"""Render the three report figures from the saved analysis tables."""
from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
OUT = ROOT / "figures"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10, "axes.spines.top":False,
                     "axes.spines.right":False, "axes.labelcolor":"#20262c",
                     "axes.titleweight":"bold", "axes.titlelocation":"left",
                     "savefig.dpi":240, "axes.axisbelow":True})
BLUE = "#15516e"
RUST = "#a74530"
GRAY = "#5d666b"
DECADES = [f"{y:02d}-{y+9:02d}" for y in range(1,61,10)]
LABELS = ["1–10","11–20","21–30","31–40","41–50","51–60"]

def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def series(ax, title, rows, values, legend=False):
    for label, data, color, dotted in rows:
        ax.plot(range(6), data, marker="s" if dotted else "o", lw=1.8, ms=4.6,
                color=color, linestyle="--" if dotted else "-", label=label)
    ax.set_title(title, fontsize=10.6, pad=7)
    ax.set_xticks(range(6), LABELS)
    ax.set_ylim(0, values)
    ax.yaxis.set_major_locator(MaxNLocator(4))
    ax.grid(axis="y",color="#e3e8eb")
    ax.tick_params(axis="both", length=0, pad=5)
    if legend:
        ax.legend(frameon=False, fontsize=8.5, loc="upper right", handlelength=2.5)

def main():
    OUT.mkdir(exist_ok=True)
    frequencies={(x["reign"],x["period"],x["genre"],x["term"]):float(x["per_100k"])
                 for x in read("frequencies.csv")}
    prevalence={(x["period"],x["term"]):float(x["per_100_entries"])
                for x in read("frequencies_entry.csv") if x["reign"]=="Qianlong" and x["genre"]=="all"}
    collocations={(x["reign"],x["period"],x["target"],x["collocate"],x["radius"]):float(x["per_100_hits"])
                  for x in read("collocations.csv")}
    def f(term,genre):
        return [frequencies[("Qianlong",p,genre,term)] for p in DECADES]
    def c(target,word):
        return [collocations.get(("Qianlong",p,target,word,"10"),float("nan")) for p in DECADES]

    fig, axs=plt.subplots(2,2,figsize=(8.1,4.8))
    for i,(ax,term,title,cap) in enumerate(zip(axs.flat,
        ("言路","直言","逆词","悖逆"),
        ("A  Avenues for speaking","B  Frank speech","C  Seditious words","D  Rebellious or insubordinate"),(8,1,5,8))):
        series(ax,title,[("All entries",f(term,"all"),BLUE,False),
                         ("Explicit edicts",f(term,"explicit_edict"),RUST,True)],cap,i==0)
    fig.supylabel("Occurrences per 100,000 Han characters",x=.02,fontsize=10)
    fig.supxlabel("Qianlong reign years",fontsize=10)
    fig.subplots_adjust(left=.11,right=.98,bottom=.13,top=.94,wspace=.23,hspace=.48)
    fig.savefig(OUT / "figure1_decade_rates.png")
    plt.close(fig)

    fig,axs=plt.subplots(1,2,figsize=(8.1,2.75))
    series(axs[0],"A  Reckless talk",[
        ("Fortune and misfortune",c("妄言","祸福"),BLUE,False),
        ("Mislead the crowd",c("妄言","惑众"),RUST,True)],55,True)
    series(axs[1],"B  Punish the offense",[
        ("Severely",c("治罪","从重"),BLUE,False),
        ("Board of Punishments",c("治罪","刑部"),RUST,True)],30,True)
    fig.supylabel("Context hits per 100 targets",x=.02,fontsize=9)
    fig.supxlabel("Qianlong reign years",fontsize=10,y=.015)
    fig.subplots_adjust(left=.105,right=.98,bottom=.20,top=.90,wspace=.23)
    fig.savefig(OUT / "figure2_context_rates.png")
    plt.close(fig)

    def indexed(values, reference):
        baseline = values[reference]
        if not baseline:
            raise ValueError("The reference period must have a positive rate.")
        return [100 * value / baseline for value in values]

    fig, axs = plt.subplots(1, 2, figsize=(8.1, 3.2))
    for ax, term, title, reference, scale in (
        (axs[0], "言路", "A  Avenues for speaking", 0, 115),
        (axs[1], "逆词", "B  Seditious words", 1, 300),
    ):
        series(ax, title, [
            ("Occurrence rate", indexed(f(term,"all"),reference), BLUE, False),
            ("Entry prevalence", indexed([prevalence[p,term] for p in DECADES],reference), RUST, True),
        ], scale)
        ax.axhline(100, color=GRAY, lw=.8, linestyle=":", zorder=1)
        ax.set_yticks([0, 100, 200, 300] if reference else [0, 25, 50, 75, 100])
    handles, labels = axs[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="upper center", bbox_to_anchor=(.56,1),
               ncols=2, fontsize=10)
    fig.supylabel("Index (reference period = 100)", x=.02, fontsize=10)
    fig.supxlabel("Qianlong reign years", y=.025, fontsize=10)
    fig.subplots_adjust(left=.11,right=.98,bottom=.18,top=.76,wspace=.22)
    fig.savefig(OUT / "figure3_occurrence_entry_trends.png")
    plt.close(fig)

if __name__=="__main__":
    main()
