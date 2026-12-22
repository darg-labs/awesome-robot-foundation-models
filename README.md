<p align="center"><img src="assets/banner.svg" alt="awesome-robot-foundation-models: Open models, datasets and code for general robot policies. Data points flow into a vision-language-action model node, which drives three robot arms." width="100%"></p>

# Awesome Robot Foundation Models

**A curated list of open models, datasets, benchmarks and training code for general-purpose robot policies.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Links](https://github.com/darg-labs/awesome-robot-foundation-models/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-robot-foundation-models/actions/workflows/links.yml)

[Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-robot-foundation-models/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot learning environments](https://github.com/darg-labs/awesome-robot-learning-environments) · [Robot safety](https://github.com/darg-labs/awesome-robot-safety) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Industrial AI](https://github.com/darg-labs/awesome-industrial-ai) · [Edge robot perception](https://github.com/darg-labs/awesome-edge-robot-perception) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

A **robot foundation model** is a policy trained on data from many robots, tasks and scenes, so that it can be adapted to a new robot or task with little extra data. Most current examples are **vision-language-action (VLA) models**: a vision-language model, pre-trained on web data, is extended to output robot actions. They sit alongside **diffusion and transformer policies** trained by imitation, and **world models** that predict how a scene will change and are used for planning, data generation or evaluation. All of them depend on **large robot datasets** in shared formats, and on **evaluation suites** that compare generalist policies on the same tasks. This list collects open projects in each of these areas, plus the code used to fine-tune and serve them and the papers behind them.

Model weights often carry a different licence from the code. Where weights are non-commercial, gated or under a custom licence, the entry says so; check the licence of each checkpoint before use.

Entries are ordered alphabetically within each section. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *(archived)* | The repository is read-only; it is kept as a reference work. |
| *non-commercial* | The code, weights or data may not be used commercially. Check the terms before use. |
| *code / weights* | The code and the model weights are under different licences; both are named. |
| *gated* | The download needs an account or acceptance of terms. |
| *no licence file* | The repository has no licence file, so reuse rights are unclear; ask the authors. |

## Contents

- [Vision-language-action models](#vision-language-action-models)
- [Diffusion and transformer policies](#diffusion-and-transformer-policies)
- [World models](#world-models)
- [Datasets](#datasets)
- [Data collection and dataset tooling](#data-collection-and-dataset-tooling)
- [Evaluation and benchmarks](#evaluation-and-benchmarks)
- [Training, fine-tuning and serving](#training-fine-tuning-and-serving)
- [Papers](#papers)
- [Related lists](#related-lists)

## Vision-language-action models

*Policies that map camera images and a language instruction to robot actions, usually built on a pre-trained vision-language model.*

- [Being-H](https://github.com/BeingBeyond/Being-H) - Family of VLA models pre-trained on large-scale human hand-motion video, including Being-H0, with training and deployment code.
- [CogACT](https://github.com/microsoft/CogACT) - VLA model that couples a vision-language backbone with a diffusion transformer action module, with weights trained on Open X-Embodiment data.
- [CrossFormer](https://github.com/rail-berkeley/crossformer) - Transformer policy trained on 900,000 trajectories from 20 embodiments, including arms, mobile robots, quadrupeds and drones, built on the Octo codebase.
- [DexVLA](https://github.com/juruobenruo/DexVLA) - Vision-language model with a plug-in diffusion action expert for cross-embodiment and dexterous manipulation (non-commercial licence).
- [FLOWER VLA](https://github.com/intuitive-robots/flower_vla_calvin) - Rectified-flow VLA policy of about one billion parameters, with code for fine-tuning on CALVIN and LIBERO.
- [GalaxeaVLA](https://github.com/OpenGalaxea/GalaxeaVLA) - Galaxea's G0 and G0.5 VLA models with training, real-robot deployment and RoboTwin evaluation code (non-commercial licence).
- [GigaBrain-0](https://github.com/open-gigaai/giga-brain-0) - VLA model trained on real robot data together with data generated by world models, released with code and weights under Apache-2.0.
- [GR-1](https://github.com/bytedance/GR-1) - GPT-style manipulation policy pre-trained on large-scale video prediction and fine-tuned on robot data, evaluated on CALVIN.
- [GR00T](https://github.com/NVIDIA/Isaac-GR00T) - NVIDIA's open foundation model for humanoid and other robots, with fine-tuning and deployment code (Apache-2.0 code; N1.7 weights under the NVIDIA Open Model License, N1.6 weights under a non-commercial licence).
- [HPT](https://github.com/liruiw/HPT) - Heterogeneous Pre-trained Transformers, which share a trunk across embodiments and use per-embodiment input stems and output heads.
- [InternVLA-M1](https://github.com/Sage-PhysicalAI/InternVLA-M1) - VLA framework that first learns spatial grounding and then uses it to guide action generation (MIT code; weights under CC BY-NC-SA 4.0).
- [LAPA](https://github.com/LatentActionPretraining/LAPA) - Latent Action Pretraining, which pre-trains a VLA on video without robot action labels by learning discrete latent actions.
- [LLaRA](https://github.com/LostXine/LLaRA) - Converts robot trajectories into conversation-style instruction data and fine-tunes a vision-language model on it as a policy.
- [Magma](https://github.com/microsoft/Magma) - Multimodal foundation model for agents, trained for both user-interface navigation and robot manipulation with set-of-mark and trace-of-mark supervision.
- [MolmoAct](https://github.com/allenai/molmoact) - Action reasoning model that predicts depth tokens and a visual trajectory before actions, with open weights, data and training code under Apache-2.0.
- [Octo](https://github.com/octo-models/octo) - Transformer policy with a diffusion action head, trained on 800,000 Open X-Embodiment trajectories, with JAX code for fine-tuning to new robots and observation types.
- [open-pi-zero](https://github.com/allenzren/open-pi-zero) - Independent re-implementation of the π0 flow-matching VLA architecture, with checkpoints trained on Open X-Embodiment subsets.
- [OpenHelix](https://github.com/OpenHelix-Team/OpenHelix) - Open dual-system VLA in which a multimodal language model handles high-level reasoning and a separate low-level policy produces actions.
- [openpi](https://github.com/Physical-Intelligence/openpi) - Physical Intelligence's π0, π0-FAST and π0.5 VLA models, with base and fine-tuned checkpoints, training code and a remote inference server (Apache-2.0 code; checkpoints build on PaliGemma).
- [OpenVLA](https://github.com/openvla/openvla) - 7-billion-parameter VLA built on the Prismatic vision-language model and trained on 970,000 Open X-Embodiment episodes, with fine-tuning and evaluation code and MIT-licensed weights.
- [pi-zero-pytorch](https://github.com/lucidrains/pi-zero-pytorch) - Unofficial PyTorch implementation of the π0 architecture.
- [RDT-1B](https://github.com/thu-ml/RoboticsDiffusionTransformer) - Robotics Diffusion Transformer, a 1.2-billion-parameter diffusion model for bimanual manipulation pre-trained on 46 datasets with a unified action space.
- [RDT2](https://github.com/thu-ml/RDT2) - Successor to RDT-1B trained on large-scale data from a redesigned UMI gripper, aimed at zero-shot deployment on unseen embodiments.
- [RoboFlamingo](https://github.com/RoboFlamingo/RoboFlamingo) - Adapts the OpenFlamingo vision-language model with a policy head for language-conditioned manipulation, trained and evaluated on CALVIN.
- [RynnVLA-001](https://github.com/alibaba-damo-academy/RynnVLA-001) - VLA model that is pre-trained on egocentric human manipulation video before being trained on robot data.
- [Seer](https://github.com/Sage-PhysicalAI/Seer) - Predictive inverse dynamics model that forecasts future visual states and infers actions from them, trained end to end.
- [SmolVLA](https://huggingface.co/lerobot/smolvla_base) - Compact VLA from Hugging Face trained on community LeRobot datasets, with Apache-2.0 weights and training code in LeRobot.
- [SpatialVLA](https://github.com/SpatialVLA/SpatialVLA) - VLA that adds 3D position encoding and adaptive spatial action grids, trained on 1.1 million real robot episodes (the README states MIT; there is no licence file).
- [TinyVLA](https://github.com/liyaxuanliyaxuan/TinyVLA) - Small VLA models that pair a compact vision-language backbone with a diffusion policy decoder for faster inference.
- [UniVLA](https://github.com/OpenDriveLab/UniVLA) - Learns task-centric latent actions from video to train a policy that transfers across embodiments.
- [villa-X](https://github.com/microsoft/villa-x) - VLA that learns latent actions grounded in robot state and predicts robot actions conditioned on them through joint diffusion.
- [VIMA](https://github.com/vimalabs/VIMA) - Transformer policy that takes multimodal prompts mixing text and images to specify manipulation tasks.
- [VLA-Adapter](https://github.com/OpenHelix-Team/VLA-Adapter) - Method for building small VLA models by bridging a 0.5-billion-parameter vision-language model to an action policy.
- [WALL-OSS](https://github.com/X-Square-Robot/wall-x) - X Square Robot's embodied foundation models WALL-OSS and Wall-OSS-0.5, with training, serving and evaluation code.
- [X-VLA](https://github.com/2toinf/X-VLA) - Cross-embodiment VLA that uses soft prompts per data source and a flow-matching transformer action model.

## Diffusion and transformer policies

*Imitation-learning policies that generate action sequences with diffusion or transformer models.*

- [3D Diffuser Actor](https://github.com/nickgkan/3d_diffuser_actor) - Diffusion policy that conditions on 3D scene features from multiple views, evaluated on RLBench and CALVIN.
- [3D Diffusion Policy](https://github.com/YanjieZe/3D-Diffusion-Policy) - Diffusion policy conditioned on compact point-cloud representations for visuomotor imitation learning.
- [ACT](https://github.com/tonyzhaozh/act) - Action Chunking with Transformers, the imitation-learning policy introduced with the ALOHA bimanual system, with simulated tasks.
- [act-plus-plus](https://github.com/MarkFzp/act-plus-plus) - Imitation-learning code for Mobile ALOHA, implementing ACT, Diffusion Policy and VINN with co-training on static data.
- [Diffusion Policy](https://github.com/real-stanford/diffusion_policy) - Visuomotor policy that generates action sequences by denoising diffusion, with simulated and real-robot training code.
- [DPPO](https://github.com/irom-princeton/dppo) - Diffusion Policy Policy Optimisation, which fine-tunes pre-trained diffusion policies with policy-gradient reinforcement learning.
- [MoDE](https://github.com/intuitive-robots/MoDE_Diffusion_Policy) - Diffusion transformer policy that uses a mixture of expert denoisers for multitask imitation learning.
- [PerAct](https://github.com/peract/peract) - Perceiver-Actor, a language-conditioned transformer that predicts next-best voxel actions for multitask manipulation.
- [Robotics Transformer (RT-1)](https://github.com/google-research/robotics_transformer) - Reference implementation of the RT-1 transformer policy for language-conditioned manipulation (archived).
- [RVT](https://github.com/NVlabs/RVT) - Robotic View Transformer and RVT-2, which render virtual views of a point cloud to predict 3D manipulation actions (non-commercial licence).
- [VQ-BeT](https://github.com/jayLEE0301/vq_bet_official) - Vector-Quantised Behaviour Transformer, which models multimodal continuous actions with hierarchical vector-quantised tokens.

## World models

*Models that predict future observations from actions, used to train, plan with or evaluate robot policies.*

- [1X World Model Challenge](https://github.com/1x-technologies/1xgpt) - Code, baselines and data for predicting future frames from humanoid robot video and actions.
- [AVDC](https://github.com/flow-diffusion/AVDC) - Learns to act from video without action labels by generating video plans and recovering actions through dense correspondences.
- [Cosmos](https://github.com/NVIDIA/cosmos) - Entry point for NVIDIA's Cosmos world foundation models, datasets and tools for robotics and autonomous driving.
- [Cosmos-Predict2.5](https://github.com/nvidia-cosmos/cosmos-predict2.5) - Video world foundation models that predict future frames from text, image or video, with post-training scripts for robot data (Apache-2.0 code; weights gated under the NVIDIA Open Model License).
- [Cosmos-Transfer2.5](https://github.com/nvidia-cosmos/cosmos-transfer2.5) - World model that generates video conditioned on depth, segmentation, edge and other control inputs, used for simulation-to-real augmentation (Apache-2.0 code; weights under the NVIDIA Open Model License).
- [Ctrl-World](https://github.com/Robert-gyj/Ctrl-World) - Action-conditioned world model trained on DROID that rolls out VLA policies in imagination to evaluate and improve them.
- [DIAMOND](https://github.com/eloialonso/diamond) - Reinforcement-learning agent trained inside a diffusion world model.
- [DINO-WM](https://github.com/gaoyuezhou/dino_wm) - World model that predicts in the patch-feature space of a pre-trained DINOv2 encoder and plans with it at test time.
- [DreamerV3](https://github.com/danijar/dreamerv3) - Model-based reinforcement-learning algorithm that learns a world model and trains an actor-critic in imagination across diverse domains.
- [DreamGen](https://github.com/NVIDIA/GR00T-Dreams) - Pipeline that fine-tunes video world models on robot data to generate synthetic trajectories for training policies.
- [Genie Envisioner](https://github.com/AgibotTech/Genie-Envisioner-V1) - Video world model platform for manipulation that combines a world model, an action decoder and a simulator (mostly CC BY-NC-SA 4.0).
- [IRASim](https://github.com/bytedance/IRASim) - Action-conditioned video generation model that simulates robot-object interaction from a given trajectory.
- [Newt](https://github.com/nicklashansen/newt) - Massively multitask world model for continuous control, trained across hundreds of tasks (the README states MIT; there is no licence file).
- [RynnVLA-002](https://github.com/alibaba-damo-academy/RynnVLA-002) - Model that unifies a VLA policy and a world model, formerly published as WorldVLA (the README states Apache-2.0; there is no licence file).
- [TD-MPC2](https://github.com/nicklashansen/tdmpc2) - Model-based reinforcement-learning algorithm that plans with a learned implicit world model, with multitask checkpoints for continuous control.
- [TesserAct](https://github.com/UMass-Embodied-AGI/TesserAct) - 4D world model that generates RGB, depth and normal video from an image and instruction to predict scenes and actions.
- [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) - Unitree's world-model-action architecture that predicts future video and actions for robot policy learning (CC BY-NC-SA 4.0).
- [V-JEPA 2](https://github.com/facebookresearch/vjepa2) - Self-supervised video model with an action-conditioned variant, V-JEPA 2-AC, used for zero-shot planning of robot manipulation.

## Datasets

*Large collections of robot and human demonstrations used to pre-train generalist policies.*

- [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World) - Large-scale real-world manipulation dataset from AgiBot robots, with the GO-1 policy built on it (CC BY-NC-SA 4.0).
- [BridgeData V2](https://rail-berkeley.github.io/bridgedata/) - About 60,000 teleoperated trajectories on a low-cost WidowX arm across many environments and skills, under CC BY 4.0.
- [DROID](https://droid-dataset.github.io/) - Distributed Robot Interaction Dataset of about 76,000 teleoperated Franka trajectories collected in many scenes and buildings.
- [EgoDex](https://github.com/apple-aiml-research/ml-egodex) - Large egocentric video dataset of dexterous human manipulation with tracked hand and finger poses (dataset under CC BY-NC-ND).
- [Galaxea Open-World Dataset](https://huggingface.co/datasets/OpenGalaxea/Galaxea-Open-World-Dataset) - More than 500 hours of real-world mobile manipulation data from a single dual-arm embodiment, in LeRobot format (gated; CC BY-NC-SA 4.0).
- [LeRobot datasets](https://huggingface.co/lerobot) - Robot datasets on the Hugging Face Hub in the LeRobot format, including ports of Open X-Embodiment, DROID and ALOHA data.
- [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) - Collection of robot datasets from many institutions in a shared RLDS format, with dataset listings, example notebooks and RT-1-X checkpoints.
- [RH20T](https://rh20t.github.io/) - Multimodal dataset of contact-rich manipulation paired with human demonstrations, including force-torque and audio (parts under non-commercial terms).
- [RoboMIND](https://x-humanoid-robomind.github.io/) - Dataset of 107,000 real-world demonstration trajectories across four embodiments and 479 tasks.

## Data collection and dataset tooling

*Teleoperation hardware, data generators and converters for recording and reformatting robot data.*

- [ALOHA](https://github.com/tonyzhaozh/aloha) - Hardware and software for a low-cost bimanual teleoperation system used to collect demonstrations.
- [any4lerobot](https://github.com/Tavish9/any4lerobot) - Utilities for converting other robot dataset formats, such as Open X-Embodiment and AgiBot World, to and from LeRobot.
- [dex-retargeting](https://github.com/dexsuite/dex-retargeting) - Optimisers that map human hand motion to robot hand joint commands for teleoperation and data collection.
- [DexMimicGen](https://github.com/NVlabs/dexmimicgen) - Generates large bimanual dexterous manipulation datasets in simulation from a small number of human demonstrations (non-commercial licence).
- [Dobb-E](https://github.com/notmahi/dobb-e) - Framework for household manipulation that includes a handheld data-collection tool, a pre-trained visual model and the Homes of New York dataset.
- [EnvLogger](https://github.com/google-deepmind/envlogger) - Wrapper that records agent-environment interactions as trajectories in the RLDS format.
- [GELLO](https://github.com/wuphilipp/gello_software) - Software for a low-cost teleoperation device that mirrors the kinematics of the robot arm being controlled.
- [LeRobot Dataset Visualizer](https://github.com/huggingface/lerobot-dataset-visualizer) - Web application for browsing robot datasets stored in the LeRobot format.
- [MimicGen](https://github.com/NVlabs/mimicgen) - Generates large simulated manipulation datasets by adapting a small set of human demonstrations to new scenes (non-commercial licence).
- [Mobile ALOHA](https://github.com/MarkFzp/mobile-aloha) - Hardware and teleoperation code for a wheeled bimanual robot used to collect whole-body demonstrations.
- [Open-TeleVision](https://github.com/OpenTeleVision/TeleVision) - Immersive teleoperation system that streams stereo video to a headset and maps the operator's arm and hand motion to a robot.
- [Rerun](https://github.com/rerun-io/rerun) - SDK and viewer for logging, visualising and querying multimodal robotics data such as images, point clouds and time series.
- [RLDS](https://github.com/google-research/rlds) - Reinforcement Learning Datasets, the episode format and tools on which Open X-Embodiment is built (archived).
- [rlds_dataset_builder](https://github.com/kpertsch/rlds_dataset_builder) - Template for converting custom robot data into the RLDS format used by Open X-Embodiment.
- [rlds_dataset_mod](https://github.com/kpertsch/rlds_dataset_mod) - Scripts that apply modifications such as resizing or filtering to RLDS and TFDS datasets.
- [TensorFlow Datasets](https://github.com/tensorflow/datasets) - Library of ready-to-use datasets, which hosts the Open X-Embodiment datasets in RLDS format.
- [Universal Manipulation Interface](https://github.com/real-stanford/universal_manipulation_interface) - Handheld gripper and processing pipeline for collecting manipulation demonstrations in the wild without a robot.

## Evaluation and benchmarks

*Simulated and real-robot suites for comparing generalist policies on shared tasks.*

- [BEHAVIOR-1K](https://github.com/StanfordVL/BEHAVIOR-1K) - Benchmark of 1,000 household activities in a physics simulator, used to evaluate embodied agents and mobile manipulation policies.
- [CALVIN](https://github.com/mees/calvin) - Benchmark for language-conditioned, long-horizon manipulation in which policies must chain instructions in a simulated tabletop environment.
- [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) - Benchmark of procedurally generated manipulation task suites for studying knowledge transfer and lifelong learning, widely used to fine-tune and compare VLAs.
- [ManiSkill](https://github.com/mani-skill/ManiSkill) - GPU-parallel robot simulator and benchmark for manipulation, with tasks and demonstrations for training and evaluating policies.
- [Meta-World](https://github.com/Farama-Foundation/Metaworld) - Set of 50 simulated manipulation tasks for benchmarking multitask and meta reinforcement learning.
- [RLBench](https://github.com/stepjam/RLBench) - Benchmark of 100 simulated manipulation tasks with demonstrations for imitation and reinforcement learning (non-commercial licence).
- [RoboArena](https://github.com/robo-arena/roboarena) - Distributed benchmark that evaluates generalist policies on real robots at several sites, with code for serving a policy and testing it in simulation before submission.
- [RoboCasa](https://github.com/robocasa/robocasa) - Large-scale simulation of household tasks in kitchen scenes for training and evaluating generalist robot policies.
- [robosuite](https://github.com/ARISE-Initiative/robosuite) - Modular MuJoCo-based simulation framework and benchmark for robot manipulation.
- [RoboTwin](https://github.com/RoboTwin-Platform/RoboTwin) - Bimanual manipulation benchmark and data generator with domain randomisation, used to evaluate VLA models.
- [SimplerEnv](https://github.com/simpler-env/SimplerEnv) - Simulated evaluation environments matched to real Google Robot and WidowX setups, used to reproduce real-world results of policies such as RT-1, Octo and OpenVLA.
- [VLABench](https://github.com/OpenMOSS/VLABench) - Benchmark of language-conditioned manipulation tasks that require world knowledge and reasoning, for evaluating VLAs and vision-language models.

## Training, fine-tuning and serving

*Code for adapting, reinforcing and running robot foundation models on new robots and hardware.*

- [Cosmos-RL](https://github.com/nvidia-cosmos/cosmos-rl) - Reinforcement-learning and post-training framework for physical-AI models, including the Cosmos models and VLA policies.
- [DeeR-VLA](https://github.com/yueyang130/DeeR-VLA) - Dynamic early-exit inference for language-model-based robot policies, reducing compute per action.
- [Dexbotic](https://github.com/dexmal/dexbotic) - Toolbox for training and deploying VLA models with shared data, model and experiment interfaces.
- [dora-rs](https://github.com/dora-rs/dora) - Dataflow middleware for robot applications that connects sensors, models and actuators as a graph of nodes.
- [DROID Policy Learning](https://github.com/droid-dataset/droid_policy_learning) - Code for training and evaluating diffusion policies on the DROID dataset, based on robomimic.
- [HIL-SERL](https://github.com/rail-berkeley/hil-serl) - Human-in-the-loop reinforcement learning for real-robot manipulation that combines demonstrations, corrections and online learning.
- [InternManip](https://github.com/Sage-PhysicalAI/InternManip) - Suite for training and evaluating manipulation policies that standardises dataset formats, model interfaces and evaluation protocols.
- [Jetson Containers](https://github.com/dusty-nv/jetson-containers) - Container builds for machine learning on NVIDIA Jetson, including packages for running VLA models such as OpenVLA on the device.
- [LeRobot](https://github.com/huggingface/lerobot) - PyTorch library for robot learning with a shared dataset format, implementations of ACT, Diffusion Policy, π0 and SmolVLA, and tools for real-robot recording and asynchronous inference.
- [MiniVLA](https://github.com/Stanford-ILIAD/openvla-mini) - Fork of OpenVLA that adds a smaller Qwen2.5 0.5B backbone, vector-quantised action chunking and multi-image input.
- [OpenVLA-OFT](https://github.com/moojink/openvla-oft) - Optimised fine-tuning recipe for OpenVLA using parallel decoding, action chunking and continuous actions with an L1 regression objective.
- [Prismatic VLMs](https://github.com/TRI-ML/prismatic-vlms) - Codebase for training visually conditioned language models, used as the base of OpenVLA.
- [Real-Time Chunking](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) - Simulated experiments for executing action-chunking flow policies in real time by inpainting the next chunk while the current one runs.
- [RL4VLA](https://github.com/gen-robot/RL4VLA) - Code for an empirical study of how reinforcement-learning fine-tuning affects the generalisation of VLA models.
- [RLinf](https://github.com/RLinf/RLinf) - Reinforcement-learning infrastructure for embodied and agentic models, with recipes for fine-tuning VLAs in simulation.
- [robomimic](https://github.com/ARISE-Initiative/robomimic) - Framework for learning from demonstration with implementations of behaviour cloning, Diffusion Policy and offline reinforcement learning, plus datasets.
- [RoboVLMs](https://github.com/Robot-VLAs/RoboVLMs) - Framework for building VLA models from different vision-language backbones and comparing design choices.
- [SERL](https://github.com/rail-berkeley/serl) - Software suite for sample-efficient reinforcement learning on real robots.
- [SimpleVLA-RL](https://github.com/PRIME-RL/SimpleVLA-RL) - Reinforcement-learning framework for training VLA models from task-outcome rewards.
- [starVLA](https://github.com/starVLA/starVLA) - Modular codebase for assembling, training and evaluating VLA models from interchangeable vision-language and action components.
- [VLA-RL](https://github.com/GuanxingLu/vlarl) - Single-file implementation of online reinforcement learning for OpenVLA-7B, built with Ray, vLLM and LoRA.

## Papers

*Papers behind the main methods, tools and benchmarks on this list.*

- [3D Diffusion Policy: Generalizable Visuomotor Policy Learning via Simple 3D Representations](https://arxiv.org/abs/2403.03954) - Paper describing diffusion policies conditioned on compact 3D point-cloud representations.
- [BridgeData V2: A Dataset for Robot Learning at Scale](https://arxiv.org/abs/2308.12952) - Paper describing the BridgeData V2 dataset and policies trained on it.
- [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) - Paper describing NVIDIA's video world foundation models, tokenisers and data pipeline for physical AI.
- [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137) - Paper introducing action generation by denoising diffusion for visuomotor policies.
- [DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) - Paper describing the DROID dataset and its collection platform.
- [Evaluating Real-World Robot Manipulation Policies in Simulation](https://arxiv.org/abs/2405.05941) - Paper describing SimplerEnv and how simulated results track real-robot performance.
- [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734) - Paper describing NVIDIA's dual-system VLA for humanoid robots.
- [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) - Paper introducing the ALOHA system and Action Chunking with Transformers.
- [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) - Paper describing UniSim, an action-conditioned video model used as a simulator for training policies.
- [Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) - Paper describing the Octo policy and its fine-tuning to new robots.
- [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) - Paper describing the pooled cross-institution dataset and the RT-1-X and RT-2-X models.
- [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) - Paper describing the OpenVLA model and its fine-tuning.
- [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) - Paper introducing a flow-matching VLA built on a pre-trained vision-language model.
- [RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) - Paper describing a transformer policy trained on a large set of real-robot demonstrations.
- [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) - Paper that introduced the term vision-language-action model by co-training a vision-language model on robot actions.

## Related lists

*Other curated lists that overlap with this one.*

- [Awesome Embodied VLA/VA/VLN](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln) - Papers on vision-language-action models, vision-language navigation and related embodied AI work.
- [Awesome Generalist Robots via Foundation Models](https://github.com/JeffreyYH/Awesome-Generalist-Robots-via-Foundation-Models) - Papers collected for a survey on general-purpose robots built with foundation models.
- [Awesome LLM Robotics](https://github.com/GT-RIPL/Awesome-LLM-Robotics) - Papers and code that use large language and multimodal models for robotics and reinforcement learning.
- [Awesome VLA Papers](https://github.com/Psi-Robot/Awesome-VLA-Papers) - Papers collected for a survey of vision-language-action models organised by action tokenisation.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Simulators, reinforcement-learning environments, path-finding solvers and benchmarks for warehouse and fulfilment robotics (maintained by the list authors).
- [Embodied-AI-Guide](https://github.com/TianxingChen/Embodied-AI-Guide) - Chinese-language guide to embodied AI topics, tools and learning resources.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. The only entry marked "(maintained by the list authors)" is the sibling list Awesome Warehouse Simulation, under Related lists. No Darg Labs software project meets this list's inclusion criteria at present, so none is listed. Entries by the list authors are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-robot-foundation-models/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-robot-foundation-models/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
