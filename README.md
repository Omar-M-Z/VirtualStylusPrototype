# ✏️ Virtual Stylus

[![Python Version](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org/)

A Python program that lets you turn any regular pen into a stylus using your webcam.

---
## How it works

1. The webcam is calibrated so it can be used for pose estimation. [More on camera calibration.](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html) These images should exist in the calibration_photos directory (I purposely left them out of the GitHub repository though).
2. Two square symbols called ArUco markers are used to track the position and rotation of the drawing pad and the stylus respectively.
3. When they're first estimated, the position and rotation of the ArUco markers are relative to the camera. To simplify all necessary operations, a linear transformation is applied to express the position of the stylus in the coordinate space of the drawing pad.
4. Wth the linear algebra from the previous step taking care of the heavy lifting, a point is finally drawn onto the screen if the stylus is close enough.
---

## Limitations/Potential Improvements
- The accuracy of the output varies on a few factors including the quality of the camera and lighting conditions of the video input among others. Performance is optimal under sufficiently bright, uniform lighting conditions with nothing obscuring the ArUco markers.
