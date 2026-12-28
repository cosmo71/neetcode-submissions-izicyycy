class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # have two arrays: 1 original, 1 with the letters sorted in each string (N log N)
            # then use a hashmap using key[sorted_string] = original[sorted_string_index] , this can be done with one for loop
        
        # hash table, each string is a hash table O(N)
            # same hash tables then anagram
            # hash map [hash table] = [] that contains the anagrams
            # hash table is a list, convert it to tupple

        

        m = {}

        for i, s in enumerate(strs):
            
            table = [0] * 26

            for c in s:
                table[ord(c) - 97] += 1
                
            m[tuple(table)] = m.get(tuple(table), []) + [s]
        

        return list(m.values())
        
        
