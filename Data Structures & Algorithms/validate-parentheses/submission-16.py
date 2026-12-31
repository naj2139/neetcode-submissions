class Solution:
    def isValid(self, s: str) -> bool:
        match = {
            '(':')',
            '{':'}',
            '[':']'
        }

        if len(s) % 2 == 1:
            return False

        track = []
        for p in s:
            if p in match:
                track.append(p)
            else:
                if not track:
                    return False

                n = track.pop()
                if p != match[n]:
                    return False

        if track:
            return False

        return True
