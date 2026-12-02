# ROAR Lab Onboarding & Group Workspace (`Templav/roar-onboarding`)

Collaborative onboarding repository for ROAR Lab at SUTD (Ubuntu 24.04 ARM64, Python 3.12, ROS 2 Jazzy).

## Branch Organization
- `main` — Consolidated, clean baseline with onboarding notes (`notes/`), ROS 2 / MuJoCo / Prajeeth contributions, updated `.gitignore`, and this `README.md`.
- `team/prajeeth-onboarding` — Prajeeth's onboarding files (`robot.py`, `ros2/my_robot_package/`, and `simulation/C2/`).
- `task/c1-revolute-description` — Revolute description package (`examplexml(revolute)_description/`) and `py_pubsub` files from `Task-C1`.
- `task/c2-2wheel-description` — Two-wheeled robot description package (`2wheel_robot_description/`) and scripts from `Task-C2`.
- `task/a4-b2-notes` — Early A4 and B2 workflow notes (`a4_notes.md`, `notes_b2.md`).

## Repository Layout
- `notes/` — Onboarding exercise notes (`c1_mujoco.md`, `c2_diff_drive.md`, `e3_loop.md`, `f1_plan.md`)
- `Prajeeth_roar_onboarding/` — Prajeeth's `robot.py`, `ros2/my_robot_package/`, and `simulation/C2/` (`drive_robot.py`, `robot.xml`)
- `py_pubsub/` — ROS 2 Python publisher/subscriber package and launch file
- `examplexml(revolute)_description/` — Revolute URDF/XML/launch/mesh package
- `2wheel_robot_description/` — Two-wheeled robot URDF/Xacro/XML/scripts/mesh package

## Onboarding Progress

| Exercise | Topic | Status | Notes |
| :--- | :--- | :--- | :--- |
| **A1** | Laptop tools & GitHub setup | Done | `Templav/roar-onboarding` initialized |
| **A2** | Terminal & `tmux` drill | Done | Verified `tmux` detach/reattach and system commands |
| **A3** | Workstation AnyDesk, SSH, `scp` & `md5sum` | Pending | Awaiting workstation credentials/access from Poven |
| **A4** | Git workflow (commits, branch, merge, push) | Done | Branching and history pushed to `origin` |
| **B1** | ROS 2 Jazzy & `turtlesim` | Done | Verified nodes, topics, and `rqt_graph` |
| **B2** | Python publisher/subscriber + launch file | Done | Built with `colcon` (`py_pubsub` & `my_robot_package`) |
| **B3** | `ros2 bag` record & replay | Done | Verified bag info and replay |
| **C1** | MuJoCo Menagerie viewer & model concepts | Done | Logged in `notes/c1_mujoco.md` + `examplexml(revolute)_description` |
| **C2** | Two-wheeled MuJoCo script & sweep | Done | Logged in `notes/c2_diff_drive.md` + `2wheel_robot_description` & `simulation/C2` |
| **C3–C5** | Fei's `run_cycle.py` & Isaac Sim exercises | Pending | C3 awaits shared pipeline repo URL; C4–C5 need workstation/supervisor |
| **D1–D2** | `trimesh`/Blender checks & TRELLIS.2 | Pending | D1 awaits `hotel_5x4m` / mesh files; D2 needs workstation/supervisor |
| **E1–E2** | LeRobot dataset viewer & short ACT train/eval | Pending | Ready to run in dedicated `.venv` |
| **E3** | Loop note (`teleoperate -> record -> train -> evaluate`) | Done | Logged in `notes/e3_loop.md` |
| **F1–F2** | Investigation plan & 5-minute team demo | F1 Drafted / F2 Pending | F1 draft in `notes/f1_plan.md` |
