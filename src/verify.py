"""Verify scope, quoted passages, and reported counts against the staged corpus."""
import csv
import hashlib
from collections import Counter

from analyze import BUCKETS, OUT, RAW, TERMS, poisson_rate_interval, wilson_entry_interval

def read(name):
    with (OUT / name).open(encoding="utf-8",newline="") as handle:
        return list(csv.DictReader(handle))

def main():
    texts = {}
    for row in read("source_manifest.csv"):
        data = (RAW / row["filename"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        texts[row["reign"]] = data.decode("utf-8").replace("\r\n","\n")

    entries = {}
    counts = Counter()
    sizes = Counter()
    last_year = {}
    for row in read("entries.csv"):
        reign,year = row["reign"],int(row["year"])
        assert row["entry_id"] not in entries
        entries[row["entry_id"]] = row
        assert year >= last_year.get(reign,1)
        last_year[reign] = year
        lo,hi = next((lo,hi) for lo,hi in BUCKETS[reign] if lo <= year <= hi)
        for period in ("all",f"{lo:02d}-{hi:02d}"):
            genres = ("all","explicit_edict") if row["genre"] == "explicit_edict" else ("all",)
            for genre in genres:
                key = reign,period,genre
                counts[key] += 1
                sizes[key] += int(row["han_characters"])
    frequencies = {}
    for row in read("frequencies.csv"):
        key = row["reign"],row["period"],row["genre"]
        assert counts[key] == int(row["entries"])
        assert sizes[key] == int(row["han_characters"])
        n = int(row["count"])
        assert abs(float(row["per_100k"]) - n*100000 / sizes[key]) < 0.000001
        low, high = poisson_rate_interval(n, sizes[key])
        assert abs(float(row["poisson95_lo_per_100k"]) - low) < 0.000001
        assert abs(float(row["poisson95_hi_per_100k"]) - high) < 0.000001
        frequencies[key+(row["term"],)] = n
    prevalence = {}
    for row in read("frequencies_entry.csv"):
        key = row["reign"],row["period"],row["genre"]
        n = counts[key]
        k = int(row["matching_entries"])
        assert n == int(row["entries"])
        assert 0 <= k <= min(n, frequencies[key+(row["term"],)])
        assert abs(float(row["per_100_entries"]) - 100*k/n) < 0.000001
        low, high = wilson_entry_interval(k,n)
        assert abs(float(row["wilson95_lo_per_100"]) - low) < 0.000001
        assert abs(float(row["wilson95_hi_per_100"]) - high) < 0.000001
        prevalence[key+(row["term"],)] = k
    for reign,periods in BUCKETS.items():
        for term in TERMS:
            for genre in ("all","explicit_edict"):
                for values in (frequencies,prevalence):
                    assert sum(values[(reign,f"{lo:02d}-{hi:02d}",genre,term)] for lo,hi in periods) == values[(reign,"all",genre,term)]
    results = [
        ("Qianlong","01-10","言路",59), ("Qianlong","all","言路",83),
        ("Qianlong","01-10","逆词",0), ("Qianlong","11-20","逆词",24),
        ("Qianlong","21-30","逆词",62), ("Qianlong","all","治罪",3000),
        ("Yongzheng","all","治罪",417), ("Yongzheng","all","直言",21),
    ]
    for reign,period,term,expected in results:
        assert frequencies[(reign,period,"all",term)] == expected
    entry_results = [
        ("Qianlong","01-10","言路",43), ("Qianlong","all","言路",65),
        ("Yongzheng","all","言路",7), ("Qianlong","01-10","逆词",0),
        ("Qianlong","11-20","逆词",18), ("Qianlong","21-30","逆词",35),
        ("Qianlong","all","逆词",116), ("Qianlong","all","治罪",2382),
        ("Yongzheng","all","治罪",326), ("Yongzheng","all","直言",19),
        ("Qianlong","all","直言",26), ("Qianlong","01-10","直言",13),
    ]
    for reign,period,term,expected in entry_results:
        assert prevalence[(reign,period,"all",term)] == expected
    collocations = {}
    for row in read("collocations.csv"):
        group = row["reign"],row["period"],"all",row["target"]
        target_entries = int(row["target_entries"])
        matching = int(row["matching_entries"])
        windows = int(row["window_count"])
        assert target_entries == prevalence[group]
        assert int(row["target_count"]) == frequencies[group]
        assert 0 <= matching <= min(target_entries,windows)
        assert abs(float(row["per_100_target_entries"]) - 100*matching/target_entries) < .000051
        if row["radius"] == "10":
            collocations[(row["reign"],row["period"],row["target"],row["collocate"])] = (windows,matching,target_entries)
    for reign,period,term,neighbor,expected in [
        ("Yongzheng","all","直言","无隐",(7,7,19)),
        ("Qianlong","all","直言","无隐",(3,3,26)),
        ("Qianlong","01-10","言路","广开",(17,17,43)),
        ("Qianlong","01-10","言路","科道",(10,10,43)),
        ("Qianlong","41-50","妄言","祸福",(8,7,14)),
        ("Qianlong","01-10","治罪","刑部",(9,9,275)),
        ("Qianlong","31-40","治罪","刑部",(60,54,391)),
    ]:
        assert collocations[(reign,period,term,neighbor)] == expected

    for row in read("concordances.csv"):
        position = int(row["offset"])
        term = row["match"]
        assert texts[row["reign"]][position:position+len(term)] == term
        assert row["source_line"] == entries[row["entry_id"]]["source_line"]
    lines = {r:s.splitlines() for r,s in texts.items()}
    for row in read("case_evidence.csv"):
        position = int(row["source_line"])-1
        assert row["excerpt"] in "\n".join(lines[row["reign"]][position:position+5])
        if row["entry_id"]:
            entry = entries[row["entry_id"]]
            for key in ("reign","juan","source_line"):
                assert row[key] == entry[key]
    print(f"Verified {len(entries):,} dated entries, the reported counts, and every evidence locator.")

if __name__=="__main__":
    main()
