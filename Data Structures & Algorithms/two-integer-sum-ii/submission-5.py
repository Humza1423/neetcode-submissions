class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Create a hashmap to store numbers and their indices.
        # Calculate the complement of each number.
        # Check if the complement has already been visited.

        memory = {}

        for i, num in enumerate(numbers):
            complement = target - num

            # Check if we have already seen the required number.
            if complement in memory:
                return [memory[complement] + 1, i + 1]

            # Store the current number and its index.
            memory[num] = i