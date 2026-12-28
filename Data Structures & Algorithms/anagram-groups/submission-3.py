class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        unique_word = {}
        for word in strs:
            sorted_word = ''.join(sorted(word))
            unique_word[sorted_word] = unique_word.get(sorted_word,[])+ [word]
        return list(unique_word.values())

        