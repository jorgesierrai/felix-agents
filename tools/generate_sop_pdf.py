"""
Generate Felix Pago CS Copilot SOP — professional PDF via reportlab Platypus.
Run: python -m tools.generate_sop_pdf
Output: assets:/Felix_Pago_CS_Copilot_SOP.pdf
"""

import re
import os
import sys
from typing import List, Tuple

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, HRFlowable, KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate

# ── Paths ──────────────────────────────────────────────────────────────────────
_ROOT     = os.path.join(os.path.dirname(__file__), "..")
_SOP_MD   = os.path.join(_ROOT, "data", "sop.md")
_OUT_DIR  = os.path.join(_ROOT, "assets:")
_OUT_PDF  = os.path.join(_OUT_DIR, "Felix_Pago_CS_Copilot_SOP.pdf")

# ── Brand colors ───────────────────────────────────────────────────────────────
NAVY    = colors.HexColor("#1B3A6B")
TEAL    = colors.HexColor("#00857C")
AMBER   = colors.HexColor("#E8A020")
RED_C   = colors.HexColor("#CC2936")
LGRAY   = colors.HexColor("#F5F5F5")
MGRAY   = colors.HexColor("#CCCCCC")
DGRAY   = colors.HexColor("#555555")
WHITE   = colors.white
BLACK   = colors.black

ZONE_COLOR = {"GREEN": TEAL, "YELLOW": AMBER, "RED": RED_C}
ZONE_BG    = {
    "GREEN":  colors.HexColor("#E8F5F4"),
    "YELLOW": colors.HexColor("#FEF9E7"),
    "RED":    colors.HexColor("#FDEDEE"),
}

PAGE_W, PAGE_H = LETTER
MARGIN = 0.75 * inch
BODY_W = PAGE_W - 2 * MARGIN

# ── Styles ────────────────────────────────────────────────────────────────────
def _build_styles():
    base = getSampleStyleSheet()
    s = {}

    def add(name, **kw):
        s[name] = ParagraphStyle(name, **kw)

    add("Cover_Title",
        fontName="Helvetica-Bold", fontSize=28, leading=34,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=12)
    add("Cover_Sub",
        fontName="Helvetica", fontSize=14, leading=18,
        textColor=DGRAY, alignment=TA_CENTER, spaceAfter=6)
    add("Cover_Meta",
        fontName="Helvetica", fontSize=11, leading=15,
        textColor=DGRAY, alignment=TA_CENTER, spaceAfter=4)

    add("Ch_Header",
        fontName="Helvetica-Bold", fontSize=16, leading=20,
        textColor=WHITE, spaceBefore=6, spaceAfter=6)

    add("Sec_Header",
        fontName="Helvetica-Bold", fontSize=13, leading=17,
        textColor=WHITE, spaceBefore=4, spaceAfter=4)

    add("Sub_Header",
        fontName="Helvetica-Bold", fontSize=11, leading=15,
        textColor=NAVY, spaceBefore=10, spaceAfter=4)

    add("Body",
        fontName="Helvetica", fontSize=9.5, leading=14,
        textColor=BLACK, spaceBefore=2, spaceAfter=4,
        alignment=TA_JUSTIFY)

    add("Bold_Body",
        fontName="Helvetica-Bold", fontSize=9.5, leading=14,
        textColor=BLACK, spaceBefore=2, spaceAfter=2)

    add("Bullet",
        fontName="Helvetica", fontSize=9.5, leading=13,
        textColor=BLACK, leftIndent=16, bulletIndent=4,
        spaceBefore=1, spaceAfter=1)

    add("Num",
        fontName="Helvetica", fontSize=9.5, leading=13,
        textColor=BLACK, leftIndent=20, bulletIndent=4,
        spaceBefore=1, spaceAfter=1)

    add("Code",
        fontName="Courier", fontSize=8.5, leading=12,
        textColor=colors.HexColor("#333333"),
        backColor=LGRAY, leftIndent=12, rightIndent=12,
        spaceBefore=4, spaceAfter=4)

    add("TOC_Ch",
        fontName="Helvetica-Bold", fontSize=11, leading=16,
        textColor=NAVY, spaceBefore=6, spaceAfter=2)

    add("TOC_Sec",
        fontName="Helvetica", fontSize=9.5, leading=14,
        textColor=DGRAY, leftIndent=16, spaceBefore=1, spaceAfter=1)

    add("Footer",
        fontName="Helvetica", fontSize=8, textColor=MGRAY,
        alignment=TA_CENTER)

    add("Zone_Label",
        fontName="Helvetica-Bold", fontSize=8, leading=11,
        textColor=WHITE, alignment=TA_CENTER)

    add("Table_Header",
        fontName="Helvetica-Bold", fontSize=8.5, leading=12,
        textColor=WHITE, alignment=TA_CENTER)

    add("Table_Cell",
        fontName="Helvetica", fontSize=8.5, leading=12,
        textColor=BLACK)

    return s

