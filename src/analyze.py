"""Parse the Qing Veritable Records transcriptions and measure local collocation."""
from bisect import bisect_right
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.parse import quote

from scipy.special import ndtri
from scipy.stats import chi2

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
COMMIT = "4a6d6f2088825f132521d848c2ea86cf9c9a7620"
SOURCES = {
    "Yongzheng": ("yongzheng.txt", "雍正", 1723, 13, "清实录雍正朝实录.txt"),
    "Qianlong": ("qianlong.txt", "乾隆", 1736, 60, "清实录乾隆朝实录.txt"),
}
TRANSLATE = str.maketrans("納諫謗訕無訓曉諭臺隱訐讒詆議陳摺", "纳谏谤讪无训晓谕台隐讦谗诋议陈折")
HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U0002fa1f]+")
HEADER = re.compile(r"大清(?:世宗|高宗)[\u3400-\u9fff\n　 ]{8,53}?皇帝实录卷[之第]?[　 ]*(?P<label>[一二三四五六七八九十百千〇零]+)(?=[　 \n\t]|$)")
DATE = re.compile(
    r"^[　 \t○]*(?P<era>乾隆|雍正|康熙|嘉庆)(?P<year>[元一二三四五六七八九十百廿]+)年"
    r"[、。　 ]*(?P<cycle>[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])"
    r"[、。　 春夏秋冬]*(?P<month>闰?[正一二三四五六七八九十冬腊]{1,2})月", re.M,
)
ENTRY = re.compile(r"^[　 \t]*○", re.M)
EDICT = re.compile(r"^(?:[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥][朔。　、 ]*)?(?:(?:上|又|复)?谕[、。曰总内军大吏兵礼刑户工诸各科部王]|敕谕|传谕)")
TERMS = ("谏", "纳谏", "直言", "言路", "直言无隐",
         "谤讪", "讪谤", "妄言", "诽谤", "悖逆", "逆词", "治罪", "晓谕", "禁")
FOCUS = ("谏", "直言", "言路", "妄言", "谤讪", "讪谤", "治罪", "晓谕")
MARKERS = {
    "谏": ("太宗", "魏徵", "台谏", "谏官", "纳谏", "拒谏"),
    "直言": ("无隐", "据实", "朕过", "具奏", "太宗"),
    "言路": ("广开", "科道", "密封", "阻塞"),
    "妄言": ("惑众", "祸福", "愚民", "造作", "狂妄"),
    "谤讪": ("逆词", "大逆", "先朝", "圣祖"),
    "讪谤": ("逆词", "著书", "书籍", "文字"),
    "治罪": ("刑部", "从重", "按律", "革职"),
    "晓谕": ("百姓", "军民", "传行", "明白"),
}
BUCKETS = {"Yongzheng": [(1, 13)], "Qianlong": [(y, y + 9) for y in range(1, 61, 10)]}

@dataclass(frozen=True)
class Entry:
    reign: str
    year: int
    juan: int
    ordinal: int
    line: int
    offset: int
    raw: str
    envelope: str
    genre: str

    @property
    def entry_id(self):
        return f"{self.reign[0]}-{self.ordinal:04d}-{self.line:06d}"

def cn_number(value):
    digits = dict(zip("〇一二三四五六七八九", range(10)))
    digits.update({"零": 0, "元": 1})
    units = {"十": 10, "百": 100, "千": 1000, "廿": 20}
    total, digit = 0, None
    for char in value:
        if char in digits:
            digit = digits[char]
        else:
            total += (1 if digit is None else digit) * units[char]
            digit = None
    return total + (digit or 0)

def cyclical(year):
    return "甲乙丙丁戊己庚辛壬癸"[(year - 4) % 10] + "子丑寅卯辰巳午未申酉戌亥"[(year - 4) % 12]

