class Solution:
    def isPalindrome(self, s: str) -> bool:
        tempString = ""
        # Build our string
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).upper()
        print(cleaned)
        valid = True
        j = len(cleaned) - 1
        for i in range(len(cleaned)):
            if cleaned[i] != cleaned[j]:
                valid = False
                return valid
            j = j-1
        return valid


        