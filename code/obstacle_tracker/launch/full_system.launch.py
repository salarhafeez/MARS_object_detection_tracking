from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='obstacle_tracker',
            executable='camera_sim',
            name='camera_sim',
            output='screen',
            parameters=[{'source': '/home/salar/test_video.mp4'}],  # 0=webcam, or path to video file
        ),
        Node(
            package='obstacle_tracker',
            executable='yolo_detector',
            name='yolo_detector',
            output='screen',
        ),
        Node(
            package='obstacle_tracker',
            executable='tracker',
            name='tracker',
            output='screen',
        ),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='cam_tf',
            arguments=['0', '0', '0', '0', '0', '0', 'world', 'camera_frame'],
        ),
    ])

