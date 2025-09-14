import time

class PIDController:
    def __init__(self, kp, ki, kd, setpoint):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint
        self.last_error = 0.0
        self.integral = 0.0
        self.last_time = time.time()

    def update_feedback(self, feedback):
        current_time = time.time()
        delta_time = current_time - self.last_time
        error = self.setpoint - feedback
        proportional_term = self.kp * error
        self.integral += error * delta_time
        integral_term = self.ki * self.integral
        derivative = (error - self.last_error) / delta_time
        derivative_term = self.kd * derivative
        control_signal = proportional_term + integral_term + derivative_term
        self.last_error = error
        self.last_time = current_time

        return control_signal

    def get_setpoint(self):
        return self.setpoint

    def set_setpoint(self, new_setpoint):
        self.setpoint = new_setpoint
        self.integral = 0.0
        self.last_error = 0.0

    def reset_controller(self):
        self.integral = 0.0
        self.last_error = 0.0
        self.last_time = time.time()
if __name__ == "__main__":
    kp_gain = 0.5
    ki_gain = 0.1
    kd_gain = 0.05
    target_setpoint = 50.0
    controller = PIDController(kp=kp_gain, ki=ki_gain, kd=kd_gain, setpoint=target_setpoint)

    print("Starting PID control simulation...")
    print(f"Target Setpoint: {target_setpoint}")
    print("-" * 30)
    for i in range(20):
       
        current_feedback = process_variable
        control_signal = controller.update_feedback(current_feedback)

        # 3. Apply the control signal to our simple "system"
        # The control signal is used to manipulate the process variable
        process_variable += control_signal * 0.1  # A simple a-linear model

        # 4. Print the feedback and output for each loop
        print(f"Loop {i+1}:")
        print(f"  Feedback: {current_feedback:.2f}")
        print(f"  Control Signal: {control_signal:.2f}")
        print(f"  New Process Variable: {process_variable:.2f}")
        print("-" * 30)
        time.sleep(0.5)

    print("Simulation finished.")
    print(f"Final Process Variable: {process_variable:.2f}")