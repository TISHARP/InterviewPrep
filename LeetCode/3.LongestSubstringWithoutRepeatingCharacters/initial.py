class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_len = 0
        letters = {}
        z = 0
        for i in range(len(s)):
            while s[i] in letters:
                #delete characters up to.
                del letters[s[z]]
                z+=1
            letters[s[i]] = i
            longest_len = max(longest_len, i-z+1)
        return longest_len