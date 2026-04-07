import pandas as pd
import numpy as np
import json

print("=" * 70)
print("🧠 MFC AI RECOMMENDATION ENGINE")
print("=" * 70)

# Load multi-sensor data
try:
    data = pd.read_csv('mfc_multi_sensor_data.csv')
    print(f"\n✓ Loaded {len(data)} readings")
except:
    print("\n❌ Error: Could not find mfc_multi_sensor_data.csv")
    exit()

# Calculate statistics
voltage = data['Scaled_Voltage'].values
temperature = data['Temperature_C'].values
humidity = data['Humidity_Percent'].values

avg_voltage = np.mean(voltage)
avg_temp = np.mean(temperature)
avg_humidity = np.mean(humidity)
voltage_trend = np.polyfit(range(len(voltage)), voltage, 1)[0]  # Slope
temp_trend = np.polyfit(range(len(temperature)), temperature, 1)[0]

print(f"\n📊 Current System Status:")
print(f"   Voltage: {avg_voltage:.3f}V (trend: {voltage_trend:.5f}V/reading)")
print(f"   Temperature: {avg_temp:.1f}°C (trend: {temp_trend:.5f}°C/reading)")
print(f"   Humidity: {avg_humidity:.1f}%")

# AI Analysis and Recommendations
recommendations = []
alerts = []
optimizations = []

# ============================================================================
# VOLTAGE ANALYSIS
# ============================================================================
print("\n⚡ VOLTAGE ANALYSIS:")
print("-" * 70)

if avg_voltage < 0.3:
    level = "CRITICAL"
    color = "red"
    recommendations.append({
        "type": "voltage",
        "level": "critical",
        "title": "⚠️ Critical: Very Low Voltage",
        "message": "MFC voltage is critically low (<0.3V)",
        "actions": [
            "Check bacterial culture health",
            "Verify substrate availability",
            "Inspect electrode connections",
            "Check for oxygen intrusion in anode chamber"
        ]
    })
    print("❌ Status: CRITICAL - Voltage too low")
    
elif avg_voltage < 0.5:
    level = "WARNING"
    color = "orange"
    recommendations.append({
        "type": "voltage",
        "level": "warning",
        "title": "⚠️ Warning: Low Voltage",
        "message": "MFC voltage is below optimal range (0.5V-1.0V)",
        "actions": [
            "Add fresh substrate (glucose/acetate)",
            "Check pH level (optimal: 6.5-7.5)",
            "Increase substrate concentration by 20%",
            "Monitor bacterial activity"
        ]
    })
    print("⚠️ Status: WARNING - Voltage suboptimal")
    
elif avg_voltage > 1.2:
    level = "EXCELLENT"
    color = "green"
    recommendations.append({
        "type": "voltage",
        "level": "success",
        "title": "✅ Excellent Performance",
        "message": "MFC voltage is excellent (>1.2V)",
        "actions": [
            "Maintain current operating conditions",
            "Consider scaling up the system",
            "Document optimal parameters for replication"
        ]
    })
    print("✅ Status: EXCELLENT - High performance")
    
else:
    level = "GOOD"
    color = "green"
    recommendations.append({
        "type": "voltage",
        "level": "success",
        "title": "✅ Good Performance",
        "message": "MFC voltage is in optimal range (0.5V-1.0V)",
        "actions": [
            "Continue monitoring",
            "Maintain substrate feeding schedule",
            "Regular pH checks recommended"
        ]
    })
    print("✅ Status: GOOD - Operating normally")

# Voltage trend analysis
if voltage_trend < -0.001:
    alerts.append({
        "type": "trend",
        "severity": "warning",
        "title": "📉 Voltage Declining",
        "message": f"Voltage decreasing at {abs(voltage_trend)*100:.3f}V per 100 readings",
        "recommendation": "Substrate depletion likely - add fresh nutrients within 24 hours"
    })
    print("📉 Trend: DECLINING - Action needed")
    
elif voltage_trend > 0.001:
    alerts.append({
        "type": "trend",
        "severity": "info",
        "title": "📈 Voltage Increasing",
        "message": f"Voltage rising at {voltage_trend*100:.3f}V per 100 readings",
        "recommendation": "Bacterial culture is growing well - optimal conditions"
    })
    print("📈 Trend: INCREASING - Excellent")
    
else:
    print("➡️ Trend: STABLE")

# ============================================================================
# TEMPERATURE ANALYSIS
# ============================================================================
print("\n🌡️ TEMPERATURE ANALYSIS:")
print("-" * 70)

optimal_temp_min = 25
optimal_temp_max = 35

if avg_temp < optimal_temp_min:
    recommendations.append({
        "type": "temperature",
        "level": "warning",
        "title": "❄️ Temperature Too Low",
        "message": f"Current: {avg_temp:.1f}°C (Optimal: {optimal_temp_min}-{optimal_temp_max}°C)",
        "actions": [
            "Increase ambient temperature",
            "Use heating pad or water bath",
            f"Target temperature: {optimal_temp_min}°C minimum",
            "Low temperature reduces bacterial metabolism"
        ]
    })
    optimizations.append("🔥 INCREASE TEMPERATURE → Expected voltage gain: +15-25%")
    print(f"❄️ Status: TOO COLD ({avg_temp:.1f}°C)")
    print("   → Increasing to 30°C could boost voltage by 20%")
    
elif avg_temp > optimal_temp_max:
    recommendations.append({
        "type": "temperature",
        "level": "warning",
        "title": "🔥 Temperature Too High",
        "message": f"Current: {avg_temp:.1f}°C (Optimal: {optimal_temp_min}-{optimal_temp_max}°C)",
        "actions": [
            "Reduce ambient temperature",
            "Improve ventilation",
            "High temperature may stress bacteria",
            f"Target temperature: {optimal_temp_max}°C maximum"
        ]
    })
    print(f"🔥 Status: TOO HOT ({avg_temp:.1f}°C)")
    print("   → Cooling to 30°C recommended")
    
