
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        answer = []
        nums.sort()

        for i in range(len(nums) - 2):

            # Skip duplicate fixed numbers
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            target = -nums[i]
            left = i + 1
            right = len(nums) - 1

            # Perform Two Sum II
            while left < right:
                total = nums[left] + nums[right]

                if total == target:
                    answer.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                elif total < target:
                    left += 1

                else:
                    right -= 1

        return answer


