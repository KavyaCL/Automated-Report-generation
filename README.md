# 📊 Professional Sales Report Generator

This project processes **sales data from a CSV file**, performs analysis, generates **charts**, and creates a **professional PDF report** with summary statistics, tables, and visualizations.

---

## ✨ Features

* 📥 Load sales data from a CSV file.
* 📈 Automatically calculate **sum, mean, max, min** for numeric columns.
* 💰 Compute **total sales** if `Quantity` and `Price` columns exist.
* 📊 Generate charts:

  * **Bar Chart** → Total sales per product
  * **Pie Chart** → Sales distribution across products
* 📄 Export a **professional PDF report** with:

  * Summary statistics
  * Overall total sales
  * Data table
  * Charts (embedded in pages)
* ⚡ Automatically open the generated PDF after creation.

---

## 🛠️ Requirements

Install the required dependencies with:

```bash
pip install pandas matplotlib fpdf
```

---

## 📂 Project Structure

```
📦 sales-report-generator
 ┣ 📜 sales_report.py          # Main script
 ┣ 📜 sales_data.csv           # Input dataset (replace with your own)
 ┣ 📜 README.md                # Documentation
 ┗ 📜 requirements.txt         # (Optional) dependencies
```

---

## ▶️ Usage

1. Place your **CSV file** (e.g., `sales_data.csv`) in the project folder.
   Example CSV format:

   | Product  | Quantity | Price |
   | -------- | -------- | ----- |
   | Laptop   | 5        | 700   |
   | Mouse    | 10       | 25    |
   | Keyboard | 8        | 50    |

2. Update the script if your CSV has a different name:

   ```python
   file_name = "sales_data.csv"  # Replace with your file
   ```

3. Run the script:

   ```bash
   python sales_report.py
   ```

4. Output:

   * `professional_sales_report.pdf` → Generated report
   * `chart_bar.png`, `chart_pie.png` → Temporary chart images

---

## 📊 Example PDF Contents

* **Title Page with Header/Footer**
* **Summary Statistics** (sum, mean, max, min)
* **Overall Total Sales**
* **Tabular Data Representation**
* **Charts (Bar & Pie)**

---

## 🚀 Future Enhancements

* Add **line charts** for time-series sales data.
* Export report as **Excel/HTML** in addition to PDF.
* Add **interactive dashboard** with Streamlit or Flask.

---

✅ With this project, you can generate **professional, automated sales reports** in just one click!

---