else:
    recommendations.append({
        "type": "temperature",
        "level": "success",
        "title": "✅ Temperature Optimal",
        "message": f"Current: {avg_temp:.1f}°C (Optimal range)",
        "actions": [
            "Maintain current temperature",
            "Temperature is ideal for bacterial growth"
        ]
    })
    print(f"✅ Status: OPTIMAL ({avg_temp:.1f}°C)")

# ============================================================================
# SUBSTRATE OPTIMIZATION RECOMMENDATIONS
# ============================================================================
print("\n🥤 SUBSTRATE RECOMMENDATIONS:")
print("-" * 70)

# Estimate substrate status based on voltage trend
if voltage_trend < -0.001:
    optimizations.append("🥤 ADD SUBSTRATE NOW → Glucose: 1-2g/L or Acetate: 1g/L")
    optimizations.append("⏰ FEEDING SCHEDULE → Every 48-72 hours recommended")
    print("🥤 Action: ADD FRESH SUBSTRATE")
    print("   Recommended: 1-2g/L glucose OR 1g/L sodium acetate")
    
elif voltage_trend < 0.0001:
    optimizations.append("🥤 SUBSTRATE OK → Next feeding in 24-48 hours")
    print("✅ Substrate: Adequate for now")
    print("   Next feeding: 24-48 hours")
    
else:
    optimizations.append("🥤 SUBSTRATE OPTIMAL → Bacteria are well-fed")
    print("✅ Substrate: Optimal levels")

# ============================================================================
# pH OPTIMIZATION
# ============================================================================
print("\n⚗️ pH RECOMMENDATIONS:")
print("-" * 70)
optimizations.append("⚗️ CHECK pH → Target: 6.5-7.5 (neutral is best)")
optimizations.append("📊 If pH < 6.0 → Add 0.1M NaOH (drop by drop)")
optimizations.append("📊 If pH > 8.0 → Add 0.1M HCl (drop by drop)")
print("⚗️ Recommended: Check pH weekly")
print("   Optimal range: 6.5-7.5")

# ============================================================================
# OXYGEN MANAGEMENT
# ============================================================================
print("\n💨 OXYGEN MANAGEMENT:")
print("-" * 70)
if avg_voltage < 0.5:
    optimizations.append("💨 ANODE CHAMBER → Ensure ANAEROBIC (no oxygen)")
    optimizations.append("💨 CATHODE CHAMBER → Ensure AEROBIC (air exposure)")
    print("⚠️ Check oxygen levels:")
    print("   Anode: Must be oxygen-free (anaerobic)")
    print("   Cathode: Needs oxygen (aerobic)")
else:
    print("✅ Oxygen management appears correct")

# ============================================================================
# POWER OPTIMIZATION
# ============================================================================
print("\n⚡ POWER OPTIMIZATION:")
print("-" * 70)

# Calculate potential power (assuming 10mA current typical for small MFC)
estimated_current = 0.01  # 10mA
estimated_power = avg_voltage * estimated_current * 1000  # mW
max_possible_power = 1.0 * 0.015 * 1000  # Maximum with 1V and 15mA

efficiency = (estimated_power / max_possible_power) * 100

print(f"Estimated Power: {estimated_power:.2f}mW")
print(f"System Efficiency: {efficiency:.1f}%")

if efficiency < 50:
    optimizations.append(f"⚡ INCREASE EFFICIENCY → Currently {efficiency:.1f}%, target >70%")
    optimizations.append("🔬 Consider: Increase electrode surface area")
    optimizations.append("🔬 Consider: Use activated carbon cloth electrodes")
    print(f"⚠️ Low efficiency ({efficiency:.1f}%)")
else:
    print(f"✅ Good efficiency ({efficiency:.1f}%)")

# ============================================================================
# PREDICTIVE MAINTENANCE
# ============================================================================
print("\n🔧 MAINTENANCE SCHEDULE:")
print("-" * 70)

maintenance = [
    {"task": "Check substrate level", "frequency": "Every 48 hours", "priority": "HIGH"},
    {"task": "Measure pH", "frequency": "Weekly", "priority": "MEDIUM"},
    {"task": "Clean electrodes", "frequency": "Monthly", "priority": "MEDIUM"},
    {"task": "Replace membrane", "frequency": "Every 3 months", "priority": "LOW"},
    {"task": "Refresh bacterial culture", "frequency": "Every 6 months", "priority": "LOW"}
]

for item in maintenance:
    print(f"• {item['task']}: {item['frequency']} (Priority: {item['priority']})")

# ============================================================================
# SAVE RECOMMENDATIONS TO JSON
# ============================================================================
output = {
    "timestamp": pd.Timestamp.now().isoformat(),
    "system_status": {
        "voltage": {"value": float(avg_voltage), "trend": float(voltage_trend), "status": level},
        "temperature": {"value": float(avg_temp), "trend": float(temp_trend)},
        "humidity": {"value": float(avg_humidity)},
        "efficiency": float(efficiency)
    },
    "recommendations": recommendations,
    "alerts": alerts,
    "optimizations": optimizations,
    "maintenance": maintenance
}

with open('ai_recommendations.json', 'w') as f:
    json.dump(output, f, indent=2)

print("\n" + "=" * 70)
print("✅ AI RECOMMENDATIONS GENERATED!")
print("=" * 70)
print("\n📁 Saved: ai_recommendations.json")
print("\n🎯 KEY ACTIONS TO TAKE:")
for i, opt in enumerate(optimizations[:5], 1):
    print(f"   {i}. {opt}")
