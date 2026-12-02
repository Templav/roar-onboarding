# C1: MuJoCo Menagerie & Model Structure

## Viewer & Push Test
- Loaded `universal_robots_ur5e/ur5e.xml` and `franka_emika_panda/panda.xml` from `mujoco_menagerie` in `python -m mujoco.viewer` inside `~/mujoco_lab/.venv`.
- Pushed both models around using `Ctrl + right-drag` and observed joint/contact motion.

## Body, Joint, and Actuator
- **Body (`<body>`):** Rigid link or part of the robot (such as a base, link, or finger) holding mass, inertia, and geoms.
- **Joint (`<joint>`):** Degree of freedom connecting a child body to a parent body (such as a `hinge` or `slide` joint) that allows relative motion.
- **Actuator (`<actuator>`):** Motor model driven via `data.ctrl` that applies force, torque, or position/velocity commands to move a joint.
