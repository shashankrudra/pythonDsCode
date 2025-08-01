

'''
Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level)3.
This problem is an excellent example of BFS application because:
It requires exploring all nodes at the current level before moving to the next level.
It maintains the order of nodes from left to right within each level.
It efficiently captures the level-wise structure of the tree.
BFS is particularly well-suited for this problem as it naturally explores the tree in a level-by-level manner, making it straightforward to group nodes by their levels.
'''


class BFSTreeTraversal:

    @staticmethod
    def solve(arr):
        return ""


if __name__ == "__main__":
    arr = [1,1,2,2,3,3,3,4,4,5,5,5,5,6]
          # i j
    newArr = BFSTreeTraversal.solve(arr)
    print(newArr)