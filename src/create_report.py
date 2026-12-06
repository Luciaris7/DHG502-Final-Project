"""Build the editable, typeset report from its text, tables, and figures."""
from pathlib import Path
import csv
import re

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report"
NAME = "DHG502_Final_Report"
TERM_NAMES = [
    ("言路", "言路  Avenues for speaking"), ("谏", "諫  Remonstrate"),
    ("直言", "直言  Speak frankly"),
    ("谤讪", "謗訕  Slander"), ("讪谤", "訕謗  Defame"), ("妄言", "妄言  Reckless talk"),
    ("逆词", "逆詞  Seditious words"), ("悖逆", "悖逆  Insubordination"),
    ("治罪", "治罪  Punish the offense"), ("晓谕", "曉諭  Notify or admonish"),
]

def set_type(style, size=12, bold=False, italic=False):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = RGBColor(0,0,0)
    fonts = style._element.get_or_add_rPr().rFonts
    for key in ("asciiTheme","hAnsiTheme","eastAsiaTheme","cstheme"):
        fonts.attrib.pop(qn(f"w:{key}"),None)
    fonts.set(qn("w:eastAsia"),"Noto Serif CJK TC")

def add_text(paragraph, text):
    for index, piece in enumerate(text.split("*")):
        for token in re.split(r"(https://[^\s]+)", piece):
            if not token:
                continue
            if token.startswith("https://"):
                add_link(paragraph, token)
            else:
                paragraph.add_run(token).italic=bool(index % 2)

def add_link(paragraph, url):
    relation = paragraph.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"),relation)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"),"single")
    props.append(underline)
    run.append(props)
    label = OxmlElement("w:t")
    label.text = url
    run.append(label)
    link.append(run)
    paragraph._p.append(link)

def data_rows(filename):
    with (ROOT/"data/processed"/filename).open(encoding="utf-8",newline="") as stream:
        return {(r["reign"],r["period"],r["term"]):r
                for r in csv.DictReader(stream) if r["genre"]=="all"}

def add_table(doc, title, rows, widths, note):
    p=doc.add_paragraph(title,style="Table Caption")
    p.paragraph_format.keep_with_next=True
    table=doc.add_table(rows=1,cols=len(widths))
    table.alignment=WD_TABLE_ALIGNMENT.CENTER
    table.style="Table Grid"
    table.autofit=False
    for c,w in zip(table.columns,widths):
        c.width=Inches(w)
    for idx,row in enumerate(rows):
        table_row=table.rows[0] if idx==0 else table.add_row()
        props=table_row._tr.get_or_add_trPr()
        props.append(OxmlElement("w:cantSplit"))
        if idx==0:
            props.append(OxmlElement("w:tblHeader"))
        for j,(cell,value) in enumerate(zip(table_row.cells,row)):
            cell.width=table.columns[j].width
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p=cell.paragraphs[0]
            p.style="Table Text"
            p.paragraph_format.keep_with_next=True
            if j>0:
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            run=p.add_run(value)
            run.bold=idx==0
            if idx%2==0:
                shade=OxmlElement("w:shd")
                shade.set(qn("w:fill"), "E8EEF2" if idx==0 else "F3F5F6")
                cell._tc.get_or_add_tcPr().append(shade)
    doc.add_paragraph(note, style="Figure Caption")

def add_reign_rates(doc):
    frequencies=data_rows("frequencies.csv")
    rows=[("Term","Yongzheng\nCount / rate","Qianlong\nCount / rate")]
    for term,label in TERM_NAMES:
        values=[frequencies[(reign,"all",term)] for reign in ("Yongzheng","Qianlong")]
        rows.append((label,*(f'{int(r["count"]):,} / {float(r["per_100k"]):.2f}' for r in values)))
    add_table(doc, "Table 1. Occurrences and normalized rates across the two reigns", rows,
              (3.55,1.475,1.475), "Rates are occurrences per 100,000 Han characters.")

def add_entry_counts(doc):
    frequencies=data_rows("frequencies.csv")
    prevalence=data_rows("frequencies_entry.csv")
    rows=[("Term","Yongzheng","Qianlong","Qianlong\nyears 1–10")]
    groups=(("Yongzheng","all"),("Qianlong","all"),("Qianlong","01-10"))
    for term in ("言路","直言","谤讪","讪谤","妄言","逆词","悖逆","治罪"):
        label=next(label.split()[0] for key,label in TERM_NAMES if key==term)
        values=[]
        for reign,period in groups:
            key=reign,period,term
            values.append(f'{int(frequencies[key]["count"]):,} / {int(prevalence[key]["matching_entries"]):,}')
        rows.append((label,*values))
    add_table(doc, "Table 2. Occurrence counts and distinct entries containing each term", rows,
              (1,1.75,1.75,2), "Cells show occurrences / entries containing the term. Each entry counts once per term.")

def add_figure(doc,name,caption,alt):
    p=doc.add_paragraph(style="Figure Image")
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    image=p.add_run().add_picture(str(ROOT/"figures"/name),width=Inches(6.45))
    image._inline.docPr.set("descr",alt)
    doc.add_paragraph(caption,style="Figure Caption")

