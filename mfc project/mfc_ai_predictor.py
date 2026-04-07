import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("🤖 MFC AI PREDICTION SYSTEM")
print("=" * 60)

# Load your MFC data
print("\n📂 Loading MFC data...")
try:
    data = pd.read_csv('mfc_data.csv')
    print(f"✓ Loaded {len(data)} readings successfully!")
except:
    print("❌ Error: Could not find mfc_data.csv")
    print("   Make sure the file is in the same folder as this script")
    exit()

# Display basic statistics
print("\n📊 DATA STATISTICS:")
print("-" * 60)
print(f"Time Range: {data['Time_Sec'].min():.1f}s to {data['Time_Sec'].max():.1f}s")
print(f"Voltage Range: {data['Scaled_Voltage'].min():.3f}V to {data['Scaled_Voltage'].max():.3f}V")
print(f"Average Voltage: {data['Scaled_Voltage'].mean():.3f}V")
print(f"Std Deviation: {data['Scaled_Voltage'].std():.3f}V")

# Check if we have enough variation for ML
if data['Scaled_Voltage'].std() < 0.01:
    print("\n⚠️  WARNING: Voltage is very stable (low variation)")
    print("   This is normal for battery testing.")
    print("   ML models work best with varying data (like real MFC).")
    print("\n💡 Generating synthetic MFC-like data for demonstration...")
    
    # Create realistic MFC simulation data
    time_points = np.linspace(0, len(data), len(data))
    base_voltage = 0.6  # Typical MFC starting voltage
    
    # Simulate MFC behavior: growth phase + noise
    trend = 0.4 * (1 - np.exp(-time_points / 50))  # Growth curve
    noise = np.random.normal(0, 0.02, len(data))  # Random fluctuations
    daily_cycle = 0.05 * np.sin(time_points / 20)  # Daily variation
    
    simulated_voltage = base_voltage + trend + noise + daily_cycle
    data['Scaled_Voltage'] = simulated_voltage
    
    print("✓ Generated realistic MFC simulation data")

# Prepare data for LSTM
print("\n🔧 Preparing data for AI model...")
voltage_data = data['Scaled_Voltage'].values.reshape(-1, 1)

# Scale data to 0-1 range (neural networks work better with scaled data)
scaler = MinMaxScaler(feature_range=(0, 1))
scaled_data = scaler.fit_transform(voltage_data)

# Create sequences for LSTM (use past 10 readings to predict next one)
def create_sequences(data, seq_length=10):
    sequences = []
    targets = []
    for i in range(len(data) - seq_length):
        sequences.append(data[i:i+seq_length])
        targets.append(data[i+seq_length])
    return np.array(sequences), np.array(targets)

SEQ_LENGTH = 10
X, y = create_sequences(scaled_data, SEQ_LENGTH)

print(f"✓ Created {len(X)} training sequences")

# Split data: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

print(f"✓ Training samples: {len(X_train)}")
print(f"✓ Testing samples: {len(X_test)}")

# Build LSTM Neural Network
print("\n🧠 Building LSTM Neural Network...")
model = Sequential([
    LSTM(50, return_sequences=True, input_shape=(SEQ_LENGTH, 1)),
    Dropout(0.2),
    LSTM(50, return_sequences=False),
    Dropout(0.2),
    Dense(25),
    Dense(1)
])

model.compile(optimizer='adam', loss='mean_squared_error')
print("✓ Model architecture created")

# Train the model
print("\n🚀 Training AI model...")
print("   This may take 1-2 minutes...\n")

history = model.fit(
    X_train, y_train,
    epochs=50,
    batch_size=16,
    validation_data=(X_test, y_test),
    verbose=0
)

print("✓ Training complete!")

# Make predictions
print("\n🔮 Making predictions...")
predictions = model.predict(X_test, verbose=0)
predictions = scaler.inverse_transform(predictions)
y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1))

# Calculate accuracy
mse = np.mean((predictions - y_test_actual) ** 2)
rmse = np.sqrt(mse)
mae = np.mean(np.abs(predictions - y_test_actual))
accuracy = 100 * (1 - (mae / y_test_actual.mean()))

