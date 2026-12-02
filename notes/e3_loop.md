# E3: Embodied AI Loop — Teleoperate, Record, Train, Evaluate

## Overview
Instead of programming every movement by hand, embodied AI trains policies from demonstrations and evaluates them across simulation and real hardware. Generated worlds and variations from the ProcessAI simulation pipeline can also supply training and test scenes alongside teleoperated demonstrations.

## Four-Stage Loop
1. **Teleoperate:** A human operator demonstrates a task on a real or simulated robot (such as an SO-101 leader-follower arm or VR controllers). Keep camera positions fixed, scope each dataset to one clear task instruction, and drop failed or messy episodes.
2. **Record:** Episodes containing observations (camera frames, joint states) and actions are saved in `LeRobotDataset` format (MP4 video and Parquet tables in v3.0, or ROS 2 bags converted to LeRobot format). Always inspect video and joint plots before training.
3. **Train:** A policy model—such as ACT (Action Chunking Transformer), which predicts chunks of future actions to reduce jitter and compounding error, or diffusion/VLA policies—is trained on the episodes. Track training and validation loss curves and save checkpoints, recognizing that low loss alone does not guarantee task success.
4. **Evaluate:** Test checkpoints under a consistent protocol (fixed starting setups, recorded outcomes, and success rates reported as `x of N`) in simulation first, and on the real robot under supervision with speed limits and an emergency stop within reach. Use failures to guide what data or domain randomisation to collect next.
