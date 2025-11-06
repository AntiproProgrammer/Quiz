
namn = input("Vad heter du? ")
print(f"Hej {namn} och välkommen till spelet!")

import random
hemligt_tal = random.randint(1, 10)

for försök in range(1, 4):
    gissning = int(input(f"Försök {försök}: Gissa talet: "))
    
    if gissning == hemligt_tal:
        print("Rätt gissat!")
        break 
    else:
        print("Fel gissat.")
else:
    print(f"Tyvärr, du har slut på försök. Det rätta talet var {hemligt_tal}.")