class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        cnt_note = {}
        cnt_mag = {}

        for ch in ransomNote:
            cnt_note[ch] = cnt_note.get(ch, 0) + 1

        for ch in magazine:
            cnt_mag[ch] = cnt_mag.get(ch, 0) + 1

        for ch in cnt_note:
            if cnt_mag.get(ch, 0) < cnt_note[ch]:
                return False

        return True