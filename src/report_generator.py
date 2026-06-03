from pathlib import Path
from datetime import datetime

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
)


def generate_pdf_report(summary, csv_path, temp_plot_path, voltage_plot_path, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = output_dir / f"project3_engineering_report_{timestamp}.pdf"

    doc = SimpleDocTemplate(
        str(report_path),
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()
    story = []

    title = "Project 3: Virtual Embedded Sensor Data Logger and Test Automation System"
    story.append(Paragraph(title, styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Engineering Test Report", styles["Heading2"]))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", styles["Normal"]))
    story.append(Spacer(1, 12))

    overview = """
    This report documents a simulated embedded sensor test. The system models a virtual
    microcontroller reading analog temperature sensor data, converting the signal into voltage
    and ADC values, evaluating warning and failure limits, logging results to CSV, generating
    plots, and producing an engineering summary.
    """
    story.append(Paragraph("Project Overview", styles["Heading2"]))
    story.append(Paragraph(overview, styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Test Limits", styles["Heading2"]))

    limits_table = Table([
        ["Condition", "Limit"],
        ["Normal", "Temperature below 40°C"],
        ["Warning", "Temperature from 40°C to below 50°C"],
        ["Fail", "Temperature 50°C or higher"],
    ])

    limits_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))

    story.append(limits_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Engineering Summary", styles["Heading2"]))

    summary_table = Table([
        ["Measurement", "Value"],
        ["Minimum Temperature", f"{summary['minimum_temperature_c']} °C"],
        ["Maximum Temperature", f"{summary['maximum_temperature_c']} °C"],
        ["Average Temperature", f"{summary['average_temperature_c']} °C"],
        ["Final Result", summary["final_result"]],
    ])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))

    story.append(summary_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Generated Files", styles["Heading2"]))
    story.append(Paragraph(f"CSV Data File: {csv_path}", styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Temperature Plot", styles["Heading2"]))
    story.append(Image(str(temp_plot_path), width=500, height=350))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Voltage Plot", styles["Heading2"]))
    story.append(Image(str(voltage_plot_path), width=500, height=350))
    story.append(Spacer(1, 12))

    conclusion = f"""
    The simulated embedded sensor test completed with a final result of {summary['final_result']}.
    The maximum recorded temperature was {summary['maximum_temperature_c']} °C. This project
    demonstrates virtual embedded data acquisition, sensor simulation, ADC conversion,
    automated test evaluation, CSV logging, plotting, and PDF report generation.
    """
    story.append(Paragraph("Engineering Conclusion", styles["Heading2"]))
    story.append(Paragraph(conclusion, styles["Normal"]))

    doc.build(story)

    return report_path