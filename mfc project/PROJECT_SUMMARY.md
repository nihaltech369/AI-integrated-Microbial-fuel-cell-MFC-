# 🔋 Microbial Fuel Cell Monitoring System
## Complete Project Documentation

---

## 📁 PROJECT FILES OVERVIEW

### **Hardware Code**
- `sketch_oct16a.ino` - Arduino voltage sensor reader
  - Reads from REES52 sensor on pin A0
  - Outputs CSV format to Serial
  - 1 second update interval

### **Data Collection**
- `mfc_data_logger.py` - Saves Arduino data to CSV
  - Connects to COM16
  - Creates mfc_data.csv
  - Timestamps all readings

### **Dashboards**
- `mfc_dashboard.html` - Static dashboard with Chart.js
- `mfc_complete_dashboard.html` - Full dashboard with AI integration
- `templates/live_dashboard.html` - Real-time streaming dashboard

### **AI/ML System**
- `mfc_ai_predictor.py` - LSTM neural network prediction
  - Trains on historical data
  - Predicts next 10 readings
  - Creates visualizations
  - Saves trained model

### **Live Monitoring**
- `mfc_live_server.py` - Flask web server
  - Real-time data streaming
  - REST API endpoints
  - Auto-updating dashboard

### **Generated Files**
- `mfc_data.csv` - Logged sensor data
- `ai_predictions.csv` - AI forecast results
- `mfc_ai_analysis.png` - ML visualization
- `mfc_lstm_model.h5` - Trained neural network

---

## 🔌 HARDWARE SETUP

### Components:
- Arduino UNO (COM16)
- REES52 DC 0-25V Voltage Sensor Module
- 1.5V AA Battery (for testing)
- Breadboard and jumper wires

### Connections:

### Voltage Scaling:
- REES52 divides input by 5
- Input: 0-25V → Output: 0-5V
- Code multiplies by 5 to get actual voltage

---

## 💻 SOFTWARE REQUIREMENTS

### Python Libraries:

### Web Technologies:
- HTML5, CSS3, JavaScript
- Chart.js library (CDN)
- Flask web framework

---

## 🎯 HOW TO USE THE SYSTEM

### 1. BASIC DATA COLLECTION
