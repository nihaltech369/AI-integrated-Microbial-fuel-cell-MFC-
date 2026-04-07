void setup() {
  Serial.begin(9600);
  Serial.println("REES52 Voltage Sensor Test");
  Serial.println("Expected: ~0.3V for 1.5V battery");
}

void loop() {
  // Take multiple readings for stability
  long total = 0;
  for (int i = 0; i < 10; i++) {
    total += analogRead(A2);
    delay(10);
  }
  int raw = total / 10;  // Average reading
  
  float sig_voltage = raw * (5.0 / 1023.0);
  float input_voltage = sig_voltage * 5.0;
  
  Serial.print("Raw ADC: ");
  Serial.print(raw);
  Serial.print("  SIG: ");
  Serial.print(sig_voltage, 3);
  Serial.print("V  Input: ");
  Serial.print(input_voltage, 3);
  Serial.println("V");
  delay(2000);
}
