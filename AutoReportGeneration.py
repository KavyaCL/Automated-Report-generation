pip install pandas fpdf matplotlib

import pandas as pd
from fpdf import FPDF
import matplotlib.pyplot as plt
import os
import subprocess
import platform


# =======================
# 1. LOAD DATA
# =======================
file_name = "sales_data.csv"  # Replace with your CSV
df = pd.read_csv(file_name)

if df.empty:
    raise Exception("CSV file is empty!")

# =======================
# 2. ANALYZE DATA
# =======================
numeric_cols = df.select_dtypes(include='number').columns.tolist()
summary_stats = df[numeric_cols].agg(['sum', 'mean', 'max', 'min']).round(2) if numeric_cols else None

# Calculate Total if Quantity and Price exist
if 'Quantity' in df.columns and 'Price' in df.columns:
    df['Total'] = df['Quantity'] * df['Price']
    overall_total = df['Total'].sum()
else:
    overall_total = 'N/A'

# =======================
# 3. CREATE CHARTS
# =======================
charts = []

# Bar chart for Total per Product
if 'Product' in df.columns and 'Total' in df.columns and df['Total'].dtype != object:
    plt.figure(figsize=(6,4))
    plt.bar(df['Product'], df['Total'], color='skyblue')
    plt.title('Total Sales per Product')
    plt.xlabel('Product')
    plt.ylabel('Total Sales')
    chart_file1 = 'chart_bar.png'
    plt.tight_layout()
    plt.savefig(chart_file1)
    plt.close()
    charts.append(chart_file1)

# Pie chart for proportion of Total per Product
if 'Product' in df.columns and 'Total' in df.columns and df['Total'].dtype != object:
    plt.figure(figsize=(5,5))
    plt.pie(df['Total'], labels=df['Product'], autopct='%1.1f%%', startangle=140)
    plt.title('Sales Distribution')
    chart_file2 = 'chart_pie.png'
    plt.tight_layout()
    plt.savefig(chart_file2)
    plt.close()
    charts.append(chart_file2)

# =======================
# 4. GENERATE PDF
# =======================
class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.set_text_color(0, 51, 102)
        self.cell(0, 10, 'Professional Sales Report', ln=True, align='C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

pdf = PDFReport()
pdf.add_page()

# =======================
# Add Summary Statistics
# =======================
pdf.set_font("Arial", 'B', 12)
pdf.set_text_color(0,0,0)
pdf.cell(0, 10, 'Summary Statistics:', ln=True)
pdf.ln(2)

if summary_stats is not None:
    for col in summary_stats.columns:
        stats_line = f"{col}: Sum={summary_stats[col]['sum']}, Mean={summary_stats[col]['mean']}, Max={summary_stats[col]['max']}, Min={summary_stats[col]['min']}"
        pdf.set_font("Arial", '', 12)
        pdf.cell(0, 8, stats_line, ln=True)

pdf.ln(5)
pdf.set_font("Arial", 'B', 12)
pdf.cell(0, 10, f"Overall Total Sales: {overall_total}", ln=True)
pdf.ln(5)

# =======================
# Add Table
# =======================
pdf.set_font("Arial", 'B', 12)
col_width = pdf.w / (len(df.columns)+1)
pdf.set_fill_color(200, 220, 255)

# Table header
for col in df.columns:
    pdf.cell(col_width, 10, str(col), border=1, align='C', fill=True)
pdf.ln()

# Table rows
pdf.set_font("Arial", '', 12)
fill = False
for _, row in df.iterrows():
    for col in df.columns:
        pdf.cell(col_width, 10, str(row[col]), border=1, align='C', fill=fill)
    pdf.ln()
    fill = not fill

# =======================
# Add Charts
# =======================
for chart in charts:
    pdf.add_page()
    pdf.image(chart, x=20, w=pdf.w - 40)

# =======================
# Save PDF
# =======================
pdf_file = "professional_sales_report.pdf"
pdf.output(pdf_file)
print(f"Professional PDF report generated successfully: {pdf_file}")

pdf_file = "professional_sales_report.pdf"
pdf.output(pdf_file)
print(f"Professional PDF report generated successfully: {pdf_file}")

# Automatically open PDF
def open_pdf(path):
    system_name = platform.system()
    if system_name == "Windows":
        os.startfile(path)  # Works on Windows
    elif system_name == "Darwin":  # macOS
        subprocess.call(["open", path])
    else:  # Linux
        subprocess.call(["xdg-open", path])

open_pdf(pdf_file)

