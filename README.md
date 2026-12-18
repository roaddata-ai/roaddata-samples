# RoadData.AI samples

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25334369.svg)](https://doi.org/10.5281/zenodo.25334369)

Notebooks that download free samples of [RoadData.AI](https://catalog.roaddata.ai/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) real-world street data and read them with plain Python: dashcam video from vehicles driving US streets, with the vehicle's satellite position (GPS, Global Positioning System) and inertial motion (IMU, inertial measurement unit) on the video's clock, and what we build from it for autonomous vehicles, robots and world models. Faces and license plates are blurred.

## Quickstart (no sign-in)

```bash
git clone https://github.com/roaddata-ai/roaddata-samples
cd roaddata-samples
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python examples/sidewalks_coco_quickstart.py
```

It downloads labeled sidewalk frames (COCO JSON, train, validation and test splits) from a public Amazon S3 bucket, counts the boxes per class and draws them on one frame per split in `out/`.

## Notebooks

Each notebook downloads the sample it needs into `data/` the first time it runs (`fetch.py` does this; `python fetch.py --list` shows every sample). Open them with `jupyter lab notebooks/`, read them here on GitHub with their outputs, or run one in Google Colab with its **Open in Colab** button: the first cell fetches this repository's helper script, so nothing needs installing.

| Notebook | What it shows | Data | Area | Run |
|---|---|---|---|---|
| [Sidewalk tracks: people, bikes, strollers](notebooks/sidewalk-tracks-people-bikes-strollers.ipynb) | Tracked people, bicycles, strollers, wheelchairs and work-zone objects on city sidewalks seen from the street | [Hugging Face](https://huggingface.co/datasets/roaddata-ai/sidewalk-video-from-the-street) · [catalog](https://catalog.roaddata.ai/sidewalks/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Environment Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/sidewalk-tracks-people-bikes-strollers.ipynb) |
| [Interrupted maneuvers: motion and labels](notebooks/interrupted-maneuvers-motion-and-labels.ipynb) | Turns and runs that stop partway, with the vehicle's motion and the labels | [catalog download](https://catalog.roaddata.ai/long-tail-events/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Vehicle Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/interrupted-maneuvers-motion-and-labels.ipynb) |
| [Line up GPS and IMU with dashcam video](notebooks/line-up-gps-and-imu-with-dashcam-video.ipynb) | Satellite position and inertial motion matched to video frames on a continuous drive | [catalog download](https://catalog.roaddata.ai/continuous-driving/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Vehicle Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/line-up-gps-and-imu-with-dashcam-video.ipynb) |
| [Read real-world OpenSCENARIO scenarios](notebooks/read-real-world-openscenario-scenarios.ipynb) | Real events as OpenSCENARIO files on OpenDRIVE maps, read with the standard library | [catalog download](https://catalog.roaddata.ai/scenario-library/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Vehicle Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/read-real-world-openscenario-scenarios.ipynb) |
| [Pseudo-LiDAR point clouds on dashcam video](notebooks/pseudo-lidar-point-clouds-on-dashcam-video.ipynb) | Pseudo-LiDAR (light detection and ranging) point clouds estimated from the camera, projected back onto the video | [catalog download](https://catalog.roaddata.ai/pseudo-lidar/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Spatial Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/pseudo-lidar-point-clouds-on-dashcam-video.ipynb) |
| [Body pose and people near heavy machines](notebooks/body-pose-and-people-near-heavy-machines.ipynb) | Estimated body pose on the street, and how close people work to heavy equipment | [catalog download](https://catalog.roaddata.ai/body-motion/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) · [catalog download](https://catalog.roaddata.ai/industrial-intelligence/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Human Activity Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/body-pose-and-people-near-heavy-machines.ipynb) |
| [Read a ROS 2 bag without ROS](notebooks/read-a-ros-2-bag-without-ros.ipynb) | A real drive as a ROS 2 (Robot Operating System 2) bag in MCAP, decoded with no ROS install | [Hugging Face](https://huggingface.co/datasets/roaddata-ai/ros2-sample-delancey-essex) · [catalog](https://catalog.roaddata.ai/sample-lab/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples#steps-ros2) | Robot Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/read-a-ros-2-bag-without-ros.ipynb) |
| [Load humanoid walks without LeRobot](notebooks/load-h1-humanoid-walks-without-lerobot.ipynb) | Simulated Unitree H1 walks across a real crossing, read straight from the LeRobot files | [Hugging Face](https://huggingface.co/datasets/roaddata-ai/h1-street-crossing-lerobot) · [catalog](https://catalog.roaddata.ai/datasets/h1-street-crossing-lerobot/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) | Robot Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/load-h1-humanoid-walks-without-lerobot.ipynb) |
| [Inspect an Isaac Lab crossing task](notebooks/inspect-an-isaac-lab-crossing-task.ipynb) | A humanoid reinforcement-learning task built from a real crossing and its recorded crowd, checked without a GPU (graphics processing unit) | [Hugging Face](https://huggingface.co/datasets/roaddata-ai/isaaclab-crossing-task) · [catalog](https://catalog.roaddata.ai/sample-lab/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples#steps-isaaclab) | Robot Intelligence | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/roaddata-ai/roaddata-samples/blob/main/notebooks/inspect-an-isaac-lab-crossing-task.ipynb) |

**Hugging Face samples:** most are gated datasets. Open the dataset page once while signed in to Hugging Face, accept the terms, then run `hf auth login` (or set `HF_TOKEN`) before running the notebook. On Colab, add your Hugging Face token as a secret named `HF_TOKEN` (key icon in the left bar). The humanoid walks need no sign-in.

The notebooks need only NumPy, pandas, Matplotlib, OpenCV and pyarrow; the Isaac Lab notebook also uses PyTorch (CPU) and `usd-core`. Every notebook here was run end to end from a fresh environment before it was published.

## More

- Packages for CARLA, NVIDIA Isaac Sim, Isaac Lab, GR00T, Cosmos-Reason and ROS 2: [roaddata-integrations](https://github.com/roaddata-ai/roaddata-integrations)
- Full collections, other cities and commercial licenses: [catalog.roaddata.ai](https://catalog.roaddata.ai/?utm_source=github&utm_medium=repo&utm_campaign=roaddata-samples) · [contact us](https://roaddata.ai/contact/?topic=github)

## Cite

Archived on Zenodo: [doi.org/10.5281/zenodo.25334369](https://doi.org/10.5281/zenodo.25334369) (all versions). GitHub's "Cite this repository" button gives the citation from [CITATION.cff](CITATION.cff).

## License

The code in this repository is under the [MIT License](LICENSE). The sample data is not part of the repository: each sample comes with its own license file, which applies when you download it (the sidewalk frames are under CC BY 4.0, Creative Commons Attribution 4.0).
