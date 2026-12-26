class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        #constraints are 1) the weight of the people in the boat 2) only two people per boat.
        # possible outcomes are only 1 person can be in boat (too heavy), or two people per boat.
        people = sorted(people)
        l = 0
        r = len(people) - 1
        boats = 0

        while l <= r:
            if people[l] + people[r] > limit:
                boats += 1
                r -= 1
            else:
                boats += 1
                r -= 1
                l += 1
        return boats
        