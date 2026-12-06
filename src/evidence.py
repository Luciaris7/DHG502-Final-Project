"""Record citations for the passages discussed in the report."""
from analyze import RAW, SOURCES, parse, write_csv

DOSSIER = "https://lfglib.cn/text/historylib/205640.html"
SAMPLES = [
    ("Yongzheng", 30, "务择忠诚为国、直言无隐者", "Official remonstrance", ""),
    ("Yongzheng", 50, "谤讪君上", "Zha Siting and Wang Jingqi", ""),
    ("Yongzheng", 81, "曾静之谤讪。由于误听流言", "Zeng Jing and Lü Liuliang", ""),
    ("Yongzheng", 87, "朕之不行诛戮者。实有隐衷", "Zeng Jing and Lü Liuliang", ""),
    ("Qianlong", 13, "广开言路。俾大小臣工。皆得密封摺奏", "Official remonstrance", ""),
    ("Qianlong", 397, "呈献诗联。毁谤圣贤", "Wang Zhaoji", "First series, Wang Zhaoji case"),
    ("Qianlong", 484, "诗文日记。谤讪诪张。大逆不道", "Hu Zhongzao", "First series, Hu Zhongzao case"),
    ("Qianlong", 486, "胡中藻免其凌迟。著即行处斩", "Hu Zhongzao", "First series, Hu Zhongzao case"),
    ("Qianlong", 1043, "此实大逆不法", "Wang Xihou", ""),
    ("Qianlong", 1054, "竟似欲杜天下人刊书传世之路", "Licensing proposal and earlier cases", ""),
    ("Qianlong", 1067, "久匿伊祖逆词", "Xu Shukui", ""),
    ("Qianlong", 1080, "妄言祸福。哄骗愚民", "Li Wanchun", ""),
    ("Qianlong", 1372, "魏徵果直言无隐", "Tang precedent", ""),
]

def main():
    records = {}
    for reign, (filename, *_) in SOURCES.items():
        records[reign] = parse(reign, (RAW / filename).read_text(encoding="utf-8"))[0]
    rows = []
    for reign, juan, excerpt, topic, dossier in SAMPLES:
        entry = next(e for e in records[reign] if e.juan == juan and excerpt in e.raw)
        rows.append(dict(topic=topic,reign=reign,reign_year=entry.year,juan=juan,
                         entry_id=entry.entry_id,source_line=entry.line,heading=entry.envelope,
                         excerpt=excerpt,dossier_locator=dossier,dossier_url=DOSSIER if dossier else ""))
    # These passages are in the accession transition, before Qianlong year 1.
    qianlong = (RAW / "qianlong.txt").read_text(encoding="utf-8")
    for juan, excerpt, date in [
        (5, "停其讲解。其颁发原书。著该督抚汇送礼部", "雍正十三年十月"),
        (9, "曾静、张熙、著照法司所拟。凌迟处死", "雍正十三年十二月"),
    ]:
        position = qianlong.index(excerpt)
        rows.append(dict(topic="Zeng Jing and the succession",reign="Qianlong",
                         reign_year="",juan=juan,entry_id="",source_line=qianlong.count("\n",0,position)+1,
                         heading=date,excerpt=excerpt,dossier_locator="",dossier_url=""))
    write_csv("case_evidence.csv", rows)

if __name__ == "__main__":
    main()