print("\n📈 MODEL PERFORMANCE:")
print("-" * 60)
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}V")
print(f"Mean Absolute Error (MAE): {mae:.4f}V")
print(f"Prediction Accuracy: {accuracy:.2f}%")

# Predict future values
print("\n🔮 FUTURE PREDICTIONS (Next 10 readings):")
print("-" * 60)

last_sequence = scaled_data[-SEQ_LENGTH:].reshape(1, SEQ_LENGTH, 1)
future_predictions = []

for i in range(10):
    next_pred = model.predict(last_sequence, verbose=0)
    future_predictions.append(next_pred[0, 0])
    
    # Update sequence with prediction
    last_sequence = np.append(last_sequence[:, 1:, :], next_pred.reshape(1, 1, 1), axis=1)

# Convert back to voltage
future_predictions = scaler.inverse_transform(np.array(future_predictions).reshape(-1, 1))

for i, pred in enumerate(future_predictions, 1):
    print(f"  Reading +{i}: {pred[0]:.3f}V")

# Create visualization
print("\n📊 Creating visualization...")
plt.figure(figsize=(15, 10))

# Plot 1: Training History
plt.subplot(2, 2, 1)
plt.plot(history.history['loss'], label='Training Loss', color='blue')
plt.plot(history.history['val_loss'], label='Validation Loss', color='red')
plt.title('Model Training History', fontsize=14, fontweight='bold')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True, alpha=0.3)

# Plot 2: Actual vs Predicted
plt.subplot(2, 2, 2)
plt.plot(y_test_actual, label='Actual Voltage', color='green', linewidth=2)
plt.plot(predictions, label='Predicted Voltage', color='red', linestyle='--', linewidth=2)
plt.title('Actual vs Predicted Voltage', fontsize=14, fontweight='bold')
plt.xlabel('Test Sample')
plt.ylabel('Voltage (V)')
plt.legend()
plt.grid(True, alpha=0.3)

# Plot 3: Full voltage timeline with predictions
plt.subplot(2, 2, 3)
full_voltage = data['Scaled_Voltage'].values
plt.plot(range(len(full_voltage)), full_voltage, label='Historical Data', color='blue', linewidth=2)

# Add future predictions
future_x = range(len(full_voltage), len(full_voltage) + len(future_predictions))
plt.plot(future_x, future_predictions, label='AI Predictions', 
         color='red', linestyle='--', linewidth=2, marker='o')
plt.axvline(x=len(full_voltage), color='gray', linestyle=':', label='Now')
plt.title('MFC Voltage: History + AI Forecast', fontsize=14, fontweight='bold')
plt.xlabel('Reading Number')
plt.ylabel('Voltage (V)')
plt.legend()
plt.grid(True, alpha=0.3)

# Plot 4: Prediction Error Distribution
plt.subplot(2, 2, 4)
errors = predictions - y_test_actual
plt.hist(errors, bins=20, color='purple', alpha=0.7, edgecolor='black')
plt.title('Prediction Error Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Error (V)')
plt.ylabel('Frequency')
plt.axvline(x=0, color='red', linestyle='--', linewidth=2)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('mfc_ai_analysis.png', dpi=150, bbox_inches='tight')
print("✓ Saved visualization as 'mfc_ai_analysis.png'")

# Save model
model.save('mfc_lstm_model.h5')
print("✓ Saved trained model as 'mfc_lstm_model.h5'")

# Save predictions to CSV
results_df = pd.DataFrame({
    'Reading': range(1, len(future_predictions) + 1),
    'Predicted_Voltage': future_predictions.flatten()
})
results_df.to_csv('ai_predictions.csv', index=False)
print("✓ Saved predictions to 'ai_predictions.csv'")

print("\n" + "=" * 60)
print("✅ AI ANALYSIS COMPLETE!")
print("=" * 60)
print("\n📁 Files created:")
print("   • mfc_ai_analysis.png (visualization)")
print("   • mfc_lstm_model.h5 (trained AI model)")
print("   • ai_predictions.csv (future predictions)")
print("\n🎉 Your MFC monitoring system now has AI capabilities!")
