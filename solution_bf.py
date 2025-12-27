"""
Brute force solution for testing
"""

def solve_bf():
    n, k, m = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Try all subsequences
    from itertools import combinations
    
    best = 0
    
    # Try all possible subsequences (by selecting indices)
    for length in range(k, n + 1):
        for indices in combinations(range(n), length):
            # Try all ways to partition this subsequence into k segments
            subseq = [a[i] for i in indices]
            
            # Try all partition points
            from itertools import combinations as comb
            if length < k:
                continue
            
            # We need k-1 partition points between the k segments
            # Partition points are between indices 0 and length-1
            for part_points in comb(range(1, length), k - 1):
                part_points = [0] + sorted(part_points) + [length]
                valid = True
                for i in range(k):
                    seg = subseq[part_points[i]:part_points[i+1]]
                    if sum(seg) % m != 0:
                        valid = False
                        break
                if valid:
                    best = max(best, length)
    
    return best

if __name__ == "__main__":
    print(solve_bf())

