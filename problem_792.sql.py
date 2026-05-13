import bisect


class Solution:
    def numMatchingSubseq(self, s: str, words) -> int:
        output = 0
        s_lookup = {
        }
        for i, ch in enumerate(s):
            if ch in s_lookup:
                s_lookup[ch].append(i)
            else:
                s_lookup[ch] = [i]
        print(s_lookup)

        for word in words:
            min_index = -1
            for ch in word:
                if ch in s_lookup:
                    if min_index > s_lookup[ch][-1]:
                        break
                    i = bisect.bisect_left(s_lookup[ch], min_index)
                    min_index = s_lookup[ch][i] + 1
                else:
                    break
            else:
                output += 1
        return output



print(Solution().numMatchingSubseq("abcde", ["a","bb","acd","ace"]))