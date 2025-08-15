import time
import random
import os
from pid import PID, smooth_throttle
from engine import Engine
from data_logger import DataLogger

# Config
NUM_RUNS = 100          # number of random RPM sessions
SIM_TIME = 30.0         # seconds per session
DT = 0.1                # timestep
LOG_FOLDER = "logs"
CSV_FILE = os.path.join(LOG_FOLDER, "ml_dataset.csv")

# Ensure logs folder exists
os.makedirs(LOG_FOLDER, exist_ok=True)

# Initialize logger
logger = DataLogger()

# PID and Engine setup
pid = PID(Kp=0.05, Ki=0.01, Kd=0.005, output_limits=(0, 100))
engine = Engine(max_rpm=7000)

for run in range(NUM_RUNS):
    # Random target RPM between 1000 and 6000
    setpoint = random.uniform(1000, 6000)
    throttle = 0.0
    t = 0.0
    engine.rpm = random.uniform(0, 1000)  # random starting RPM

    while t <= SIM_TIME:
        pid_output = pid.update(setpoint, engine.rpm, DT)
        throttle = smooth_throttle(throttle, pid_output, rate=50, dt=DT)
        rpm = engine.update(throttle, DT)

        logger.log(t, rpm, setpoint, throttle)

        print(f"Run {run+1}/{NUM_RUNS} | Time: {t:.1f}s | RPM: {rpm:.1f} | Target: {setpoint:.1f} | Throttle: {throttle:.1f}%")
        t += DT
        time.sleep(0.01)  slow down simulation

print(f"All runs completed. Dataset saved to {CSV_FILE}")