def main():
    doc=Document()
    doc.core_properties.title="Remonstrance and Punishable Speech in the Qing Veritable Records"
    doc.core_properties.author="James, Tony, and Wenqian"
    section=doc.sections[0]
    section.page_width=Inches(8.5)
    section.page_height=Inches(11)
    section.top_margin=section.bottom_margin=section.left_margin=section.right_margin=Inches(1)
    section.footer_distance=Inches(.45)
    styles=doc.styles
    normal=styles["Normal"]
    set_type(normal)
    normal.paragraph_format.line_spacing=Pt(24)
    normal.paragraph_format.space_after=Pt(0)
    for name,size,bold,italic in (("Title",12,True,False),("Heading 1",12,True,False),("Heading 2",12,True,True)):
        style=styles[name]
        set_type(style,size,bold,italic)
        ppr=style._element.get_or_add_pPr()
        for border in ppr.findall(qn("w:pBdr")):
            ppr.remove(border)
        style.paragraph_format.line_spacing=Pt(24)
        style.paragraph_format.space_before=Pt(6 if name!="Title" else 0)
        style.paragraph_format.space_after=Pt(0)
        style.paragraph_format.keep_with_next=True
    for name,size,spacing,bold in (("Metadata",12,24,False),("Table Text",12,17,False),
                                    ("Table Caption",12,18,True),("Figure Caption",12,18,False),
                                    ("Figure Image",12,None,False),("Bibliography Entry",12,24,False)):
        style=styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
        style.base_style=normal
        set_type(style,size,bold)
        style.paragraph_format.line_spacing=Pt(spacing) if spacing else 1
        style.paragraph_format.space_before=Pt(0)
        style.paragraph_format.space_after=Pt(0)
    styles["Table Text"].paragraph_format.space_after=Pt(2)
    styles["Table Text"].paragraph_format.space_before=Pt(2)
    styles["Figure Image"].paragraph_format.keep_with_next=True
    styles["Figure Image"].paragraph_format.space_before=Pt(7)
    styles["Figure Caption"].paragraph_format.space_after=Pt(7)
    styles["Figure Caption"].paragraph_format.space_before=Pt(4)
    bib=styles["Bibliography Entry"].paragraph_format
    bib.left_indent=Inches(.27)
    bib.first_line_indent=Inches(-.27)
    bib.space_after=Pt(7)
    bib.keep_together=True

    content=(REPORT/"report_text.md").read_text(encoding="utf-8").strip().split("\n\n")
    first,*body=content
    title,author,course=first.splitlines()
    for line,style in [(title.removeprefix("# "),"Title"),(author,"Metadata"),(course,"Metadata")]:
        p=doc.add_paragraph(line,style=style)
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next=True
    in_references=False
    for block in body:
        if block.startswith("### "):
            doc.add_heading(block[4:],2)
        elif block.startswith("## "):
            doc.add_heading(block[3:],1)
            in_references=block=="## References"
        elif block=="@table1":
            add_reign_rates(doc)
        elif block=="@table2":
            add_entry_counts(doc)
        elif block=="@figure1":
            add_figure(doc,"figure1_decade_rates.png",
                       "Figure 1. Qianlong rates for 言路, 直言, 逆詞, and 悖逆. The dashed series uses only entries with explicit edict openers.",
                       "Four panels compare all entries and entries starting with an edict by Qianlong reign decade. Avenues for speaking and frank speech peak early. Seditious words rise after decade one. Insubordination peaks in years 41–50.")
        elif block=="@figure2":
            add_figure(doc,"figure2_context_rates.png",
                       "Figure 2. Selected bigrams within ten Han characters of 妄言 and 治罪 in Qianlong. Rates count collocate occurrences per 100 target hits.",
                       "The fortune and misfortune marker peaks near reckless talk in years 41–50. The Board of Punishments marker appears more frequently around punish the offense by years 31–40.")
        elif block=="@figure3":
            add_figure(doc,"figure3_occurrence_entry_trends.png",
                       "Figure 3. Occurrence rates and entry prevalence by Qianlong reign decade. Each series is indexed to its reference period. For 言路, years 1–10 = 100. For 逆詞, years 11–20 = 100 because both rates are zero in years 1–10.",
                       "Two panels compare indexed occurrence rates and entry prevalence. Avenues for speaking peak in years 1–10. Seditious words peak in years 21–30 by both measures. The panels use different vertical scales.")
        else:
            p=doc.add_paragraph(style="Bibliography Entry" if in_references else "Normal")
            if not in_references:
                p.paragraph_format.first_line_indent=Inches(.25)
            add_text(p,block.replace("\n"," "))
    footer=section.footer.paragraphs[0]
    footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    footer.paragraph_format.line_spacing=1
    field=OxmlElement("w:fldSimple")
    field.set(qn("w:instr"),"PAGE")
    footer._p.append(field)
    doc.save(REPORT/f"{NAME}.docx")

if __name__=="__main__":
    main()
