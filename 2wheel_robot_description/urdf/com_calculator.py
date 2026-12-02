import mujoco

model = mujoco.MjModel.from_xml_path("your_robot.xml")
com_local = model.body("base_link").ipos
print("base_link CoM (x, y, z):", com_local)