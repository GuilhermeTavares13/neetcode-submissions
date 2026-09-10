class Solution:
    def isPalindrome(self, s: str) -> bool:
        word1 = ''
        i = 0
        while (i <= len(s) - 1):
            if (s[i] != ' ') and (s[i].isalnum()):
                word1 += s[i].lower()
            i += 1;

        word2 = ''
        i = len(s) - 1;
        while (i >= 0):
            if (s[i] != ' ') and (s[i].isalnum()):
                word2 += s[i].lower()
            i -= 1;

        print(word1)
        print(word2)

        if word1 == word2:
            return True
        else:
            return False