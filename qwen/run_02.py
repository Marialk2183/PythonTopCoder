"""
Qwen Attempt 2: DP but wrong state definition - tracks segments incorrectly
This approach uses DP but has a bug in handling segment completion.
"""

def solve():
    n, k, m = map(int, input().split())
    a = list(map(int, input().split()))
    a = [x % m for x in a]
    
    # dp[i][j] = max length using first i elements with j segments
    # BUG: Doesn't track current segment sum, so can't ensure segments are valid
    INF = -10**9
    dp = [[INF] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    
    for i in range(1, n + 1):
        for j in range(k + 1):
            # Skip element i
            dp[i][j] = max(dp[i][j], dp[i-1][j])
            
            # Try to add element i
            # BUG: We don't know if adding this element completes a segment
            # because we don't track the current segment sum
            if j > 0:
                # Assume we can always add if j > 0 (WRONG!)
                dp[i][j] = max(dp[i][j], dp[i-1][j] + 1)
            elif j == 0:
                # Starting first segment
                if a[i-1] % m == 0:
                    dp[i][1] = max(dp[i][1], dp[i-1][0] + 1)
                else:
                    dp[i][0] = max(dp[i][0], dp[i-1][0] + 1)
    
    return dp[n][k] if dp[n][k] != INF else 0

if __name__ == "__main__":
    print(solve())

