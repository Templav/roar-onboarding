# C2: Two-Wheeled Robot Friction and Timestep Sweep

## Setup
- Model & script: `~/mujoco_lab/diff_drive.xml` and `~/mujoco_lab/run_c2.py` (3.0 s forward phase, 3.0 s spin phase, printed every 0.5 s).
- Tested frictions (`mu`): `0.1`, `0.8`, `1.5`
- Tested timesteps (`dt`): `0.002`, `0.01`

## Measurements
- **dt = 0.002, mu = 0.1:** At `t = 3.00 s`, `x = -1.1233 m`, `y = 0.0000 m`, `yaw = 0.00°`. At `t = 6.00 s`, `x = -1.2787 m`, `y = 0.0476 m`, `yaw = -1.9963 rad` (`-114.38°`).
- **dt = 0.002, mu = 0.8:** At `t = 3.00 s`, `x = -1.1875 m`, `y = 0.0000 m`, `yaw = 0.00°`. At `t = 6.00 s`, `x = -1.1876 m`, `y = -0.0405 m`, `yaw = 3.0881 rad` (`176.93°`).
- **dt = 0.002, mu = 1.5:** At `t = 3.00 s`, `x = -1.1714 m`, `y = 0.0000 m`, `yaw = 0.00°`. At `t = 6.00 s`, `x = -1.176 m` around spin (`x = -0.8176 m`, `y = -0.0456 m`), `yaw = -2.8274 rad` (`-162.00°`).
- **dt = 0.01, mu = 0.1:** At `t = 3.00 s`, `x = -1.0782 m`, `y = 0.0000 m`, `yaw = 0.00°`. At `t = 6.00 s`, `x = 0.7468 m`, `y = -0.3197 m`, `yaw = 2.9207 rad` (`167.34°`).
- **dt = 0.01, mu = 0.8:** At `t = 3.00 s`, `x = -1.1462 m`, `y = 0.0000 m`, `yaw = 0.00°`. Unstable during spin (`QACC` warning at `t = 4.1300 s`, `x = -16.6009 m` at `t = 6.00 s`).
- **dt = 0.01, mu = 1.5:** At `t = 3.00 s`, `x = -1.1163 m`, `y = 0.0000 m`, `yaw = 0.00°`. Unstable during spin (`QACC` warning at `t = 3.7400 s`, `x = 1.4126 m`, `y = -1.3057 m`, `yaw = 1.0756 rad` at `t = 6.00 s`).

## What Changed
- **Friction:** Lower friction (`0.1`) reduced traction and altered spin yaw progression compared to `0.8` and `1.5`, while higher friction with a coarse timestep (`0.01`) amplified contact impulses and triggered solver instability during rotation.
- **Timestep:** `dt = 0.002` stayed smooth and stable across all three friction values, whereas `dt = 0.01` introduced large numerical/contact jumps during the spin phase and triggered `QACC` instability warnings at `mu = 0.8` (`t = 4.13 s`) and `mu = 1.5` (`t = 3.74 s`). Also noted sign convention in `diff_drive.xml` caused `-x` motion for positive wheel commands.
