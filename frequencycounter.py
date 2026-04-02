#Frequency counter using python
# a frequency counter is a technique used to count how many times an element appears  in the given data
'''
common frequency counters:
Numbers
characters
words
Lines in  a file
IP Addresses in logs
'''
#basic counter
from collections import Counter
data = [1,2,3,4,5,5]
freq = {}
for item in data:
    if item in freq:
        freq[item] += 1
    else:
        freq[item] = 1
print(freq)

#using collections module
freq = Counter(data)
print(freq)

#frequency counter for words
text = input("Enter any text:")
words = text.split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
print(freq)

#frequency counter from a file
#open a file  which we want to analyze
with open("data.txt", "r") as f:
    text = f.read()

words = text.split()
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
print(freq)


