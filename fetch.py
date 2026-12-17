"""Download RoadData.AI free samples into ./data, once.

    python fetch.py --list
    python fetch.py interrupted-maneuvers

Catalog samples download with no sign-in. Samples hosted on Hugging Face as
gated datasets need a Hugging Face account: open the dataset page once, accept
the terms, then run `hf auth login` (or set HF_TOKEN).
"""
import argparse
import os
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

DATA = Path(os.environ.get("ROADDATA_DATA", Path(__file__).resolve().parent / "data"))
CATALOG = "https://catalog.roaddata.ai/"
S3 = "https://roaddata-sidewalks-open.s3.amazonaws.com/sidewalks-seen-from-the-street/"

# name: (kind, source, what it is)
SAMPLES = {
    "sidewalks-coco": ("s3", "sidewalks-seen-from-the-street", "Labeled sidewalk frames in COCO JSON (no sign-in)"),
    "interrupted-maneuvers": ("zip", "downloads/roaddata-interrupted-maneuvers-sample.zip", "Interrupted turns and runs, with motion and labels"),
    "continuous-drive": ("zip", "downloads/roaddata-continuous-driving-cudr_0016.zip", "A continuous drive with satellite position and inertial motion"),
    "scenario-starter": ("zip", "scenario-library/roaddata-scenario-starter.zip", "Real events as OpenSCENARIO scenarios on OpenDRIVE maps"),
    "pseudo-lidar": ("zip", "downloads/roaddata-pseudo-lidar-pcd.zip", "Pseudo-LiDAR point clouds estimated from camera video"),
    "body-motion": ("zip", "downloads/roaddata-body-motion-sample.zip", "Estimated body pose of people on the street"),
    "industrial": ("zip", "downloads/roaddata-industrial-intelligence-sample.zip", "People working beside heavy machines"),
    "sidewalk-tracks": ("hf", "roaddata-ai/sidewalk-video-from-the-street", "Sidewalk video with every road user tracked"),
    "h1-walks": ("hf", "roaddata-ai/h1-street-crossing-lerobot", "Humanoid crossing walks in LeRobot format"),
    "isaaclab-task": ("hf", "roaddata-ai/isaaclab-crossing-task", "An Isaac Lab crossing task built from a real crowd"),
    "ros2-bag": ("hf", "roaddata-ai/ros2-sample-delancey-essex", "A real drive as a ROS 2 bag (MCAP)"),
}

S3_FILES = (["README.md", "LICENSE.txt"]
            + [f"{s}/_annotations.coco.json" for s in ("train", "valid", "test")])


def _get(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "roaddata-samples"})
    with urllib.request.urlopen(req) as r, open(tmp, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0)
        done = 0
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if total and sys.stderr.isatty():
                print(f"\r  {dest.name}: {done * 100 // total}%", end="", file=sys.stderr)
    if total and sys.stderr.isatty():
        print(file=sys.stderr)
    tmp.replace(dest)


def _fetch_s3(target):
    import json
    for name in S3_FILES:
        if not (target / name).exists():
            _get(S3 + name, target / name)
    for split in ("train", "valid", "test"):
        coco = json.loads((target / split / "_annotations.coco.json").read_text())
        for img in coco["images"]:
            p = target / split / img["file_name"]
            if not p.exists():
                _get(f"{S3}{split}/{img['file_name']}", p)


def _fetch_zip(target, zip_name):
    archive = DATA / "_downloads" / Path(zip_name).name
    if not archive.exists():
        print(f"Downloading {CATALOG}{zip_name}")
        _get(CATALOG + zip_name, archive)
    tmp = target.with_name(target.name + ".unzipping")
    shutil.rmtree(tmp, ignore_errors=True)
    with zipfile.ZipFile(archive) as z:
        z.extractall(tmp)
    tmp.rename(target)


def _fetch_hf(target, repo_id):
    try:
        from huggingface_hub import snapshot_download
        from huggingface_hub.errors import GatedRepoError
    except ImportError:
        sys.exit("pip install huggingface_hub")
    try:
        snapshot_download(repo_id, repo_type="dataset", local_dir=target)
    except GatedRepoError:
        sys.exit(f"{repo_id} is a gated dataset. Open https://huggingface.co/datasets/{repo_id}, "
                 "accept the terms, run `hf auth login`, then try again.")


def fetch(name):
    """Make sure sample `name` is in DATA and return its folder."""
    if name not in SAMPLES:
        raise KeyError(f"unknown sample {name!r}; choose from {', '.join(SAMPLES)}")
    kind, source, _ = SAMPLES[name]
    target = DATA / name
    done = target / ".complete"
    if not done.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        if kind == "s3":
            target.mkdir(exist_ok=True)
            _fetch_s3(target)
        elif kind == "zip":
            shutil.rmtree(target, ignore_errors=True)
            _fetch_zip(target, source)
        else:
            _fetch_hf(target, source)
        done.write_text(source + "\n")
    return target


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="sample names (see --list)")
    ap.add_argument("--list", action="store_true", help="list the samples")
    a = ap.parse_args()
    if a.list or not a.names:
        for n, (kind, src, what) in SAMPLES.items():
            where = {"s3": "Amazon S3", "zip": "catalog.roaddata.ai", "hf": "Hugging Face"}[kind]
            print(f"{n:24s} {where:20s} {what}")
        return
    for n in a.names:
        print(n, "->", fetch(n))


if __name__ == "__main__":
    main()
