from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib import colors

ROOT = Path(__file__).resolve().parent
input_path = ROOT / "assignment_answers.md"
output_path = ROOT / "assignment_submission.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CustomBody', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, leading=13, spaceAfter=6))
styles.add(ParagraphStyle(name='CustomHeading1', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=16, leading=20, spaceAfter=10, textColor=colors.HexColor('#0b3d91')))
styles.add(ParagraphStyle(name='CustomHeading2', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=12, leading=14, spaceAfter=8, textColor=colors.HexColor('#1f4e79')))
styles.add(ParagraphStyle(name='CustomHeading3', parent=styles['Heading3'], fontName='Helvetica-Bold', fontSize=10.5, leading=12, spaceAfter=6))

story = []

with input_path.open("r", encoding="utf-8") as handle:
    lines = handle.readlines()

for line in lines:
    raw = line.rstrip('\n')
    if not raw.strip():
        story.append(Spacer(1, 6))
        continue
    if raw.startswith('# '):
        story.append(Paragraph(raw[2:], styles['CustomHeading1']))
    elif raw.startswith('## '):
        story.append(Paragraph(raw[3:], styles['CustomHeading2']))
    elif raw.startswith('### '):
        story.append(Paragraph(raw[4:], styles['CustomHeading3']))
    elif raw.startswith('- '):
        story.append(Paragraph(f"• {raw[2:]}", styles['CustomBody']))
    else:
        story.append(Paragraph(raw, styles['CustomBody']))


doc = SimpleDocTemplate(str(output_path), pagesize=A4, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
doc.build(story)
print(f"PDF created: {output_path}")
