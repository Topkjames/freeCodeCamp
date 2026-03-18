from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image

# File path
poster_path = "Topk_James_Focus_and_Time_Stretch_Rule_Poster.pdf"

# Create document
doc_poster = SimpleDocTemplate(poster_path, pagesize=A4, title="Focus & Time Stretch Rule Poster")
styles = getSampleStyleSheet()

# Define styles
title_style = ParagraphStyle(
    'TitleStyle',
    parent=styles['Title'],
    fontSize=28,
    leading=32,
    alignment=1,
    textColor=colors.HexColor("#0B5394")  # Deep Blue
)

rule_title_style = ParagraphStyle(
    'RuleTitle',
    parent=styles['Heading2'],
    fontSize=20,
    textColor=colors.HexColor("#FFD700"),  # Gold
    spaceBefore=10,
    spaceAfter=10,
    alignment=1
)

text_style = ParagraphStyle(
    'TextStyle',
    parent=styles['Normal'],
    fontSize=14,
    leading=20,
    textColor=colors.black,
    alignment=1
)

quote_style = ParagraphStyle(
    'QuoteStyle',
    parent=styles['Normal'],
    fontSize=16,
    textColor=colors.HexColor("#0B5394"),
    leading=22,
    alignment=1,
    spaceBefore=12,
    spaceAfter=12
)

signature_style = ParagraphStyle(
    'SignatureStyle',
    parent=styles['Normal'],
    fontSize=14,
    textColor=colors.HexColor("#FFD700"),
    alignment=2
)

# Build content
poster_content = []

poster_content.append(Spacer(1, 0.5 * inch))
poster_content.append(Paragraph("FOCUS & TIME STRETCH RULE", title_style))
poster_content.append(Spacer(1, 0.2 * inch))

poster_content.append(Paragraph("“Discipline means structure — not restriction.”", quote_style))

poster_content.append(Spacer(1, 0.2 * inch))
poster_content.append(Paragraph("""
- Extend your study or work time <b>only when you're in deep focus or finishing something important.</b><br/>
- <b>Never</b> stretch time for distractions or random browsing.<br/>
- Always <b>record where you stopped</b> before ending your session.<br/>
- <b>Consistency beats perfection</b> — daily progress matters more than perfect timing.
""", text_style))

poster_content.append(Spacer(1, 0.3 * inch))
poster_content.append(Paragraph("⚡ “If it’s productive, extend it. If it’s random, end it.”", quote_style))

poster_content.append(Spacer(1, 0.4 * inch))
poster_content.append(Paragraph("DAILY FOCUS METER (1–10)", rule_title_style))
poster_content.append(Spacer(1, 0.1 * inch))

# Create focus meter boxes visually
focus_meter_data = [["☐ 1", "☐ 2", "☐ 3", "☐ 4", "☐ 5", "☐ 6", "☐ 7", "☐ 8", "☐ 9", "☐ 10"]]
focus_meter_table = Table(focus_meter_data, colWidths=[50]*10)
focus_meter_table.setStyle(TableStyle([
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 12),
    ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#0B5394"))
]))
poster_content.append(focus_meter_table)

poster_content.append(Spacer(1, 0.3 * inch))
poster_content.append(Paragraph("“Focus is the art of ignoring lesser things.”", quote_style))
poster_content.append(Spacer(1, 0.6 * inch))

# Signature section
poster_content.append(Paragraph("Topk James", signature_style))
poster_content.append(Paragraph("_____________________", signature_style))
poster_content.append(Paragraph("Signature", signature_style))

# Build the PDF
doc_poster.build(poster_content)

poster_path
