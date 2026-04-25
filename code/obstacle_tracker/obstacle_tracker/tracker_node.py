#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from visualization_msgs.msg import MarkerArray, Marker
from filterpy.kalman import KalmanFilter
import numpy as np

class TrackedObject:
    _next_id = 0
    def __init__(self, x, y, z):
        TrackedObject._next_id += 1
        self.id = TrackedObject._next_id
        self.misses = 0
        self.kf = KalmanFilter(dim_x=6, dim_z=3)
        dt = 0.1
        self.kf.F = np.array([
            [1,0,0,dt,0,0],[0,1,0,0,dt,0],[0,0,1,0,0,dt],
            [0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]], dtype=float)
        self.kf.H = np.eye(3, 6)
        self.kf.R *= 0.5
        self.kf.Q *= 0.1
        self.kf.x[:3] = np.array([[x],[y],[z]])
    def predict(self): self.kf.predict()
    def update(self, x, y, z):
        self.kf.update(np.array([[x],[y],[z]]))
        self.misses = 0
    @property
    def position(self): return self.kf.x[:3].flatten()

class TrackerNode(Node):
    def __init__(self):
        super().__init__('tracker_node')
        self.tracks = []
        self.sub = self.create_subscription(MarkerArray, '/detections/markers', self.detection_cb, 10)
        self.pub = self.create_publisher(MarkerArray, '/tracked/markers', 10)
        self.timer = self.create_timer(0.1, self.predict_step)
        self.get_logger().info('Tracker node started')

    def predict_step(self):
        for t in self.tracks:
            t.predict()
            t.misses += 1
        self.tracks = [t for t in self.tracks if t.misses < 5]
        self._publish_tracks()

    def detection_cb(self, msg):
        detections = [(m.pose.position.x, m.pose.position.y, m.pose.position.z)
                      for m in msg.markers if m.ns == 'detections']
        unmatched = list(range(len(detections)))
        for track in self.tracks:
            px, py, pz = track.position
            best, best_dist = None, 1.5
            for i in unmatched:
                dx, dy, dz = detections[i]
                d = np.sqrt((px-dx)**2+(py-dy)**2+(pz-dz)**2)
                if d < best_dist: best, best_dist = i, d
            if best is not None:
                track.update(*detections[best])
                unmatched.remove(best)
        for i in unmatched:
            self.tracks.append(TrackedObject(*detections[i]))

    def _publish_tracks(self):
        ma = MarkerArray()
        for t in self.tracks:
            px, py, pz = t.position
            m = Marker()
            m.header.frame_id = 'camera_frame'
            m.header.stamp = self.get_clock().now().to_msg()
            m.ns = 'tracks'
            m.id = t.id
            m.type = Marker.SPHERE
            m.action = Marker.ADD
            m.pose.position.x = float(px)
            m.pose.position.y = float(py)
            m.pose.position.z = float(pz)
            m.pose.orientation.w = 1.0
            m.scale.x = m.scale.y = m.scale.z = 0.4
            m.color.r = 0.0
            m.color.g = 0.8
            m.color.b = 1.0
            m.color.a = 0.9
            m.lifetime.sec = 1
            ma.markers.append(m)
            tm = Marker()
            tm.header = m.header
            tm.ns = 'track_ids'
            tm.id = t.id + 10000
            tm.type = Marker.TEXT_VIEW_FACING
            tm.action = Marker.ADD
            tm.pose.position.x = float(px)
            tm.pose.position.y = float(py) + 0.4
            tm.pose.position.z = float(pz)
            tm.pose.orientation.w = 1.0
            tm.scale.z = 0.3
            tm.color.r = tm.color.g = tm.color.b = 1.0
            tm.color.a = 1.0
            tm.text = f"ID:{t.id}"
            tm.lifetime.sec = 1
            ma.markers.append(tm)
        self.pub.publish(ma)

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(TrackerNode())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
