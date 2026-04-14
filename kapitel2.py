#KAPITEL 2

##wir schreiben in diesem Kapitel ein einfaches "Kassensystem".
##Weil es wegen der Berechnung besser ist verwenden wir float da der Preis nicht immer ganze Zahlen umfässt.

#preis= float(input('Gib den Preis ein: '))
#zahlung= float(input('Der Kunde zahlt: '))

##damit es schöner ist, soll ich nun die Werte der Variablen in einem eigenen Schritt konvertieren.
#preis= input('Gib den Preis ein: ')
#zahlung= input('Der Kunde zahlt: ')

#preis= float(preis)
#zahlung= float(zahlung)
##jetzt berechnen wir noch das Rückgeld
#rueckgeld= zahlung-preis
#print('Gegeben:', zahlung, 'Preis:', preis)
#print('Wechselgeld:', rueckgeld)

##Ende der Aufgabe

#ÜBUNG
#Ich soll nun in das System ein Rabatt einbauen in Höhe von 7%
preis= input('Gib den Preis ein: ')
rabatt_in_prozent= input('Rabatt in %: ')
preis= float(preis)
rabatt_in_prozent= float(rabatt_in_prozent)

rabatt_in_euro= preis/100*rabatt_in_prozent
neuer_preis= preis - rabatt_in_euro
print('Preis mit', rabatt_in_prozent,"% Rabatt ist", neuer_preis)

zahlung= input('Der Kunde zahlt: ')

preis= float(preis)
zahlung= float(zahlung)

rueckgeld= zahlung-neuer_preis
print('Gegeben:', zahlung, 'Preis:', neuer_preis)
print('Wechselgeld:', rueckgeld)
#Es funktioniert. Alles, was ich tun musste, war nur den "neuer_preis" einzutragen damit die Berechnung stimmt.


