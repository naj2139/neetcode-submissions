class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        def check(cp_count):
            for key, val in cp_count.items():
                if val != 0:
                    return False
            return True 

        count = defaultdict(int)
        for key in s1:
            count[key] += 1

        idx = 0
        window_len = len(s1) - 1
        str_len = len(s2)
        while idx+window_len < str_len:
            cp_count = count.copy()
            if s2[idx] in cp_count:
                for j in range(idx, idx+window_len+1):
                    if s2[j] not in cp_count:
                        cp_count = count.copy()
                        break
                    cp_count[s2[j]] -= 1

            if check(cp_count):
                return True

            idx += 1
        return False