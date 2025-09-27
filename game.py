import os
import time

print("\n" * 8)

print("Hello, you have 5 min to play. If you make a mistake, you’re pc will shutdown...")
print("")
print("You have to write which of this words is the intruder.")
print("")
print("Recently, lately, soon, often, generally, usually, never, always, seldom, friendly")

rep1 = input("Which word is the intruder? -->  ")

if rep1 == "friendly":
    print("Correct")
else: 
    print("That's the wrong answer, say bye bye")
    time.sleep(3)
    os.system("pmset sleepnow")



print("Second exercise")

rep2 = input("Guesse a title of this list -->  ")

if rep2 == "adjectives of frequency" or rep2 == "adverbs": 
    print("correct")
else:
    print("That's the wrong answer, say bye bye")
    time.sleep(3)
    os.system("pmset sleepnow")


print("\n" * 7)
print("Third exercise")
print("Translate (in french) in the order, the words you saw before")
print("For remember, the order is : recently, lately, soon, often, generally, usually, never, always, seldom, friendly")

rep3 = input("your answer -->  ")

if rep3 == "récemment, dernièrement, bientôt, souvent, généralement, habituellement, jamais, toujours, rarement, amical":
    print("correct")
    print("Congratulation, you win")
else:
    print("That's the wrong answer, say bye bye")
    time.sleep(3)
    os.system("pmset sleepnow")

# ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓██████▓▒░░▒▓███████▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓██████▓▒░  ░▒▓██████▓▒░   ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓████████▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒

