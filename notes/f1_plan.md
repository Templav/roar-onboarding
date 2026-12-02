# F1: Investigation Plan — MuJoCo and Isaac Sim Cross-Check

## Target Issue
Fei's MuJoCo pipeline runs end-to-end across random layouts (bump-and-turn driving, coverage scoring, and video) and is transitioning from hand-coded rooms to generated asset packs, while Hashim's Isaac Sim scene builder (`build_scene.py`) and physics checks run on `hotel_5x4m`. Fei's layouts have not yet been built and cross-checked in Isaac Sim.

## Investigation Steps
1. **Inspect Inputs & Conventions:** Compare a `hotel_5x4m` asset pack (`physics.json`, layout, and room/object meshes) with a MuJoCo layout definition, confirming units (`m`, `kg`, `s`), coordinate axes (`z`-up vs `y`-up), and object placement coordinates.
2. **Preview & Build in Isaac Sim:** Run `build_scene.py --plan` on `hotel_5x4m` to verify prim paths and object placements before running full scene construction with colliders, static/dynamic physics flags, and friction values.
3. **Compare Runs & Report to Poven:** Run a short driving/navigation check in both MuJoCo and Isaac Sim, log any geometric, contact, or collider differences, and review findings with Poven before automating a cross-check.
