class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # 1. I need to make the response storage
        dp=[False]*(len(s)+1)
        print(dp)
        # 2. I need to set the base case
        dp[0]=True
        # 3. check each chunk of up to i letters in s to see if there is a word at the end that fits. for each word at the end that fits (length k), check if the remainder (first i-k) can be split. If it can be split with no remainder then dp[i] is true.
        for i in range(1,len(s)+1):
            currentString = s[:i]
            for word in wordDict:
                # take length of word (n) and compare it to those last n letters of s[:i]
                # going to keep these variables for now (when is it best to make a variable vs do it inline)
                # need to check that first part and last part match.
                chars = len(word)
                if currentString[-chars:] != word:
                    continue
                if len(currentString) == len(word):
                    dp[i]=True
                    continue
                if not dp[i-chars]:
                    continue
                dp[i]=True 
                
        return dp[len(s)]


            


