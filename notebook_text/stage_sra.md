## Start here

The role is a senior ML robotics engineer on a dexterity team, so expect the coding question to be about learning dexterous behavior: imitation learning, RL, diffusion, or VLAs, in PyTorch, with robotics follow ups. Practice in this order:

| Area | Mocks |
|---|---|
| Imitation learning | **M1** debug a BC pipeline that fails on the robot, **M2** action chunk dataset, **M17** teacher to student distillation with DAgger |
| Diffusion | **M13** train and sample a small diffusion policy (schedule, eps network, DDPM and DDIM) |
| RL | **M15** PPO for reaching (tanh squashed Gaussian, GAE with truncation, clipped loss), **M17** privileged teacher |
| VLAs | **M18** flow matching action head on a frozen backbone with LoRA, **M14** action tokens (binning, DCT compression) |
| Kinematics | **M16** spatial FK and full pose IK, batched |
| Then | **M3** multimodal policy, the contact rich set M10 to M12, and the rest |

## How to run this mock (45 minutes)

| Minutes | Part | What they listen for |
|---|---|---|
| 0 to 3 | Intros | A 30 second summary of what you build |
| 3 to 15 | Implementation experience: robot systems, then ML systems | Concrete numbers, what broke, what you changed |
| 15 to 42 | One coding problem below (M1 to M9) | Clarifying first, a plan out loud, working code, testing it, debugging calmly |
| 42 to 45 | Your questions | Interest in the team's actual problems |

The round is not LeetCode. Before you type, restate the problem, ask the clarifying questions in the docstring (they are graded), and say your plan in one sentence. While you code, say what you are checking. When a test fails, read the message out loud and reason from it. Treat the interviewer as a teammate: propose, ask, adjust. Use Python and PyTorch, which is what the team writes.

To practice: set a 27 minute timer, pick one problem, read only its Problem section, and say your clarifying questions before you open the rest. Afterwards, read the talk track in the solutions notebook and answer the "Say out loud" follow ups.

## Talk through questions: implementation experience

Have one project ready for each block, with numbers (rates, latencies, trial counts, success rates, dataset hours).

**Robot systems**
- Walk me through a robot system you built end to end: sensors, compute, control loop rates, and what broke first on hardware.
- How did you calibrate the cameras to the robot (hand eye), and how did you know it was good enough? What does a 5 mm calibration error do to a grasp? (M4)
- Your policy works in sim and fails on the robot. What do you check, in order?
- What rate does your policy run at, and what rate does the low level controller run at? How do you handle perception to action latency? (M7, M8)
- Position, impedance, or admittance control for a contact rich task: which and why? How did you tune stiffness and damping? (R4)
- What does force or tactile sensing give you that vision cannot? Describe a task where you used it. (M3, M7)
- How did you synchronize your sensor streams, and what went wrong with timestamps? (M7)

**ML systems**
- Where did your training data come from (teleop, VR, UMI, sim), how much, and how did you clean it? Which data quality checks caught real problems? (M1, M2)
- Describe your policy architecture: inputs, action representation, action chunks, and why. Diffusion vs flow vs autoregressive heads. (M2, E29)
- How do you know one policy is better than another? How many trials, what metric, what would make you not trust the result? (M9)
- How would you monitor a deployed model and detect distribution shift or sensor degradation?
- Training and serving: GPU count, data loading bottlenecks, mixed precision, and inference latency on the robot's compute (quantization, TensorRT, smaller heads).
- RL fine tuning of a pretrained policy: reward design, sim to real, safety on hardware. (M15)
- PPO vs SAC for robot learning; on policy with massively parallel sim vs off policy on hardware. (M15)
- Diffusion vs flow matching vs discrete action tokens for a policy head; how many denoising steps you can afford at your control rate. (M13, M14)
- How a VLA is put together: the VLM backbone, the action head, action chunking, what is frozen, and what data it needs. (M14)
- Joint space vs Cartesian action spaces, and where IK sits in a learned pipeline. (M16)

**Learning dexterity** (most likely focus)
- Walk me through how you would train an in hand reorientation policy: sim, privileged teacher, student with touch and proprioception, sim to real. (M17)
- Behavior cloning compounding error: why it happens and what fixes it (DAgger, action chunks, noise injection in data collection). (M1, M2, M17)
- ACT vs Diffusion Policy vs a VLA with a flow matching action expert: inputs, action representation, inference cost, data needs. (M13, M18)
- How would you fine tune a VLA for a new dexterous task with 200 demos? What do you freeze, and how do you avoid forgetting? (M18)
- Collecting dexterous demonstrations: gloves, VR teleop, retargeting human video, and what each gets wrong. (M12)
- Domain randomization for hands: which parameters (friction, mass, latency, joint damping), how wide, and how you know it was enough.
- Reward design for dexterous RL, and how you combine demonstrations with RL (demo augmented RL, residual RL, RL fine tuning of a BC policy).

**Dexterity specific**
- Analytic grasp planning vs learned grasping: when each wins. (M6)
- Why dexterous hands are hard: degrees of freedom, contact modeling, sensing, data collection.
- How would you fuse vision and touch, and what happens when one sensor drops out? (M3)
- How do you represent and learn orientations without discontinuities? (M5)
- Where does MPC fit relative to a learned policy and an impedance controller? (M8)

**Contact rich manipulation** (the dexterity team's core area; expect at least one of these)
- How would you plan a motion that makes and breaks contact (pivoting, pushing, regrasping)? Mode enumeration vs contact implicit optimization with complementarity constraints, and what makes each hard to solve.
- An open loop plan from trajectory optimization fails on hardware because the mass or friction was wrong. How do you close the loop? What would tactile or force feedback estimate? (M10)
- How does friction help stability, and how would you keep a plan feasible under uncertain friction or mass (robust or chance constrained planning)? (M11)
- Why can a linear feedback controller (LQR) around a contact rich plan fail, and what would you try instead?
- Optimization generated demonstrations vs teleop demonstrations for training a policy: what each gives you, and how you would combine optimization and RL.
- Estimating where a held tool touches the world from a wrist F/T sensor or tactile images. (M10)
- Learning dexterity from human video: the embodiment gap, retargeting, and what breaks when you only match fingertips. (M12)

## Questions to ask them
- What hardware does the dexterity team work with (hands, tactile sensors, arms), and how much is done in sim?
- How is teleop data collected and how much do you have? Who owns data quality?
- How do results move from the lab to Samsung product teams?
- What would a strong first six months look like in this role?

## Related problems elsewhere in the bank
Kinematics and IK: R1, R2, R8. RL: #20, #26, #28. PID and impedance: R3, R4. Augmentations and success checks: R5, R6. Diffusion: E28, E29. Attention and transformers: #25, #31.