STYLES = _build_styles()


# ── Page layout with header/footer ────────────────────────────────────────────
class SectionState:
    current_chapter = ""
    current_zone    = "GREEN"


_state = SectionState()


def _first_page(canv: canvas.Canvas, doc):
    canv.saveState()
    # Thin top bar
    canv.setFillColor(NAVY)
    canv.rect(0, PAGE_H - 0.35 * inch, PAGE_W, 0.35 * inch, fill=1, stroke=0)
    # Footer
    canv.setFillColor(MGRAY)
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(PAGE_W / 2, 0.4 * inch,
        "Felix Pago — Customer Support Copilot  |  Internal Use Only  |  Confidential")
    canv.restoreState()


def _later_pages(canv: canvas.Canvas, doc):
    canv.saveState()
    # Top bar
    canv.setFillColor(NAVY)
    canv.rect(0, PAGE_H - 0.35 * inch, PAGE_W, 0.35 * inch, fill=1, stroke=0)
    # Chapter label in bar
    canv.setFillColor(WHITE)
    canv.setFont("Helvetica-Bold", 8)
    canv.drawString(MARGIN, PAGE_H - 0.25 * inch, _state.current_chapter[:80])
    # Page number
    canv.drawRightString(PAGE_W - MARGIN, PAGE_H - 0.25 * inch,
                         f"Page {doc.page}")
    # Footer
    canv.setFillColor(MGRAY)
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(PAGE_W / 2, 0.4 * inch,
        "Felix Pago — Customer Support Copilot  |  Internal Use Only  |  Confidential")
    canv.restoreState()


# ── Markdown-lite inline renderer ─────────────────────────────────────────────
def _inline(text: str) -> str:
    """Convert **bold**, `code`, and bare > quotes to reportlab XML."""
    # Escape ampersands first
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # **bold**
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # *italic*
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    # `code`
    text = re.sub(r'`(.+?)`', r'<font name="Courier" size="9">\1</font>', text)
    return text


# ── Table parser ──────────────────────────────────────────────────────────────
def _parse_table(lines: List[str]) -> List[List[str]]:
    rows = []
    for line in lines:
        if re.match(r'^\s*\|[-| :]+\|\s*$', line):
            continue  # separator row
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
    return rows


