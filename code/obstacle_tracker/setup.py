from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'obstacle_tracker'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='salar',
    maintainer_email='salarhafeez4@gmail.com',
    description='Obstacle detection and tracking',
    license='MIT',
    entry_points={
        'console_scripts': [
            'camera_sim    = obstacle_tracker.camera_sim_node:main',
            'yolo_detector = obstacle_tracker.yolo_detector_node:main',
            'tracker       = obstacle_tracker.tracker_node:main',
        ],
    },
)
