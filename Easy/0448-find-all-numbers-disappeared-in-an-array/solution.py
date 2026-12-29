class Solution:
    def findDisappearedNumbers(self, nums):
        n = len(nums)
        store = set(range(1, n + 1))

        for num in nums:
            store.discard(num)

        return list(store)
