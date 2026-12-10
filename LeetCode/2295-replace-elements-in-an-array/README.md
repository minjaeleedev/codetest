---
platform: LeetCode  # LeetCode | Baekjoon | Kattis | Codeforces | AtCoder | HackerRank | etc.
platform-problem-id: "2295"
title: "Replace Elements in an Array"
url: "https://leetcode.com/problems/replace-elements-in-an-array"
difficulty: Medium  # LeetCode: Easy | Medium | Hard | Baekjoon: Bronze | Silver | Gold | Platinum | Diamond
topics:
  - Array
  - Hash Table
  - Simulation

# Solution Tracking
status: Not Started  # Not Started | Attempted | Solved | Reviewed
date-attempted:
date-solved:
attempts:

# Personal Notes
rating:   # 1-10 difficulty rating (personal)
needs-review: false  # Set to true for problems that need review
tags: []  # Personal tags: interview-prep, tricky, favorite, etc.
notes: ""
similar-problems:
  - platform:
    id:

# Review Schedule (for spaced repetition)
next-review: null  # Auto-managed by review script
review-count: 0
last-reviewed: null
---

## [2295. Replace Elements in an Array](https://leetcode.com/problems/replace-elements-in-an-array)

Medium

You are given a 0-indexed array nums that consists of n distinct positive integers. 
Apply m operations to this array, where in the ith operation you replace the number operations[i][0] with operations[i][1].

It is guaranteed that in the ith operation:

- operations[i][0] exists in nums.
- operations[i][1] does not exist in nums.

Return the array obtained after applying all the operations.

 
#### Example 1:

> Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
> Output: [3,2,7,1]
> Explanation: We perform the following operations on nums:
> - Replace the number 1 with 3. nums becomes [3,2,4,6].
> - Replace the number 4 with 7. nums becomes [3,2,7,6].
> - Replace the number 6 with 1. nums becomes [3,2,7,1].
> We return the final array [3,2,7,1].

#### Example 2:

> Input: nums = [1,2], operations = [[1,3],[2,1],[3,2]]
> Output: [2,1]
> Explanation: We perform the following operations to nums:
> - Replace the number 1 with 3. nums becomes [3,2].
> - Replace the number 2 with 1. nums becomes [3,1].
> - Replace the number 3 with 2. nums becomes [2,1].
> We return the array [2,1].
 

#### Constraints:

- n == nums.length
- m == operations.length
- 1 <= n, m <= 10<sup>5</sup>
- All the values of nums are distinct.
- operations[i].length == 2
- 1 <= nums[i], operations[i][0], operations[i][1] <= 10<sup>6</sup>
- operations[i][0] will exist in nums when applying the ith operation.
- operations[i][1] will not exist in nums when applying the ith operation.