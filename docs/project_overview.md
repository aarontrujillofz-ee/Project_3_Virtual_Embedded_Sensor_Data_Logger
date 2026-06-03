# Project 3 Overview  
## Virtual Embedded Sensor Data Logger and Test Automation System

## Project Summary

This project is a Python-based virtual embedded sensor data logger and automated test system. It simulates how a microcontroller reads data from an analog temperature sensor, converts the sensor signal into voltage and ADC values, evaluates the data against engineering limits, logs results to CSV, generates plots, and creates a professional PDF engineering report.

The project was created to demonstrate embedded systems thinking, test automation, data acquisition, sensor simulation, and engineering documentation without requiring physical hardware.

## Purpose

The purpose of this project is to model a real embedded hardware validation workflow in software. In many engineering environments, testing and validation tools are developed before final hardware is available. This project follows that same idea by using a virtual sensor model and automated software testing workflow.

## System Description

The system simulates a temperature sensor whose voltage output increases as temperature increases. A virtual 12-bit ADC converts the voltage into a digital value from 0 to 4095. The software then evaluates each temperature reading using predefined limits.

The system classifies readings into three categories:

| Status | Condition |
|---|---|
| NORMAL | Temperature below 40°C |
| WARN | Temperature from 40°C to below 50°C |
| FAIL | Temperature 50°C or higher |

## Main Outputs

The program generates:

- CSV sensor data logs
- Temperature vs. time plot
- Voltage vs. time plot
- PDF engineering report
- Terminal engineering summary

## Engineering Skills Demonstrated

This project demonstrates:

- Python programming
- Embedded systems concepts
- Virtual sensor modeling
- ADC conversion
- Data logging
- Automated test logic
- Engineering plotting
- PDF report generation
- Modular software design
- Technical documentation

## Connection to Previous Projects

This project builds on my earlier portfolio projects:

- Project 1: NTC Thermistor Temperature-Sensing Circuit
- Project 2: Virtual Automated Electronics Test Station
- Project 3: Virtual Embedded Sensor Data Logger and Test Automation System

Together, these projects show a complete engineering workflow:

**Circuit Design → Test Automation → Embedded Sensor Validation**

## Current Project Status

The current version successfully runs from PowerShell, generates CSV data, creates voltage and temperature plots, and produces a PDF engineering report. The project has also been reorganized into modular Python files for better readability and maintainability.