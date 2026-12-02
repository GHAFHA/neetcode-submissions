class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # for an anagram two things are true, the length is the same, and the same chars appear
        # the problem also says that the order doesnt matter
        if len(s) != len(t):
            return False
        if sorted(s) == sorted(t):
            return True
        
        return False
