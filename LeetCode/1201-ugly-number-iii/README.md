---
platform: LeetCode  # LeetCode | Baekjoon | Kattis | Codeforces | AtCoder | HackerRank | etc.
platform-problem-id: "1201"
title: "Ugly Number III"
url: "https://leetcode.com/problems/ugly-number-iii"
difficulty: Medium   # LeetCode: Easy | Medium | Hard | Baekjoon: Bronze | Silver | Gold | Platinum | Diamond
topics:
  - Math
  - Binary Search
  - Combinatorics
  - Number Theory
  - Least Common Multiple
  - Euclidean Algorithm
  - Greatest Common Divisor
  - Inclusion-Exclusion Principle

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

## [1201. Ugly Number III](https://leetcode.com/problems/ugly-number-iii)

Medium

An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.
 

#### Example 1:

> Input: n = 3, a = 2, b = 3, c = 5
> Output: 4
> Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.

#### Example 2:

> Input: n = 4, a = 2, b = 3, c = 4
> Output: 6
> Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.

#### Example 3:

> Input: n = 5, a = 2, b = 11, c = 13
> Output: 10
> Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
 

#### Constraints:

- 1 <= n, a, b, c <= 10<sup>9</sup>
- 1 <= a * b * c <= 10<sup>18</sup>
- It is guaranteed that the result will be in range [1, 2 * 10<sup>9</sup>].