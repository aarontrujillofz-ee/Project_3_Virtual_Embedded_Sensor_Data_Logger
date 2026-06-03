import random
import pandas as pd

from adc_converter import voltage_to_adc
from test_logic import get_status


def temperature_to_voltage(temp_c):
    """
    Simulates a virtual temperature sensor output voltage.
    The voltage increases as temperature increases.
    """
    voltage = 0.5 + (temp_c * 0.02)
    return max(0, min(3.3, voltage))


def simulate_sensor_data(samples=120):
    """
    Creates simulated embedded sensor readings over time.
    """
    rows = []

    for t in range(samples):
        base_temp = 25 + (t * 0.18)
        noise = random.uniform(-0.6, 0.6)
        temp_c = base_temp + noise

        voltage = temperature_to_voltage(temp_c)
        adc_value = voltage_to_adc(voltage)
        status = get_status(temp_c)

        rows.append({
            "time_s": t,
            "adc_value": adc_value,
            "voltage_v": round(voltage, 3),
            "temperature_c": round(temp_c, 2),
            "status": status,
        })

    return pd.DataFrame(rows)