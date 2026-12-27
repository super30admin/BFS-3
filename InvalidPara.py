from typing import List

class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:

        # Helper function to check if parentheses are valid
        def isValid(string):
            balance = 0

            for char in string:
                if char == "(":
                    balance += 1

                elif char == ")":
                    balance -= 1

                # Closing parentheses without matching opening
                if balance < 0:
                    return False

            # All opening parentheses must be matched
            return balance == 0

        # Each BFS level contains strings with
        # the same number of parentheses removed
        level = {s}

        while level:

            # Find all valid strings at the current level
            valid = [string for string in level
                     if isValid(string)]

            # Return immediately if valid strings are found
            # BFS guarantees minimum removals
            if valid:
                return valid

            next_level = set()

            for string in level:
                for i in range(len(string)):

                    # Remove only parentheses, not letters
                    if string[i] in "()":

                        # Skip consecutive duplicate parentheses
                        if i > 0 and string[i] == string[i - 1]:
                            continue

                        # Remove the character at index i
                        new_string = string[:i] + string[i + 1:]

                        # Set prevents duplicate strings
                        next_level.add(new_string)

            # Move to the next BFS level
            level = next_level

        return [""]


# Time Complexity: O(n * 2^n)
# n is the length of the input string.
# In the worst case, each parenthesis can be kept or removed.
# This creates up to O(2^n) possible subsets.
# Validating or constructing each string takes O(n).
# Overall: O(n * 2^n).

# Space Complexity: O(n * 2^n)
# The BFS level can store exponentially many strings.
# Each string can contain up to n characters.
# The set also prevents duplicate strings.