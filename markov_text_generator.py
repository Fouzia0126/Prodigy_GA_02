import random

class MarkovChainTextGenerator:
    def __init__(self):
        self.model = {}

    def train(self, text):
        words = text.split()
        for i in range(len(words) - 1):
            curr_word = words[i]
            next_word = words[i + 1]
            if curr_word not in self.model:
                self.model[curr_word] = []
            self.model[curr_word].append(next_word)

    def generate(self, start_word, length=20):
        if start_word not in self.model:
            return "Start word not in training data."
        result = [start_word]
        current_word = start_word
        for _ in range(length - 1):
            next_words = self.model.get(current_word)
            if not next_words:
                break
            current_word = random.choice(next_words)
            result.append(current_word)
        return ' '.join(result)


if __name__ == "__main__":
    sample_text = """
    Once upon a time there was a brave princess who lived in a faraway kingdom.
    The princess loved to explore the woods and talk to animals.
    One day she found a mysterious cave.
    """

    generator = MarkovChainTextGenerator()
    generator.train(sample_text)
    print(generator.generate(start_word="princess", length=15))
