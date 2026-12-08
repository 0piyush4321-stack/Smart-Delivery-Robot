import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
import xacro


def generate_launch_description():
    pkg = get_package_share_directory('delivery_bot_description')
    xacro_file = os.path.join(pkg, 'urdf', 'smart_delivery_bot.urdf.xacro')
    world_file = os.path.join(pkg, 'worlds', 'delivery_world.sdf')
    params = os.path.join(pkg, 'config', 'nav2_params.yaml')
    map_file = os.path.join(pkg, 'maps', 'delivery_map.yaml')
    rviz_file = os.path.join(pkg, 'rviz', 'delivery.rviz')
    sim_time = {'use_sim_time': True}

    robot_description = ParameterValue(
        xacro.process_file(xacro_file).toxml(), value_type=str)

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': f'-r {world_file}'}.items())

    state_publisher = Node(
        package='robot_state_publisher', executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}, sim_time],
        output='screen')

    spawn = Node(
        package='ros_gz_sim', executable='create',
        arguments=['-world', 'delivery_world', '-topic', 'robot_description',
                   '-name', 'smart_delivery_bot',
                   '-x', '-2.16', '-y', '-2.56', '-z', '0.02', '-Y', '0.0'],
        output='screen')

    # [ means Gazebo -> ROS, ] means ROS -> Gazebo
    bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
        ],
        output='screen')

    def nav_node(package, executable, extra=None):
        return Node(
            package=package, executable=executable, name=executable,
            parameters=[params] + ([extra] if extra else []),
            output='screen')

    nav_nodes = [
        nav_node('nav2_map_server', 'map_server', {'yaml_filename': map_file}),
        nav_node('nav2_amcl', 'amcl'),
        nav_node('nav2_controller', 'controller_server'),
        nav_node('nav2_planner', 'planner_server'),
        nav_node('nav2_behaviors', 'behavior_server'),
        nav_node('nav2_bt_navigator', 'bt_navigator'),
        Node(
            package='nav2_lifecycle_manager', executable='lifecycle_manager',
            name='lifecycle_manager_navigation', output='screen',
            parameters=[{
                'use_sim_time': True,
                'autostart': True,
                'node_names': ['map_server', 'amcl', 'controller_server',
                               'planner_server', 'behavior_server', 'bt_navigator'],
            }]),
    ]

    rviz = Node(
        package='rviz2', executable='rviz2',
        arguments=['-d', rviz_file], parameters=[sim_time], output='screen')

    mission = Node(
        package='delivery_bot_description', executable='delivery_mission.py',
        parameters=[sim_time], output='screen')

    return LaunchDescription([
        gazebo,
        state_publisher,
        bridge,
        TimerAction(period=6.0, actions=[spawn]),
        TimerAction(period=12.0, actions=nav_nodes + [rviz]),
        TimerAction(period=20.0, actions=[mission]),
    ])