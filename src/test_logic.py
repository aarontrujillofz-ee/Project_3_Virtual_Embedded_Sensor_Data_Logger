WARNING_LIMIT_C = 40
FAIL_LIMIT_C = 50


def get_status(temp_c):
    """
    Classify the temperature reading as NORMAL, WARN, or FAIL.
    """
    if temp_c >= FAIL_LIMIT_C:
        return "FAIL"
    elif temp_c >= WARNING_LIMIT_C:
        return "WARN"
    else:
        return "NORMAL"


def summarize_test(df):
    """
    Calculate engineering summary values and final test result.
    """
    max_temp = df["temperature_c"].max()
    min_temp = df["temperature_c"].min()
    avg_temp = df["temperature_c"].mean()

    if "FAIL" in df["status"].values:
        final_result = "FAIL"
    elif "WARN" in df["status"].values:
        final_result = "WARN"
    else:
        final_result = "PASS"

    return {
        "minimum_temperature_c": round(min_temp, 2),
        "maximum_temperature_c": round(max_temp, 2),
        "average_temperature_c": round(avg_temp, 2),
        "final_result": final_result,
    }