class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # sort it  O(N log N)
            # iterate through the with a heap with max elements as 2 , and ordering descending O(k log k)

        # get counts using hash map (N log N)
        # store in list as tuples then sort



        m = {}

        for n in nums:
            m[n] = m.get(n, 0) + 1

        
        a = sorted(m.items(), key = lambda x: -x[1])

        return [n for n, c in a[:k]]