
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency):
        node = self.root

        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end_of_word = True
        node.frequency = frequency

    def find_prefix_node(self, prefix):
        node = self.root

        for char in prefix.lower():
            if char not in node.children:
                return None

            node = node.children[char]

        return node

    def collect_words(self, node, current_word, results):
        if node.is_end_of_word:
            results.append(
                (current_word, node.frequency)
            )

        for char, child_node in node.children.items():
            self.collect_words(
                child_node,
                current_word + char,
                results
            )

    def search(self, prefix):
        node = self.find_prefix_node(prefix)

        if node is None:
            return []

        results = []

        self.collect_words(node, prefix.lower(), results)

        return results
