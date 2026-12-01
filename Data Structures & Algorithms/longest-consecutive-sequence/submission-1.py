class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        longestSequence = 0
        startingVals = []
        lookupTable = dict.fromkeys(nums)

        

        #Get our starts of sequences
        for n in range(len(nums)):
            if (nums[n] - 1) not in lookupTable:
                startingVals.append(nums[n])

        if len(startingVals) > 0:
            longestSequence = 1
    
        # Build our sequence lists 
        for n in range(len(startingVals)):
            tempLongestSequence = 1
            start = startingVals[n]
            print(start)
            while (start + 1) in lookupTable:
                print((start + 1) in lookupTable)
                tempLongestSequence = tempLongestSequence + 1
                start = start + 1
            if tempLongestSequence > longestSequence:
                longestSequence = tempLongestSequence

        return longestSequence
        