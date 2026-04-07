from flask import Flask, render_template, jsonify
import serial
import threading
import time
from collections import deque
import json
import numpy as np

app = Flask(__name__)

# Configuration
ARDUINO_PORT = 'COM17'  # Change to your port
BAUD_RATE = 9600
MAX_DATA_POINTS = 100

# Global data storage
live_data = deque(maxlen=MAX_DATA_POINTS)
is_running = False
ser = None

# AI Recommendations storage
current_recommendations = {
    "voltage_status": "Unknown",
    "temp_status": "Unknown",
    "humidity_status": "Unknown",
    "alerts": [],
    "suggestions": []
}

print("=" * 70)
print("🔴 MFC LIVE MONITORING SERVER - MULTI-SENSOR + AI")
print("=" * 70)

# Real-time AI analysis
def analyze_data():
    """Analyze current data and generate recommendations"""
    global current_recommendations
    
    if len(live_data) < 10:
        return
    
    # Get recent data
    recent_voltage = [d['scaled_voltage'] for d in list(live_data)[-20:]]
    recent_temp = [d['temperature'] for d in list(live_data)[-20:]]
    recent_humidity = [d['humidity'] for d in list(live_data)[-20:]]
    
    avg_voltage = np.mean(recent_voltage)
    avg_temp = np.mean(recent_temp)
    avg_humidity = np.mean(recent_humidity)
    
    voltage_trend = np.polyfit(range(len(recent_voltage)), recent_voltage, 1)[0]
    temp_trend = np.polyfit(range(len(recent_temp)), recent_temp, 1)[0]
    
    # Reset recommendations
    current_recommendations = {
        "voltage_status": "Unknown",
        "temp_status": "Unknown",
        "humidity_status": "Unknown",
        "alerts": [],
        "suggestions": []
    }
    
    # VOLTAGE ANALYSIS
    if avg_voltage >= 0.8:
        current_recommendations["voltage_status"] = "Excellent"
        current_recommendations["suggestions"].append("✅ Voltage optimal - maintain current conditions")
    elif avg_voltage >= 0.5:
        current_recommendations["voltage_status"] = "Good"
        current_recommendations["suggestions"].append("✓ Voltage stable - monitor regularly")
    elif avg_voltage >= 0.3:
        current_recommendations["voltage_status"] = "Warning"
        current_recommendations["alerts"].append("⚠️ Low voltage detected")
        current_recommendations["suggestions"].append("🥤 Consider adding fresh substrate")
    else:
        current_recommendations["voltage_status"] = "Critical"
        current_recommendations["alerts"].append("🚨 CRITICAL: Very low voltage!")
        current_recommendations["suggestions"].append("⚡ Immediate action needed: Check MFC health")
    
    # Voltage trend
    if voltage_trend < -0.001:
        current_recommendations["alerts"].append("📉 Voltage declining")
        current_recommendations["suggestions"].append("🥤 Add substrate within 24 hours")
    elif voltage_trend > 0.001:
        current_recommendations["suggestions"].append("📈 Voltage increasing - excellent!")
    
    # TEMPERATURE ANALYSIS
    if avg_temp < 25:
        current_recommendations["temp_status"] = "Too Cold"
        current_recommendations["alerts"].append("❄️ Temperature below optimal")
        current_recommendations["suggestions"].append("🔥 INCREASE TEMPERATURE → Expected +20% voltage gain")
    elif avg_temp > 35:
        current_recommendations["temp_status"] = "Too Hot"
        current_recommendations["alerts"].append("🔥 Temperature too high")
        current_recommendations["suggestions"].append("❄️ Cool down to 30°C recommended")
    else:
        current_recommendations["temp_status"] = "Optimal"
        current_recommendations["suggestions"].append("✅ Temperature in optimal range (25-35°C)")
    
    # HUMIDITY ANALYSIS
    if avg_humidity < 40:
        current_recommendations["humidity_status"] = "Low"
        current_recommendations["suggestions"].append("💧 Consider increasing ambient humidity")
    elif avg_humidity > 70:
        current_recommendations["humidity_status"] = "High"
        current_recommendations["suggestions"].append("💨 Improve ventilation to reduce humidity")
    else:
        current_recommendations["humidity_status"] = "Optimal"

