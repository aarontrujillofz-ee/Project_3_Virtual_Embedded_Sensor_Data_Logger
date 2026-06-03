# Engineering Design Notes

## Project 3: Virtual Embedded Sensor Data Logger and Test Automation System

## 1. Design Purpose

The purpose of this project is to simulate an embedded sensor data acquisition system using Python. The system represents how a microcontroller could read an analog temperature sensor, convert the signal into voltage and ADC values, evaluate the result against engineering limits, and generate automated test documentation.

This project was designed to demonstrate embedded systems thinking, sensor modeling, test automation, data logging, plotting, and professional report generation without requiring physical hardware.

## 2. System Design Concept

The system is divided into several major parts:

1. Virtual sensor model
2. ADC conversion model
3. Test logic
4. CSV data logging
5. Plot generation
6. PDF report generation
7. Main program controller

Each section is separated into its own Python file to make the project easier to read, test, and improve.

## 3. Virtual Sensor Model

The virtual sensor simulates a temperature sensor whose voltage increases as temperature increases.

The simulated temperature starts near room temperature and slowly increases over time. Random noise is added to represent real-world measurement variation.

The temperature-to-voltage relationship is modeled using:

```text
voltage = 0.5 + temperature_c × 0.02
```

This means:

* At 25°C, the sensor voltage is about 1.0 V
* As temperature increases, voltage increases
* The output is limited so it stays within the 0 V to 3.3 V range

This is a simplified model, but it is useful for demonstrating embedded sensor data acquisition.

## 4. ADC Conversion Model

The project uses a virtual 12-bit ADC model.

The ADC settings are:

| Parameter         | Value     |
| ----------------- | --------- |
| Reference Voltage | 3.3 V     |
| ADC Resolution    | 12-bit    |
| ADC Range         | 0 to 4095 |

The ADC conversion equation is:

```text
adc_value = voltage / 3.3 × 4095
```

This simulates how a microcontroller converts an analog voltage into a digital value.

## 5. Test Logic Design

The system classifies each temperature reading into one of three states:

| Status | Condition                           |
| ------ | ----------------------------------- |
| NORMAL | Temperature below 40°C              |
| WARN   | Temperature from 40°C to below 50°C |
| FAIL   | Temperature 50°C or higher          |

The final test result is based on the highest severity condition found during the test.

For example:

* If all readings stay below 40°C, the final result is PASS.
* If any reading reaches 40°C but stays below 50°C, the final result is WARN.
* If any reading reaches 50°C or higher, the final result is FAIL.

## 6. Modular Code Design

The project was organized into separate Python modules.

| File                  | Purpose                                    |
| --------------------- | ------------------------------------------ |
| `main.py`             | Runs the full project workflow             |
| `sensor_simulator.py` | Generates simulated sensor data            |
| `adc_converter.py`    | Converts voltage to ADC and ADC to voltage |
| `test_logic.py`       | Handles NORMAL, WARN, and FAIL logic       |
| `data_logger.py`      | Saves data to CSV                          |
| `plot_generator.py`   | Creates temperature and voltage plots      |
| `report_generator.py` | Generates the PDF engineering report       |

This modular structure makes the project more professional and easier to maintain.

## 7. Data Logging Design

The project saves simulated test data into timestamped CSV files.

Each CSV file contains:

| Column          | Description                      |
| --------------- | -------------------------------- |
| `time_s`        | Time in seconds                  |
| `adc_value`     | Simulated 12-bit ADC value       |
| `voltage_v`     | Simulated sensor voltage         |
| `temperature_c` | Simulated temperature in Celsius |
| `status`        | NORMAL, WARN, or FAIL status     |

Timestamped file names make it possible to keep multiple test runs without overwriting previous results.

## 8. Plot Design

The project generates two plots:

1. Temperature vs. Time
2. Voltage vs. Time

The temperature plot includes warning and failure limit lines at:

* 40°C warning limit
* 50°C failure limit

These plots help visualize the simulated embedded system behavior over time.

## 9. PDF Report Design

The PDF report is automatically generated after each test run.

The report includes:

* Project title
* Test date and time
* Project overview
* Test limits
* Engineering summary table
* CSV output file path
* Temperature plot
* Voltage plot
* Engineering conclusion

This makes the project look more like a real engineering validation workflow.

## 10. Engineering Result Interpretation

A sample successful test run produced a WARN result.

The system reached a maximum temperature above 40°C, which triggered the warning condition. However, the temperature stayed below 50°C, so the system did not fail.

This shows that the test logic is working correctly.

## 11. Design Strengths

This project demonstrates several important engineering skills:

* Embedded systems concepts
* Sensor simulation
* ADC modeling
* Python programming
* Modular software design
* Automated testing
* CSV data logging
* Plot generation
* PDF report generation
* Engineering documentation

## 12. Future Design Improvements

Future improvements could include:

* Real-time live plotting
* A graphical user interface
* Multiple sensor channels
* User-adjustable test limits
* Simulated serial communication
* More realistic NTC thermistor equation
* Arduino, ESP32, Raspberry Pi Pico, or Tiva-C support
* Unit tests for each Python module
* GitHub Actions automated testing

## 13. Conclusion

The design successfully models a virtual embedded sensor monitoring and test automation system. The project shows how sensor data can be simulated, converted, evaluated, logged, plotted, and reported using a professional engineering workflow.

This project is useful for demonstrating skills related to electrical engineering, embedded systems, test engineering, validation engineering, and automation.
