import smtplib
from email.mime.text import MIMEText
import serial
import time

# Email configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"
SENDER_PASSWORD = "your-app-password"  # Use Gmail App Password
RECEIVER_EMAIL = "alert-receiver@gmail.com"

# Alert thresholds
VOLTAGE_LOW_THRESHOLD = 0.5  # Alert if voltage below 0.5V
VOLTAGE_HIGH_THRESHOLD = 1.2  # Alert if voltage above 1.2V

def send_alert(subject, message):
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
    
    print(f"✉️ Alert sent: {subject}")

# Monitor and send alerts
ser = serial.Serial('COM16', 9600, timeout=1)
time.sleep(2)

alert_sent = False

while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8').strip()
        data = line.split(', ')
        
        if len(data) == 4:
            voltage = float(data[3])
            
            if voltage < VOLTAGE_LOW_THRESHOLD and not alert_sent:
                send_alert(
                    "⚠️ MFC LOW VOLTAGE ALERT",
                    f"MFC voltage dropped to {voltage:.3f}V\n"
                    f"Threshold: {VOLTAGE_LOW_THRESHOLD}V\n"
                    f"Action needed: Check MFC performance"
                )
                alert_sent = True
            
            elif voltage > VOLTAGE_HIGH_THRESHOLD:
                send_alert(
                    "⚠️ MFC HIGH VOLTAGE ALERT",
                    f"MFC voltage reached {voltage:.3f}V\n"
                    f"Threshold: {VOLTAGE_HIGH_THRESHOLD}V"
                )
            
            else:
                alert_sent = False  # Reset
    
    time.sleep(1)
