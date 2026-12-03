""" 
    The Counter is an collection use to store teh values which are repeated in an array 
    Example : [1 , 1 , 2 , 3 , 2]
    collection = {
        "value" : "frequency"
        1 : 2,
        2 : 2,
        3 : 1
    }
"""
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = Counter(nums)

        ## The most common give the top K values from the collection
        ## and then we get the value and the frequency from the collection
        ## and save just the value in the list and lastly return
        return[num for num , freq in count.most_common(k)]

        