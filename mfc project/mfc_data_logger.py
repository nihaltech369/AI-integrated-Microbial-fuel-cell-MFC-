import serial
import csv
from datetime import datetime
import time

# Configuration - CHANGE COM PORT TO MATCH YOUR ARDUINO
ARDUINO_PORT = 'COM16'  # Your Arduino port
BAUD_RATE = 9600
CSV_FILENAME = 'mfc_data.csv'

print("=== MFC Data Logger Starting ===")
print(f"Connecting to Arduino on {ARDUINO_PORT}...")

try:
    # Connect to Arduino
    ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Wait for Arduino to reset
    print("Connected successfully!")
    print(f"Logging data to: {CSV_FILENAME}")
    print("Press Ctrl+C to stop logging\n")
    
    # Create CSV file with headers
    with open(CSV_FILENAME, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Timestamp', 'Time_Sec', 'Raw_ADC', 'SIG_Voltage', 'Scaled_Voltage'])
        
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
                    if len(data) == 4:
                        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        writer.writerow([timestamp] + data)
                        csvfile.flush()  # Save immediately
                        
                        reading_count += 1
                        print(f"Reading #{reading_count}: {data[3]}V at {timestamp}")
                
                except Exception as e:
                    print(f"Error parsing line: {line}")
                    
except KeyboardInterrupt:
    print("\n\nLogging stopped by user")
    print(f"Total readings saved: {reading_count}")
    print(f"Data saved to: {CSV_FILENAME}")

except serial.SerialException as e:
    print(f"ERROR: Could not connect to Arduino on {ARDUINO_PORT}")
    print(f"Make sure:")
    print(f"  1. Arduino is connected to COM16")
    print(f"  2. Serial Monitor is CLOSED in Arduino IDE")
    print(f"  3. No other program is using COM16")
    print(f"Error details: {e}")

except Exception as e:
    print(f"Unexpected error: {e}")
