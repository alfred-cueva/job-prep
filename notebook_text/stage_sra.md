## Start here

The role is a senior ML robotics engineer on a dexterity team, so expect the coding question to be about learning dexterous behavior: imitation learning, RL, diffusion, or VLAs, in PyTorch, with robotics follow ups. Practice in this order:

| Area | Mocks |
|---|---|
| Imitation learning | **M1** debug a BC pipeline that fails on the robot, **M2** action chunk dataset, **M3** teacher to student distillation with DAgger |
| RL for manipulation | **M4** REINFORCE in PyTorch (Gaussian policy, padded episodes, baselines, gradient variance), **M5** PPO for reaching (tanh squashed Gaussian, GAE with truncation, clipped loss), **M6** RL with optimizer demos (residual policy, BC regularized PPO), **M7** one human video to an RL tracking task (track cleanup, tracking reward, randomization curriculum), **M3** privileged teacher |
| Diffusion | **M8** train and sample a small diffusion policy (schedule, eps network, DDPM and DDIM), **M9** steer sampling with differentiable contact and collision costs |
| VLAs | **M10** flow matching action head on a frozen backbone with LoRA, **M11** action tokens (binning, DCT compression) |
| Kinematics | **M12** spatial FK and full pose IK, batched |
| Contact rich control | **M13** LQR around a pushing plan with randomized smoothing, **M14** contact from F/T, **M15** pivoting statics, **M16** hand retargeting |
| Then | **M17** multimodal policy, **M18** to **M20** perception and grasping, **M21** to **M23** sensing, MPC, and evaluation |

## How to run this mock (45 minutes)

| Minutes | Part | What they listen for |
|---|---|---|
| 0 to 3 | Intros | A 30 second summary of what you build |
| 3 to 15 | Implementation experience: robot systems, then ML systems | Concrete numbers, what broke, what you changed |
| 15 to 42 | One coding problem below | Clarifying first, a plan out loud, working code, testing it, debugging calmly |
| 42 to 45 | Your questions | Interest in the team's actual problems |

The round is not LeetCode. Before you type, restate the problem, ask the clarifying questions in the docstring (they are graded), and say your plan in one sentence. While you code, say what you are checking. When a test fails, read the message out loud and reason from it. Treat the interviewer as a teammate: propose, ask, adjust. Use Python and PyTorch, which is what the team writes.

To practice: set a 27 minute timer, pick one problem, read only its Problem section, and say your clarifying questions before you open the rest. Afterwards, read the talk track in the solutions notebook and answer the "Say out loud" follow ups.

## Talk through questions: implementation experience

Have one project ready for each block, with numbers (rates, latencies, trial counts, success rates, dataset hours).

**Robot systems**
- Walk me through a robot system you built end to end: sensors, compute, control loop rates, and what broke first on hardware.
- How did you calibrate the cameras to the robot (hand eye), and how did you know it was good enough? What does a 5 mm calibration error do to a grasp? (M18)
- Your policy works in sim and fails on the robot. What do you check, in order?
- What rate does your policy run at, and what rate does the low level controller run at? How do you handle perception to action latency? (M21, M22)
- Position, impedance, or admittance control for a contact rich task: which and why? How did you tune stiffness and damping? (R4)
- What does force or tactile sensing give you that vision cannot? Describe a task where you used it. (M17, M21)
- How did you synchronize your sensor streams, and what went wrong with timestamps? (M21)

**ML systems**
- Where did your training data come from (teleop, VR, UMI, sim), how much, and how did you clean it? Which data quality checks caught real problems? (M1, M2)
- Describe your policy architecture: inputs, action representation, action chunks, and why. Diffusion vs flow vs autoregressive heads. (M2, E29)
- How do you know one policy is better than another? How many trials, what metric, what would make you not trust the result? (M23)
- How would you monitor a deployed model and detect distribution shift or sensor degradation?
- Training and serving: GPU count, data loading bottlenecks, mixed precision, and inference latency on the robot's compute (quantization, TensorRT, smaller heads).
- RL fine tuning of a pretrained policy: reward design, sim to real, safety on hardware. (M5)
- PPO vs SAC for robot learning; on policy with massively parallel sim vs off policy on hardware. (M5)
- Diffusion vs flow matching vs discrete action tokens for a policy head; how many denoising steps you can afford at your control rate. (M8, M11)
- How a VLA is put together: the VLM backbone, the action head, action chunking, what is frozen, and what data it needs. (M11)
- Joint space vs Cartesian action spaces, and where IK sits in a learned pipeline. (M12)

