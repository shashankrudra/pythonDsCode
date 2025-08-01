class Solution:
    def findMaxSegments(self, n: int, x: int, y: int, z: int) -> int:

        # If n is 0 or negative, we can't make any *new* cuts from here.
        # This is a base case where no more segments can be added.
        # We return 0, meaning '0 additional segments from this point'.
        if n == 0:
            return 0

        if n < 0:
            return -float('inf')

        # Initialize counts for each option.
        # We set them to a very small number initially so that if a cut
        # is truly impossible (e.g., n=1, x=5), it doesn't get picked.
        xCount = -float('inf')
        yCount = -float('inf')
        zCount = -float('inf')

        '''
        # Try cutting with x, but only if x is a valid length to cut
        if n - x >= 0: # Ensure remaining length is not negative (or 0) after cutting
            xCount = 1 + self.findMaxSegments(n - x, x, y, z)

        # Try cutting with y
        if n - y >= 0:
            yCount = 1 + self.findMaxSegments(n - y, x, y, z)

        # Try cutting with z
        if n - z >= 0:
            zCount = 1 + self.findMaxSegments(n - z, x, y, z)
        '''
        xCount = 1 + self.findMaxSegments(n - x, x, y, z)
        yCount = 1 + self.findMaxSegments(n - y, x, y, z)
        zCount = 1 + self.findMaxSegments(n - z, x, y, z)

        # Find the maximum number of segments from the valid options.
        maxCount = max(xCount, yCount, zCount)

        # If maxCount is still -inf, it means no valid cuts could be made
        # from the current 'n' with any of x, y, z. In this case, we return 0
        # as we couldn't add any segments.
        return maxCount if maxCount != -float('inf') else 0

# Example Usage:
sol = Solution()

n_val = 5
x_val = 10
y_val = 8
z_val = 9
print(f"For n={n_val}, x={x_val}, y={y_val}, z={z_val}, max segments (with leftovers): {sol.findMaxSegments(n_val, x_val, y_val, z_val)}")


n_val = 5
x_val = 2
y_val = 8
z_val = 9
print(f"For n={n_val}, x={x_val}, y={y_val}, z={z_val}, max segments (with leftovers): {sol.findMaxSegments(n_val, x_val, y_val, z_val)}")

n_val = 7
x_val = 2
y_val = 3
z_val = 4
print(f"For n={n_val}, x={x_val}, y={y_val}, z={z_val}, max segments (with leftovers): {sol.findMaxSegments(n_val, x_val, y_val, z_val)}") # Should be 3 (2+2+3 or 3+4)