class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        lp = 0
        rp = len(s) - 1

        while lp < rp:
            
            if s[lp].isalnum() == False:
                lp+=1
            elif s[rp].isalnum() == False:
                rp-=1
            elif s[lp].lower() == s[rp].lower():
                lp+=1
                rp-=1
            else:
                return False
        return True