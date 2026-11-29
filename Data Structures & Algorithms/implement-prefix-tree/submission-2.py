class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class PrefixTree:
    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        """
        cat 
        self.root will start as 

        self.root Trie Node {children: {}, is_end: False}
        root {children: {c TrieNode}, is_end: False}
        |
        c (children: {a (TrieNode)}, is_end: false)
        |
        a (children: {t (TrieNode)}, is_end: false)
        |---------------------------------
        |                                  \
        t (children: {}, is_end: true)      r (children: {}, is_end: true)
        """
        current = self.root
        for char in word: 
            # make a new node and move the cursor to it
            if char in current.children:
                current = current.children[char]
                continue
            new_node = TrieNode()
            current.children[char] = new_node
            current = current.children[char]
        current.is_end = True

        

    def search(self, word: str) -> bool:
        current = self.root
        for char in word:
            if char in current.children:
                current = current.children[char]
                continue
            else:
                return False
        
        return current.is_end
        

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for char in prefix: 
            if char in current.children:
                current = current.children[char]
            else:
                return False
        
        return True
            
        
        