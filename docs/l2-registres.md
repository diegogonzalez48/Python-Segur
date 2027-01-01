# L2 · Fitxers i registres

!!! abstract "En 1 minut"
    Obre amb `with`, llegeix **línia a línia** i extreu amb una expressió regular. Un fitxer de 5 GB passa per un portàtil de 8.

## Obrir

[![Amb read tot va a la memòria; línia a línia només n'hi ha una cada vegada](assets/images/linia-a-linia.svg){ width="800" loading=lazy }](assets/images/linia-a-linia.svg)

```python
with open('auth.log', encoding='utf-8', errors='replace') as f:
    for linia in f:
        ...
```

| Tros | Per què |
| --- | --- |
| `with` | Tanca el fitxer encara que hi hagi un error |
| `encoding='utf-8'` | A Windows, el valor per defecte pot ser un altre |
| `errors='replace'` | Un byte estrany no ha d'aturar l'anàlisi. **Un atacant n'hi pot posar** |
| `for linia in f` | Una línia cada vegada. `f.read()` ho carregaria tot |

## Extreure

```python
>>> import re
>>> linia = 'sshd[812]: Failed password for invalid user admin from 198.51.100.7 port 51022 ssh2'
>>> m = re.search(r'Failed password for (?:invalid user )?(\S+) from (\S+) port', linia)
>>> m[1], m[2]
('admin', '198.51.100.7')
>>> print(re.search(r'Accepted', linia))
None

```

Si no troba res, torna `None`. Comprova-ho sempre abans de fer `m[1]`.

| Patró | Vol dir |
| --- | --- |
| `\d+` | Un dígit o més |
| `\S+` | Tot fins a l'espai |
| `( )` | El que vull guardar |
| `(?: )?` | Pot ser-hi o no, i no ho guardo |

!!! danger "🔒 L'atacant escriu dins dels teus registres"
    El nom d'usuari d'un intent fallit **el tria ell**. Pot intentar entrar com a `x from 10.0.0.9 port 1` perquè la teva eina acusi una altra adreça. El patró d'aquí dalt hi cau:

    ```python
    >>> import re
    >>> linia = 'Failed password for invalid user x from 10.0.0.9 port 1 from 198.51.100.7 port 51022 ssh2'
    >>> re.search(r'(\S+) from (\S+) port', linia)[2]
    '10.0.0.9'
    >>> re.search(r'(.*) from (\S+) port \d+ ssh2$', linia)[2]
    '198.51.100.7'

    ```

    La solució és lligar el patró al **final** de la línia (`$`), que l'escriu el servidor.

## Comptar

```python
>>> from collections import Counter
>>> c = Counter(['10.0.0.1', '10.0.0.9', '10.0.0.1'])
>>> c.most_common(1)
[('10.0.0.1', 2)]

```

## Dates

Compara **dates**, no textos, i sempre amb fus horari:

```python
>>> from datetime import datetime, timedelta
>>> a = datetime.fromisoformat('2027-02-05T02:28:24+01:00')
>>> b = datetime.fromisoformat('2027-02-05T01:30:00+00:00')
>>> b - a
datetime.timedelta(seconds=96)
>>> b - a < timedelta(minutes=10)
True

```

Com a text, `a` semblaria posterior a `b`.

## Tot junt

```python
--8<-- "exemples/registres/resum.py"
```

```bash
python3 exemples/registres/resum.py /var/log/auth.log --minim 10 --csv sortida.csv
```

## Comprova què has après

??? question "Per què compta() rep línies i no el nom del fitxer?"
    Perquè així serveix per a un fitxer, per a l'entrada estàndard i per a una llista curta en una prova. És la separació entre **calcular** i **llegir**.

??? question "El fitxer té una línia amb bytes que no són UTF-8. Què passa sense errors='replace'?"
    `UnicodeDecodeError` i el guió s'atura a mig fer. Algú podria provocar-ho a posta per amagar el que ve després.
