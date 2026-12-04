class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hs={}
        ans=[-1]*2
        n=len(nums)
        for i in range(n):
            t=target-nums[i]
            if t in hs:
                ans[0]=i
                ans[1]=hs.get(t)
                return ans
            hs[nums[i]]=i
        return ans