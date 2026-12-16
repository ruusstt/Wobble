import rclpy
from .base_controller import BaseController

class pidcontroller(BaseController):
    def __init__(self):
        super().__init__('pid_controller')
        self.declare_parameter('kp_theta', 0.5)
        self.declare_parameter('kd_theta', 1.20)
        self.declare_parameter('kp_x', 1.00)
        self.declare_parameter('kd_x', 2.0)
        self.declare_parameter('ki_theta', 0.0)
        


    def compute(self, state):
        [x, theta, v, w] = self.state
        kp_x1 = self.get_parameter('kp_x').value
        kd_x1 = self.get_parameter('kd_x').value
        kp_theta1 = self.get_parameter('kp_theta').value
        kd_theta1 = self.get_parameter('kd_theta').value
        
        theta_target = -kp_x1*x - kd_x1*v
     
        force = kp_theta1*(theta-theta_target) + kd_theta1*(w)

        return force

def main():
    rclpy.init()
    node = pidcontroller()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
     




       





    
