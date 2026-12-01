class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        intersection=[]
        for i in range(0,len(nums1)):
            if nums1[i] in nums2 and nums1[i] not in intersection:
                intersection.append(nums1[i])
        return intersection