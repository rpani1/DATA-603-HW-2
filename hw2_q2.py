# 04/06/2004

from mrjob.job import MRJob
from spellchecker import SpellChecker
import string

class MapReduceNonEng(MRJob):

    #map
    def mapper(self, _, line):
        spell = SpellChecker()
        #making words lowercase
        line = line.lower()
        #fixing curly quotes and dashes from pdf extraction
        line = line.replace("“", "")
        line = line.replace("”", "")
        line = line.replace("’", "'")
        line = line.replace("-", " ")
        # spellchecker can't handle apostrophes
        line = line.replace("'s", " ")
        line = line.replace("'m", " am")
        line = line.replace("'re", " are")
        line = line.replace("n't", " not")
        line = line.replace("'ll", " will")
        line = line.replace("'ve", " have")
        line = line.replace("'d", " would")
        line = line.translate(str.maketrans("", "", string.punctuation))
        
        #splitting lines into words and keeping words not in dict
        for word in line.split():
            if word not in spell:
                yield (word, 1)
    #reduce
    def reducer(self, word, counts):
        yield (word, sum(counts))

if __name__ == "__main__":
    MapReduceNonEng.run()

    
