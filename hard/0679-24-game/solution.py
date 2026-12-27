class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:
        def dfs(nums):
            if len(nums) == 1:
                return abs(nums[0] - 24) < 1e-6

            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    rest = [nums[k] for k in range(len(nums)) if k != i and k != j]
                    a, b = nums[i], nums[j]

                    candidates = [a + b, a - b, b - a, a * b]
                    if abs(b) > 1e-12:
                        candidates.append(a / b)
                    if abs(a) > 1e-12:
                        candidates.append(b / a)

                    for x in candidates:
                        rest.append(x)
                        if dfs(rest):
                            return True
                        rest.pop()

            return False

        return dfs([float(x) for x in cards])