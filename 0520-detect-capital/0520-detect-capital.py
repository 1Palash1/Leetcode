class Solution(object):
    def detectCapitalUse(self, word):
        cp=word[:]
        if word==cp.lower():
            return True
        if word==cp.upper():
            return True
        if word==cp.capitalize():
            return True
        return False