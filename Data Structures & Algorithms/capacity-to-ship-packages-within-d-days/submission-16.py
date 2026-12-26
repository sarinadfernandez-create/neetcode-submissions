class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # binary search with possible max weight capacity as the thing we are searching over
        # have to do a few things:
            # 1. figure out how to do a quick check of wether a max weight capacity will allows shipment in days days. tbh maxes arent that high its possible we check slowly -- nvm
            # 2. figure out what lowest and highest possible max weight capacity is
        
        # space complexity is O(1), time complexity is O(nlogn) since you have to do an O(n) calculation do see if each maxWeight works.
        weightMax = 0
        for w in weights:
            weightMax = max(weightMax, w)
        
        # checking helper
        def works(maxWeight):
            running_days = 1
            currentWeight = 0
            for w in weights:
                if currentWeight + w > maxWeight:
                    running_days += 1
                    currentWeight = w
                else:
                    currentWeight += w
            
            if running_days>days:
                return False
            return True

    
        # ------ outline ------
        # cannot be lower than the max weight of any one weight this since then the heavier weights would never go.
        low = weightMax
        # worst case scenario is that we have one day to ship 50,000 500 pound weights. so max is 
        high = sum(weights)
        # yikes
        while low < high:
            midpoint = (low + high) // 2
            if works(midpoint):
                high = midpoint
            else:
                low = midpoint + 1
        return low




