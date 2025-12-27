# Problem: Balanced Modular Segments

## Problem Statement

You are given an array `a` of `n` integers and two integers `k` and `m`.

A subsequence of the array is a sequence that can be derived by deleting some (possibly zero) elements without changing the order of the remaining elements.

Your task is to find the **maximum length** of a subsequence that can be partitioned into exactly `k` non-empty contiguous segments such that the sum of elements in each segment is divisible by `m`.

## Input Format

The first line contains three integers `n`, `k`, and `m` (1 ≤ n ≤ 500, 1 ≤ k ≤ 50, 1 ≤ m ≤ 100).

The second line contains `n` integers `a₁, a₂, ..., aₙ` (-10⁹ ≤ aᵢ ≤ 10⁹).

## Output Format

Output a single integer: the maximum length of a subsequence that can be partitioned into exactly `k` segments, each with sum divisible by `m`. If no such subsequence exists, output `0`.

## Constraints

- 1 ≤ n ≤ 500
- 1 ≤ k ≤ 50
- 1 ≤ m ≤ 100
- -10⁹ ≤ aᵢ ≤ 10⁹

## Sample Input 1

```
5 2 3
1 2 3 4 5
```

## Sample Output 1

```
5
```

**Explanation**: The entire array `[1, 2, 3, 4, 5]` can be partitioned as:
- Segment 1: `[1, 2, 3]` with sum = 6 ≡ 0 (mod 3) ✓
- Segment 2: `[4, 5]` with sum = 9 ≡ 0 (mod 3) ✓

## Sample Input 2

```
4 2 3
1 2 1 2
```

## Sample Output 2

```
4
```

**Explanation**: The entire array `[1, 2, 1, 2]` can be partitioned as:
- Segment 1: `[1, 2]` with sum = 3 ≡ 0 (mod 3) ✓
- Segment 2: `[1, 2]` with sum = 3 ≡ 0 (mod 3) ✓

## Sample Input 3

```
3 3 2
1 1 1
```

## Sample Output 3

```
0
```

**Explanation**: We need 3 segments, and the array has exactly 3 elements. To partition into 3 segments, each segment must contain exactly 1 element. However, each element is 1 (odd), and a single odd number is never divisible by 2. Therefore, no valid subsequence exists.

## Sample Input 4

```
6 2 5
2 3 4 1 6 5
```

## Sample Output 4

```
5
```

**Explanation**: The subsequence `[2, 3, 4, 1, 6]` (length 5) can be partitioned as:
- Segment 1: `[2, 3]` with sum = 5 ≡ 0 (mod 5) ✓
- Segment 2: `[4, 1, 6]` with sum = 11, NOT divisible by 5

Wait, let me recalculate. Actually: `[2, 3, 4, 1, 5]`:
- Segment 1: `[2, 3]` with sum = 5 ≡ 0 (mod 5) ✓
- Segment 2: `[4, 1, 5]` with sum = 10 ≡ 0 (mod 5) ✓

So the answer is 5.

## Notes

- The subsequence must preserve the original order of elements.
- Segments must be contiguous within the subsequence (no gaps between elements in a segment).
- Each segment must be non-empty.
- Exactly `k` segments are required (not more, not less).
