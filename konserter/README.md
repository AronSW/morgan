# Konserter

Alt som ligger i denne mappen vises på https://morgan.werkland.no/konserter/.
Hver konsert er én mappe. Siden bygger seg selv: du trenger ikke skrive kode.

## Legg til en konsert

1. Lag en mappe på datamaskinen din og gi den navn med dato først, så tittel:
   `2026-11-28 Hvaltorvet, Tønsberg`
   (Datoen sorterer konsertene, nyeste øverst. Resten blir overskriften.)
2. Legg bildene i mappen, rett fra mobilen eller kameraet. Store bilder og iPhone-bilder (HEIC) går fint: de blir krympet og snudd riktig automatisk.
3. Gå til denne mappen på GitHub, trykk **Add file → Upload files**, og dra hele mappen inn i vinduet.
4. Trykk den grønne knappen **Commit changes**. Etter et par minutter er konserten på nettsiden.

## Video

Last opp videoen til YouTube (velg gjerne *Unlisted / Ikke oppført* om den ikke skal vises der) og lim inn lenken i en fil som heter `videoer.txt` i konsertmappen. Én lenke per linje, og skriv gjerne en tekst etter lenken:

```
https://youtu.be/abc123def45 Første låt
https://www.youtube.com/watch?v=xyz987uvw65 Ekstranummer
```

Vimeo-lenker virker også. Korte videoklipp (under 25 MB) kan legges rett i mappen som bilder, men alt større må på YouTube. GitHub tar ikke imot store filer.

## Valgfritt

- `info.txt` i konsertmappen: en kort tekst som vises under overskriften.
- Bildene vises i alfabetisk rekkefølge etter filnavn.

## Endre eller slette

- Legg til flere bilder: åpne konsertmappen på GitHub og bruk **Add file → Upload files** der.
- Endre tekst eller lenker: åpne filen og trykk blyanten.
- Slett et bilde: åpne bildet, trykk **⋯** oppe til høyre og **Delete file**.