def write_csv(name, rows):
    if not rows:
        raise ValueError(f"No rows for {name}")
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def parse(reign, text):
    _, expected_era, _, years, _ = SOURCES[reign]
    era_base = {"康熙": 1662, "雍正": 1723, "乾隆": 1736, "嘉庆": 1796}
    headers = list(HEADER.finditer(text))
    line_starts = [m.start() for m in re.finditer("\n", text)]
    state = None
    dating_seen = set()
    rejected = []
    duplicate_blocks = []
    tracked_blocks = []
    corpus = []
    previous_block = None
    structural_ordinal = 0
    for index, header in enumerate(headers):
        start = header.end()
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        block = text[start:end]
        events = {m.start(): m for m in ENTRY.finditer(block)}
        dates = list(DATE.finditer(block))
        if not events and not dates:
            continue
        structural_ordinal += 1
        juan = cn_number(header["label"])
        tracked_blocks.append({"reign": reign, "block": structural_ordinal, "printed_juan": juan,
                               "source_line": bisect_right(line_starts, header.start()) + 1})
        if block == previous_block:
            duplicate_blocks.append(structural_ordinal)
            continue
        previous_block = block
        for stamp in dates:
            year = cn_number(stamp["year"])
            if stamp["cycle"] != cyclical(era_base[stamp["era"]] + year - 1):
                rejected.append({"reign":reign,"juan":juan,"line":bisect_right(line_starts,start+stamp.start())+1,
                                 "header": stamp[0].strip(), "reason":"year disagrees with cyclical label"})
            else:
                events[stamp.start()] = stamp
        cuts = sorted(events)
        for head, tail in zip(cuts, cuts[1:] + [len(block)]):
            match = events[head]
            segment = block[head:tail]
            raw = segment.lstrip().removeprefix("○").strip()
            text_start = start + head + segment.find(raw)
            if match.re is DATE:
                state = match["era"], cn_number(match["year"]), match["month"], match[0].strip().lstrip("○").strip()
            if state is None or state[0] != expected_era or not 1 <= state[1] <= years:
                continue
            dating_seen.add(state[1])
            if not raw:
                continue
            raw_for_genre = raw
            if match.re is DATE:
                raw_for_genre = raw_for_genre[len(state[3]):].lstrip("、。　 ")
            genre = "explicit_edict" if EDICT.match(raw_for_genre) else "other"
            corpus.append(Entry(reign, state[1], juan, structural_ordinal,
                                bisect_right(line_starts, start + head) + 1, text_start,
                                raw, state[3], genre))
    if dating_seen != set(range(1, years + 1)):
        raise ValueError(f"Incomplete dating for {reign}: {dating_seen}")
    return corpus, tracked_blocks, duplicate_blocks, rejected

def matches_for(raw, terms):
    for chunk in HAN.finditer(raw):
        normalized = chunk[0].translate(TRANSLATE)
        for term in terms:
            for hit in re.finditer(term, normalized):
                yield term, chunk.start() + hit.start(), chunk.start() + hit.end()

def context(raw, start, end, span):
    left = "".join(HAN.findall(raw[:start]))[-span:].translate(TRANSLATE)
    right = "".join(HAN.findall(raw[end:]))[:span].translate(TRANSLATE)
    return left, right

def bigrams(string):
    return (string[i:i+2] for i in range(len(string)-1))

def periods(entry):
    yield "all"
    for lo, hi in BUCKETS[entry.reign]:
        if lo <= entry.year <= hi:
            yield f"{lo:02d}-{hi:02d}"

def poisson_rate_interval(count, exposure):
    """Garwood 95% limits in occurrences per 100,000 Han characters."""
    low = chi2.ppf(.025, 2 * count) / 2 if count else 0
    high = chi2.ppf(.975, 2 * (count + 1)) / 2
    return low * 100000 / exposure, high * 100000 / exposure

def wilson_entry_interval(count, entries):
    """Wilson 95% limits in matching entries per 100 dated entries."""
    z = ndtri(.975)
    proportion = count / entries
    denominator = 1 + z**2 / entries
    center = (proportion + z**2 / (2 * entries)) / denominator
    half_width = z * math.sqrt(proportion * (1 - proportion) / entries + z**2 / (4 * entries**2)) / denominator
    return max(0, 100 * (center - half_width)), min(100, 100 * (center + half_width))

