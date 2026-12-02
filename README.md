# ROAR Lab Onboarding (`Templav/roar-onboarding`)

Onboarding progress, notes, and exercises for the ROAR Lab at SUTD (Ubuntu 24.04, ROS 2 Jazzy, Python 3.12).

## Repository Structure
- `notes/c1_mujoco.md` — C1 MuJoCo Menagerie viewer test and body/joint/actuator notes
- `notes/c2_diff_drive.md` — C2 two-wheeled robot friction and timestep sweep results
- `notes/e3_loop.md` — E3 note on the `teleoperate -> record -> train -> evaluate` loop
- `notes/f1_plan.md` — F1 investigation plan for the MuJoCo and Isaac Sim cross-check

## Progress Summary

| Exercise | Topic | Status | Notes |
| :--- | :--- | :--- | :--- |
| **A1** | Laptop tools & GitHub setup | Done | `Templav/roar-onboarding` initialized |
| **A2** | Terminal & `tmux` drill | Done | Verified `tmux` detach/reattach and file/disk commands |
| **A3** | 4090 workstation AnyDesk, SSH, `scp` & `md5sum` | Pending | Awaiting workstation credentials from Poven |
| **A4** | Git workflow (commits, branch, merge, push) | Done | Pushed history to `main` |
| **B1** | ROS 2 Jazzy & `turtlesim` | Done | Verified nodes, topics, and `rqt_graph` |
| **B2** | Python publisher/subscriber + launch file | Done | Built with `colcon` |
| **B3** | `ros2 bag` record & replay | Done | Verified bag info and replay |
| **C1** | MuJoCo Menagerie viewer & model concepts | Done | Logged in `notes/c1_mujoco.md` |
| **C2** | Two-wheeled MuJoCo script & sweep | Done | Logged in `notes/c2_diff_drive.md` |
| **C3–C5** | Fei's `run_cycle.py` & Isaac Sim exercises | Pending | C3 awaits shared pipeline repo URL; C4–C5 need 4090/supervisor |
| **D1–D2** | Blender/`trimesh` checks & TRELLIS.2 generation | Pending | D1 local; D2 on 4090 with supervisor |
| **E1–E2** | LeRobot dataset viewer & short ACT train/eval | Pending | — |
| **E3** | Loop note (`teleoperate -> record -> train -> evaluate`) | Done | Logged in `notes/e3_loop.md` |
| **F1–F2** | Investigation plan & 5-minute team demo | F1 Drafted / F2 Pending | F1 draft in `notes/f1_plan.md` for Poven review |
