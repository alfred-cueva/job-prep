# Verbal question bank

Answer out loud, in 60 to 90 seconds each. Silvia: write your own flashcards ("writing your own cards is half the learning") and run mock interviews with an LLM (prompt below). Nishanth's mix was about 50% coding, 15% ML system design, 15% conceptual, 10% research, 10% behavioral.

**General ML** (Nishanth, Yuan Meng): generative vs discriminative; bias and variance; detecting overfitting and underfitting from train and validation curves; L1 vs L2, early stopping, dropout; gradients of sigmoid, BCE, softmax, NLL, normalization layers; precision, recall, F1, ROC AUC; entropy, cross entropy, KL; vanishing and exploding gradients; weight initialization; feature and model selection.

**Optimization**: SGD, momentum, RMSProp, Adam, AdamW (decoupled weight decay), cosine schedules and warmup, mixed precision, gradient checkpointing.

**Transformers and LLMs** (Silvia, Alisa, Nishanth, Tesla, Nvidia): FLOPs of attention vs MLP per layer, params ≈ 12D², training ≈ 6ND; checkpoint size and Adam state for a 7B model; tensor vs pipeline parallel and what is communicated where; why scale by √d; O(T²d) cost and how flash attention changes memory but not FLOPs; KV cache memory math; positional encodings (sinusoidal, learned, RoPE, ALiBi) — Alisa was asked "what are different ways of encoding positional information?"; pre vs post norm; MoE routing; tokenization and BPE; scaling laws; "what is 5D parallelism?" (data, tensor, pipeline, sequence or context, expert); LLM to VLM; quantization.

**RL** (Nishanth, Silvia, Alisa): policy gradient vs value based; on vs off policy; write the Bellman backup; value vs policy iteration; advantages and baselines (why a baseline is unbiased); tabular and deep Q learning; the PPO objective and why clip; PPO vs GRPO (Alisa was asked this) and GRPO failure modes; DPO; RLHF.

**Generative models** (Silvia, Nishanth, Tesla): write the one step and closed form forward process; ε vs v prediction and which is well conditioned near pure noise; VAE ELBO and reparameterization; DDPM update; score functions; flow matching vs diffusion and when to use each; classifier free guidance; time embeddings; use in diffusion policy.

**Robot learning** (Nishanth, your list): how VLAs and world action models work (Physical Intelligence π0, NVIDIA GR00T with a VLM backbone and diffusion or flow action head); action chunking; diffusion policy vs flow matching vs autoregressive actions; behavior cloning vs RL; end to end vs modular; data collection (teleop, UMI, VR, real to sim); sensor tradeoffs (depth and IR vs stereo, wrist vs third person cameras).

**Controls and classical robotics** (your list, Nishanth): forward and inverse kinematics, 2D IK on paper, how 6 DOF IK works (analytic for spherical wrists, numerical with the Jacobian); joint, Cartesian, impedance, and admittance control; operational space control; what to tune in a real time IK controller (damping, gain, step limit, joint limits, rate); RRT and PRM; TAMP; SLAM.

**Simulation** (your list): basic MuJoCo/robosuite and Isaac Sim/Isaac Lab; defining a simple task (scene, observations, actions, reward, reset, success); a pick and place success check (problem R6); generating data for sim to real (domain randomization of dynamics, visuals, and cameras; scripted or RL experts; real to sim).

**Systems design** (your list, Nishanth, Tesla, Nvidia): draw the end to end robot learning system from collection to deployment and back; a pipeline for a million hours of human video, and how to show a QC rule helped the model; design a robot learning system on Franka or ALOHA: sensors, teleop, data format, training, evaluation; how you validate data collection (sync, calibration, replay checks, success labels); how you debug a trained policy that does not work (replay training data through the policy, check normalization and action spaces, overfit one episode, check latency and control rate, visualize attention or rollouts, compare sim and real observations). Clarify constraints first: latency, data volume, online vs offline, failure modes. Example prompt from Nishanth: a laundry folding system learning from demonstrations.

**Research and behavioral** (Alisa, Nishanth, Tesla, Nvidia): a deep dive on one paper (method, design choices, ablations, what you would change, how it scales); why you chose your projects and what you learned; where the field is going; 5, 10, and 20 minute versions of your talk, ending with how your work connects to the role; STAR (or STAR-L) stories mapped to common behavioral questions.

**Mock interview prompt** (Silvia's tip, paste into Claude):

> You are interviewing me for a [role] at [company]. This round is [ML coding / ML breadth / robotics system design]. I am an MS robotics student working on diffusion policies and RL fine tuning for humanoids. Ask one question at a time, wait for my answer, push on weak spots with follow ups, and at the end give blunt feedback and a score against a hire bar. Do not be flattering.