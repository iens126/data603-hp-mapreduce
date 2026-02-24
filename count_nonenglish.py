from mrjob.job import MRJob
import re

WORD_RE = re.compile(r"[\w']+")


with open("english3.txt") as file:
    english_words = set(line.strip().lower() for line in file)

class MRCountNonEnglish(MRJob):
    # DOB: 01/26/2001
    def mapper(self, _, line):
        for word in WORD_RE.findall(line):
            w = word.lower()

            if len(w) <= 2:
                continue

            if w not in english_words:
                yield w, 1

    def reducer(self, word, counts):
        yield word, sum(counts)

if __name__ == '__main__':
    MRCountNonEnglish.run()
