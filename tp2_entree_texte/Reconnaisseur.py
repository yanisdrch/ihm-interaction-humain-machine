import math
import numpy as np
from PyQt5.QtCore import QPoint
from fastdtw import fastdtw
from scipy.spatial.distance import euclidean

def interpolate(a: QPoint, b: QPoint, d: int) -> QPoint:
    ab = math.sqrt((a.x() - b.x())**2 + (a.y() - b.y())**2)
    ratio = d / ab
    x = ratio * b.x() + (1 - ratio) * a.x()
    y = ratio * b.y() + (1 - ratio) * a.y()
    return QPoint(int(x), int(y))

def resample(stroke: list, d: int) -> list:
    if not stroke:
        return []
    resampled = [stroke[0]]
    i = 1
    while i < len(stroke):
        if math.sqrt((resampled[-1].x() - stroke[i].x())**2 + (resampled[-1].y() - stroke[i].y())**2) > d:
            resampled.append(interpolate(resampled[-1], stroke[i], d))
        else:
            i += 1
    return resampled

"""
def dtw_distance(s: np.ndarray, t: np.ndarray) -> float:
    n, m = len(s), len(t)
    DTW = np.full((n+1, m+1), np.inf)
    DTW[0, 0] = 0

    for i in range(1, n+1):
        for j in range(1, m+1):
            cost = np.linalg.norm(s[i-1] - t[j-1])
            DTW[i, j] = cost + min(DTW[i-1, j], DTW[i, j-1], DTW[i-1, j-1])

    return DTW[n, m]
"""


def dtw_distance(s: list, t: list) -> float:
    # Convert lists of QPoint objects to numpy arrays
    s = np.array([[point.x(), point.y()] for point in s])
    t = np.array([[point.x(), point.y()] for point in t])
    distance, _ = fastdtw(s, t, dist=euclidean)
    return distance

def find_best_match(user_gesture: np.ndarray, dictionary: dict) -> str:
    best_word = None
    best_distance = np.inf

    for word, stroke in dictionary.items():
        distance = dtw_distance(user_gesture, stroke)
        if distance < best_distance:
            best_distance = distance
            best_word = word

    return best_word
