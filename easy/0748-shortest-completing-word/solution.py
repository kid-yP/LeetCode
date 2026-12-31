class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        from collections import Counter

        need = Counter(ch.lower() for ch in licensePlate if ch.isalpha())
        ans = None

        for word in words:
            if ans is not None and len(word) >= len(ans):
                continue
            have = Counter(word)
            if all(have[ch] >= cnt for ch, cnt in need.items()):
                ans = word

        return ans