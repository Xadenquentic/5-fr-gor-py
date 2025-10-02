import os 
import random
import math

correct = 0
incorrect = 0
correct_1 = correct + 1

print("What year was the computer invented?: ",
      "1940s = A", "1960s = B", "1980s = C",  "1920s = D",)
question_1 = input("")

if question_1 in ["A", "a"]:
    print("Correct")
    correct_1 = correct + 1
else:
    print("Incorrect")
    incorrect_1 = incorrect - 1  # moved inside else

#__________________________________________________________


print("When did internet become generally available for anyone: ",
      "1980s = A", "1960s = B", "2000s = C",  "1990s = D",)


question_2 = input("")

if question_2 in ["D", "d"]:
    print("Correct")
    correct_1 = correct + 1
else:
    print("Incorrect")
    incorrect_1 = incorrect - 1
#__________________________________________________________

print("What gender dominated computer work"
      "when it first came around", "A = Women" "B = Men")


question_3 = input("")

if question_3 in ["A", "a"]:
    print("Correct")
    correct_1 = correct + 1
else:
    print("Incorrect")
    incorrect_1 = incorrect - 1

#__________________________________________________________


print("Have you ever used hole cards to control computers"
      "A = Yes" "B = No")


question_4 = input("")

if question_4 in ["Yes", "yes", "Y", "y" "Ja", "ja", "J", "j", "sure", "Sure",]:
    print("Correct")
    correct_1 = correct + 1
else:
    print("Incorrect")
    incorrect_1 = incorrect - 1

#__________________________________________________________

print("who invented hole cards?" "A = Charles Babbage"
      "B = Ada Lovelace" "C = Alan Turing" "D = Herman Hollerith")


question_5 = input("")

if question_5 in ["B", "b"]:
    print("Correct")
    correct_1 = correct + 1
else:
    print("Incorrect")
    incorrect_1 = incorrect - 1





# Slutet
result = correct_1 if question_1 in ["A", "a"] else incorrect - 1

print("Congratulations, you got", 
      result,"/ 5 correct")
