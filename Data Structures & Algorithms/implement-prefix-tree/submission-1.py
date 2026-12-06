class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False




class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                #if ch not in children then add it as new TrieNode
                curr.children[ch] = TrieNode()

            #Advance curr pointer 
            curr = curr.children[ch]

        #To mark end of word as true 
        curr.is_end = True

    def search(self, word: str) -> bool:
        
        #Helper dfs function to recurrsively call dfs to search for word char by char in word. Arg Index -> To keep track of position in word and node -> Current Node
        def dfs(index,node):
            
            #base case to check if we have reached end of word
            if len(word) == index:
                return node.is_end

            ch = word[index]


            if ch in node.children:
                if dfs(index + 1,node.children[ch]):
                    return True
                return False
            else:
                return False
        return dfs(0,self.root)
    

    #For this function, just check if every character exists in current nodes children and advance pointer.
    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for ch in prefix:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]

        return True








        