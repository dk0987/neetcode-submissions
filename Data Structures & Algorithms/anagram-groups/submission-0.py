class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ## Used for store same anagrams with sorted version of the word
        anagrams = {}

        for word in strs:
            """
                sorted helps to sort the word in charater list
                and ''.joins() helps to join the sorted chracter list in sorted word
                then we check if the sorted word is exist or not in the dictonary 
                if exist then append the looping word into it or make a empty array for the sorted key
                word
            """
            sortedWord = ''.join(sorted(word))

            if sortedWord not in anagrams:
                anagrams[sortedWord] = []

            anagrams[sortedWord].append(word)

        return list(anagrams.values())

        