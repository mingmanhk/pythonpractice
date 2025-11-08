"""
Reverse Integer - LeetCode Problem

Given a signed 32-bit integer x, return x with its digits reversed.
If reversing x causes the value to go outside the signed 32-bit integer range [-2^31, 2^31 - 1],
then return 0.

Constraints: -2^31 <= x <= 2^31 - 1
"""


class Solution:
    def reverse(self, x: int) -> int:
        """
        Reverse the digits of a 32-bit signed integer.

        Args:
            x: The integer to reverse

        Returns:
            The reversed integer, or 0 if overflow occurs
        """
        # Define 32-bit signed integer boundaries
        INT_MIN = -2**31  # -2147483648
        INT_MAX = 2**31 - 1  # 2147483647

        # Handle the sign
        sign = -1 if x < 0 else 1
        x = abs(x)

        # Reverse the digits
        reversed_num = 0
        while x != 0:
            # Extract the last digit
            digit = x % 10
            x //= 10

            # Check for overflow before adding the digit
            # If reversed_num > INT_MAX // 10, then reversed_num * 10 will overflow
            # If reversed_num == INT_MAX // 10, then we need to check if adding digit causes overflow
            if reversed_num > INT_MAX // 10:
                return 0
            if reversed_num == INT_MAX // 10 and digit > INT_MAX % 10:
                return 0

            # Build the reversed number
            reversed_num = reversed_num * 10 + digit

        # Apply the sign and check final bounds
        result = sign * reversed_num

        # Final overflow check
        if result < INT_MIN or result > INT_MAX:
            return 0

        return result


def test_solution():
    """Test the solution with various test cases."""
    solution = Solution()

    # Test cases from the problem
    print("Test Case 1:")
    print(f"Input: x = 123")
    print(f"Output: {solution.reverse(123)}")
    print(f"Expected: 321")
    print()

    print("Test Case 2:")
    print(f"Input: x = -123")
    print(f"Output: {solution.reverse(-123)}")
    print(f"Expected: -321")
    print()

    print("Test Case 3:")
    print(f"Input: x = 120")
    print(f"Output: {solution.reverse(120)}")
    print(f"Expected: 21")
    print()

    # Additional test cases
    print("Test Case 4 (Overflow):")
    print(f"Input: x = 1534236469")
    print(f"Output: {solution.reverse(1534236469)}")
    print(f"Expected: 0 (because 9646324351 > 2^31 - 1)")
    print()

    print("Test Case 5 (Negative Overflow):")
    print(f"Input: x = -2147483648")
    print(f"Output: {solution.reverse(-2147483648)}")
    print(f"Expected: 0 (overflow)")
    print()

    print("Test Case 6 (Zero):")
    print(f"Input: x = 0")
    print(f"Output: {solution.reverse(0)}")
    print(f"Expected: 0")
    print()

    print("Test Case 7 (Single digit):")
    print(f"Input: x = 5")
    print(f"Output: {solution.reverse(5)}")
    print(f"Expected: 5")
    print()

    print("Test Case 8 (Negative single digit):")
    print(f"Input: x = -5")
    print(f"Output: {solution.reverse(-5)}")
    print(f"Expected: -5")
    print()


if __name__ == "__main__":
    test_solution()
