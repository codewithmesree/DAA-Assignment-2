import math 

def euclid_dist(p1,p2):
    #calculate distance between two points using formula
    dist = math.sqrt(((p1[0]-p2[0])**2)-((p1[1]-p2[1])**2))
    print(f"    Distance between {p1} and {p2}: {dist:.4f}")
    return dist

def brute_force(pts):
    print(f"  BRUTE_FORCE called with {len(pts)} points: {pts}")
    min_dist = float('inf')  #infinity

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            distance = euclid_dist(points[i], points[j])
            min_dist = min(min_dist, distance)

    print(f"  BRUTE_FORCE result: {min_dist:.4f}\n")
    return min_dist

def check_strip(strip, min_dist):
    """Check distances between points in the strip"""
    print(f"  CHECK_STRIP called with {len(strip)} points and min_dist={min_dist:.4f}")
    print(f"  Strip points (sorted by y): {strip}")

    min_strip_dist = min_dist

    for i in range(len(strip)):
        j = i + 1
        while j < len(strip) and (strip[j][1] - strip[i][1]) < min_strip_dist:
            distance = euclid_dist(strip[i], strip[j])
            min_strip_dist = min(min_strip_dist, distance)
            j += 1

    print(f"  CHECK_STRIP result: {min_strip_dist:.4f}\n")
    return min_strip_dist

def closest_pair(points_sorted_by_x, depth=0):
    """Find the closest pair of points using divide and conquer"""
    indent = "  " * depth
    n = len(points_sorted_by_x)

    print(f"{indent}CLOSEST_PAIR called with {n} points: {points_sorted_by_x}")

    # Base case: brute force for small arrays
    if n <= 3:
        return brute_force(points_sorted_by_x)

    # Step 1: Divide based on median
    mid = n // 2
    midpoint = points_sorted_by_x[mid]
    left_half = points_sorted_by_x[:mid]
    right_half = points_sorted_by_x[mid:]

    print(f"{indent}Dividing at index {mid}, midpoint: {midpoint}")
    print(f"{indent}Left half: {left_half}")
    print(f"{indent}Right half: {right_half}\n")

    # Step 2: Recursively find closest pairs in each half
    print(f"{indent}Processing LEFT half:")
    left_min_dist = closest_pair(left_half, depth + 1)

    print(f"{indent}Processing RIGHT half:")
    right_min_dist = closest_pair(right_half, depth + 1)

    # Step 3: Find minimum distance from the two halves
    min_dist = min(left_min_dist, right_min_dist)
    print(f"{indent}Min distance from halves: {min_dist:.4f} (left={left_min_dist:.4f}, right={right_min_dist:.4f})\n")

    # Step 4: Check points near the dividing line - Create a strip
    strip = []
    for point in points_sorted_by_x:
        if abs(point[0] - midpoint[0]) < min_dist:
            strip.append(point)

    print(f"{indent}Strip contains {len(strip)} points within {min_dist:.4f} of x={midpoint[0]}")

    # Sort strip by y-coordinate
    strip.sort(key=lambda p: p[1])

    # Check distances between points in strip
    strip_min_dist = check_strip(strip, min_dist)

    # Step 5: Combine - return overall minimum
    result = min(min_dist, strip_min_dist)
    print(f"{indent}CLOSEST_PAIR returning: {result:.4f}\n")
    return result

# Main execution
if __name__ == "__main__":
    # Input points: (1,10), (1,10), (4,1), (4,10), (2,5), (3,5)
   # points = [(1, 1), (1, 10), (4, 1), (4, 10), (2, 5), (3, 5)]  #-- Example in PDF

    points = [(2,3), (12,30), (40,50), (5,1), (12,10), (3, 4)] # -- Example Solved in Class Notes

    print("="*70)
    print("CLOSEST PAIR ALGORITHM")
    print("="*70)
    print(f"Input points: {points}\n")

    # Sort points by x-coordinate
    points_sorted = sorted(points, key=lambda p: p[0])
    print(f"Points sorted by x-coordinate: {points_sorted}\n")
    print("="*70)
    print("Starting algorithm...\n")

    # Find closest pair
    min_distance = closest_pair(points_sorted)

    print("="*70)
    print(f"FINAL RESULT: Minimum distance = {min_distance:.4f}")
    print("="*70)