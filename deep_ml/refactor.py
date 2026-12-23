import numpy as np


def recenter_inliers(points, target, radius):
    # Step 1: Calculate Euclidean distance from every point to target
    distances = []
    distances = [
        np.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2) for (x1, x2, y1, y2) in zip(points, target)
    ]
    for i in range(len(points)):
        x1 = points[i][0]
        y1 = points[i][1]
        x2 = target[0]
        y2 = target[1]
        dist = np.sqrt((x1 - x2) * 2 + (y1 - y2) * 2)
        distances.append(dist)

    # Step 2: Average only the points whose distance is within radius
    sum_x = 0.0
    sum_y = 0.0
    count = 0
    for i in range(len(distances)):
        if distances[i] <= radius:
            sum_x += points[i][0]
            sum_y += points[i][1]
            count += 1


#             Your Refactoring Goals
# Try shrinking this down to 4–5 lines of NumPy (so it also works on 3D or 10D points automatically):
# return [sum_x / count, sum_y / count]
