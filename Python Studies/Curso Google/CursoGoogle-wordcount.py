#!/usr/bin/python3
# Copyright 2010 Google Inc.
# Licensed under the Apache License, Version 2.0
# http://www.apache.org/licenses/LICENSE-2.0

# Google's Python Class
# http://code.google.com/edu/languages/google-python-class/

"""Wordcount exercise
Google's Python class

The main() below is already defined and complete. It calls print_words()
and print_top() functions which you write.

1. For the --count flag, implement a print_words(filename) function that counts
how often each word appears in the text and prints:
word1 count1
word2 count2
...

Print the above list in order sorted by word (python will sort punctuation to
come before letters -- that's fine). Store all the words as lowercase,
so 'The' and 'the' count as the same word.

2. For the --topcount flag, implement a print_top(filename) which is similar
to print_words() but which prints just the top 20 most common words sorted
so the most common word is first, then the next most common, and so on.

Use str.split() (no arguments) to split on all whitespace.

Workflow: don't build the whole program at once. Get it to an intermediate
milestone and print your data structure and sys.exit(0).
When that's working, try for the next milestone.

Optional: define a helper function to avoid code duplication inside
print_words() and print_top().

"""
import sys
import re #import file
from collections import Counter

# +++your code here+++
# Define print_words(filename) and print_top(filename) functions.
# You could write a helper utility function that reads a file
# and builds and returns a word/count dict for it.
# Then print_words() and print_top() can just call the utility function.
def read_file(filename:str) -> list:
  string = """We are not what we should be
  We are not what we need to be
  But at least we are not what we used to be
  -- Football Coach'
  """
  #print (string)
  word_list = string.lower().split()
  #print (word_list)
  new_dict = dict()

  #iterar palavras
  for w in word_list:
    #tenta ler valor da chave w, se chave não existir adiciona a chave w com valor zero
    dict_value = int(new_dict.setdefault(w,0))
    new_dict.update({w:dict_value+1})
    #print(w, ':', new_dict.get(w))

  #transformar dict em list de set (grupo palavra / count)
  new_list = list()
  for i in new_dict:
    new_list.append([i,new_dict.get(i)])
  new_list = sorted(new_list,key=lambda x:x[1], reverse=True)
  #print('new list', new_list)
 
  return new_list

def read_file_2 (filename:str) -> Counter:
  """f = open(filename, 'r', encoding='utf-8')
  word_list = re.findall(r'\w+', f.read().lower())
  f.close()"""
  word_list = re.findall(r'\w+', open(filename, 'r', encoding='utf-8').read().lower())
  contador = Counter(word_list)
  return contador

def print_words(filename:str):
  print ('print_words file:', filename)
  #new_list = read_file(filename)
  #for word in new_list:
  #  print(word)  
  new_counter = read_file_2(filename)
  for word, count in new_counter.items():
    print(word, count)  

def print_top(filename:str):
  print ('print_top file:', filename)
  #new_list = read_file(filename)
  #top_list = new_list[:6]
  new_counter = read_file_2(filename)
  top_list = new_counter.most_common(5)
  for word in top_list:
   print(word)  

###
# This basic command line argument parsing code is provided and
# calls the print_words() and print_top() functions which you must define.
def main():  
  print(sys.argv[0],sys.argv[1],sys.argv[2])
  if len(sys.argv) != 3:
    print('usage: ./wordcount.py {--count | --topcount} file')
    sys.exit(1)

  option = sys.argv[1]
  filename = sys.argv[2]
  if option == '--count':
    print_words(filename)
  elif option == '--topcount':
    print_top(filename)
  else:
    print('unknown option: ' + option)
    sys.exit(1)

if __name__ == '__main__':
  main()
