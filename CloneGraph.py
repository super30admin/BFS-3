from typing import Optional

# Definition for a Node is provided by LeetCode.

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # Maps original nodes to their cloned nodes
        old_to_new = {}

        def dfs(node):

            # If the node has already been cloned,
            # return the existing copy
            if node in old_to_new:
                return old_to_new[node]

            # Create a new node with the same value
            copy = Node(node.val)

            # Store the clone before visiting neighbors
            # to prevent infinite recursion in cycles
            old_to_new[node] = copy

            # Recursively clone all neighboring nodes
            for neighbor in node.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy

        # Handle an empty graph
        return dfs(node) if node else None


# Time Complexity: O(V + E)
# V is the number of vertices (nodes).
# E is the number of edges.
# Each node is cloned exactly once.
# Each edge is processed during neighbor traversal.
# Overall: O(V + E).

# Auxiliary Space Complexity: O(V)
# The hash map stores V original-to-clone mappings.
# The recursion stack can contain up to V nodes.
# Overall: O(V) + O(V) = O(V).

# Output Space Complexity: O(V + E)
# The cloned graph contains V nodes and E edges.