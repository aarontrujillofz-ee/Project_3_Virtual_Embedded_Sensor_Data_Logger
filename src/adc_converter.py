VREF = 3.3
ADC_MAX = 4095


def voltage_to_adc(voltage, vref=VREF, adc_max=ADC_MAX):
    """
    Convert voltage into a simulated ADC value.
    Uses a 12-bit ADC range from 0 to 4095.
    """
    voltage = max(0, min(vref, voltage))
    adc_value = int((voltage / vref) * adc_max)
    return adc_value


def adc_to_voltage(adc_value, vref=VREF, adc_max=ADC_MAX):
    """
    Convert a simulated ADC value back into voltage.
    """
    adc_value = max(0, min(adc_max, adc_value))
    voltage = (adc_value / adc_max) * vref
    return voltage