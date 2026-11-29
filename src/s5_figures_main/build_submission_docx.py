"""Export the editable English submission draft from the manuscript source."""

from pathlib import Path
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Paper" / "Manuscript_v5.0_fulltext.md"
OUTPUT = ROOT / "Paper" / "Manuscript_v5.0_submission.docx"


def add_text(paragraph, text):
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if part.startswith("**") and part.endswith("**"):
            paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*"):
            paragraph.add_run(part[1:-1]).italic = True
        else:
            paragraph.add_run(part)


def main():
    document = Document()
    section = document.sections[0]
    section.top_margin = section.bottom_margin = Inches(0.85)
    section.left_margin = section.right_margin = Inches(0.9)
    for name, size in (("Normal", 11), ("Title", 17), ("Heading 1", 13), ("Heading 2", 11)):
        style = document.styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
    normal = document.styles["Normal"].paragraph_format
    normal.space_after = Pt(7)
    normal.line_spacing = 1.16

    # Keep the figures as separate upload files and the captions in the manuscript.
    table = None
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            fields = [field.strip() for field in line[1:-1].split("|")]
            if all(re.fullmatch(r"[-: ]+", field) for field in fields):
                continue
            if table is None:
                table = document.add_table(rows=0, cols=len(fields))
                table.style = "Table Grid"
            row = table.add_row()
            properties = row._tr.get_or_add_trPr()
            properties.append(OxmlElement("w:cantSplit"))
            if len(table.rows) == 1:
                properties.append(OxmlElement("w:tblHeader"))
            for cell, field in zip(row.cells, fields, strict=True):
                add_text(cell.paragraphs[0], field)
            continue
        table = None
        if not line or line == "---" or line.startswith((">", "**Manuscript v")):
            continue
        if line.startswith("# "):
            document.add_paragraph(line[2:], style="Title")
        elif line.startswith("## "):
            document.add_heading(line[3:], level=1)
        elif line.startswith("### "):
            document.add_heading(line[4:], level=2)
        else:
            paragraph = document.add_paragraph()
            add_text(paragraph, line)
            if re.match(r"^\[\d+\] ", line):
                paragraph.paragraph_format.keep_together = True

    document.core_properties.title = document.paragraphs[0].text
    document.core_properties.author = "Yucheng Peng"
    document.save(OUTPUT)


if __name__ == "__main__":
    main()
