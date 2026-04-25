#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from visualization_msgs.msg import MarkerArray, Marker
from cv_bridge import CvBridge
from ultralytics import YOLO

class YoloDetectorNode(Node):
    def __init__(self):
        super().__init__('yolo_detector_node')
        self.bridge = CvBridge()
        self.model = YOLO('/home/salar/yolov8n.pt')
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.pub_markers = self.create_publisher(MarkerArray, '/detections/markers', 10)
        self.pub_image = self.create_publisher(Image, '/detections/annotated', 10)
        self.get_logger().info('YOLOv8 Detector node started')

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(frame, verbose=False)[0]
        marker_array = MarkerArray()
        for i, box in enumerate(results.boxes):
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            conf = float(box.conf[0])
            cls  = int(box.cls[0])
            label = self.model.names[cls]
            if conf < 0.4:
                continue
            cx = (x1 + x2) / 2.0
            cy = (y1 + y2) / 2.0
            m = Marker()
            m.header = msg.header
            m.header.frame_id = 'camera_frame'
            m.ns = 'detections'
            m.id = i
            m.type = Marker.CUBE
            m.action = Marker.ADD
            m.pose.position.x = (cx - 320) / 100.0
            m.pose.position.y = -(cy - 240) / 100.0
            m.pose.position.z = 5.0
            m.pose.orientation.w = 1.0
            m.scale.x = (x2 - x1) / 100.0
            m.scale.y = (y2 - y1) / 100.0
            m.scale.z = 0.3
            m.color.r = 1.0
            m.color.g = 0.3
            m.color.b = 0.0
            m.color.a = 0.7
            m.lifetime.sec = 1
            marker_array.markers.append(m)
            t = Marker()
            t.header = msg.header
            t.header.frame_id = 'camera_frame'
            t.ns = 'labels'
            t.id = i + 1000
            t.type = Marker.TEXT_VIEW_FACING
            t.action = Marker.ADD
            t.pose.position.x = (cx - 320) / 100.0
            t.pose.position.y = -(cy - 240) / 100.0 + 0.4
            t.pose.position.z = 5.0
            t.pose.orientation.w = 1.0
            t.scale.z = 0.3
            t.color.r = 1.0
            t.color.g = 1.0
            t.color.b = 0.0
            t.color.a = 1.0
            t.text = f"{label} {conf:.2f}"
            t.lifetime.sec = 1
            marker_array.markers.append(t)
        self.pub_markers.publish(marker_array)
        annotated = results.plot()
        self.pub_image.publish(self.bridge.cv2_to_imgmsg(annotated, 'bgr8'))

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(YoloDetectorNode())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
