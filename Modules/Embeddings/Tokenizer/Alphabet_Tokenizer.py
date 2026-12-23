import re

class Alphabet_Tokenizer():
    def __init__(self, alphabet=None):
        self.vocab = alphabet if alphabet is not None else "abcdefghijklmnopqrstuvwxyz0123456789 .!?"
        self.char2tok = {char: i for i, char in enumerate(self.vocab)}
        self.tok2char = {value: key for key, value in self.char2tok.items()}
        
    def tokenize(self, input):
        input = input.lower()
        matches = re.findall(r"[a-z0-9 .!?]", input)
        output = []
        
        for char in matches:
            output.append(self.char2tok[char])
        return output
    
    def reverse_tokenization(self, input):
        output = ''
        for token in input:
            output += str(self.tok2char[token])
        return output

        