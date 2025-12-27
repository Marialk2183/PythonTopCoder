"""
Qwen Attempt 1: Greedy approach - fails because it doesn't consider all subsequences
This approach tries to greedily form segments but misses optimal solutions.
"""

def solve():
    n, k, m = map(int, input().split())
    a = list(map(int, input().split()))
    a = [x % m for x in a]
    
    # Greedy: try to form segments from left to right
    segments = []
    current_sum = 0
    current_segment = []
    
    for i in range(n):
        new_sum = (current_sum + a[i]) % m
        if new_sum == 0:
            # Complete current segment
            current_segment.append(i)
            segments.append(current_segment)
            current_segment = []
            current_sum = 0
            if len(segments) == k:
                # Count total elements
                return sum(len(seg) for seg in segments)
        else:
            current_segment.append(i)
            current_sum = new_sum
    
    # If we have exactly k segments
    if len(segments) == k:
        return sum(len(seg) for seg in segments)
    
    return 0

if __name__ == "__main__":
    print(solve())

