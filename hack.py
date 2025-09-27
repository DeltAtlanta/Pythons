import os
import platform
import time

print("Hello, World! We are Anonymous")

print("""
         ______
      .-        -.
     /            \\
    |,  .-.  .-.  ,|
    | )(_o/  \o_)( |
    |/     /\     \|
    (_     ^^     _)
     \__|IIIIII|__/
      | \IIIIII/ |
      \          /
       `--------`
""")


print("")
print("Vous devez virer 10000$ sur ce RIB -> 12345678900")
print("Nous avons le controle total sur votre PC")


rep1 = input("Vous voulez PAYER ou être HACKÉ? (ecrivez payer ou hacker)-->  ")

if rep1 == "payer": 
    print("Sage décision")
else:
    print("Vous avez fait le mauvais choix, say bye bye")
    time.sleep(3)
    if platform.system() == "Windows":
        os.system("shutdown /s /t 0")
    elif platform.system() == "Darwin":  # macOS
        os.system("pmset sleepnow")
    else:
        print("Commande non prise en charge pour ce système d'exploitation.")

# ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓██████▓▒░░▒▓███████▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓██████▓▒░  ░▒▓██████▓▒░   ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓████████▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒
