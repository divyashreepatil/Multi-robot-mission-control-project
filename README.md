# Multi-Robot Mission Control System

A ROS 2 and Gazebo-based warehouse simulation where two TurtleBot3 robots operate in a shared environment. This project focuses on robot navigation, path planning, obstacle avoidance and basic warehouse mission management. It also includes a web dashboard to monitor and manage robot, station and mission information.

**GitHub Repository:** [Multi-Robot Mission Control Project](https://github.com/divyashreepatil/Multi-robot-mission-control-project)

## 1. About the Project

I created this project to explore how multiple mobile robots can operate inside a warehouse environment. The idea is to build a warehouse where two TurtleBot3 robots can move between different stations while avoiding obstacles.

I used ROS 2 Humble for robot communication and control, and Gazebo Classic for the warehouse simulation. Each robot runs under its own namespace (`/robot1` and `/robot2`), keeping their topics separate.

The project currently includes:

- A custom warehouse environment built using Gazebo SDF.
- Two TurtleBot3 Burger robots running in separate ROS 2 namespaces.
- An occupancy grid map of the warehouse.
- A map-generation script.
- An A* path-planning algorithm.
- Obstacle inflation for safer navigation.
- A go-to-goal robot controller.
- A LiDAR testing script.
- Mission priority sorting and mission state-transition logic.
- A Flask backend with REST API endpoints.
- A React dashboard for viewing robots, stations and missions.
- Python tests and a GitHub Actions workflow for backend testing.

**Implementation note:** The fleet-manager logic is currently implemented as a standalone Python module with its own tests. It handles mission priority sorting and state transitions, but is not yet integrated with ROS 2 as a fleet-management node.

## 2. System Architecture

The system is organized into simulation, navigation, mission management and dashboard components.

<img width="597" height="656" alt="{C93B5AFF-D7DB-4FC0-A481-B3B9D082443B}" src="https://github.com/user-attachments/assets/c113be52-535c-46e8-8fc6-5542eb6162d4" />


The Gazebo environment provides the warehouse where both robots operate. ROS 2 handles robot communication and movement. The Flask backend provides API endpoints, while the React dashboard provides the user interface. The fleet-manager module separately handles mission sorting and state-transition rules.

## 3. Technologies and Dependencies

**Robotics and Simulation**
- Ubuntu 22.04 (WSL2)
- ROS 2 Humble
- Gazebo Classic 11
- TurtleBot3 Burger
- Python 3
- colcon
- pytest and pytest-cov

**Backend**
- Python
- Flask
- Flask-CORS

**Frontend**
- React
- Vite
- Node.js
- npm

## 4. Environment Setup and Installation

I used Ubuntu 22.04 through WSL2 on my Windows laptop to set up the ROS 2 development environment.

### Step 1: Install Ubuntu 22.04 using WSL2

Set up Ubuntu 22.04 on Windows using WSL2. This provides a Linux environment for installing ROS 2 and the required robotics tools.

### Step 2: Install ROS 2 Humble Desktop

Follow the official installation guide:

[ROS 2 Humble Installation Guide](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debians.html)

Run:

```bash
sudo apt update
sudo apt install ros-humble-desktop -y
```

### Step 3: Configure ROS 2

Add the ROS 2 setup script to `.bashrc`:

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

Verify the installation:

```bash
ros2 pkg list
```

### Step 4: Install Gazebo Classic 11

```bash
sudo apt update
sudo apt install gazebo -y
```

### Step 5: Install ROS-Gazebo Integration

```bash
sudo apt install ros-humble-gazebo-ros-pkgs -y
```

### Step 6: Install TurtleBot3 Packages

```bash
sudo apt install ros-humble-turtlebot3 ros-humble-turtlebot3-gazebo -y
```

### Step 7: Select the TurtleBot3 Burger Model

```bash
echo "export TURTLEBOT3_MODEL=burger" >> ~/.bashrc
source ~/.bashrc
```

### Step 8: Install Development Tools

```bash
sudo apt install python3-colcon-common-extensions python3-rosdep python3-pip git -y
```

**Documentation references:**

- [ROS 2 Humble Documentation](https://docs.ros.org/en/humble/)
- [ROS 2 Tutorials](https://docs.ros.org/en/humble/Tutorials.html)
- [Gazebo Classic Tutorials](https://get.gazebosim.org/tutorials?tut=install_ubuntu)
- [TurtleBot3 Simulation](https://emanual.robotis.com/docs/en/platform/turtlebot3/simulation/)

## 5. Clone and Build the Project

Create the ROS 2 workspace:

```bash
mkdir -p ~/warehouse_ws/src
cd ~/warehouse_ws/src
```

Clone the repository:

```bash
git clone https://github.com/divyashreepatil/Multi-robot-mission-control-project.git
```

Build the workspace:

```bash
cd ~/warehouse_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

Source the workspace:

```bash
source install/setup.bash
```

## 6. Running the Warehouse Simulation

Before launching the simulation, source the ROS 2 environment and workspace:

```bash
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger
```

Launch the warehouse simulation:

```bash
ros2 launch warehouse_sim warehouse.launch.py
```

The launch file starts the custom Gazebo warehouse world and sets up both robots.

To check the available ROS 2 topics:

```bash
ros2 topic list
```

Some of the robot topics include:

```text
/robot1/cmd_vel
/robot1/odom
/robot1/scan

/robot2/cmd_vel
/robot2/odom
/robot2/scan
```

Each robot has its own namespace to avoid communication conflicts.

### Running Additional Robot Scripts

The following scripts can be tested using separate Ubuntu terminals.

**Terminal 1 – Start Gazebo and both robots**

```bash
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash

ros2 launch warehouse_sim warehouse.launch.py
```

**Terminal 2 – Run LiDAR Testing**

```bash
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash

cd ~/warehouse_ws/src/Multi-robot-mission-control-project

python3 warehouse_sim/lidar_test.py
```

**Terminal 3 – Run the Go-to-Goal Controller**

```bash
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash

cd ~/warehouse_ws/src/Multi-robot-mission-control-project

python3 warehouse_sim/go_to_goal.py
```

These scripts are used to test robot sensor readings and movement control in the simulation.

### View the Warehouse World

To open the warehouse SDF world directly in Gazebo:

```bash
gazebo ~/warehouse_ws/src/Multi-robot-mission-control-project/worlds/warehouse.sdf
```

## 7. Path Planning and Robot Navigation

For navigation, I implemented an A* path-planning algorithm to find a path from a starting position to a goal position on the warehouse map.

I also added obstacle inflation to maintain a safer distance from obstacles. The go-to-goal controller moves the robot towards a target, while the LiDAR script checks sensor readings around the robot.

The main implementation files are:

| Component | Source Code |
|---|---|
| A* Path Planner | [path_planner.py](warehouse_sim/path_planner.py) |
| Go-to-Goal Controller | [go_to_goal.py](warehouse_sim/go_to_goal.py) |
| LiDAR Testing | [lidar_test.py](warehouse_sim/lidar_test.py) |
| Obstacle Inflation | [obstacle_inflation.py](warehouse_sim/obstacle_inflation.py) |

## 8. Fleet Mission Management

I also created a fleet-manager module for basic warehouse mission management. It currently contains two main parts.

### Mission Priority Queue

Missions are sorted using:

1. Mission priority.
2. Creation time when two missions have the same priority.

This ensures that higher-priority missions are considered first, while missions with equal priority follow their creation order.

### Mission State Transitions

I added checks that allow a mission to move only through valid states.

The states handled by the module are:

```text
CREATED
ASSIGNED
TO_PICKUP
LOADING
TO_DROP
COMPLETED
FAILED
CANCELLED
```

Before a mission moves to its next state, the module checks whether the requested transition is allowed.

The fleet-manager implementation and tests are maintained separately from the ROS 2 simulation package.

Source files:

- [Fleet Manager Implementation](fleet_manager/fleet_manager_tasks.py)
- [Fleet Manager Notebook](fleet_manager/Fleet_Manager_tasks.ipynb)
- [Fleet Manager Tests](test/test_fleet_manager.py)

## 9. Running the Flask Backend

The project includes a Flask backend that provides REST API endpoints for robot, station and mission information.

Open a new Ubuntu terminal and navigate to the backend directory:

```bash
cd ~/warehouse_ws/src/Multi-robot-mission-control-project/dashboard/warehouse-backend
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install Flask flask-cors pytest
```

Start the Flask backend:

```bash
python app.py
```

The backend provides endpoints for retrieving robot, station and mission information, creating missions and cancelling missions.

## 10. Running the React Dashboard

Open another Ubuntu terminal and navigate to the dashboard directory:

```bash
cd ~/warehouse_ws/src/Multi-robot-mission-control-project/dashboard
```

Install frontend dependencies:

```bash
npm ci
```

Start the development server:

```bash
npm run dev
```

Vite displays a local development URL in the terminal. Open that URL in your browser to view the dashboard.

To create a production build:

```bash
npm run build
```
Running the Frontend Dashboard

Open a new terminal in VS Code and navigate to the dashboard folder:

cd dashboard
npm install
npm run dev

Once the frontend server starts, open the following URL in your browser:

Frontend Dashboard: http://localhost:5173/

Keep the frontend development server running while accessing the dashboard. <img width="940" height="474" alt="image" src="https://github.com/user-attachments/assets/7160189e-257d-425b-86b9-d8054fc7271a" />


## 11. Running Automated Tests

Python test cases were added to verify the path-planning and fleet-manager modules.

Install testing dependencies:

```bash
python3 -m pip install pytest pytest-cov
```

Run the project tests from the repository root:

```bash
python3 -m pytest test/ -v
```

Check test coverage for the path planner and fleet manager:

```bash
python3 -m pytest test/ \
  --cov=warehouse_sim.path_planner \
  --cov=fleet_manager.fleet_manager_tasks \
  --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python3 -m pytest test/ \
  --cov=warehouse_sim.path_planner \
  --cov=fleet_manager.fleet_manager_tasks \
  --cov-report=html
```

The HTML report is generated in:

```text
htmlcov/index.html
```

### Flask Backend API Tests

Navigate to the backend directory:

```bash
cd dashboard/warehouse-backend
```

Run the backend tests:

```bash
python3 -m pytest tests/ -v
```

### GitHub Actions

A GitHub Actions workflow is included at `.github/workflows/tests.yml`. It runs the Flask backend API tests when code is pushed to GitHub.

## 12. Adding a New Warehouse Station

The warehouse environment is defined in the Gazebo SDF world file.

To add another station:

1. Open `worlds/warehouse.sdf`.
2. Find an existing station model or structure to use as a reference.
3. Copy its SDF structure.
4. Give the new station a unique name.
5. Update its position and dimensions.
6. Save the changes.
7. Launch the simulation again to verify the station.

If the new station also needs to appear on the occupancy grid map, update the corresponding map-generation input and run the map-generation script again.

## 13. Accessing Source Code Through Ubuntu (WSL)

To inspect the complete source code directly from an Ubuntu terminal, first clone the repository:

```bash
git clone https://github.com/divyashreepatil/Multi-robot-mission-control-project.git
cd Multi-robot-mission-control-project
```

Use the following commands to view each implementation:

**1. A* Path Planner**

```bash
cat warehouse_sim/path_planner.py
```

**2. Go-to-Goal Robot Controller**

```bash
cat warehouse_sim/go_to_goal.py
```

**3. LiDAR Testing**

```bash
cat warehouse_sim/lidar_test.py
```

**4. Obstacle Inflation**

```bash
cat warehouse_sim/obstacle_inflation.py
```

**5. Fleet Manager**

```bash
cat fleet_manager/fleet_manager_tasks.py
```

**6. Fleet Manager Tests**

```bash
cat test/test_fleet_manager.py
```


**GitHub repository](https://github.com/divyashreepatil/Multi-robot-mission-control-project.**
