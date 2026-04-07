// MFC Voltage Sensor Test Program
void setup() {
  Serial.begin(9600);
  Serial.println("=== MFC Voltage Sensor Starting ===");
  Serial.println("Time(sec), Raw_ADC, SIG_Voltage(V), Scaled_Input(V)");
}

void loop() {
  // Read sensor data
  int raw = analogRead(A0);
  float sig_voltage = raw * (5.0 / 1023.0);
  float actual_voltage = sig_voltage * 5.0;  // REES52 scales down by 5
  
  // Calculate time in seconds
  float time_seconds = millis() / 1000.0;
  
  // Print data in CSV format
  Serial.print(time_seconds, 1);
  Serial.print(", ");
  Serial.print(raw);
  Serial.print(", ");
  Serial.print(sig_voltage, 3);
  Serial.print(", ");
  Serial.println(actual_voltage, 3);
  
  delay(1000);  // Read every 1 second
}
