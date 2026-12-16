from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # --- arguments you can override on the command line ---
    world_default = PathJoinSubstitution(
        [FindPackageShare('cartpole_gazebo'), 'worlds', 'cartpole.world'])
    world_arg = DeclareLaunchArgument('world', default_value=world_default)
    gui_arg = DeclareLaunchArgument('gui', default_value='true')

    # --- 1. Gazebo itself (gazebo_ros ships this launch file) ---
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([FindPackageShare('gazebo_ros'), 'launch', 'gazebo.launch.py'])),
        launch_arguments={
            'world': LaunchConfiguration('world'),
            'gui': LaunchConfiguration('gui'),
        }.items())

    # --- 2. expand the xacro and publish it as /robot_description ---
    xacro_file = PathJoinSubstitution(
        [FindPackageShare('cartpole_description'), 'urdf', 'cartpole.urdf.xacro'])
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)

    robot_state_publisher = Node(
        package='robot_state_publisher', executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
        output='screen')

    # --- 3. create the robot inside Gazebo ---
    spawn_entity = Node(
        package='gazebo_ros', executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'cartpole'],
        output='screen')

    # --- 4 and 5. load controllers (declared in controllers.yaml) ---
    load_joint_state_broadcaster = Node(
        package='controller_manager', executable='spawner',
        arguments=['joint_state_broadcaster'], output='screen')

    load_effort_controller = Node(
        package='controller_manager', executable='spawner',
        arguments=['effort_controller'], output='screen')

    return LaunchDescription([
        world_arg,
        gui_arg,
        gazebo,
        robot_state_publisher,
        spawn_entity,
        # when spawn_entity finishes, load the broadcaster ...
        RegisterEventHandler(OnProcessExit(
            target_action=spawn_entity, on_exit=[load_joint_state_broadcaster])),
        # ... and when that finishes, load the effort controller
        RegisterEventHandler(OnProcessExit(
            target_action=load_joint_state_broadcaster, on_exit=[load_effort_controller])),
    ])