import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def launch_setup(context, *args, **kwargs):
    name = LaunchConfiguration('controller').perform(context)   # 'pid' or 'lqr'
    config = os.path.join(
        get_package_share_directory('cartpole_control'), 'config', f'{name}.yaml')
    return [Node(package='cartpole_control',
                 executable=f'{name}_controller',
                 parameters=[config],
                 output='screen')]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('controller', default_value='pid'),
        OpaqueFunction(function=launch_setup),
    ])