def _build_table(rows: List[List[str]], zone_color) -> Table:
    if not rows:
        return Spacer(0, 0)

    n_cols = max(len(r) for r in rows)
    # Pad short rows
    rows = [r + [''] * (n_cols - len(r)) for r in rows]

    col_w = BODY_W / n_cols

    data = []
    for i, row in enumerate(rows):
        cell_row = []
        for cell in row:
            style = STYLES["Table_Header"] if i == 0 else STYLES["Table_Cell"]
            cell_row.append(Paragraph(_inline(cell), style))
        data.append(cell_row)

    tbl = Table(data, colWidths=[col_w] * n_cols, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0), zone_color),
        ("TEXTCOLOR",   (0, 0), (-1, 0), WHITE),
        ("FONTNAME",    (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE",    (0, 0), (-1, 0), 8.5),
        ("ALIGN",       (0, 0), (-1, 0), "CENTER"),
        ("BACKGROUND",  (0, 1), (-1, -1), LGRAY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LGRAY]),
        ("FONTNAME",    (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE",    (0, 1), (-1, -1), 8.5),
        ("GRID",        (0, 0), (-1, -1), 0.5, MGRAY),
        ("VALIGN",      (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING",  (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING",   (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 4),
    ]))
    return tbl


# ── SOP parser → flowables ────────────────────────────────────────────────────

CHAPTER_MAP = {
    "SOP-1": "Chapter 1 — Tone, Register & Communication",
    "SOP-2": "Chapter 2 — Transaction Status & Partner Operations",
    "SOP-3": "Chapter 3 — KYC, Limits & Account Verification",
    "SOP-4": "Chapter 4 — Refunds, Cancellations & Disputes",
    "SOP-5": "Chapter 5 — Fees, FX Rates & Pricing Transparency",
    "SOP-6": "Chapter 6 — Compliance, AML & Fraud",
    "SOP-7": "Chapter 7 — Escalation & Supervisor Protocols",
    "SOP-8": "Chapter 8 — Corridor Operations",
    "SOP-9": "Chapter 9 — Partner & Channel Operations",
    "SOP-10": "Chapter 10 — Quality Assurance & Continuous Improvement",
}


def _chapter_key(section_id: str) -> str:
    m = re.match(r'(SOP-\d+)', section_id)
    return m.group(1) if m else ""


def _zone_badge(zone: str) -> Table:
    color = ZONE_COLOR.get(zone, TEAL)
    cell  = Paragraph(zone, STYLES["Zone_Label"])
    tbl   = Table([[cell]], colWidths=[0.7 * inch])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0, 0), (-1, -1), color),
        ("TOPPADDING",   (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 3),
        ("LEFTPADDING",  (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return tbl


def _section_header_row(section_id: str, title: str, zone: str) -> Table:
    zone_color = ZONE_COLOR.get(zone, TEAL)
    badge_text = Paragraph(zone, STYLES["Zone_Label"])
    badge_tbl  = Table([[badge_text]], colWidths=[0.65 * inch])
    badge_tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0, 0), (-1, -1), zone_color),
        ("TOPPADDING",   (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 5),
        ("LEFTPADDING",  (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))

    header_txt = Paragraph(
        f"{section_id} — {title}",
        STYLES["Sec_Header"]
    )
    header_bg = ZONE_COLOR.get(zone, TEAL)

    row_tbl = Table(
        [[header_txt, badge_tbl]],
        colWidths=[BODY_W - 0.75 * inch, 0.75 * inch],
    )
    row_tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0, 0), (0, 0), header_bg),
        ("BACKGROUND",   (1, 0), (1, 0), zone_color),
        ("VALIGN",       (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING",  (0, 0), (0, 0), 8),
        ("RIGHTPADDING", (0, 0), (0, 0), 4),
        ("TOPPADDING",   (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 6),
        ("LINEBELOW",    (0, 0), (-1, -1), 1, ZONE_COLOR.get(zone, TEAL)),
    ]))
    return row_tbl


