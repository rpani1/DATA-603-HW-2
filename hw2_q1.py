# my birthday is 04/06/2004

from mrjob.job import MRJob
import string

class MapReduceCount(MRJob):

    #map
    def mapper(self, _, line):
        #making words lowercase
        line = line.lower()
        #fixing curly quotes and dashes from pdf extraction
        line = line.replace("“", "")
        line = line.replace("”", "")
        line = line.replace("’", "'")
        line = line.replace("-", " ")
        line = line.translate(str.maketrans("", "", string.punctuation))

        #splitting line into words
        for word in line.split():
            yield (word, 1)

    #reduce
    def reducer(self, word, counts):
        yield (word, sum(counts))

if __name__ == "__main__":
    MapReduceCount.run()
