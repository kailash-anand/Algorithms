class Solution:
    def longestBeautifulSubstring(self, word: str) -> int:
        count = 1
        max_len = 0
        left = right = 0

        while right < len(word) - 1:
            if word[right] > word[right + 1]:
                left = right + 1
                count = 1

            if word[right] < word[right + 1]:
                count += 1

            if count == 5:
                max_len = max(max_len, right - left + 2)

            right += 1

        return max_len