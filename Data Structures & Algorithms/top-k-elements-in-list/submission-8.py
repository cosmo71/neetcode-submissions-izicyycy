class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # sort it  O(N log N)
            # iterate through the with a heap with max elements as 2 , and ordering descending O(k log k)

        # get counts using hash map (N log N)
        # store in list as tuples then sort

        


        # m = {}

        # for n in nums:
        #     m[n] = m.get(n, 0) + 1

        
        # a = sorted(m.items(), key = lambda x: -x[1])

        # return [n for n, c in a[:k]]



        # # frequency map
            # use an array with same lenght nums bc at min will be each str is the differe and max will be if each str is the same
            # then just get the last k


        bucket = [[]] * len(nums)


        m = {}

        for n in nums:
            m[n] = m.get(n, 0) + 1

        
        # val: cnt

        for val, cnt in m.items():
            bucket[cnt - 1] = bucket[cnt - 1] + [val]

        k_most_freq = []

        for item in bucket[::-1]:
            if k == 0:
                return k_most_freq
            else:
                if len(item) != 0:
                    k -= len(item)
                    k_most_freq = k_most_freq + item

        return k_most_freq


        