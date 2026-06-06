import cv2
import numpy as np
import requests


def extract_visual_symptoms(path):
    img = cv2.imread(path)
    if img is None:
        return []
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    symptoms = []
    brown = cv2.inRange(hsv, np.array([5, 50, 20]), np.array([30, 255, 200]))
    yellow = cv2.inRange(hsv, np.array([15, 100, 100]), np.array([35, 255, 255]))
    # Detect burned/dry edges: bright pixels concentrated near top/bottom border
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, _ = gray.shape
    border = gray[: h // 6, :].mean() + gray[-h // 6 :, :].mean()
    if brown.mean() > 2:
        symptoms.append("brown spots")
    if yellow.mean() > 2:
        symptoms.append("yellowing")
    if border > 200:
        symptoms.append("dry edges")
    return symptoms


def get_plant_info(name):
    try:
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{name}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.json().get("extract")
    except requests.RequestException:
        pass
    return "No information found."
