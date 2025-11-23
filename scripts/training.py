from ultralytics import YOLO

import subprocess
import pandas
import numpy
import cv2

model = YOLO("yolo11n-pose.pt")
