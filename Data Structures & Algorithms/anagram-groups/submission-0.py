class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        unique_word = {}
        for word in strs:
            sorted_word= "".join(sorted(word))
            if sorted_word in unique_word:
                unique_word[sorted_word].append(word)
            else:
                unique_word[sorted_word] = [word]
        return list(unique_word.values())

        