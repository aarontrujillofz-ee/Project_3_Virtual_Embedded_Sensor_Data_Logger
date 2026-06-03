from pathlib import Path

from sensor_simulator import simulate_sensor_data
from data_logger import save_csv
from plot_generator import create_temperature_plot, create_voltage_plot
from test_logic import summarize_test
from report_generator import generate_pdf_report


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PLOTS_DIR = BASE_DIR / "plots"
REPORTS_DIR = BASE_DIR / "reports"

DATA_DIR.mkdir(exist_ok=True)
PLOTS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)


def main():
    print("Project 3: Virtual Embedded Sensor Data Logger")
    print("Running simulated embedded sensor test...")

    df = simulate_sensor_data(samples=120)

    csv_path = save_csv(df, DATA_DIR)
    temp_plot = create_temperature_plot(df, PLOTS_DIR)
    voltage_plot = create_voltage_plot(df, PLOTS_DIR)
    summary = summarize_test(df)

    report_path = generate_pdf_report(
        summary=summary,
        csv_path=csv_path,
        temp_plot_path=temp_plot,
        voltage_plot_path=voltage_plot,
        output_dir=REPORTS_DIR,
    )

    print()
    print("Test Complete")
    print("------------")
    print(f"CSV saved to: {csv_path}")
    print(f"Temperature plot saved to: {temp_plot}")
    print(f"Voltage plot saved to: {voltage_plot}")
    print(f"PDF report saved to: {report_path}")

    print()
    print("Engineering Summary")
    print("-------------------")
    print(f"Minimum Temperature: {summary['minimum_temperature_c']} C")
    print(f"Maximum Temperature: {summary['maximum_temperature_c']} C")
    print(f"Average Temperature: {summary['average_temperature_c']} C")
    print(f"Final Result: {summary['final_result']}")


if __name__ == "__main__":
    main()