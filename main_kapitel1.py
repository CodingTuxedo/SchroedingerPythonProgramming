#KAPITEL 1

#ich möchte meine prinzessin damit begrüßen und sage hier hallo und name
mein_text= "hallo emma"
#nun möchte ich das der text auch angezeigt wird
print (mein_text)
#fertig



#einfacher ist das hier
print ("hallo emma")
#fertig

#erste übung in zwei zeilen drucken
begruessung= "hallo"
ort= "welt"

#anzeigen von unserer ersten übung
print (begruessung)
print (ort)
#fertig

#zweite übung damit ich verstehe wie das print funktioniert
erstes_wort= "pauli"
zweites_wort= "baxle y"

ergebnis= erstes_wort +" "+ zweites_wort
print (ergebnis)
print (erstes_wort + " und " + zweites_wort)

#aufgabe von emma:
katze1= "pauli"
katze2= "baxley"
#sep= "und"

print (katze1,katze2, sep=' und ')

#neue aufgabe von emma
rain= "regen"
sun= "sonne"
weather= (rain,sun)
wetter = rain + " " + sun
for i in weather:
    print (i)

print (wetter, sep=' & ', end='\n')
print (rain, sun, sep=' & ', end=' -- ')

print (rain, sun, sep=' & ')


#juhu noch eine übung
Cat= "Pauli"
Cat2= "baxley"
essen= "mag"

print (Cat, end=' ')
print (essen, end=' ')
print (Cat2)

#fertig mit der welt

#Abschlussübung von Emma
human1 = "Emma"
human2 = "Max"
cat12 = "Bapfi"
cat22 = "Bauli"

# Aufgabe 1: Auf der cmd (Kommandozeile) soll folgendes zu sehen sein: "Pauli und Baxley sind Kater von Max und Emma."
# Beachte:
#   - Wenn vorhanden, verwende eine passende Variable für Ausdrücke im Ergebnis.
#   - Du darfst die Werte der Variablen nicht einfach umschreiben.
cat1= "Baxley"
cat2= "Pauli"
print (cat2, "und", cat1, "sind Kater von", human2, "und", human1)

# Aufgabe 2: Das gleiche Ergebnis wie in Aufgabe 1, jedoch soll nach jedem Wort ein Rufzeichen sein.
# Beachte:
#   - Du darfst die Werte der Variablen nicht einfach umschreiben.
a= "!"
b= "sind Kater von"
print (cat2,a, "und",a, cat1,a,b, human2,a, "und!", human1,a)
print (cat2, "und",cat1,b,human2, "und",human1, sep="!")

# Aufgabe 3: Auf der cmd (Kommandozeile) soll folgendes zu sehen sein: "Pauli und Baxley sind Kater. Sie sind Kater von Max und Emma."
# Beachte:
#   - Verwende zwei print() statements

print (cat2, "und", cat1, "sind Kater.", end=" ")
print ("Sie sind Kater von", human2, "und", human1)

#übung aus dem buch, wo wir etwas mit mathe machen, eine print berechnung.
print (42+12.0*False)

#nun soll ich eine zeichenkette machen da dies eine Ausnahme darstellt im Rahmen von strings mit integer zu multiplizieren
zeichenkette= "-"*10
print (zeichenkette)
#na bitte geht doch :)

#nun werden wir ein paar übungen zum thema datentypen konvertieren machen
#übung 1
eine_zahl= int("42")+23
print (eine_zahl)

#übung 2
ein_text= "42"+str(23)
print (ein_text)

#übung 3
eggs= 20
spam= "Jeder Tag hat "+str(4+eggs)+" Stunden"
print (spam)

#übung 4
eggs= int("2"+"4")
spam= "Jeder Tag hat "+str(eggs+12)+" Stunden"
print (spam)


#nächstes Abteil mit typ zuordnung
eingabe= "Hallo"
if type(eingabe)==str:
    print ("Ein String")

#übung 1
spam1= "10"*42
spam= int("42")> 30
egg= 12.0*3
ergebnis= spam*egg
print (ergebnis)
#---------------------------------------------------------------------------------------------------------------------
#KAPITEL 2
