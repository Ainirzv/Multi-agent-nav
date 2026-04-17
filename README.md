

# Multi-Agent Nav2 Simulation with Global Observer

This project implements a high-fidelity autonomous multi-robot navigation system using **ROS 2 Humble**, **Nav2**, and **Gazebo Classic**. The system simulates a swarm of **5 TurtleBot3 Burger robots** operating within a shared environment, coordinated via custom logic, and monitored by a ceiling-mounted "Global Observer" camera for ground-truth verification.

---

## 📌 Origin & Acknowledgments
This repository is a specialized extension of the multi-robot framework developed by **Arshad Mehmood**.
* **Original Repository:** [arshadlab/tb3_multi_robot](https://github.com/arshadlab/tb3_multi_robot)
* **Base Models:** [ROBOTIS TurtleBot3](https://github.com/ROBOTIS-GIT/turtlebot3)

---

## 🛠 Key Enhancements & Changes

### 1. Scaling to 5 Robots
The original framework was designed for 4 robots. This version has been scaled to support a 5th agent (`tb5`).
* **Launch Logic:** Updated `gazebo_multi_nav2_world.launch.py` to iterate through 5 unique namespaces.
* **Initial Pose Automation:** The launch script now automatically triggers a `PoseWithCovarianceStamped` message to the `/tb5/initialpose` topic upon successful spawning to align the Nav2 costmaps.

### 2. Global Observer (Ceiling Camera)
A static "God's Eye View" camera has been integrated into the Gazebo World (`worlds/multi_robot_world.world`).
* **Pose:** Mounted at $Z=6.0m$ looking directly down.
* **Data Stream:** Publishes a raw BGR8 image stream to `/ceiling/image_raw`.
* **Purpose:** Provides a centralized view for external CV algorithms (e.g., swarm coordination or centralized obstacle detection) independent of the robots' individual sensors.

### 3. Custom Control & Monitoring Scripts
Two custom Python nodes were added to the `turtlebot3_multi_robot` directory:
* **`goal_sender.py`**: A centralized coordinator that uses `ActionClients` to send simultaneous `MapsToPose` goals to all 5 robots. It includes a staggered delay logic to prevent CPU spikes during path planning.
* **`ceiling_viewer.py`**: An OpenCV-based subscriber that captures the ceiling camera feed and renders it in a standalone window, providing a template for future image processing tasks.

### 4. Performance & Resource Optimization
Running 5 independent Nav2 stacks is computationally intensive. To ensure stability on standard hardware, the following parameters were tuned:
* **Controller Frequency:** Reduced from $20Hz$ to $5Hz$ in `nav2_params.yaml` to lower CPU overhead.
* **Physics Engine:** Adjusted Gazebo's `<max_step_size>` to `0.004` and `<real_time_update_rate>` to `250.0` in the `.world` file to stabilize the simulation Real-Time Factor (RTF).

---

## 📂 Repository Structure
```text
.
├── launch/
│   ├── gazebo_multi_nav2_world.launch.py  # Main entry point (5 robots)
│   └── nav2_bringup/                      # Individual stack bringup logic
├── worlds/
│   └── multi_robot_world.world             # World file with Ceiling Camera
├── params/
│   └── nav2_params.yaml                    # Optimized Nav2 parameters
├── turtlebot3_multi_robot/
│   ├── goal_sender.py                      # Multi-robot task coordinator
│   └── ceiling_viewer.py                   # OpenCV Observer interface
├── urdf/                                   # Robot model descriptions
└── README.md
```


## 🚀 Getting Started

### Prerequisites
* Ubuntu 22.04 with **ROS 2 Humble**
* Nav2 and TurtleBot3 Binaries:
    ```bash
    sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-turtlebot3*
    ```

### Installation
```bash
# Create Workspace
mkdir -p ~/robot_ws/src
cd ~/robot_ws/src
git clone [https://github.com/Ainirzv/Multi-agent-nav.git](https://github.com/Ainirzv/Multi-agent-nav.git) .

# Build
cd ~/robot_ws
rosdep install --from-paths src -r -y
colcon build --symlink-install
source install/setup.bash
```

### Execution
1.  **Launch Simulation:**
    ```bash
    ros2 launch turtlebot3_multi_robot gazebo_multi_nav2_world.launch.py
    ```
2.  **Dispatch Goals (New Terminal):**
    ```bash
    ros2 run turtlebot3_multi_robot goal_sender.py
    ```
3.  **Start Global Observer (New Terminal):**
    ```bash
    ros2 run turtlebot3_multi_robot ceiling_viewer.py
    ```

---

## 📝 License
Distributed under the Apache License 2.0.

## 👥 Authors
* **Aini Rizvi** - *Implementation and Scaling*
* **Arshad Mehmood** - *Base Multi-Robot Framework*
```

---

### Instructions for adding images:
1.  In your GitHub repository, create a folder named `media`.
2.  Upload your simulation screenshots (e.g., `gazebo.png` and `opencv.png`) to that folder.
3.  Add the following lines at the end of the `README.md` to display them:
    ```markdown
    ## 📸 Simulation Preview
    ![Gazebo Simulation](media/gazebo.png)
    ![OpenCV Ceiling View](media/opencv.png)
    ```
