class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        mpp = {}
        for word in wordList:
            for i in range(len(word)):
                chopped_word = word[:i] + "*" + word[i+1:]
                if chopped_word in mpp:
                    mpp[chopped_word].append(word)
                else:
                    mpp[chopped_word] = []
                    mpp[chopped_word].append(word)
                
        min_count = 2
        print(mpp)

        q = deque()
        vis = set()
    

        for i in range(len(beginWord)):
            chopped_word = beginWord[:i] + "*" + beginWord[i+1:]
            if chopped_word in mpp:
                for word in mpp[chopped_word]:
                    q.append(word)
                    vis.add(word)
        
        print(q)

        while q:
            for _ in range(len(q)):
                curr_word = q.popleft()
                if curr_word == endWord:
                    return min_count
                for i in range(len(curr_word)):
                    chopped_word = curr_word[:i] + "*" + curr_word[i+1:]                    
                    if chopped_word in mpp:
                        for word in mpp[chopped_word]:
                            if word not in vis:
                                q.append(word)
                                vis.add(word)

            min_count += 1

        return 0
                                


        


            



        