import random
import time
right = 1
points = 0
# reads words into list
f = open("valid_words.txt")
validWords = f.readlines()
validWords = [x.strip() for x in validWords]
f.close()
print('ready....')
print('set....')
print('Go!')
letter = []
for i in range(7):
  letter.append(chr(random.randint(97,122)))
print('Your random letters are\n' + str(letter))
for i in range(5040):
  word = input('enter a word: ')
  right = 1
  if word in validWords:
    if(len(word) > 2) and (len(word) < 8):
      for j in word:
        if not j in letter:
          right = 0
          print('invalid, you are not using the correct letters')
          break
  else:
    print('invalid, not a word')
    right = 0
  
  if right == 1:
    points += len(word)
    print('Valid word! Your score: ' + str(points))
