import torch
import matplotlib.pyplot as plt
import numpy as np

# Load trained MLP
class ThrottleMLP(torch.nn.Module):
    def __init__(self, input_size=3):
        super().__init__()
        self.net = torch.nn.Sequential(
            torch.nn.Linear(input_size, 64),
            torch.nn.ReLU(),
            torch.nn.Linear(64, 32),
            torch.nn.ReLU(),
            torch.nn.Linear(32, 1)
        )

    def forward(self, x):
        return self.net(x)

model = ThrottleMLP(input_size=3)
model.load_state_dict(torch.load("ml_mlp_model_pid.pth"))
model.eval()

# Virtual engine
class VirtualEngine:
    def __init__(self):
        self.rpm = 0.0
        self.throttle = 0.0
        self.dt = 0.1
        self.k = 600.0  # acceleration factor
        self.damping = 0.98

    def step(self, throttle):
        rpm_change = self.k * throttle * self.dt
        self.rpm += rpm_change
        self.rpm *= self.damping
        self.throttle = throttle
        return self.rpm

# Run simulation
engine = VirtualEngine()
target_rpm = 3000  # fixed target RPM
timesteps = int(30 / engine.dt)  # 30 seconds

rpm_history, throttle_history, time_history = [], [], []

for t in range(timesteps):
    error = target_rpm - engine.rpm
    input_tensor = torch.tensor([[engine.rpm, target_rpm, error]], dtype=torch.float32)
    throttle = model(input_tensor).item()
    throttle = max(0.0, min(1.0, throttle))
    rpm = engine.step(throttle)

    rpm_history.append(rpm)
    throttle_history.append(throttle)
    time_history.append(t * engine.dt)

    print(f"Time: {t*engine.dt:.2f}s | Current RPM: {rpm:.1f} | Target RPM: {target_rpm} | Throttle: {throttle*100:.1f}%")

# Plot results
plt.figure(figsize=(10,5))
plt.plot(time_history, rpm_history, label="Current RPM")
plt.axhline(target_rpm, color='r', linestyle='--', label="Target RPM")
plt.plot(time_history, np.array(throttle_history)*target_rpm, label="Throttle (scaled)")
plt.xlabel("Time (s)")
plt.ylabel("RPM / Throttle")
plt.title("AI PID Simulation - 30s Run")
plt.legend()
plt.show()
