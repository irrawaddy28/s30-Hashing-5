'''
269 Alien Dictionary
https://leetcode.com/problems/alien-dictionary/description/

There is a new alien language that uses the English alphabet. However, the order of the letters is unknown to you.

You are given a list of strings words from the alien language's dictionary. Now it is claimed that the strings in words are by the rules of this new language.

If this claim is incorrect, and the given arrangement of string in words cannot correspond to any order of letters, return "".

Otherwise, return a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules. If there are multiple solutions, return any of them.


Example 1:
Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"

Example 2:
Input: words = ["z","x"]
Output: "zx"

Example 3:
Input: words = ["z","x","z"]
Output: ""
Explanation: The order is invalid, so return "".

Solution:
1. Topological Sort + Hashing
First, we create a graph (adjacency list) by comparing a pair of adjacent words in the input word list. We traverse the two words character by character until the first char mismatch. When that happens, we note down character precedence in the adjacency list.
eg. words = ["wrt","wrf","er","ett","rftt"]
pair 1: word1 = wrt, word2 = wrf
adj_list = {t: [f]}

pair 2: word1 = wrf, word2 = er
adj_list = {t: [f], w: [e]}
.
.
.

Why should we stop at first char mismatch? Why not consider 2nd or 3rd char mismatches?
Consider the two lexicographically ordered strings in English language
first = 'acdeb'
second = 'adbec'

The 1st mismatch (c != d) is at index 1. This implies that c comes before d in the English language alphabet ordering.

The 2nd mismatch (d != b) is at index 2. Does this imply that d comes before b in the English language alphabet ordering? No.

ONLY at the FIRST mismatch can we know the correct lexicograph ordering of characters.

Coming back to the problem, from the graph, we count the incoming edges (indegrees) and start BFS with nodes having zero indegree. As we process, we append characters to the result and reduce indegrees of neighbors.

Let N = no. of words in the input list 'words' and K = avg length of word in the input list, V = no. of vertices in the adjacent list, E = no. of edges
TC: O(NK + V+E) = O(NK), SC: O(1)

https://youtu.be/gYpcp_e1rXM?t=1796 (RK)
https://youtu.be/7HKnPY52JSE?t=1343 (JS, up to the next 20 min)

'''
from typing import List
from collections import deque


def alienOrder(words: List[str]) -> str:
    def build_graph(words):
        adj_list = {c: set() for word in words for c in word} # O(NK)

        # for every consecutive pair of words,
        # find the first pair of characters (u, v) that
        # don't match. Form the adjacency list using u, v
        for j in range(N-1): # O(N-1)
            fw, fl = words[j], len(words[j]) # first word
            sw, sl = words[j+1], len(words[j+1]) # second word
            min_len = min(fl, sl)

            # Invalid ordering in the problem defn: if longer word comes before
            # its own prefix (e.g., ["abc", "ab"]), then the claim is wrong
            if fw[:min_len] == sw[:min_len] and fl > sl:
                adj_list = {}
                return adj_list

            i = 0
            while i < min_len: # O(K)
                u, v = fw[i], sw[i]
                i += 1
                if u != v:
                    # if u --> v edge not already added, increment indegrees[v]
                    # if edge already exist, don't increment indegrees[v] again
                    if v not in adj_list[u]:
                        adj_list[u].add(v)
                        index = ord(v) - ord('a')
                        indegrees[index] += 1
                    break # stop looping after first mismatch

        return adj_list


    N = len(words)
    indegrees = [0]*26
    result = ''
    q = deque()
    adj_list = build_graph(words) # O(NK)

    # Enque characters if indegree[c] is 0
    for c in adj_list: # O(V)
        index = ord(c) - ord('a')
        if indegrees[index] == 0:
            q.append(c)

    while q:
        u = q.popleft()
        result += u
        for v in adj_list[u]: # O(E)
            index = ord(v) - ord('a')
            indegrees[index] -= 1
            if indegrees[index] == 0:
                q.append(v)

    # if indegrees array is not all 0's, then there are
    # loops and hence no topological sorting is possible
    for c in adj_list:
        index = ord(c) - ord('a')
        if indegrees[index] != 0:
            return ""
    return result

def run_tests():
    tests = [(["wrt","wrf","er","ett","rftt"], "wertf"), # straight forward
             (["wrt","wrf","er","ett","rfttz"], "wzertf"), # disconnected graph, ans could be "wzertf" or "wertfz", dont care positon of z
             (["wrt","wrf","er","ett","rzew", "rzet", "rztt"], "wzertf"), # disconnected graph, ans could be wzertf or zwertf or wertfz, don't care position of z
             (["wrt","wrf","er","ett","rzew", "rzet", "rzttpq"], "wzpqertf"), #
             # disconnected graph, ans could be "wzpqertf" or "pqwertfz", don't care position of pqz
             (["wrt","wrf","er","tf","te"], ""), # cyclic graph
             (["abc", "ab"], ""), # invalid claim (words not ordered lxgrpcal)
             (["ac","ab","zc","zb"], "aczb"), # tricky, if the same edge appears twice c -> b, we shouldn't increment indegrees[b] again
             (["z","x"], "zx"),
             (["z","x","z"], ""),

    ]
    for test in tests:
        words, ans = test[0], test[1]
        print(f"\nwords = {words}")
        alphabet = alienOrder(words)
        print(f"alphabet = {alphabet}")
        passed = (ans == alphabet)
        assert passed == True, f"Test case failed"
        print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()