def _parse_sop(sop_path: str):
    with open(sop_path, "r", encoding="utf-8") as f:
        raw = f.read()

    section_blocks = re.split(r'(?=^---\nsection_id:)', raw, flags=re.MULTILINE)
    section_blocks = [b.strip() for b in section_blocks if b.strip()]

    story = []
    seen_chapters = set()

    for block in section_blocks:
        fm_match = re.match(r'^---\n(.*?)\n---\n(.*)', block, re.DOTALL)
        if not fm_match:
            continue
        fm_raw, body = fm_match.group(1), fm_match.group(2).strip()

        fm: dict = {}
        for line in fm_raw.splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                fm[k.strip()] = v.strip()

        section_id = fm.get("section_id", "")
        title      = fm.get("title", "")
        zone       = fm.get("policy_zone", "GREEN")
        updated    = fm.get("last_updated", "")

        # Chapter break
        ch_key = _chapter_key(section_id)
        if ch_key and ch_key not in seen_chapters:
            seen_chapters.add(ch_key)
            ch_label = CHAPTER_MAP.get(ch_key, ch_key)
            _state.current_chapter = ch_label
            story.append(PageBreak())
            story.append(Spacer(1, 0.3 * inch))
            # Chapter header bar
            ch_tbl = Table(
                [[Paragraph(ch_label, STYLES["Ch_Header"])]],
                colWidths=[BODY_W],
            )
            ch_tbl.setStyle(TableStyle([
                ("BACKGROUND",   (0, 0), (-1, -1), NAVY),
                ("TOPPADDING",   (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING",(0, 0), (-1, -1), 10),
                ("LEFTPADDING",  (0, 0), (-1, -1), 12),
            ]))
            story.append(ch_tbl)
            story.append(Spacer(1, 0.2 * inch))

        # Section header
        _state.current_chapter = f"{section_id} — {title}"
        story.append(KeepTogether([
            _section_header_row(section_id, title, zone),
            Spacer(1, 0.08 * inch),
        ]))

        # Parse body
        body = re.sub(r'^## SOP-[^\n]+\n', '', body).strip()
        story += _render_body(body, zone)
        story.append(Spacer(1, 0.2 * inch))
        story.append(HRFlowable(width=BODY_W, thickness=0.5, color=MGRAY))
        story.append(Spacer(1, 0.15 * inch))

    return story


def _render_body(body: str, zone: str) -> list:
    """Convert markdown-lite body text to reportlab flowables."""
    zone_color = ZONE_COLOR.get(zone, TEAL)
    story = []
    lines = body.split('\n')
    i = 0

    while i < len(lines):
        line = lines[i]

        # --- Table block ---
        if line.startswith('|'):
            table_lines = []
            while i < len(lines) and lines[i].startswith('|'):
                table_lines.append(lines[i])
                i += 1
            rows = _parse_table(table_lines)
            if rows:
                story.append(Spacer(1, 0.06 * inch))
                story.append(_build_table(rows, zone_color))
                story.append(Spacer(1, 0.06 * inch))
            continue

        # --- ### Sub-header ---
        if line.startswith('### '):
            text = line[4:].strip()
            story.append(Spacer(1, 0.05 * inch))
            story.append(Paragraph(_inline(text), STYLES["Sub_Header"]))
            i += 1
            continue

        # --- ## Section header (skip — already rendered) ---
        if line.startswith('## '):
            i += 1
            continue

        # --- # Title ---
        if line.startswith('# '):
            text = line[2:].strip()
            story.append(Paragraph(_inline(text), STYLES["Sub_Header"]))
            i += 1
            continue

        # --- Bullet list ---
        if re.match(r'^\s*[-*]\s+', line):
            text = re.sub(r'^\s*[-*]\s+', '', line)
            story.append(Paragraph(
                f"• {_inline(text)}",
                STYLES["Bullet"]
            ))
            i += 1
            continue

        # --- Numbered list ---
        if re.match(r'^\s*\d+\.\s+', line):
            m = re.match(r'^\s*(\d+)\.\s+(.*)', line)
            num, text = m.group(1), m.group(2)
            story.append(Paragraph(
                f"{num}. {_inline(text)}",
                STYLES["Num"]
            ))
            i += 1
            continue

        # --- Code block ---
        if line.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1  # skip closing ```
            code_text = '\n'.join(code_lines)
            story.append(Paragraph(
                code_text.replace('\n', '<br/>').replace(' ', '&nbsp;'),
                STYLES["Code"]
            ))
            continue

        # --- Blockquote ---
        if line.startswith('> '):
            text = line[2:].strip()
            story.append(Paragraph(
                f"<i>{_inline(text)}</i>",
                ParagraphStyle("Quote",
                    parent=STYLES["Body"],
                    leftIndent=16, rightIndent=16,
                    textColor=DGRAY,
                    borderPad=4,
                )
            ))
            i += 1
            continue

        # --- Horizontal rule ---
        if re.match(r'^-{3,}$', line.strip()):
            story.append(Spacer(1, 0.04 * inch))
            story.append(HRFlowable(width=BODY_W, thickness=0.5, color=MGRAY))
            story.append(Spacer(1, 0.04 * inch))
            i += 1
            continue

        # --- Blank line ---
        if not line.strip():
            story.append(Spacer(1, 0.04 * inch))
            i += 1
            continue

        # --- Normal paragraph (may contain **bold**) ---
        story.append(Paragraph(_inline(line.strip()), STYLES["Body"]))
        i += 1

    return story


# ── Cover page ────────────────────────────────────────────────────────────────
def _build_cover() -> list:
    story = []
    story.append(Spacer(1, 1.5 * inch))

    # Logo bar
    logo_tbl = Table(
        [[Paragraph("FELIX PAGO", ParagraphStyle(
            "Logo", fontName="Helvetica-Bold", fontSize=32,
            textColor=WHITE, alignment=TA_CENTER))]],
        colWidths=[BODY_W],
    )
    logo_tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0, 0), (-1, -1), NAVY),
        ("TOPPADDING",   (0, 0), (-1, -1), 18),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 18),
    ]))
    story.append(logo_tbl)
    story.append(Spacer(1, 0.4 * inch))

    story.append(Paragraph(
        "Customer Support Copilot",
        STYLES["Cover_Title"]
    ))
    story.append(Paragraph(
        "Standard Operating Procedures",
        ParagraphStyle("CoverSub2", fontName="Helvetica-Bold",
                       fontSize=18, textColor=TEAL, alignment=TA_CENTER,
                       spaceAfter=24)
    ))
    story.append(Spacer(1, 0.5 * inch))

    # Zone legend
    legend_data = [
        [
            Paragraph("Policy Zone Legend", ParagraphStyle(
                "LegendTitle", fontName="Helvetica-Bold", fontSize=10,
                textColor=NAVY, alignment=TA_CENTER)),
            "", ""
        ],
        [
            Paragraph("GREEN\nDraft autonomously", ParagraphStyle(
                "LG", fontName="Helvetica-Bold", fontSize=9,
                textColor=WHITE, alignment=TA_CENTER)),
            Paragraph("YELLOW\nReview required", ParagraphStyle(
                "LY", fontName="Helvetica-Bold", fontSize=9,
                textColor=WHITE, alignment=TA_CENTER)),
            Paragraph("RED\nHard escalate — do not draft", ParagraphStyle(
                "LR", fontName="Helvetica-Bold", fontSize=9,
                textColor=WHITE, alignment=TA_CENTER)),
        ]
    ]
    legend_tbl = Table(legend_data, colWidths=[BODY_W / 3] * 3)
    legend_tbl.setStyle(TableStyle([
        ("SPAN",         (0, 0), (-1, 0)),
        ("BACKGROUND",   (0, 0), (-1, 0), LGRAY),
        ("BACKGROUND",   (0, 1), (0, 1), TEAL),
        ("BACKGROUND",   (1, 1), (1, 1), AMBER),
        ("BACKGROUND",   (2, 1), (2, 1), RED_C),
        ("TOPPADDING",   (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 10),
        ("LEFTPADDING",  (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("GRID",         (0, 0), (-1, -1), 0.5, MGRAY),
    ]))
    story.append(legend_tbl)
    story.append(Spacer(1, 0.5 * inch))

    # Meta
    story.append(Paragraph("Version 2.0 — May 2026", STYLES["Cover_Meta"]))
    story.append(Paragraph("Classification: Internal / Confidential", STYLES["Cover_Meta"]))
    story.append(Paragraph(
        "10 Chapters · 46 Sections · AI-Assisted Compliance",
        STYLES["Cover_Meta"]
    ))

    story.append(PageBreak())
    return story


# ── Table of Contents ─────────────────────────────────────────────────────────
def _build_toc(sop_path: str) -> list:
    with open(sop_path, "r", encoding="utf-8") as f:
        raw = f.read()

    section_blocks = re.split(r'(?=^---\nsection_id:)', raw, flags=re.MULTILINE)
    section_blocks = [b.strip() for b in section_blocks if b.strip()]

    story = []
    story.append(Paragraph("Table of Contents", ParagraphStyle(
        "TOC_Title", fontName="Helvetica-Bold", fontSize=20,
        textColor=NAVY, spaceAfter=16
    )))
    story.append(HRFlowable(width=BODY_W, thickness=1, color=NAVY))
    story.append(Spacer(1, 0.12 * inch))

    seen_chapters = set()

    for block in section_blocks:
        fm_match = re.match(r'^---\n(.*?)\n---\n', block, re.DOTALL)
        if not fm_match:
            continue
        fm: dict = {}
        for line in fm_match.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                fm[k.strip()] = v.strip()

        section_id = fm.get("section_id", "")
        title      = fm.get("title", "")
        zone       = fm.get("policy_zone", "GREEN")

        ch_key = _chapter_key(section_id)
        if ch_key and ch_key not in seen_chapters:
            seen_chapters.add(ch_key)
            ch_label = CHAPTER_MAP.get(ch_key, ch_key)
            story.append(Spacer(1, 0.08 * inch))
            story.append(Paragraph(ch_label, STYLES["TOC_Ch"]))

        zone_dot = {
            "GREEN":  "<font color='#00857C'>●</font>",
            "YELLOW": "<font color='#E8A020'>●</font>",
            "RED":    "<font color='#CC2936'>●</font>",
        }.get(zone, "●")

        story.append(Paragraph(
            f"&nbsp;&nbsp;{zone_dot}&nbsp; {section_id} — {title}",
            STYLES["TOC_Sec"]
        ))

    story.append(PageBreak())
    return story


# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    os.makedirs(_OUT_DIR, exist_ok=True)

    doc = SimpleDocTemplate(
        _OUT_PDF,
        pagesize=LETTER,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=MARGIN + 0.35 * inch,
        bottomMargin=MARGIN,
        title="Felix Pago CS Copilot — Standard Operating Procedures",
        author="Felix Pago",
        subject="Customer Support AI Copilot SOP v2.0",
    )

    story = []
    story += _build_cover()
    story += _build_toc(_SOP_MD)
    story += _parse_sop(_SOP_MD)

    print(f"[generate_sop_pdf] Building PDF …")
    doc.build(story, onFirstPage=_first_page, onLaterPages=_later_pages)
    size_kb = os.path.getsize(_OUT_PDF) // 1024
    print(f"[generate_sop_pdf] Done → {_OUT_PDF}  ({size_kb} KB)")


if __name__ == "__main__":
    main()
