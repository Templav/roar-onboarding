# F1: Investigation Plan — MuJoCo and Isaac Sim Cross-Check

## Problem Statement
Fei's MuJoCo pipeline runs end-to-end across random layouts with bump-and-turn driving, coverage scoring, and video, and is moving from hand-coded rooms onto generated asset packs. Meanwhile, Hashim has an Isaac Sim scene builder (`build_scene.py`) and physics checks on `hotel_5x4m`, but Fei's layouts have not yet been built and cross-checked in Isaac Sim.

## Investigation Steps
1. **Align Scene & Asset Inputs:** Inspect a `hotel_5x4m` asset pack (`physics.json`, layout, and room/object meshes) alongside one of Fei's MuJoCo layout definitions to verify units (m, kg, s), coordinate conventions (`z`-up vs `y`-up), and object placement coordinates.
2. **Build Equivalent Layout in Isaac Sim:** Run `build_scene.py --plan` first to verify how each object and prim is placed, then construct the corresponding layout in Isaac Sim with proper colliders, rigid-body/static flags, and friction settings.
3. **Compare Behaviour & Metrics:** Run a short test trajectory/driving check in both MuJoCo and Isaac Sim, log any discrepancies (contact/sliding differences, collider mismatches, or missing assets), and review findings with Poven before automating cross-checks.
