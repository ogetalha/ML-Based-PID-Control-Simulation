import csv
import os
from datetime import datetime

class DataLogger:
    def __init__(self, folder="logs"):
        # Make folder if it doesn't exist
        os.makedirs(folder, exist_ok=True)
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.filename = os.path.join(folder, f"rpm_log_{timestamp}.csv")
        # Create file with header
        with open(self.filename, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["time", "current_rpm", "target_rpm", "throttle"])

    def log(self, time, current_rpm, target_rpm, throttle):
        with open(self.filename, mode="a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([time, current_rpm, target_rpm, throttle])
