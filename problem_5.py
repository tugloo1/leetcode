from unittest import TestCase

class PalindromeFinder:
    def find_longest_palindrome(self, s: str, start):
        max_index = len(s) - 1
        sub_string = s[start:]
        first_char = s[start]
        if len(sub_string) == 1:
            return start, start + 1
        elif len(sub_string) == 2:
            if sub_string[0] == sub_string[1]:
                return start, start + 2
            else:
                return -1, -1
        # subsequent_substring = s[start+1:]
        subsequent_start, end = self.find_longest_palindrome(s, start + 1)
        if subsequent_start == -1 and end == -1:
            return start, start + 1

        # Case 1
        if end == len(s):
            return subsequent_start, end

        # Case 2
        if s[end + 1] == first_char:
            return start, end
        else:
            return start, start + 1

def longest_palindrome(s: str, start, end):
    # first case, the first letter is not part of palindrome

    # sec case, the first letter is part of palindrome
    # so its first letter + largest first palindrome of rest of the string + first letter

    # third case,
    pass


class Solution:

    @staticmethod
    def longestPalindrome(s: str) -> str:
        finder = PalindromeFinder()
        start, end = finder.find_longest_palindrome(s, 0)
        substring = s[start:end]
        return substring

    # Old Big Oh n2 implementation
    # @staticmethod
    # def longestPalindrome(s: str) -> str:
    #     if len(s) == 1:
    #         return s
    #     longest_palindrome = ''
    #     start, end = 0, 1
    #     while start < len(s) - 1:
    #         substring = s[start:end]
    #         if substring == substring[::-1] and len(substring) > len(longest_palindrome):
    #             longest_palindrome = substring
    #         if end < len(s):
    #             end += 1
    #         else:
    #             start += 1
    #             end = start + 1
    #     return longest_palindrome


class SolutionTest(TestCase):
    def test_one(self):
        # assert Solution.longestPalindrome('a') == 'a'
        # assert Solution.longestPalindrome('bb') == 'bb'
        # assert Solution.longestPalindrome('aab') == 'aa'
        assert Solution.longestPalindrome('babcd') == 'bab'
    #     assert Solution.longestPalindrome('babad') == 'bab'
