"""
Optimal solution for Balanced Modular Segments
Time Complexity: O(n * k * m)
Space Complexity: O(k * m)
"""

def solve():
    n, k, m = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Normalize array values to their modulo m equivalents (handles negative numbers)
    a = [x % m for x in a]
    
    # dp[j][r] = maximum length using processed elements,
    # j complete segments, current segment sum ≡ r (mod m)
    INF = -10**9
    dp = [[INF] * m for _ in range(k + 1)]
    dp[0][0] = 0  # Base: 0 segments, sum 0, length 0
    
    # Process each element
    for i in range(n):
        new_dp = [[INF] * m for _ in range(k + 1)]
        
        for j in range(k + 1):
            for r in range(m):
                if dp[j][r] == INF:
                    continue
                
                # Option 1: Skip current element
                new_dp[j][r] = max(new_dp[j][r], dp[j][r])
                
                # Option 2: Add current element to subsequence
                if r == 0:
                    # We've completed j segments, ready for next
                    if j < k:
                        # Can start a new segment
                        new_r = a[i] % m
                        if new_r == 0:
                            # New segment completes immediately, so we now have j+1 complete segments
                            new_dp[j + 1][0] = max(new_dp[j + 1][0], dp[j][0] + 1)
                            # Also can extend previous segment if element is 0 mod m
                            new_dp[j][0] = max(new_dp[j][0], dp[j][0] + 1)
                        else:
                            # New segment in progress (still j complete segments)
                            new_dp[j][new_r] = max(new_dp[j][new_r], dp[j][0] + 1)
                    elif j == k:
                        # We've completed all k segments
                        # Can still add if element is 0 mod m (extends last segment, sum stays 0)
                        if a[i] % m == 0:
                            new_dp[k][0] = max(new_dp[k][0], dp[k][0] + 1)
                else:
                    # We're in the middle of a segment
                    new_r = (r + a[i]) % m
                    if new_r == 0:
                        # Adding this element completes the segment
                        if j < k:
                            new_dp[j + 1][0] = max(new_dp[j + 1][0], dp[j][r] + 1)
                        # If j == k, we can't complete another segment
                    else:
                        # Continue current segment (works even if j == k, as long as we don't complete)
                        new_dp[j][new_r] = max(new_dp[j][new_r], dp[j][r] + 1)
        
        dp = new_dp
    
    # Answer: exactly k segments, last segment complete (r == 0)
    result = dp[k][0]
    return result if result != INF else 0

if __name__ == "__main__":
    print(solve())
