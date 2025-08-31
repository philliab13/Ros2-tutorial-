#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

#Creating node
class MyNode(Node):

    def __init__(self):
        super().__init__("first_node")
        self.counter_ =0
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("help " + str(self.counter_))
        self.counter_+=1

def main(args=None):
    #Start comms
    rclpy.init(args=args)

    node =MyNode() 
    #Running node all the time, spinning
    rclpy.spin(node)


    #End  comms
    rclpy.shutdown()


if __name__== "__main__":
    main()