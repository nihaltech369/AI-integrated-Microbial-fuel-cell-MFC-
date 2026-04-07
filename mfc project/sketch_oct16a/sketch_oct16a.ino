// MFC Multi-Sensor Monitor: Voltage + Temperature (FINAL CORRECTED VERSION)
#include <DHT.h>

// DHT11 Configuration
#define DHTPIN 2          // DHT11 connected to Digital Pin 2
#define DHTTYPE DHT11     // DHT11 sensor type
DHT dht(DHTPIN, DHTTYPE);

// Voltage sensor pin
#define VOLTAGE_PIN A0

// REES52 Voltage Offset Calibration
#define VOLTAGE_OFFSET 0.973  // Bottom rail offset

void setup() {
  Serial.begin(9600);
  dht.begin();
  
  Serial.println("=== MFC Multi-Sensor Monitor ===");
  Serial.println("Time(sec), Raw_ADC, SIG_Voltage(V), Scaled_Voltage(V), Temperature(C), Humidity(%)");
  
  delay(2000);
}

void loop() {
  // Read voltage sensor
  int raw = analogRead(VOLTAGE_PIN);
  float sig_voltage = raw * (5.0 / 1023.0);
  
  // Apply offset correction with deadband
  float corrected = sig_voltage - VOLTAGE_OFFSET;
  if (corrected < 0.05) {
    corrected = 0;  // Deadband to eliminate noise
  }
  float actual_voltage = corrected * 5.0;
  
  // Read DHT11
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();
  
  // Handle invalid DHT readings
  if (isnan(temperature) || isnan(humidity)) {
    temperature = -999;
    humidity = -999;
  }
  
  // Calculate time
  float time_seconds = millis() / 1000.0;
  
  // Print CSV format
  Serial.print(time_seconds, 1);
  Serial.print(", ");
  Serial.print(raw);
  Serial.print(", ");
  Serial.print(sig_voltage, 3);
  Serial.print(", ");
  Serial.print(actual_voltage, 3);
  Serial.print(", ");
  Serial.print(temperature, 1);
  Serial.print(", ");
  Serial.println(humidity, 1);
  
  delay(2000);
}
