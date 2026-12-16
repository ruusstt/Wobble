from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray

class BaseController(Node):
   
    def step(self):
    
                if self.state is None: 
                    return
    
                force = self.compute(self.state)
                force= max(-10, min(10, force))
                msg=Float64MultiArray()
                msg.data = [float(force)]
                self.pub.publish(msg)
    
    
    def __init__(self, name):
        super().__init__(name)
        self.declare_parameter('control_rate', 100.0)
        self.declare_parameter('force_limit', 10.0 )
        self.force_limit = self.get_parameter('force_limit').value
        rate= self.get_parameter('control_rate').value
        self.create_timer(1.0/rate, self.step)
        self.state = None
        self.pub = self.create_publisher(Float64MultiArray, '/effort_controller/commands', 10)
        self.sub = self.create_subscription(JointState, '/joint_states', self.joint_cb, 10 )

    def joint_cb(self, msg):
          cart_idx = msg.name.index('cart_slider')
          pole_idx = msg.name.index('pole_hinge')

          x = msg.position[cart_idx]
          theta = msg.position[pole_idx]
          v = msg.velocity[cart_idx]
          w = msg.velocity[pole_idx]

          self.state = [x, theta, v ,w]

    def compute(self, msg):
          raise NotImplementedError
                
          








 



