class TrieNode:

    def __init__(self):
        
        #dictionary for storing children and boolean marking end of word to signal if we have reached end of word
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode() #Marking root as Empty TrieNode

    def addWord(self, word: str) -> None:
        #To add word we first need to check if each character is present using for loop
        curr = self.root
        #1) if char is not present in current node children then we create a new trie node and add it
        #2) advance curr pointer
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
            
        # Setting is_end flag to true to mark that a word can end here
        curr.is_end = True

    def search(self, word: str) -> bool:
        
        def dfs(index,node):
        
            #base case for checking if word has ended
            if len(word) == index:
                return node.is_end

            ch = word[index]
            #Normal case where ch is a character
            if ch in node.children:

                return dfs(index + 1,node.children[ch])
            
            #recursive case:
            if ch == ".":
                for child in node.children.values():
                    if dfs(index + 1,child):
                        return True
                
            #Character not found therefor word is not in word dictionary
            if ch not in node.children:
                return False
            
        return dfs(0,self.root)