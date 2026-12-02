# 方法一：暴力循环
class SolutionBrute:
    def twoSum(self, nums, target):
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []


# 方法二：哈希表，字典
class SolutionHash:
    def twoSum(self, nums, target):
        hashtable = dict()
        for i, num in enumerate(nums):
            need = target - num
            if need in hashtable:
                return [hashtable[need], i]
            hashtable[num] = i
        return []


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    s1 = SolutionBrute()
    s2 = SolutionHash()
    print("暴力解:", s1.twoSum(nums, target))
    print("哈希解:", s2.twoSum(nums, target))