**Learning dexterity** (most likely focus)
- Walk me through how you would train an in hand reorientation policy: sim, privileged teacher, student with touch and proprioception, sim to real. (M3)
- Behavior cloning compounding error: why it happens and what fixes it (DAgger, action chunks, noise injection in data collection). (M1, M2, M3)
- ACT vs Diffusion Policy vs a VLA with a flow matching action expert: inputs, action representation, inference cost, data needs. (M8, M10)
- How would you fine tune a VLA for a new dexterous task with 200 demos? What do you freeze, and how do you avoid forgetting? (M10)
- Collecting dexterous demonstrations: gloves, VR teleop, retargeting human video, and what each gets wrong. (M16)
- Domain randomization for hands: which parameters (friction, mass, latency, joint damping), how wide, and how you know it was enough.
- Reward design for dexterous RL, and how you combine demonstrations with RL (demo augmented RL, residual RL, RL fine tuning of a BC policy).

**Real to sim to real: learning from human video** (likely if the team's current direction comes up)
- Why train in a physics simulator at all when you have human video? What does the sim give you that imitation from video does not? (M7)
- The classic sim to real loop needs an engineer to build the sim assets, the reward, and the randomization for every task. How would you automate that from one video of a person doing the task? (M7)
- The hand tracker and the object pose tracker are noisy. What breaks downstream, and how do you clean or down weight the reference? (M7)
- How do you turn a human demonstration into a reward? Object trajectory tracking vs hand pose tracking, and what the policy can exploit (reward hacking). (M7)
- Physics aware retargeting vs kinematic retargeting of fingertips: what fails when the robot hand is bigger, has fewer fingers, or the human hand penetrates the object in the tracked data? (M16, M7)
- Which physical parameters can you estimate from the video, and which do you randomize instead? (M7)
- How would you evaluate a policy learned from one video: on what objects and starts, and with how many trials? (M23)

**From optimization to learning** (the contact rich side of the team)
- How would you use a trajectory optimizer's plans to train an RL policy? Demo augmented RL, residual RL, reset to demo states. (M6)
- When is a residual policy on top of a base policy (scripted, optimized, or a pretrained diffusion policy) a good idea, and when does it fail? (M6)
- How would you make a pretrained diffusion policy respect a new obstacle or keep a contact without retraining? (M9)
- Why does LQR around a contact rich plan fail, and how does smoothing the contact dynamics help? (M13)
- Privileged training for sim to real with force and vision feedback: what the teacher sees, what the student sees. (M3)
- Estimating extrinsic contact (where the held object touches the world) from vision, touch, and force together, and handling a missing modality. (M17, M14)

**Dexterity specific**
- Analytic grasp planning vs learned grasping: when each wins. (M20)
- Why dexterous hands are hard: degrees of freedom, contact modeling, sensing, data collection.
- How would you fuse vision and touch, and what happens when one sensor drops out? (M17)
- How do you represent and learn orientations without discontinuities? (M19)
- Where does MPC fit relative to a learned policy and an impedance controller? (M22)

**Contact rich manipulation** (the dexterity team's core area; expect at least one of these)
- How would you plan a motion that makes and breaks contact (pivoting, pushing, regrasping)? Mode enumeration vs contact implicit optimization with complementarity constraints, and what makes each hard to solve.
- An open loop plan from trajectory optimization fails on hardware because the mass or friction was wrong. How do you close the loop? What would tactile or force feedback estimate? (M14)
- How does friction help stability, and how would you keep a plan feasible under uncertain friction or mass (robust or chance constrained planning)? (M15)
- Why can a linear feedback controller (LQR) around a contact rich plan fail, and what would you try instead?
- Optimization generated demonstrations vs teleop demonstrations for training a policy: what each gives you, and how you would combine optimization and RL.
- Estimating where a held tool touches the world from a wrist F/T sensor or tactile images. (M14)
- Learning dexterity from human video: the embodiment gap, retargeting, and what breaks when you only match fingertips. (M16)

## Questions to ask them
- What hardware does the dexterity team work with (hands, tactile sensors, arms), and how much is done in sim?
- How is teleop data collected and how much do you have? Who owns data quality?
- How do results move from the lab to Samsung product teams?
- What would a strong first six months look like in this role?

## Related problems elsewhere in the bank
Kinematics and IK: R1, R2, R8. RL: #20, #26, #28. PID and impedance: R3, R4. Augmentations and success checks: R5, R6. Diffusion: E28, E29. Attention and transformers: #25, #31.
