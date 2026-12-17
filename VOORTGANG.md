01. python begrijpen						Afgerond
02. python en vs code installeren			Afgerond
03. eerste programma en terminal			Afgerond
04. variabelen en datatypes					Afgerond
05. invoer en strings						Afgerond
06. voorwaarden								Afgerond
07. herhalingen								Afgerond
08. lijsten en dictionaries					Afgerond
09. functies								Afgerond
10. debuggen								Afgerond
11. modules en imports						Afgerond
12. fouten afhandelen						Afgerond
13. json en bestanden						Afgerond
14. klassen en objecten						Afgerond
15. virtuele omgevingen en packages			Afgerond
16. testen en codekwaliteit					Afgerond
17. csv, http en api-basis					Afgerond
18. afronden en voorbereiden eindopdracht  	Afgerond

Module 1:

Beschrijf twee toepassingen van Python die niets met websites te maken hebben.

Python kan kleine/grote scripts uitvoeren waarmee je repeterende handelingen kan automatiseren.
Met Python kan je programma's schrijven, die van alles kunnen doen. Ik zelf vind het leuk om te experimenteren met een Tradingbot te maken in Python doordat Python allemaal libraries(al bestaande onderdelen) heeft, is het perfect daarvoor.

Leg het verschil uit tussen broncode (wat jij schrijft) en een interpreter (wat de code uitvoert).

De broncode is wat jijzelf schrijft/gebruikt in de gekozen taal, dit hoeft niet per se Python te zijn, dat zou ook: Ruby on rails, C++, C# kunnen zijn. 
Maar de broncode is voor ons makkelijker te schrijven dan de machine code/binair waar de interpreter het naar omzet voor de pc. 
Want een pc lijkt slim, maar kan alleen doen wat jij hem precies verteld, en de interpreter is de vertaler van mens naar pc.

Schrijf drie verschillen op tussen Python en de JavaScript die je eerder hebt gebruikt.
1. Python kan voor verschillende doeleinden worden gebruikt bijv: scripts, programma's, websites. Waarbij JavaScript vooral voor websites is bedoeld.
2. Python kan gebruik maken van libraries waardoor er al bestaande stukken code zijn, die je kan gebruiken voor je eigen code. Waardoor het sneller werkt, en je niet alles zelf hoeft te ontwerpen/bedenken. Bij JavaScript ben je op jezelf aangewezen.
3. JavaScript is meer voor front-end en Python meer voor backend.

Module 5 foutcode bewaren:

PS C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp> py module-05/invoer.py
Randy 
zeven
File "C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp\module-05\invoer.py", line 2, in <module>
    aantal = int(input("Hoeveel producten? "))
ValueError: invalid literal for int() with base 10: 'zeven'

5. Test het verschil tussen 5 / 2, 5 // 2 en 5 % 2; schrijf de betekenis in een commentaar.
5/2 : 5 gedeeld door 2 = 2.5
5//2: 5 gedeeld door 2 = 2 omdat de dubbele // betekend een ''gehele deling'' wat zorgt dat het antwoord 2 word.
5%2 : 5 gedeeld door 2 = 1 omdat de % alleen de restwaarde berekend. Bij 5 gedeeld door 2, past de waarde (2) er 2x in en blijft er 1 over, dus is 1 het antwoord (restwaarde)

Doorlopend project :
PS C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp> py module-05/invoer.py
Wat is je naam? Randy
Welke producten gekocht?Alienware laptops
Hoeveel producten? 21
Randy heeft 21 Alienware laptops gekocht.

Module 6

0 en 1 en 20 om te vergelijken:

PS C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp> py module-06/voorwaarden.py                    
Aantal: 0
Uitverkocht
PS C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp> py module-06/voorwaarden.py
Aantal: 1
Bijna op
PS C:\Users\henne\OneDrive\Bureaublad\Bootcamp\Python-bootcamp\python-bootcamp> py module-06/voorwaarden.py
Aantal: 20
Op voorraad

Test ook -1; leg uit waarom het voorbeeld dit al afwijst.

Dat komt door deze code:
if aantal < 0:
print("Ongeldig aantal")

Die zegt wanneer kleiner dan <0 word het een "ongeldig aantal", daarom word het afgekeurd.

Module 7

Verander range(1, 6) naar range(1, 11). Welke getallen verschijnen?
1,2,3,4,5,6,7,8,9,10

Module 12 

Schrijf in je notities het verschil tussen conversie en validatie.
Conversie: Bij conversie krijg je altijd een tekst en om daarmee te kunnen rekenen moet je het omzetten (converteren)
Validatie: Bij validatie word er eerst gecontroleerd of de gegevens bruikbaar zijn voor je gaat rekenen. 

Module 13:


Maak een tweede script dat producten.json leest en de productnamen toont.
Test wat er gebeurt als het bestand ontbreekt. Vang FileNotFoundError op en gebruik dan een lege
lijst.


Module 14

Leg in je eigen woorden uit wat het verschil is tussen een klasse en een object:

Een class is het voorbeeld voor de object, de object gebruikt de dingen die in de class staan. 


Moducle 16

AAA

=

Arrange: Zet de beginsituatie klaar, zoals een lege of gevulde dictionary.

Act: Roep de functie aan die je wilt.

Assert: Controleer of de uitkomst klopt.


Module 17

Bespreek wat een endpoint is en welke gegevens je terugverwacht.

Een endpoint is waar je script/programma een verzoek stuurt om bepaalde gegevens op te vragen of te sturen.

Module 18

Hier gestopt. Alles heb ik wel een keer gewijzigd vandaag, en gecommit, gepusht en verwijderd. 
Volgende stap word het aanleveren, en Tim op de hoogte stellen