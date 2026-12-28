# SIT-UP: posture detection and intervention prototype

SIT-UP is a course-scale research prototype for monitoring sitting posture and
testing interventions. MediaPipe Pose runs on a front camera and a side camera,
scores neck and torso inclination, logs the signal, and, depending on the study
group, sends a phone vibration or sound (via Pushover) or raises a standing desk
(via an Arduino). It is not an active research thrust, not a paper project and
not a medical device. Kausar Patherya built the front- and side-camera detection
and logging pipelines, the streaming layer, the analysis scripts, and the
vibration and desk-actuation prototypes.

Project page: [kausarpatherya.com](https://kausarpatherya.com/projects/situp/index.html) ·
Write-up: [SIT-UP: posture and HRI](https://kausarpatherya.com/2024/12/09/situp-posture-hri/index.html) ·
Demo video: [YouTube](https://www.youtube.com/watch?v=W3mUOfoK-hg)

## Install

Verified with Python 3.11 on Linux. MediaPipe 0.10.15 supports Python 3.9 to 3.12.

```bash
git clone https://github.com/kpatherya/situp.git
cd situp
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Minimal run

`side/side-logging.py` reads `videos/kausar-posture-input.mp4` (a side-view
recording, not included), draws the pose overlay, and writes
`videos/kausar-posture-output.mp4` and `logs/kausar-posture-log.csv`:

```bash
mkdir -p videos
cp /path/to/side-view.mp4 videos/kausar-posture-input.mp4
python side/side-logging.py
```

Expected output: `Processing..`, then `Finished.` and
`Data saved to .../logs/kausar-posture-log.csv`, with one row per frame
(timestamp, neck and torso inclination, good/bad frame counts). This was run
on a short synthetic side-view clip; not tested on a real recording.

## Running the study scripts

These need hardware and were not tested in the reproducibility audit
(`--help` works for each).

| Script | Group | Needs |
| --- | --- | --- |
| `stream/dual-video-control-group.py` | control | front and side cameras |
| `stream/dual-video-passive-group.py` | passive | cameras, two Pushover devices (vibration and sound, order randomized) |
| `stream/dual-video-active-group.py` | active | cameras, Arduino desk controller on `COM3` (edit for your port) |
| `stream/dual-video-prev.py` | earlier version | cameras, Pushover |
| `front/front-detector.py` | front camera only | camera, MediaPipe model file |
| `vibrate/test_pyicloud.py` | Pushover test | Pushover |
| `vibrate/phone_vibrate.py` | iCloud experiment | Apple ID, app-specific password in the system keyring |

Camera indices are set with `-fc` and `-sc`; a phone can act as a camera
through DroidCam (`capture/video-capture-phone.py`).

Pushover credentials are read from environment variables:

```bash
export PUSHOVER_TOKEN=...          # dual-video-prev.py, test_pyicloud.py
export PUSHOVER_USER=...
export PUSHOVER_VIBRATE_TOKEN=...  # passive/control group, vibration device
export PUSHOVER_VIBRATE_USER=...
export PUSHOVER_DING_TOKEN=...     # passive/control group, sound device
export PUSHOVER_DING_USER=...
export ICLOUD_APPLE_ID=...         # phone_vibrate.py
```

`front/front-detector.py` loads `models/pose_landmarker_full.task` relative to
the working directory. Download the "Pose landmarker (Full)" model from the
[MediaPipe pose landmarker page](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker)
into `models/` and run the script from the repository root (not verified).

The desk controller firmware is `table_control/table_control/table_control.ino`
(115200 baud).

## Reproducing the analysis

The scripts in `analysis/` read per-participant logs from `logs/analysis/`,
which are not in the repository (see [DATA_POLICY.md](DATA_POLICY.md)), so
the figures in `analysis/viz/` cannot be regenerated from a clone. Most scripts
use paths relative to the repository root, so run them from there.
`logs/samples/anonymized_posture_sample.csv` shows a reduced log schema; it is
not the format the analysis scripts expect.

## Repository layout

```
front/          front-camera detection
side/           side-camera logging and overlay video
stream/         dual-camera study scripts (control, passive, active groups)
capture/        laptop and phone camera capture tests
vibrate/        Pushover and iCloud notification tests
table_control/  Arduino firmware for the standing desk
analysis/       statistics and plotting scripts; viz/ holds the study figures
logs/           anonymized sample log and schema notes
questionnaire/  study design and questionnaire templates
readings/       related papers
```

## Data and privacy

Only anonymized samples belong in this repository. Raw participant data and
identifiable responses stay private. See [DATA_POLICY.md](DATA_POLICY.md) and
[CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

See [CITATION.cff](CITATION.cff).

## License

MIT. See [LICENSE](LICENSE).
