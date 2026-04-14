## šeit ir visas preces un to cenas, ko var iegādāties veikalā
cenradis = {"ābols": 10, "bumbieris": 15, "ķirsis": 5, "vīnogas": 8}

## Šī funkcija ļauj lietotājam pirkt preci, ja tā ir pieejama veikalā. Ja prece nav pieejama, tiek izvadīts atbilstošs paziņojums.
def pirkt_lietu(nosaukums):
    if nosaukums in cenradis:
        cena = cenradis[nosaukums]
        print(f"Jūs nopirkāt {nosaukums} par {cena}$.")
    else:
        print(f"Prece '{nosaukums}' nav pieejama veikalā.")

## Galvenā cilpa, kas ļauj lietotājam turpināt pirkt preces, līdz viņš izlemj pārtraukt programmu.
while True:
    print("Laipni lūdzam veikalā! Mēs piedāvājam šādas preces:")
    print(", ".join(cenradis.keys()))
    pirkt_lietu(input("Ievadiet preces nosaukumu, kuru vēlaties pirkt: "))  
