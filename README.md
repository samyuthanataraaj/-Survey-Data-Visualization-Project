

This project demonstrates **survey data analysis** using **Python**, **Plotly**, and **Dash**.
It includes:

* A **PDF report** with key insights and visuals.
* An **interactive web-based dashboard** built using Plotly Dash.

---

## Features

✅ Loads and analyzes survey dataset (or Iris dataset if survey data unavailable).
✅ Generates descriptive statistics and visualizations.
✅ Interactive dashboard with filters and charts.
✅ PDF report summarizing insights.

---

## Tech Stack

* **Python 3.10+**
* **Pandas** – data manipulation
* **Plotly** – data visualization
* **Dash** – interactive dashboard
* **Matplotlib / ReportLab** – for PDF export

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/survey-dashboard.git
cd survey-dashboard
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, install manually:

```bash
pip install pandas plotly dash matplotlib reportlab
```

---

## Usage

### Run Dashboard

```bash
python surveydas.py
```

Then open [http://127.0.0.1:8050/](http://127.0.0.1:8050/) in your browser.

### Generate Report

The script automatically generates a **PDF report** (e.g., `survey_report.pdf`) with key charts and insights.

---

## Example Outputs

📊 **Dashboard Example:** Interactive filters and plots.
📑 **Report Example:** Clean PDF with charts and summary.

---

## Folder Structure

```
project/
│── surveydas.py        # Main dashboard + report script
│── survey_report.pdf   # Auto-generated report
│── README.md           # Project documentation
│── requirements.txt    # Python dependencies
```

---

## Future Improvements

* Add real survey datasets.
* Enhance filtering options in dashboard.
* Include AI/ML analysis for insights.