def build():
    entries, volumes, rejected, manifest = [], [], [], []
    for reign, (filename, _, _, _, upstream) in SOURCES.items():
        path = RAW / filename
        data = path.read_bytes()
        source = data.decode("utf-8").replace("\r\n", "\n")
        parsed, blocks, duplicates, date_flags = parse(reign, source)
        entries.extend(parsed)
        volumes.extend(blocks)
        rejected.extend(date_flags)
        manifest.append({"reign":reign,"filename":filename,
                         "source_url":f"https://raw.githubusercontent.com/garychowcmu/daizhigev20/{COMMIT}/"+quote("史藏/别史/"+upstream),
                         "repo_commit":COMMIT,"retrieved":"2026-11-26","bytes":len(data),
                         "decoded_codepoints":len(data.decode("utf-8")),"sha256":hashlib.sha256(data).hexdigest(),
                         "parsed_header_blocks":len(blocks),"exact_duplicate_blocks_excluded":"|".join(map(str,duplicates))})
    write_csv("source_manifest.csv", manifest)
    write_csv("volume_index.csv", volumes)
    write_csv("date_flags.csv", rejected)
    coverage = Counter()
    hits = Counter()
    entry_hits = Counter()
    n_entries = Counter()
    ctx = defaultdict(Counter)
    context_entries = defaultdict(Counter)
    slots = Counter()
    bgs = defaultdict(Counter)
    bg_slots = Counter()
    ledger, concordances = [], []
    for entry in entries:
        chunks = HAN.findall(entry.raw)
        n_chars = sum(map(len,chunks))
        groups = [(entry.reign,p,g) for p in periods(entry)
                  for g in ("all",entry.genre) if g in ("all","explicit_edict")]
        for g in groups:
            coverage[g] += n_chars
            n_entries[g] += 1
        ledger.append(dict(entry_id=entry.entry_id,reign=entry.reign,year=entry.year,juan=entry.juan,
                           block=entry.ordinal,source_line=entry.line,genre=entry.genre,
                           date_heading=entry.envelope,han_characters=n_chars))
        # Background bigrams use the same punctuation rule as windows: join Han spans.
        compact = "".join(chunks).translate(TRANSLATE)
        # The background uses all bigram positions but counts only observation vocabulary.
        bg_counts = Counter(bg for bg in bigrams(compact) if bg in WATCHED)
        for g in groups:
            if g[2] == "all":
                bgs[g].update(bg_counts)
                bg_slots[g] += max(0,len(compact)-1)
        targets_in_entry = set()
        neighbors_in_entry = defaultdict(set)
        for term,start,end in matches_for(entry.raw, TERMS):
            targets_in_entry.add(term)
            for g in groups:
                hits[g+(term,)] += 1
            if term not in FOCUS:
                continue
            left,right = context(entry.raw,start,end,20)
            if term not in ("治罪","晓谕"):
                concordances.append(dict(entry_id=entry.entry_id,reign=entry.reign,year=entry.year,juan=entry.juan,
                                    source_line=entry.line,term=term,offset=entry.offset+start,
                                    left=entry.raw[max(0,start-34):start],match=entry.raw[start:end],
                                    right=entry.raw[end:end+34]))
            for radius in (10,20):
                left_window,right_window=left[-radius:],right[:radius]
                grams=list(bigrams(left_window))+list(bigrams(right_window))
                neighbors_in_entry[(term,radius)].update(grams)
                for g in groups:
                    if g[2] == "all":
                        key=g+(term,radius)
                        slots[key]+=len(grams)
                        ctx[key].update(grams)
        for g in groups:
            for term in targets_in_entry:
                entry_hits[g+(term,)] += 1
            if g[2] == "all":
                for (term, radius), neighbors in neighbors_in_entry.items():
                    context_entries[g+(term,radius)].update(neighbors)
    rates = []
    entry_rates = []
    for g,n in sorted(coverage.items()):
        reign,period,genre=g
        for term in TERMS:
            count=hits[g+(term,)]
            low,high=poisson_rate_interval(count,n)
            rates.append(dict(reign=reign,period=period,genre=genre,term=term,count=count,
                              han_characters=n,entries=n_entries[g],per_100k=round(100000*count/n,6),
                              poisson95_lo_per_100k=round(low,6),poisson95_hi_per_100k=round(high,6)))
            matching=entry_hits[g+(term,)]
            low,high=wilson_entry_interval(matching,n_entries[g])
            entry_rates.append(dict(reign=reign,period=period,genre=genre,term=term,
                                   matching_entries=matching,entries=n_entries[g],
                                   per_100_entries=round(100*matching/n_entries[g],6),
                                   wilson95_lo_per_100=round(low,6),wilson95_hi_per_100=round(high,6)))
    write_csv("entries.csv",ledger)
    write_csv("frequencies.csv",rates)
    write_csv("frequencies_entry.csv",entry_rates)
    write_csv("concordances.csv",concordances)
    collocations = []
    for key,counts in sorted(ctx.items()):
        reign,period,genre,target,radius=key
        group=key[:3]
        n=hits[group+(target,)]
        target_entries=entry_hits[group+(target,)]
        use=set(MARKERS[target])
        tokens = set(t for t,_ in counts.most_common(25)).union(use)
        for token in sorted(tokens,key=lambda t:(-counts[t],t)):
            c=counts[token]
            matching_entries=context_entries[key][token]
            bg=bgs[group][token] if token in WATCHED else None
            lift=math.log2((c/slots[key])/(bg/bg_slots[group])) if c>=3 and bg else None
            collocations.append(dict(reign=reign,period=period,target=target,radius=radius,collocate=token,
                window_count=c,target_count=n,window_bigram_slots=slots[key],
                per_100_hits=round(100*c/n,4),specified_marker=token in use,
                matching_entries=matching_entries,target_entries=target_entries,
                per_100_target_entries=round(100*matching_entries/target_entries,4),
                background_count=bg,background_bigram_slots=bg_slots[group] if bg is not None else None,
                log2_lift=round(lift,4) if lift is not None else None))
    write_csv("collocations.csv",collocations)
    summary = {"scopes": {r: {p: {"entries": n_entries[(r,p,"all")], "han_characters": n}
                           for (name,p,g),n in coverage.items() if name==r and g=="all"}
                          for r in SOURCES},
               "excluded_or_flagged_anchors": len(rejected)}
    (OUT/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return entries

WATCHED = set().union(*MARKERS.values())

if __name__ == "__main__":
    OUT.mkdir(parents=True,exist_ok=True)
    build()
