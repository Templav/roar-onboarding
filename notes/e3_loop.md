# E3: Embodied AI Loop — Teleoperate, Record, Train, Evaluate

## Overview
Instead of hand-coding every trajectory or rule, embodied AI learns robot policies from demonstrations and iterative evaluation across simulation and real hardware. In our lab workflow, generated worlds and variations from the simulation pipeline can also produce training and test scenes alongside teleoperated demonstrations[cite: 1].

## The Four-Stage Loop

1. **Teleoperate:** A human operator controls the robot (such as a leader-follower arm setup like SO-101, VR controllers, or a simulated/real robot) to demonstrate a task cleanly and consistently[cite: 1]. Keeping cameras fixed, keeping each dataset focused on one clear task instruction, and discarding failed or messy episodes improves data quality[cite: 1].
2. **Record:** Demonstrations are captured as episodes containing observations (camera images, joint states) and actions, stored in `LeRobotDataset` format (MP4 video + Parquet tables in v3.0, or ROS 2 bags converted to LeRobot format)[cite: 1]. Inspecting video and joint plots before training helps catch recording or sensor issues early[cite: 1].
3. **Train:** A policy network (such as ACT—Action Chunking Transformer—which predicts chunks of future actions to reduce jitter and compounding error, or other imitation/VLA policies) is trained on the recorded episodes[cite: 1]. Training and validation loss curves are monitored and checkpoints are saved, while keeping in mind that low loss alone does not guarantee task success[cite: 1].
4. **Evaluate:** Checkpoints are tested under a fixed evaluation protocol (such as a consistent set of starting conditions, recorded outcomes, and success rates reported as `x of N`) in simulation and, under supervision with safety limits and an e-stop ready, on the real robot[cite: 1]. Failure cases guide what new demonstrations or domain randomisation to collect next[cite: 1].
