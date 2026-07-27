"""
Convert CZS Nexus sketch from markdown to .docx with formatting requirements:
- Font: Arial 12pt
- Single line spacing (1.0)
- Margins: 2 cm all sides
- Headings: 14pt bold (H1), 12pt bold (H2)
"""

import re
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn


def parse_markdown_to_docx(md_path: str, docx_path: str):
    doc = Document()

    # Page setup: 2 cm margins (CZS Nexus requirement)
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(12)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(4)
    style.paragraph_format.line_spacing = 1.0

    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    in_table = False
    table_rows_buffer = []

    while i < len(lines):
        line = lines[i].rstrip()

        # Skip empty lines
        if not line:
            i += 1
            continue

        # Horizontal rule
        if line.strip() == '---':
            i += 1
            continue

        # H1 heading
        if line.startswith('# ') and not line.startswith('## '):
            text = line[2:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(text)
            run.bold = True
            run.font.size = Pt(14)
            run.font.name = 'Arial'
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.0
            i += 1
            continue

        # H2 heading
        if line.startswith('## '):
            text = line[3:].strip()
            p = doc.add_paragraph()
            run = p.add_run(text)
            run.bold = True
            run.font.size = Pt(12)
            run.font.name = 'Arial'
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.0
            i += 1
            continue

        # Table rows
        if line.startswith('|') and line.endswith('|'):
            table_rows_buffer.append(line)
            # Check if next line is also a table row
            if i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
                i += 1
                continue
            # End of table - render it
            _render_table(doc, table_rows_buffer)
            table_rows_buffer = []
            i += 1
            continue
        elif table_rows_buffer:
            # Non-table line after table buffer means buffer is stale - flush
            table_rows_buffer = []

        # List items
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            prefix = '– '  # en dash bullet
            text = line.strip()[2:].strip()
            _add_formatted_run(p, prefix + text)
            i += 1
            continue

        # Regular paragraph — parse inline bold
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.0
        _add_formatted_run(p, line.strip())
        i += 1

    doc.save(docx_path)
    print(f"Saved: {docx_path}")


def _render_table(doc, rows):
    """Convert markdown table rows to a Word table."""
    # Filter out separator row (|---|)
    data_rows = [r for r in rows if not re.match(r'^\|[\s\-:]+\|$', r.strip())]
    if not data_rows:
        return

    cells_data = []
    for row in data_rows:
        cells = [c.strip() for c in row.strip().strip('|').split('|')]
        cells_data.append(cells)

    if not cells_data:
        return

    table = doc.add_table(rows=len(cells_data), cols=len(cells_data[0]))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'

    for r_idx, row_data in enumerate(cells_data):
        for c_idx, cell_text in enumerate(row_data):
            cell = table.cell(r_idx, c_idx)
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0

            run = p.add_run(cell_text)
            run.font.name = 'Arial'
            run.font.size = Pt(11)

            # Header row bold
            if r_idx == 0:
                run.bold = True
            # Total rows bold
            if cell_text.startswith('**') and cell_text.endswith('**'):
                run.bold = True
                run.text = cell_text.strip('*')

    doc.add_paragraph()  # spacing after table


def _add_formatted_run(paragraph, text):
    """Add text to paragraph, handling inline **bold** markers."""
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        else:
            run = paragraph.add_run(part)
        run.font.name = 'Arial'
        run.font.size = Pt(12)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 build_docx.py <input.md> [output.docx]")
        sys.exit(1)

    md_path = sys.argv[1]
    docx_path = sys.argv[2] if len(sys.argv) > 2 else str(Path(md_path).with_suffix('.docx'))

    if not Path(md_path).exists():
        print(f"Error: {md_path} not found")
        sys.exit(1)

    parse_markdown_to_docx(md_path, docx_path)
