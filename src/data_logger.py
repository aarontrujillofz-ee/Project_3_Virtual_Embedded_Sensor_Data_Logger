from pathlib import Path
from datetime import datetime


def save_csv(df, output_dir):
    """
    Save sensor data to a timestamped CSV file.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_path = output_dir / f"project3_sensor_log_{timestamp}.csv"

    df.to_csv(csv_path, index=False)

    return csv_path