class PID:
    def __init__(self, Kp, Ki, Kd, output_limits=(0, 100)):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.output_limits = output_limits

        self.integral = 0
        self.prev_error = 0

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt

        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative

        min_out, max_out = self.output_limits
        if output > max_out:
            output = max_out
            self.integral -= error * dt  # anti-windup
        elif output < min_out:
            output = min_out
            self.integral -= error * dt  # anti-windup

        self.prev_error = error
        return output

def smooth_throttle(current, target, rate=10.0, dt=0.1):
    delta = target - current
    max_change = rate * dt
    if abs(delta) > max_change:
        delta = max_change if delta > 0 else -max_change
    return current + delta
