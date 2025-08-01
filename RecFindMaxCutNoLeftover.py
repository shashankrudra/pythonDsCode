import math
class Solution23:
    def findMaxSegments(self, n: int, x: int, y: int, z: int) -> int:
        """
        Finds the maximum number of segments a rod of length 'n' can be cut into,
        where each segment must have length x, y, or z.

        This implementation strictly requires that the entire rod must be cut
        without any leftover material. If a path leads to a state where no
        more cuts can be made, but 'n' is not 0, that path is considered invalid.

        Args:
            n: The current length of the rod.
            x: The length of the first type of segment.
            y: The length of the second type of segment.
            z: The length of the third type of segment.

        Returns:
            The maximum number of segments. Returns -1 if it's not possible to
            cut the rod of length 'n' perfectly using the given segment lengths.
        """
        # Base Case 1: If the rod length is exactly 0, we have successfully
        # cut it perfectly. This path yields 0 *additional* segments from this point.
        if n == 0:
            return 0

        # Base Case 2: If the rod length becomes negative, this path is invalid
        # because we cut too much. Return a very small negative number to
        # ensure it's not chosen by the max() function.
        if n < 0:
            return -float('inf')

        # Initialize counts for each option.
        # Set them to -inf so that if a particular cut is not possible or
        # leads to an invalid final state, it won't be chosen as the max.
        xCount = -float('inf')
        yCount = -float('inf')
        zCount = -float('inf')

        # Recursive Step: Try cutting a segment of length x, y, or z

        # Option 1: Try cutting a segment of length x
        # Add 1 to the result of the recursive call for this cut.
        # This 1 represents the current segment being cut.
        # We don't need a direct 'n-x >= 0' check here because findMaxSegments(n-x)
        # will itself return -inf if n-x < 0.
        res_x = 1 + self.findMaxSegments(n - x, x, y, z)
        #if res_x != -float('inf'): # Only add 1 if the subproblem found a valid solution
         #   xCount = 1 + res_x

        # Option 2: Try cutting a segment of length y
        res_y = 1 + self.findMaxSegments(n - y, x, y, z)
       # if res_y != -float('inf'):
        #    yCount = 1 + res_y

        # Option 3: Try cutting a segment of length z
        res_z = 1 + self.findMaxSegments(n - z, x, y, z)
        #if res_z != -float('inf'):
        #    zCount = 1 + res_z

        # Return the maximum number of segments obtained from these three options.
        # If all options lead to -float('inf'), then the result will also be -float('inf').
        max_segments = max(xCount, yCount, zCount)

        # Final check for the top-level call:
        # If after all possibilities, max_segments is still -float('inf'),
        # it means it's impossible to cut the rod of length 'n' perfectly.
        # In such cases, as per common problem interpretations, return -1.
        # Otherwise, return the calculated maximum segments.
        return max_segments if max_segments != -float('inf') else -1

# Example Usage:
sol = Solution23()


# Example where it's possible to cut perfectly (e.g., 7 = 3 + 4)
n1 = 7
x1, y1, z1 = 2, 3, 4
print(f"For n={n1}, x={x1}, y={y1}, z={z1}, max segments (no leftovers): {sol.findMaxSegments(n1, x1, y1, z1)}") # Expected: 2 (e.g., 3+4)

# Example where it's possible to cut perfectly (e.g., 6 = 2+2+2)
n2 = 6
x2, y2, z2 = 2, 3, 4
print(f"For n={n2}, x={x2}, y={y2}, z={z2}, max segments (no leftovers): {sol.findMaxSegments(n2, x2, y2, z2)}") # Expected: 3 (2+2+2)

# Example where it's NOT possible to cut perfectly (n=5, x=2, y=8, z=9)
# You can cut 2+2=4 leaving 1, but 1 cannot be cut. So, invalid.
n3 = 5
x3, y3, z3 = 2, 8, 9
print(f"For n={n3}, x={x3}, y={y3}, z={z3}, max segments (no leftovers): {sol.findMaxSegments(n3, x3, y3, z3)}") # Expected: -1

# Example: n=1, x=2, y=3, z=4
n4 = 1
x4, y4, z4 = 2, 3, 4
print(f"For n={n4}, x={x4}, y={y4}, z={z4}, max segments (no leftovers): {sol.findMaxSegments(n4, x4, y4, z4)}") # Expected: -1
