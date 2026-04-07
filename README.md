# AI-integrated-Microbial-fuel-cell-MFC-
Our project is an AI‑integrated Microbial Fuel Cell (MFC) monitoring and optimization system that combines Arduino‑based data logging with a modern web dashboard and intelligent recommendations.
What the system does
Continuously measures MFC voltage (and other sensors you add, like temperature or humidity) using an Arduino and voltage sensor module, then logs the readings to a CSV file in real time.

Visualizes this data on a beautiful interactive dashboard with charts for voltage over time, distribution of values, and key performance indicators such as current voltage, average voltage, maximum voltage, and total readings.

Uses an AI layer to analyze historical patterns and current operating conditions, then gives human‑readable suggestions such as “increase temperature slightly” or “add more organic waste” to help improve MFC output.

Technical components
Hardware: Arduino (UNO/compatible), REES52 voltage sensor, microbial fuel cell setup, and optional extra sensors (temperature, humidity, etc.).

Software:

Arduino/C++ firmware to read analog voltage and stream/log data.

A web‑based dashboard (HTML, CSS, JavaScript) for loading CSV files, plotting interactive charts, and showing live status cards.

A Python/AI module that processes the logged data to detect trends and generate optimization recommendations, inspired by recent work on AI‑assisted MFC performance prediction and parameter optimization.

Innovation and significance
Moves beyond simple MFC voltage logging by integrating AI so the system does not just “show data” but actively learns from it and suggests how to improve performance.

Demonstrates how low‑cost electronics, IoT‑style dashboards, and machine learning can be combined into a smart, educational platform for renewable bioelectricity and wastewater‑based energy harvesting.
