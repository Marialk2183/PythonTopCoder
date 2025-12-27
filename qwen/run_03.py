"""
Qwen Attempt 3: DP with modulo tracking but incorrect transition logic
This approach tracks modulo but has a bug in when to start new segments.
"""

def solve():
    n, k, m = map(int, input().split())
    a = list(map(int, input().split()))
    a = [x % m for x in a]
    
    # dp[j][r] = max length with j segments, current sum ≡ r
    INF = -10**9
    dp = [[INF] * m for _ in range(k + 1)]
    dp[0][0] = 0
    
    for i in range(n):
        new_dp = [[INF] * m for _ in range(k + 1)]
        
        for j in range(k + 1):
            for r in range(m):
                if dp[j][r] == INF:
                    continue
                
                # Skip
                new_dp[j][r] = max(new_dp[j][r], dp[j][r])
                
                # Add element
                if r == 0:
                    # BUG: Always starts new segment when r==0, even if j==k
                    # Should only start if j < k
                    new_r = a[i] % m
                    if new_r == 0:
                        new_dp[j + 1][0] = max(new_dp[j + 1][0], dp[j][0] + 1)
                    else:
                        new_dp[j + 1][new_r] = max(new_dp[j + 1][new_r], dp[j][0] + 1)
                else:
                    new_r = (r + a[i]) % m
                    if new_r == 0:
                        if j < k:
                            new_dp[j + 1][0] = max(new_dp[j + 1][0], dp[j][r] + 1)
                    else:
                        new_dp[j][new_r] = max(new_dp[j][new_r], dp[j][r] + 1)
        
        dp = new_dp
    
    # BUG: Doesn't check if we need exactly k segments
    result = 0
    for j in range(k + 1):
        result = max(result, dp[j][0])
    
    return result if result > 0 else 0

if __name__ == "__main__":
    print(solve())

