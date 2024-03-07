import csv
import itertools
import random
import os
import math

target_sizes = [6, 12, 18]
target_counts = [30, 60, 90]
techniques = ['Rope', 'Bubble', 'Normal']

combinations = list(itertools.product(techniques, target_sizes, target_counts))

file_counts = {technique: 0 for technique in techniques}

def circles_overlap(c1, c2):
    x1, y1, r1 = c1
    x2, y2, r2 = c2
    distance = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return distance < r1 + r2

for technique, size, count in combinations:
    targets = []
    for _ in range(count):
        while True:
            new_target = (random.randint(size, 1024 - size), random.randint(size, 800 - size), size)
            if not any(circles_overlap(new_target, existing_target) for existing_target in targets):
                targets.append(new_target)
                break
    
    os.makedirs(technique, exist_ok=True)
    
    with open(os.path.join(technique, f'targets_{file_counts[technique]}.csv'), 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(targets)
    
    random_targets = random.sample(targets, min(15, len(targets)))
    with open(os.path.join(technique, f'to_select_targets_{file_counts[technique]}.csv'), 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(random_targets)
    
    file_counts[technique] += 1