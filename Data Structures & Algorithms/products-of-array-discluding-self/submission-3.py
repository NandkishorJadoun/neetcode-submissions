class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = nums.copy()
        post = nums[::-1]

        for index, value in enumerate(pre):
            if index == 0:
                continue
            pre[index] = pre[index - 1] * value

        for index, value in enumerate(post):
            if index == 0:
                continue
            post[index] = post[index - 1] * value
        post = post[::-1]

        res = []
        for index, value in enumerate(nums):
            if index == 0:
                res.append(post[index + 1])
            elif index == (len(nums) - 1):
                res.append(pre[index - 1])
            else:
                res.append(post[index + 1] * pre[index - 1])

        return res
