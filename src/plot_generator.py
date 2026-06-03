from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt


def create_temperature_plot(df, output_dir):
    """
    Create a temperature vs. time plot.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    plot_path = output_dir / f"temperature_plot_{timestamp}.png"

    plt.figure()
    plt.plot(df["time_s"], df["temperature_c"])
    plt.axhline(40, linestyle="--", label="Warning Limit 40 C")
    plt.axhline(50, linestyle="--", label="Fail Limit 50 C")
    plt.xlabel("Time (s)")
    plt.ylabel("Temperature (C)")
    plt.title("Project 3 Virtual Embedded Sensor Temperature Test")
    plt.legend()
    plt.grid(True)
    plt.savefig(plot_path, dpi=300, bbox_inches="tight")
    plt.close()

    return plot_path


def create_voltage_plot(df, output_dir):
    """
    Create a voltage vs. time plot.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    plot_path = output_dir / f"voltage_plot_{timestamp}.png"

    plt.figure()
    plt.plot(df["time_s"], df["voltage_v"])
    plt.xlabel("Time (s)")
    plt.ylabel("Sensor Voltage (V)")
    plt.title("Project 3 Virtual Sensor Voltage Output")
    plt.grid(True)
    plt.savefig(plot_path, dpi=300, bbox_inches="tight")
    plt.close()

    return plot_path