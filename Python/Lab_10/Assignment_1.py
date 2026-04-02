import pandas as pd
points_P = [(3, 5), (4, 5.5), (2, 4), (6, 7), (8, 10), (2, 5), (5, 7.5)]
points_Q = [(0, 0)] * len(points_P)

# Canberra Distance
def canberra_distance(p, q):
    d1 = abs(p[0] - q[0]) / (abs(p[0]) + abs(q[0])) if (abs(p[0]) + abs(q[0])) != 0 else 0
    d2 = abs(p[1] - q[1]) / (abs(p[1]) + abs(q[1])) if (abs(p[1]) + abs(q[1])) != 0 else 0
    return d1 + d2

# Czekanowski Distance
def czekanowski_distance(p, q):
    numerator = abs(p[0] - q[0]) + abs(p[1] - q[1])
    denominator = (abs(p[0]) + abs(q[0])) + (abs(p[1]) + abs(q[1]))
    return numerator / denominator if denominator != 0 else 0

# Calculate results
results_2 = []
for p, q in zip(points_P, points_Q):
    results_2.append({
        "Point P": p,
        "Point Q": q,
        "Canberra": canberra_distance(p, q),
        "Czekanowski": czekanowski_distance(p, q)
    })

# Convert to DataFrame
df2 = pd.DataFrame(results_2)
print("Results for Image 2 (Canberra & Czekanowski Distance):")
print(df2)
