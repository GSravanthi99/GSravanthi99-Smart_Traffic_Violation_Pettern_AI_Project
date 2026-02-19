
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_excel(data, filename="report.xlsx"):
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)

def generate_pdf(text, filename="report.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []
    elements.append(Paragraph(text, styles['Normal']))
    elements.append(Spacer(1, 12))
    doc.build(elements)
