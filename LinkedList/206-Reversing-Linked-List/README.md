# 206 Reversing Linked List

**Link:** [LeetCode](https://leetcode.com/problems/reverse-linked-list/description/)  
**Difficulty:** Easy/

## Approach
See Linked List is like this: A -> B -> C -> None.
So, if we just reverse the direction of arrows or simply, we just use two variables to swap the pointers, we can reverse the linked list. It becomes:  None <- A <- B <- C. 

---

**Time Complexity:** O(N)  
**Space Complexity:** O(1)

## Key Learning
Linked List pointers and how to set them and change according to needs.

## Mistakes
1. Tried to solve it using 2 pinters inplace but its taking time complexity to O(n^2).