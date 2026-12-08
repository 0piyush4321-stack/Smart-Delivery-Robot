# 🤖 Smart Delivery Robot

**An autonomous indoor delivery robot simulation built using ROS 2 Jazzy, Gazebo, and Navigation2 (Nav2).**

The Smart Delivery Robot is a robotics project that demonstrates autonomous navigation in a simulated indoor delivery environment. The robot starts at an initial position and automatically navigates toward a target destination using ROS 2 and the Nav2 navigation framework.

The project integrates robot modeling, simulation, localization, path planning, and automated mission execution.

---

## 🚀 Features

- **Robot Modeling:** Robot designed using URDF and Xacro.
- **Gazebo Simulation:** Simulated indoor delivery environment.
- **Obstacle Environment:** Custom Gazebo world containing obstacles for navigation testing.
- **LiDAR Sensing:** LaserScan data for environmental perception.
- **ROS-Gazebo Communication:** Integration using `ros_gz_bridge`.
- **Autonomous Navigation:** Navigation using the ROS 2 Nav2 framework.
- **Localization:** AMCL-based localization.
- **Path Planning:** Autonomous route planning and navigation.
- **Motion Control:** Nav2 controller for robot movement.
- **Automated Delivery Mission:** Python-based mission node to initiate navigation.
- **Visualization:** Robot and navigation visualization using RViz2.

---

## 🛠️ Technologies Used

| Technology         | Purpose                 |
| ------------------ | ----------------------- |
| ROS 2 Jazzy        | Robotics middleware     |
| Ubuntu 24.04       | Development environment |
| Gazebo             | Robot simulation        |
| RViz2              | Visualization           |
| Navigation2 (Nav2) | Autonomous navigation   |
| URDF / Xacro       | Robot modeling          |
| Python             | Mission execution       |
| CMake              | Package build system    |

---

## 📁 Project Structure

```text
Smart-Delivery-Robot/
│
├── config/
│   └── nav2_params.yaml
│
├── launch/
│   └── sim.launch.py
│
├── maps/
│   └── delivery_map.yaml
│
├── rviz/
│   └── delivery.rviz
│
├── scripts/
│   └── delivery_mission.py
│
├── urdf/
│   └── smart_delivery_bot.urdf.xacro
│
├── worlds/
│   └── delivery_world.sdf
│
├── CMakeLists.txt
├── package.xml
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure the following are installed:

- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo compatible with ROS 2 Jazzy
- Navigation2
- RViz2
- Colcon
- Git

### 1. Create a ROS 2 workspace

```bash
mkdir -p ~/smart_delivery_ws/src
cd ~/smart_delivery_ws/src
```

### 2. Clone the repository

```bash
git clone https://github.com/0piyush4321-stack/Smart-Delivery-Robot.git delivery_bot_description
```

### 3. Install dependencies

```bash
cd ~/smart_delivery_ws

rosdep update

rosdep install --from-paths src --ignore-src -r -y
```

### 4. Build the workspace

```bash
colcon build
```

### 5. Source the workspace

```bash
source install/setup.bash
```

---

## ▶️ Running the Simulation

Launch the complete simulation using:

```bash
ros2 launch delivery_bot_description sim.launch.py
```

The launch file starts the following components:

1. Gazebo simulation environment.
2. Robot State Publisher.
3. Smart Delivery Robot spawning.
4. ROS-Gazebo Bridge.
5. Nav2 navigation components.
6. RViz2 visualization.
7. Automated delivery mission node.

The robot then starts its navigation mission toward the configured destination.

---

## 🧠 System Architecture

The project uses the following workflow:

```text
        Smart Delivery Robot
                 |
                 v
          Gazebo Simulation
                 |
                 v
          LiDAR and Odometry
                 |
                 v
          ROS-Gazebo Bridge
                 |
                 v
          ROS 2 Navigation
                 |
        +--------+--------+
        |                 |
        v                 v
   AMCL Localization   Nav2 Planner
        |                 |
        +--------+--------+
                 |
                 v
          Nav2 Controller
                 |
                 v
          Velocity Commands
                 |
                 v
          Robot Movement
                 |
                 v
          Delivery Destination
```

---

## 📸 Project Demonstration

![Gazebo Simulation](/home/piyush_23/smart_delivery_ws/src/delivery_bot_description/images/gazebo.png)

![Autonomous Navigation](/home/piyush_23/smart_delivery_ws/src/delivery_bot_description/images/simulation.png)

![Rviz](/home/piyush_23/smart_delivery_ws/src/delivery_bot_description/images/rviz.png)

![Project demonstration](/home/piyush_23/smart_delivery_ws/src/delivery_bot_description/images/robot_simulation.mp4)
```

## 🔮 Future Improvements

- Dynamic obstacle avoidance improvements.
- Multiple delivery destinations.
- Advanced delivery mission management.
- Real-world robot deployment.
- Integration with a warehouse management system.

---

## 👨‍💻 Author

**Piyush Kumar**

Computer Science and Engineering
Indian Institute of Information Technology Dharwad (IIIT Dharwad)

---
