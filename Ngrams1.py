import spacy
from nltk import ngrams

nlp=spacy.load("en_core_web_sm")
sentence4="""MAchine Learning (ML) is the scientific study of algorithms and statistical models
that computer system use to perform a specific task without 
using explicit instruction,relying on patterns and inference instead.it is seen as a subject of artificial intelligence."""
doc=nlp(sentence4)
unigrams=ngrams(doc,1)
print(list(unigrams))
bigrams=ngrams(doc,2)
print(list(bigrams))
trigrams=ngrams(doc,3)
print(list(trigrams))