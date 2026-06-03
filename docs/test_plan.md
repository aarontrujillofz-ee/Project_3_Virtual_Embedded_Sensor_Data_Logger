# Project 3 Test Plan

## Virtual Embedded Sensor Data Logger and Test Automation System

## 1. Test Plan Overview

This test plan describes how the Virtual Embedded Sensor Data Logger and Test Automation System is tested. The purpose of the test is to verify that the software can simulate embedded sensor data, convert sensor values into voltage and ADC readings, classify system status, log data, generate plots, and create a PDF engineering report.

The project does not require physical hardware. Instead, it uses a virtual sensor model to represent how an embedded system might monitor temperature data from an analog sensor.

## 2. Test Objective

The main objective of this test is to confirm that the program can:

* Generate simulated temperature sensor readings
* Convert simulated temperature into sensor voltage
* Convert sensor voltage into a 12-bit ADC value
* Classify each reading as NORMAL, WARN, or FAIL
* Save the test data to a CSV file
* Generate temperature and voltage plots
* Create a PDF engineering report
* Display an engineering summary in the terminal

## 3. Test Setup

The test is performed using a Python virtual environment.

### Software Used

* Python
* Pandas
* Matplotlib
* ReportLab
* Windows PowerShell
* Visual Studio Code

### Project Folders Used

| Folder    | Purpose                 |
| --------- | ----------------------- |
| `src`     | Python source code      |
| `data`    | Generated CSV data logs |
| `plots`   | Generated graph images  |
| `reports` | Generated PDF reports   |
| `docs`    | Project documentation   |
| `tests`   | Future unit tests       |

## 4. Simulated System Description

The software simulates a temperature sensor that increases in temperature over time. Random noise is added to make the data more realistic.

The virtual sensor model converts temperature into voltage using a simple linear relationship. The voltage is then converted into a simulated ADC value.

The ADC model uses:

| Parameter         | Value     |
| ----------------- | --------- |
| Reference Voltage | 3.3 V     |
| ADC Resolution    | 12-bit    |
| ADC Range         | 0 to 4095 |

## 5. Test Limits

The system uses the following temperature limits:

| Status | Condition                           |
| ------ | ----------------------------------- |
| NORMAL | Temperature below 40°C              |
| WARN   | Temperature from 40°C to below 50°C |
| FAIL   | Temperature 50°C or higher          |

The final result is based on the highest severity status detected during the test.

## 6. Test Procedure

### Step 1: Open the Project Folder

```powershell
cd "C:\Users\fall3\Desktop\Project_3_Virtual_Embedded_Sensor_Data_Logger"
```

### Step 2: Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Run the Program

```powershell
python src\main.py
```

### Step 4: Verify Terminal Output

The program should display:

* CSV file path
* Temperature plot path
* Voltage plot path
* PDF report path
* Minimum temperature
* Maximum temperature
* Average temperature
* Final result

### Step 5: Verify Generated Files

Run the following commands:

```powershell
dir data
dir plots
dir reports
```

The program should create new timestamped output files in each folder.

## 7. Expected Results

The program is expected to generate:

| Output           | Expected Result                              |
| ---------------- | -------------------------------------------- |
| CSV data log     | Created in the `data` folder                 |
| Temperature plot | Created in the `plots` folder                |
| Voltage plot     | Created in the `plots` folder                |
| PDF report       | Created in the `reports` folder              |
| Terminal summary | Displays min, max, average, and final result |

## 8. Pass Criteria

The test passes if:

* The Python program runs without errors
* A CSV file is created
* A temperature plot is created
* A voltage plot is created
* A PDF report is created
* The terminal prints an engineering summary
* The final result correctly matches the temperature limits

## 9. Example Test Result

A successful test run produced the following output:

| Measurement         | Value   |
| ------------------- | ------- |
| Minimum Temperature | 24.89°C |
| Maximum Temperature | 46.30°C |
| Average Temperature | 35.69°C |
| Final Result        | WARN    |

The result was classified as WARN because the simulated temperature exceeded the 40°C warning limit but did not reach the 50°C failure limit.

## 10. Conclusion

The test confirms that the Virtual Embedded Sensor Data Logger and Test Automation System works as intended. The software successfully simulates embedded sensor readings, converts the data into engineering values, evaluates system status, logs data, generates plots, and creates a professional PDF report.

This test plan shows that the project follows a repeatable engineering validation workflow similar to real test engineering and embedded systems development.
