# engine.py
class Engine:
    def __init__(self, max_rpm=7000, max_torque=200.0, inertia=0.05, load=100.0):
        self.rpm = 0.0
        self.max_rpm = max_rpm
        self.max_torque = max_torque
        self.inertia = inertia
        self.load = load  # resistive force

    def update(self, throttle, dt):
        """
        throttle: 0-100%
        dt: timestep in seconds
        """
        torque = (throttle / 100.0) * self.max_torque
        rpm_change = (torque - self.load) / self.inertia * dt
        self.rpm += rpm_change

        # clamp RPM
        if self.rpm < 0:
            self.rpm = 0
        elif self.rpm > self.max_rpm:
            self.rpm = self.max_rpm

        return self.rpm
