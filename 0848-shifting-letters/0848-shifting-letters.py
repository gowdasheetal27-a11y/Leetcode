class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        total = 0
        res = []
        for i in range(len(shifts)-1,-1,-1):
            total += shifts[i]
            total %= 26

            new_chr = chr((ord(s[i]) - ord('a') + total) % 26 + ord('a'))
            res.append(new_chr)
        return "".join(res[::-1])