# Arduino data collection thread
def collect_data():
    global is_running, ser, live_data
    
    try:
        ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)
        print(f"✓ Connected to Arduino on {ARDUINO_PORT}")
        
        # Skip header lines
        for _ in range(3):
            ser.readline()
        
        reading_count = 0
        while is_running:
            if ser.in_waiting > 0:
                try:
                    line = ser.readline().decode('utf-8').strip()
                    data = line.split(', ')
                    
                    if len(data) >= 6:  # Multi-sensor data
                        reading_count += 1
                        timestamp = time.strftime('%H:%M:%S')
                        
                        data_point = {
                            'id': reading_count,
                            'timestamp': timestamp,
                            'time_sec': float(data[0]),
                            'raw_adc': int(data[1]),
                            'sig_voltage': float(data[2]),
                            'scaled_voltage': float(data[3]),
                            'temperature': float(data[4]),
                            'humidity': float(data[5])
                        }
                        
                        live_data.append(data_point)
                        print(f"📊 #{reading_count}: {data[3]}V | {data[4]}°C | {data[5]}% at {timestamp}")
                        
                        # Analyze every 10 readings
                        if reading_count % 10 == 0:
                            analyze_data()
                        
                except Exception as e:
                    print(f"⚠️ Error parsing: {e}")
            
            time.sleep(0.1)
            
    except serial.SerialException as e:
        print(f"❌ Error: Could not connect to {ARDUINO_PORT}")
        print(f"   Make sure Arduino is connected and Serial Monitor is closed")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        if ser and ser.is_open:
            ser.close()

# Flask routes
@app.route('/')
def index():
    return render_template('live_multi_sensor_dashboard.html')

@app.route('/api/data')
def get_data():
    """Get all sensor data"""
    return jsonify(list(live_data))

@app.route('/api/latest')
def get_latest():
    """Get latest reading only"""
    if live_data:
        return jsonify(live_data[-1])
    return jsonify({})

@app.route('/api/stats')
def get_stats():
    """Get statistics"""
    if not live_data:
        return jsonify({
            'voltage': {'current': 0, 'average': 0, 'max': 0, 'min': 0},
            'temperature': {'current': 0, 'average': 0, 'max': 0, 'min': 0},
            'humidity': {'current': 0, 'average': 0, 'max': 0, 'min': 0},
            'count': 0
        })
    
    voltages = [d['scaled_voltage'] for d in live_data]
    temps = [d['temperature'] for d in live_data]
    humidities = [d['humidity'] for d in live_data]
    
    return jsonify({
        'voltage': {
            'current': voltages[-1],
            'average': sum(voltages) / len(voltages),
            'max': max(voltages),
            'min': min(voltages)
        },
        'temperature': {
            'current': temps[-1],
            'average': sum(temps) / len(temps),
            'max': max(temps),
            'min': min(temps)
        },
        'humidity': {
            'current': humidities[-1],
            'average': sum(humidities) / len(humidities),
            'max': max(humidities),
            'min': min(humidities)
        },
        'count': len(live_data)
    })

@app.route('/api/recommendations')
def get_recommendations():
    """Get AI recommendations"""
    return jsonify(current_recommendations)

if __name__ == '__main__':
    print("\n🌐 Starting multi-sensor web server...")
    print("📍 Dashboard: http://localhost:5000")
    print("🔴 Press Ctrl+C to stop\n")
    
    # Auto-start monitoring
    is_running = True
    thread = threading.Thread(target=collect_data, daemon=True)
    thread.start()
    
    # Start Flask server
    app.run(debug=False, host='0.0.0.0', port=5000)
