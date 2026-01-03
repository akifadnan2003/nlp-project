import time
import random

# Simulating hyperparameters
LEARNING_RATE = 0.001
EPOCHS = 50

print(f"Starting training with LR={LEARNING_RATE}...")

for epoch in range(EPOCHS):
    # Simulate a training step
    time.sleep(0.5) 
    loss = random.uniform(0.1, 1.0) / (epoch + 1)
    print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {loss:.4f}")

print("Training complete. Model ready.")