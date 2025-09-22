#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

class OdomSimulator(Node):
    def __init__(self):
        super().__init__('odom_simulator')
        
        # 创建里程计发布器
        self.odom_publisher = self.create_publisher(Odometry, '/odom', 10)
        
        # 创建TF广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 定时器 - 50Hz发布频率
        self.timer = self.create_timer(0.02, self.timer_callback)  # 50Hz
        
    def timer_callback(self):
        current_time = self.get_clock().now().to_msg()
        
        # 创建里程计消息
        odom = Odometry()
        odom.header.stamp = current_time
        odom.header.frame_id = "odom"
        odom.child_frame_id = "base_link"
        
        # 设置位置 (静态位置)
        odom.pose.pose.position.x = 0.0
        odom.pose.pose.position.y = 0.0
        odom.pose.pose.position.z = 0.0
        odom.pose.pose.orientation.x = 0.0
        odom.pose.pose.orientation.y = 0.0
        odom.pose.pose.orientation.z = 0.0
        odom.pose.pose.orientation.w = 1.0
        
        # 设置速度 (静止)
        odom.twist.twist.linear.x = 0.0
        odom.twist.twist.linear.y = 0.0
        odom.twist.twist.linear.z = 0.0
        odom.twist.twist.angular.x = 0.0
        odom.twist.twist.angular.y = 0.0
        odom.twist.twist.angular.z = 0.0
        
        # 发布里程计消息
        self.odom_publisher.publish(odom)
        
        # 创建并发布TF变换
        t = TransformStamped()
        t.header.stamp = current_time
        t.header.frame_id = "odom"
        t.child_frame_id = "base_link"
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.0
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0
        
        self.tf_broadcaster.sendTransform(t)

def main(args=None):
    rclpy.init(args=args)
    odom_simulator = OdomSimulator()
    try:
        rclpy.spin(odom_simulator)
    except KeyboardInterrupt:
        pass
    finally:
        odom_simulator.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()