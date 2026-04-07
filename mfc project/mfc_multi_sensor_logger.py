import serial
import csv
from datetime import datetime
import time

# Configuration
ARDUINO_PORT = 'COM17'
BAUD_RATE = 9600
CSV_FILENAME = 'mfc_multi_sensor_data.csv'

print("=" * 60)
print("=== MFC Multi-Sensor Data Logger ===")
print("=" * 60)
print(f"Connecting to Arduino on {ARDUINO_PORT}...")

try:
    # Connect to Arduino
    ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print("Connected successfully!")
    print(f"Logging data to: {CSV_FILENAME}")
    print("Sensors: Voltage + Temperature + Humidity")
    print("Press Ctrl+C to stop logging\n")
    
    # Create CSV file with headers
    with open(CSV_FILENAME, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Timestamp', 'Time_Sec', 'Raw_ADC', 'SIG_Voltage', 
                        'Scaled_Voltage', 'Temperature_C', 'Humidity_Percent'])
        
        # Skip first few lines (Arduino startup messages)
        for _ in range(3):
            ser.readline()
        
        # Start logging
        reading_count = 0
        while True:
            if ser.in_waiting > 0:
                try:
                    # Read line from Arduino
                    line = ser.readline().decode('utf-8').strip()
                    
                    # Parse the CSV data
                    data = line.split(', ')
                    if len(data) == 6:
                        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        writer.writerow([timestamp] + data)
                        csvfile.flush()
                        
                        reading_count += 1
                        
                        # Display reading
                        voltage = data[3]
                        temp = data[4]
                        humidity = data[5]
                        
                        print(f"Reading #{reading_count}: {voltage}V | {temp}°C | {humidity}% at {timestamp}")
                
                except Exception as e:
                    print(f"Error parsing line: {line}")
                    
except KeyboardInterrupt:
    print("\n\nLogging stopped by user")
    print(f"Total readings saved: {reading_count}")
    print(f"Data saved to: {CSV_FILENAME}")

except serial.SerialException as e:
    print(f"ERROR: Could not connect to Arduino on {ARDUINO_PORT}")
    print(f"Make sure:")
    print(f"  1. Arduino is connected to {ARDUINO_PORT}")
    print(f"  2. Serial Monitor is CLOSED")
    print(f"  3. DHT11 sensor is properly connected")

except Exception as e:
    print(f"Unexpected error: {e}")
