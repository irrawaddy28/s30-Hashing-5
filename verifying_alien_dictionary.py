'''
953 Verifying an Alien Dictionary
https://leetcode.com/problems/verifying-an-alien-dictionary/description/

In an alien language, surprisingly, they also use English lowercase letters, but possibly in a different order. The order of the alphabet is some permutation of lowercase letters.

Given a sequence of words written in the alien language, and the order of the alphabet, return true if and only if the given words are sorted lexicographically in this alien language.

Example 1:
Input: words = ["hello","leetcode"], order = "hlabcdefgijkmnopqrstuvwxyz"
Output: true
Explanation: As 'h' comes before 'l' in this language, then the sequence is sorted.

Example 2:
Input: words = ["word","world","row"], order = "worldabcefghijkmnpqstuvxyz"
Output: false
Explanation: As 'd' comes after 'l' in this language, then words[0] > words[1], hence the sequence is unsorted.

Example 3:
Input: words = ["apple","app"], order = "abcdefghijklmnopqrstuvwxyz"
Output: false
Explanation: The first three characters "app" match, and the second string is shorter (in size.) According to lexicographical rules "apple" > "app", because 'l' > '∅', where '∅' is defined as the blank character which is less than any other character (More info).

Constraints:
1 <= words.length <= 100
1 <= words[i].length <= 20
order.length == 26
All characters in words[i] and order are English lowercase letters.

Solution:
1. Hashing
First, we store each character's rank order in a hash map using the alien dictionary. Then we compare each pair of adjacent words in the inpur words array to check their order using the rank map. If any word comes later but should appear earlier, return false — else everything's good.

Time: O(NK), Space: O(1) (map size is fixed  at 26), K = avg len of word

https://youtu.be/gYpcp_e1rXM?t=234
'''
from typing import List
from collections import defaultdict


def isAlienSorted(words: List[str], order: str) -> bool:
    ''' Time: O(NK), Space: O(1) (map size is fixed  at 26), K = avg len of
        word
    '''

    N = len(words)
    if N == 1:
        return True
    h = defaultdict(int)
    for i, c in enumerate(order): # O(1)
        h[c] = i

    # for each pair of words, check the ordering
    # of the characters
    for i in range(N-1): # O(N-1)
        fw, fl = words[i], len(words[i])
        sw, sl = words[i+1], len(words[i+1])
        min_len = min(fl, sl)

        # If the second word is a prefix of the first
        # word, e.g. [abc, ab],  then the order is incorrect
        # since ab = ab"" and it should come before abc ("")
        if fl > sl and fw[:min_len] == sw[:min_len]:
            return False

        i = 0
        while i < min_len: # O(K)
            u, v = fw[i], sw[i]
            if u != v:
                if h[u] > h[v]:
                    return False
                break
            i += 1

    return True




def run_tests():
    tests = [(["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz", True),
             (["word","world","row"], "worldabcefghijkmnpqstuvxyz", False),
             (["apple","app"], "abcdefghijklmnopqrstuvwxyz", False),
             (["kuvp","q"], "ngxlkthsjuoqcpavbfdermiywz", True),
    ]
    for test in tests:
        words, order, ans = test[0], test[1], test[2]
        print(f"\nwords = {words}")
        print(f"order = {order}")
        flag = isAlienSorted(words, order)
        passed = (ans == flag)
        assert passed == True, f"Test case failed"
        print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()
