# 🤖 Real-Time Obstacle Detection and Tracking using ROS2

> **PES University | Mobile and Autonomous Robots (UE23CS343BB7)**
> **Student:** Salar Hafeez | **SRN:** PES1UG24CS827 | **Instructor:** Dr. Ashok Kumar Patil

---

## 📌 Overview

A complete real-time obstacle detection and tracking system built on **ROS2 Humble**, integrating **YOLOv8** deep learning with **Kalman Filter** tracking, visualized live in **RViz2** — the same architecture used in self-driving cars and autonomous robots.

---

## 🏗️ Architecture
Video File
│
▼
┌─────────────────┐   /camera/image_raw   ┌──────────────────────┐
│  camera_sim     │ ────────────────────▶ │  yolo_detector_node  │
│  Node  30 FPS   │                       │  YOLOv8n  80 classes │
└─────────────────┘                       └──────────┬───────────┘
│ /detections/markers
▼
┌──────────────────────┐
│  tracker_node        │
│  Kalman Filter 6DOF  │
│  Unique IDs @ 10Hz   │
└──────────┬───────────┘
│ /tracked/markers
▼
┌──────────────────────┐
│  RViz2               │
│  Cyan spheres + IDs  │
│  Live camera feed    │
└──────────────────────┘

---

## 🧠 How It Works

### YOLOv8 — Detection
- Processes every frame in a single neural network pass
- Detects person, car, bicycle, motorcycle and 76 more classes
- Outputs bounding box + class label + confidence score

### Kalman Filter — Tracking
- 6D state vector: position (x,y,z) + velocity (vx,vy,vz)
- **Predict:** estimates next position using linear motion model
- **Update:** corrects estimate using new YOLOv8 detection
- Nearest-neighbour matching with 1.5m threshold
- Unique persistent ID assigned to every obstacle
- Tracks deleted after 5 missed detections

### ROS2 Node Pipeline

| Node | Input | Output | Rate |
|------|-------|--------|------|
| camera_sim_node | Video file | /camera/image_raw | 30 Hz |
| yolo_detector_node | /camera/image_raw | /detections/markers | 10-15 Hz |
| tracker_node | /detections/markers | /tracked/markers | 10 Hz |
| static_transform_publisher | — | /tf_static | once |

---

## 📁 Repository StructureMARS_object_detection_tracking/
├── code/
│   └── obstacle_tracker/
│       ├── obstacle_tracker/
│       │   ├── camera_sim_node.py       # Reads video, publishes frames
│       │   ├── yolo_detector_node.py    # YOLOv8 detection + markers
│       │   ├── tracker_node.py          # Kalman filter tracking
│       │   └── init.py
│       ├── launch/
│       │   └── full_system.launch.py    # Launches all 4 nodes
│       ├── rviz/
│       │   └── obstacle_tracker.rviz    # RViz2 display config
│       ├── setup.py
│       ├── package.xml
│       └── setup.cfg
├── screenshots/
│   ├── terminal_nodes_running.png       # All 4 nodes running
│   ├── terminal_topics_hz.png           # Live topic frequency
│   └── rviz_camera_feed.png             # RViz2 visualization
├── demo/
│   └── obstacle_detection_demo.mp4      # Full system demo video
└── README.md

---

## 🛠️ Installation

```bash1. Install Python dependencies
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu --break-system-packages
pip3 install ultralytics filterpy --break-system-packages2. Setup ROS2 workspace
mkdir -p ~/ros2_ws/src
cp -r code/obstacle_tracker ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash3. Download YOLOv8 model
wget -O ~/yolov8n.pt "https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n.pt"4. Download test video
wget -O ~/test_video.mp4 "https://github.com/intel-iot-devkit/sample-videos/raw/master/person-bicycle-car-detection.mp4"

---

## 🚀 Run the System

```bashTerminal 1 — Launch all 4 nodes
source ~/ros2_ws/install/setup.bash
ros2 launch obstacle_tracker full_system.launch.pyTerminal 2 — Open RViz2
export DISPLAY=:0
source ~/ros2_ws/install/setup.bash
rviz2 -d ~/ros2_ws/src/obstacle_tracker/rviz/obstacle_tracker.rvizTerminal 3 — Verify tracking is live
source ~/ros2_ws/install/setup.bash
ros2 topic hz /tracked/markersTerminal 4 — Check all nodes
source ~/ros2_ws/install/setup.bash
ros2 node list

---

## 📸 Screenshots

### All 4 Nodes Running
![Nodes Running](screenshots/terminal_nodes_running.png)

### Live Topic Frequency Confirmed
![Topics Hz](screenshots/terminal_topics_hz.png)

### RViz2 Live Visualization
![RViz2](screenshots/rviz_camera_feed.png)

---

## 🎥 Demo Video
See `demo/obstacle_detection_demo.mp4` for full system demonstration showing real-time detection and tracking on person-bicycle-car video.

---

## 🔧 Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| ROS2 Humble | 2022 LTS | Robot middleware |
| YOLOv8 Nano | 8.4.0 | Object detection |
| FilterPy | 1.4.5 | Kalman filter |
| OpenCV | 4.6 | Image processing |
| RViz2 | Humble | 3D visualization |
| Ubuntu | 22.04 WSL2 | Runtime OS |
| Python | 3.12 | Implementation |

