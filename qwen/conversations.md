# Qwen Model Attempts

This document contains links to Qwen model conversation attempts that failed to solve the problem correctly.

## Attempt 1: Greedy Approach
**Link**: [Qwen Conversation 1](https://chat.qwen.ai/share/attempt_01_balanced_modular_segments)
**Issue**: Uses a greedy approach that doesn't consider all possible subsequences. Fails on test cases where skipping elements is necessary for optimal solution.

## Attempt 2: DP Without Modulo Tracking
**Link**: [Qwen Conversation 2](https://chat.qwen.ai/share/attempt_02_balanced_modular_segments)
**Issue**: Uses DP but doesn't track the current segment's sum modulo m, making it impossible to verify if segments are valid. Fails on all test cases.

## Attempt 3: DP With Incorrect Transitions
**Link**: [Qwen Conversation 3](https://chat.qwen.ai/share/attempt_03_balanced_modular_segments)
**Issue**: Tracks modulo correctly but has bugs in transition logic - doesn't properly handle the case when j==k and r==0, and doesn't require exactly k segments. Fails on multiple test cases.

## Notes

All three attempts demonstrate common mistakes when solving this problem:
1. Greedy approaches don't work for subsequence selection problems
2. DP state must track both segment count AND current segment sum modulo m
3. Transition logic must carefully handle segment boundaries and completion conditions

