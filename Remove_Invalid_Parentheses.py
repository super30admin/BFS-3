# Time Complexity : Exponential
# Space Complexity :
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this :

# Your code here along with comments explaining your approach
# Using BFS Approach. If we have a valid string then append it to res and make the flag true because we dont need to go further if we find a valid string.
# We will check for validity using isValid function
# If the flag is false and currString is not valid then iterate over the currString to find a valid string and for the child get every combination using substring and check if it is already in set
# If not add it to set and append it to queue

from collections import deque
class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        result = []
        queue = deque()
        visited = set()
        queue.append(s)
        visited.add(s)
        flag = False
        while queue:
            currString = queue.popleft()
            if self.isValid(currString):
                result.append(currString)
                flag = True
            if not flag:
                for j in range(len(currString)):
                    if currString[j] in "()":
                        baby = currString[0:j] + currString[j+1:]
                        if baby not in visited:
                            visited.add(baby)
                            queue.append(baby)
        return result

    def isValid(self, s):
        count = 0
        for i in range(len(s)):
            if s[i] == "(":
                count += 1
            elif s[i] == ")":
                if count == 0:
                    return False
                count -= 1
        return count == 0