# ROS2-PubSub-Turtlesim
Implementing a custom ROS2 Publisher/Subscriber and automating a Turtlesim square path.

# ROS2 Core Concepts: Custom Pub/Sub & Turtlesim Automation

## 📌 Introduction
The project demonstrates foundational knowledge in the Robot Operating System (ROS 2 Humble), specifically focusing on Node communication (Publisher/Subscriber) and autonomous control of a simulated robot (Turtlesim) via Python scripts.

---

## 📡  1: Custom Publisher & Subscriber Nodes
**Objective:** Develop a custom ROS2 Publisher node that continuously transmits a personalized message, and a Subscriber node that receives and logs this data in real-time.

*   **Topic Name:** `smart_topic`
*   **Message Type:** `std_msgs/String`
*   **Custom Payload:** `"I'm EE student, Focus on Robotics. - Msg ID: %d"`

### Execution Commands:
**Terminal 1 (Running the Publisher):**
```bash
python3 publisher.py
```
**Terminal 2 (Running the Subscriber):**
```bash
python3 subscriber.py
```

### Output Verification:
The following screenshot demonstrates the successful bidirectional communication between the custom publisher and subscriber nodes:

<img width="2559" height="1254" alt="Screenshot 2026-08-10 061436" src="https://github.com/user-attachments/assets/122309b5-a91e-42dc-b2c1-96aa2ee16f49" />


---

## 🐢  2: Turtlesim Square Path Automation
**Objective:** Program the ROS2 `turtlesim` node to move autonomously in a perfect square pattern. This was achieved by writing a Python script that precisely publishes linear (`linear.x`) and angular (`angular.z`) velocities to the `/turtle1/cmd_vel` topic with calculated time delays.

### Execution Commands:
**Terminal 1 (Starting the Simulation GUI):**
```bash
export DISPLAY=:0
ros2 run turtlesim turtlesim_node
```
**Terminal 2 (Running the Automation Script):**
```bash
python3 square_turtle.py
```

### Output Verification:
The following screenshot captures the Turtlesim robot successfully executing the code and completing the square trajectory:

<img width="533" height="556" alt="Screenshot 2026-08-10 063330" src="https://github.com/user-attachments/assets/8b91fde9-7dfd-4d74-b1fb-3a2c10d4a6e2" />
---

## 🔧 Troubleshooting: WSLg GUI Display Issue
During the execution, an issue was encountered where the `turtlesim` GUI window failed to render, appearing only as a blank/transparent icon in the Windows taskbar with a `[WARN:COPY MODE]` log in the preview. This is a known issue with the Windows Subsystem for Linux GUI (WSLg) display server failing to map the graphical output.

**The Solution:**
The issue was successfully resolved by forcing a complete shutdown of the WSL instance and updating the WSL kernel to the latest version to patch the graphical display bugs.

*Commands executed in Windows PowerShell (Administrator):*
```powershell
wsl --shutdown
wsl --update
```
After the update, reopening the Ubuntu terminal and executing the ROS2 nodes restored full GUI functionality without requiring third-party X-Servers (like VcXsrv).

---
