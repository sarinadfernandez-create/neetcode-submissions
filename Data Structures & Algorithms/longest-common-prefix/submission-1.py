class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        #worst case scenario is each string is the same word and you have to go over all letters to determine that.
        min_length = len(strs[0])
        for s in strs:
            if len(s)<=min_length:
                min_string = s
                min_length = len(s)
        #print(min_string)

        while min_length>0:
            #print(min_string)
            for s in strs:
                print("currently at string, ",s)
                if min_string!=s[:min_length]:
                    print("min_string is currently ",min_string)
                    min_length-=1
                    min_string = min_string[:min_length]
                    print("exiting if statement")
                    break  # Exits the inner loop
            else:
                print("answer found")
                break
            
        return min_string

        
        