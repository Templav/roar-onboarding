import mujoco

# 1. Name of your URDF file
urdf_filename = "examplexml(revolute).urdf"

# 2. Name of the output file you want
mjcf_filename = "examplexml(revolute).xml"

# 3. Load the URDF into MuJoCo
print(f"Loading {urdf_filename}...")
model = mujoco.MjModel.from_xml_path(urdf_filename)

# 4. Save as native MuJoCo XML
mujoco.mj_saveLastXML(mjcf_filename, model)

print(f"Success! Native MuJoCo model saved to: {mjcf_filename}")