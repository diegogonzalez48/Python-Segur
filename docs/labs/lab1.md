# Lab 1 · Qui ha entrat?

**2 hores.** Comptar errors és fàcil i no diu gaire: internet falla contrasenyes tot el dia. El que importa és **qui ha fallat moltes vegades i després ha encertat**.

## L'encàrrec

Escriu `accessos.py`, que rep un fitxer de registre i:

- Troba les adreces amb un `Accepted password` precedit de **5 o més** `Failed password` **de la mateixa adreça en els 10 minuts anteriors**.
- Escriu per pantalla **només** una llista JSON ordenada: `["203.0.113.10"]`, o `[]`.
- Torna `1` si n'hi ha cap, `0` si no, i `2` si no pot llegir el fitxer, amb un missatge clar.
- No s'atura amb línies trencades.

Una línia té aquest aspecte:

```text
2027-02-05T08:28:24+00:00 srv01 sshd[4999]: Accepted password for suport from 203.0.113.10 port 56181 ssh2
```

## Comprova-ho

```bash
python3 exemples/lab1/comprova.py accessos.py
```

Fa registres **nous cada vegada**, amb tres trampes: molt soroll sense cap encert, una persona que s'equivoca tres cops i una altra que falla sis cops **repartits en hores**. Ha de sortir `5 de 5`, i més d'un cop.

## Per passos

1. Llegeix i imprimeix només les línies de contrasenya.
2. Extreu hora, resultat i adreça.
3. Guarda les hores de les fallades de cada adreça.
4. En un `Accepted`, compta quantes són de fa menys de 10 minuts.
5. Afegeix arguments, errors i codis de sortida.

??? tip "Pista: l'estructura"
    Un diccionari `adreça → llista d'hores`. `collections.defaultdict(list)` t'estalvia mirar si ja existeix.

??? tip "Pista: la finestra"
    ```python
    recents = [h for h in fallades[ip] if hora - h <= timedelta(minutes=10)]
    ```

??? success "Una solució"
    ```python
    --8<-- "proves/accessos_bo.py"
    ```

    Fa servir una cua (`deque`) i treu les hores velles a mesura que avança: amb milions de línies, la memòria no creix.

## Per pensar

1. L'atacant prova una contrasenya cada tres minuts. El detectes? Què canviaries, i què et costaria?
2. I si fa servir cent adreces diferents?
3. Què faries amb el resultat: avisar o bloquejar? Què passa si algú provoca que bloquegis l'adreça del director?

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| `5 de 5`, repetit | 50 % |
| Càlcul separat de fitxers i pantalla | 20 % |
| Dues proves pròpies, una d'elles de frontera | 20 % |
| Preguntes | 10 % |
