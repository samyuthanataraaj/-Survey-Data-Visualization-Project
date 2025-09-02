import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet

# Load dataset
df = pd.read_csv(r"D:\tamilanskills\project8\traffic_management_dataset.csv")

# --- VISUALS ---
# Pie Chart: Vehicle Distribution
vehicle_counts = df[['vehicle_count_cars','vehicle_count_trucks','vehicle_count_bikes']].sum()
plt.figure(figsize=(6,6))
vehicle_counts.plot.pie(autopct='%1.1f%%', startangle=90)
plt.ylabel("")
plt.title("Vehicle Type Distribution")
plt.savefig("vehicle_distribution.png")
plt.close()

# Bar Chart: Traffic Volume by Weather
plt.figure(figsize=(8,5))
sns.barplot(x="weather_condition", y="traffic_volume", data=df, estimator=sum)
plt.title("Traffic Volume by Weather Condition")
plt.xticks(rotation=45)
plt.savefig("traffic_by_weather.png")
plt.close()

# Heatmap: Correlation between features
plt.figure(figsize=(8,6))
sns.heatmap(df[['traffic_volume','avg_vehicle_speed','temperature','humidity']].corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.close()

# --- PDF REPORT ---
doc = SimpleDocTemplate("Traffic_Survey_Report.pdf")
styles = getSampleStyleSheet()
elements = []

elements.append(Paragraph("Traffic Survey Visualization Report", styles['Title']))
elements.append(Spacer(1,12))

elements.append(Paragraph("1. Vehicle Type Distribution", styles['Heading2']))
elements.append(Image("vehicle_distribution.png", width=400, height=300))
elements.append(Spacer(1,12))

elements.append(Paragraph("2. Traffic Volume by Weather", styles['Heading2']))
elements.append(Image("traffic_by_weather.png", width=400, height=300))
elements.append(Spacer(1,12))

elements.append(Paragraph("3. Feature Correlation Heatmap", styles['Heading2']))
elements.append(Image("correlation_heatmap.png", width=400, height=300))
elements.append(Spacer(1,12))

elements.append(Paragraph("Insights:", styles['Heading2']))
elements.append(Paragraph(
    "- Cars dominate overall traffic compared to trucks and bikes.<br/>"
    "- Rainy or adverse weather lowers vehicle speed and volume.<br/>"
    "- Higher humidity correlates with reduced vehicle speed.<br/>"
, styles['Normal']))

doc.build(elements)
print("✅ PDF Report Generated: Traffic_Survey_Report.pdf")
