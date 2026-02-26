from launch import LaunchDescription
from launch_ros.actions import Node
import custom_action_interfaces
def generate_launch_description():
    return LaunchDescription([

        Node(
            package='lab_scripts',
            executable='lab1_server.py', # The name defined in setup.py or CMake
            name='coordinate_server'
        )
        
    ])