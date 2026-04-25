#!/usr/bin/env python3
"""Publishes a webcam feed (or a static test video) as /camera/image_raw."""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class CameraSimNode(Node):
    def __init__(self):
        super().__init__('camera_sim_node')
        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, '/camera/image_raw', 10)

        # Use webcam (index 0) or pass a video file path
        self.declare_parameter('source', '0')
        src = self.get_parameter('source').get_parameter_value().string_value
        self.cap = cv2.VideoCapture(int(src) if src.isdigit() else src)

        self.timer = self.create_timer(1.0/30.0, self.timer_cb)
        self.get_logger().info(f'Camera sim started, source={src}')

    def timer_cb(self):
        ret, frame = self.cap.read()
        if not ret:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            return
        msg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_frame'
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(CameraSimNode())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
