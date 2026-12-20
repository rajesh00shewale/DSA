class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}
        cout = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            cout[char] = cout.get(char, 0) + 1

        return count  == cout