---

## 📚 References
1. Ultralytics YOLOv8 — https://github.com/ultralytics/ultralytics
2. ROS2 Humble Docs — https://docs.ros.org/en/humble/
3. Kalman R.E. (1960) — A N
---

## 🧠 How It Works

### YOLOv8 — Detection
- Processes every frame in a single neural network pass
- Detects person, car, bicycle, motorcycle and 76 more classes
- Outputs bounding box + class label + confidence score

### Kalman Filter — Tracking
- 6D state vector: position (x,y,z) + velocity (vx,vy,vz)
- **Predict:** estimates next position using linear motion model
- **Update:** corrects estimate using new YOLOv8 detection
- Nearest-neighbour matching with 1.5m threshold
- Unique persistent ID assigned to every obstacle
- Tracks deleted after 5 missed detections

### ROS2 Node Pipeline

| Node | Input | Output | Rate |
|------|-------|--------|------|
| camera_sim_node | Video file | /camera/image_raw | 30 Hz |
| yolo_detector_node | /camera/image_raw | /detections/markers | 10-15 Hz |
| tracker_node | /detections/markers | /tracked/markers | 10 Hz |
| static_transform_publisher | — | /tf_static | once |

---

## 📁 Repository Structure
MARS_object_detection_tracking/
├── code/
│   └── obstacle_tracker/
│       ├── obstacle_tracker/
│       │   ├── camera_sim_node.py       # Reads video, publishes frames
│       │   ├── yolo_detector_node.py    # YOLOv8 detection + markers
│       │   ├── tracker_node.py          # Kalman filter tracking
│       │   └── init.py
│       ├── launch/
│       │   └── full_system.launch.py    # Launches all 4 nodes
│       ├── rviz/
│       │   └── obstacle_tracker.rviz    # RViz2 display config
│       ├── setup.py
│       ├── package.xml
│       └── setup.cfg
├── screenshots/
│   ├── terminal_nodes_running.png       # All 4 nodes running
│   ├── terminal_topics_hz.png           # Live topic frequency
│   └── rviz_camera_feed.png             # RViz2 visualization
├── demo/
│   └── obstacle_detection_demo.mp4      # Full system demo video
└── README.md
---

## 🛠️ Installation

```bash
# 1. Install Python dependencies
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu --break-system-packages
pip3 install ultralytics filterpy --break-system-packages

# 2. Setup ROS2 workspace
mkdir -p ~/ros2_ws/src
cp -r code/obstacle_tracker ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash

# 3. Download YOLOv8 model
wget -O ~/yolov8n.pt "https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n.pt"

# 4. Download test video
wget -O ~/test_video.mp4 "https://github.com/intel-iot-devkit/sample-videos/raw/master/person-bicycle-car-detection.mp4"
```

---

## 🚀 Run the System

```bash
# Terminal 1 — Launch all 4 nodes
source ~/ros2_ws/install/setup.bash
ros2 launch obstacle_tracker full_system.launch.py

# Terminal 2 — Open RViz2
export DISPLAY=:0
source ~/ros2_ws/install/setup.bash
rviz2 -d ~/ros2_ws/src/obstacle_tracker/rviz/obstacle_tracker.rviz

# Terminal 3 — Verify tracking is live
source ~/ros2_ws/install/setup.bash
ros2 topic hz /tracked/markers

# Terminal 4 — Check all nodes
source ~/ros2_ws/install/setup.bash
ros2 node list
```

---

## 📸 Screenshots

### All 4 Nodes Running
![Nodes Running](screenshots/terminal_nodes_running.png)

### Live Topic Frequency Confirmed
![Topics Hz](screenshots/terminal_topics_hz.png)

### RViz2 Live Visualization
![RViz2](screenshots/rviz_camera_feed.png)

---

## 🎥 Demo Video
See `demo/obstacle_detection_demo.mp4` for full system demonstration showing real-time detection and tracking on person-bicycle-car video.

---

## 🔧 Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| ROS2 Humble | 2022 LTS | Robot middleware |
| YOLOv8 Nano | 8.4.0 | Object detection |
| FilterPy | 1.4.5 | Kalman filter |
| OpenCV | 4.6 | Image processing |
| RViz2 | Humble | 3D visualization |
| Ubuntu | 22.04 WSL2 | Runtime OS |
| Python | 3.12 | Implementation |

---

## 📚 References
1. Ultralytics YOLOv8 — https://github.com/ultralytics/ultralytics
2. ROS2 Humble Docs — https://docs.ros.org/en/humble/
3. Kalman R.E. (1960) — A New Approach to Linear Filtering, Journal of Basic Engineering
4. Macenski et al. (2022) — Robot Operating System 2, Science Robotics

---

## 👤 Author
**Salar Hafeez** | SRN: PES1UG24CS827
PES University, Bangalore
Mobile and Autonomous Robots (UE23CS343BB7)
Instructor: Dr. Ashok Kumar Patil
