import mujoco
import mujoco.viewer
import numpy as np
import time
import math

# ==========================================
# 1. LOAD MODEL
# ==========================================

model = mujoco.MjModel.from_xml_path("robot.xml")
data = mujoco.MjData(model)

# ==========================================
# 2. SIMULATION PARAMETERS
# ==========================================

FORWARD_DURATION = 3.0
SPIN_DURATION = 3.0
TOTAL_DURATION = FORWARD_DURATION + SPIN_DURATION

PRINT_INTERVAL = 0.5

FORWARD_SPEED = 5.0
SPIN_SPEED = 5.0

FRICTION_MIN = 0.1
FRICTION_MAX = 2.0
INITIAL_FRICTION = 1.0

TIMESTEP = 0.002
model.opt.timestep = TIMESTEP


# ==========================================
# 3. IDENTIFY ACTUATORS
# ==========================================

left_id = model.actuator("left_motor").id
right_id = model.actuator("right_motor").id
friction_id = model.actuator("friction_coefficient").id

# ==========================================
# 4. IDENTIFY CONTACT GEOMETRIES
# ==========================================

friction_geoms = [
    "floor",
    "left_wheel_geom",
    "right_wheel_geom"
]

friction_ids = [
    model.geom(name).id
    for name in friction_geoms
]

# ==========================================
# 5. HEADING CALCULATION
# ==========================================

def get_heading():

    quat = data.body("robot").xquat

    rotation = np.zeros(9)

    mujoco.mju_quat2Mat(rotation, quat)

    matrix = rotation.reshape(3, 3)

    heading = math.atan2(
        matrix[1, 0],
        matrix[0, 0]
    )

    return math.degrees(heading)

# ==========================================
# 6. PRINT ROBOT STATE
# ==========================================

def print_state():

    position = data.body("robot").xpos

    heading = get_heading()

    friction = data.ctrl[friction_id]

    print(
        f"Time: {data.time:5.2f} s | "
        f"X: {position[0]:7.3f} m | "
        f"Y: {position[1]:7.3f} m | "
        f"Heading: {heading:8.2f} deg | "
        f"Friction: {friction:.2f}"
    )

# ==========================================
# 7. UPDATE FRICTION
# ==========================================

def update_friction():

    friction = float(data.ctrl[friction_id])

    friction = np.clip(
        friction,
        FRICTION_MIN,
        FRICTION_MAX
    )

    for geom_id in friction_ids:

        model.geom_friction[geom_id, 0] = friction

# ==========================================
# 8. AUTOMATIC MOTOR CONTROL
# ==========================================

def update_motors():

    if data.time < FORWARD_DURATION:

        data.ctrl[left_id] = FORWARD_SPEED
        data.ctrl[right_id] = FORWARD_SPEED

    elif data.time < TOTAL_DURATION:

        data.ctrl[left_id] = -SPIN_SPEED
        data.ctrl[right_id] = SPIN_SPEED

    else:

        data.ctrl[left_id] = 0.0
        data.ctrl[right_id] = 0.0

# ==========================================
# 9. RUN SIMULATION
# ==========================================

print("\nMuJoCo Differential Drive Simulation")
print("-------------------------------------")

print("Forward: 0 - 3 seconds")
print("Spin:    3 - 6 seconds")
print("Stop:    after 6 seconds")

print("\nUse the friction slider in the viewer.")
print("Motor speeds are controlled automatically.\n")

with mujoco.viewer.launch_passive(
    model, data
) as viewer:

    mujoco.mj_resetData(model, data)

    data.ctrl[friction_id] = INITIAL_FRICTION

    mujoco.mj_forward(model, data)

    next_print = 0.0
    previous_time = data.time
    completed = False

    while viewer.is_running():

        step_start = time.time()

        # Synchronize viewer controls
        viewer.sync()

        # Detect reset from viewer
        if data.time < previous_time - 1e-9:

            next_print = 0.0
            completed = False

            print("\nSimulation reset!\n")

        previous_time = data.time

        # Apply friction slider value
        update_friction()

        # Set fixed motor speeds
        update_motors()

        # Print at 0.5-second intervals
        if data.time + 1e-9 >= next_print:

            print_state()

            next_print += PRINT_INTERVAL

        # Advance simulation
        if data.time < TOTAL_DURATION:

            mujoco.mj_step(model, data)

        elif not completed:

            print("\nSimulation completed!")

            completed = True

        # Update viewer
        viewer.sync()

        # Real-time pacing
        elapsed = time.time() - step_start

        remaining = model.opt.timestep - elapsed

        if remaining > 0:
            time.sleep(remaining)
