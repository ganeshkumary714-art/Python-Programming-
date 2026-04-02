import math
def euclidean_distance(x1, x2, y1, y2):
	return math.sqrt((x1 - y1)**2 + (x2 - y2)**2)
	
def statistical_distance(x1, x2, y1, y2):
	return abs(x1 - y1) + abs(x2 - y2)

points = [(3, 5), (4, 5.5), (2, 4), (6, 7), (8, 10), (2, 5), (5, 7.5)]
origin = (0, 0)

print("Comparative Study of Distance\n")
print(f"{'Point (x1,x2)' :<15} {'Euclidean Dist' :<20} {'Statistical Dist'}")
print("-" * 50)

for (x1, x2) in points:
	euc = euclidean_distance(x1, x2, origin[0], origin[1])
	stat = statistical_distance(x1, x2, origin[0], origin[1])
	print(f"({x1},{x2})".ljust(15), f"{euc:<20.4f}", f"{stat:.4f}")
