class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans = []
        j = 0

        for i in range(1, n + 1):
            ans.append("Push")

            if i == target[j]:
                j += 1
            else:
                ans.append("Pop")

            if j == len(target):
                break

        return ans