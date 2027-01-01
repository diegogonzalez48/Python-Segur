# L6 · Dades de fora

!!! abstract "En 1 minut"
    Tot el que no has escrit tu és **de fora**: fitxers, API, formularis, noms d'equip. Es comprova en entrar, i es fan servir formats que només porten dades, no codi.

## Formats que executen codi

[![Les dades de fora es comproven en entrar i es passen a part, mai com a codi](assets/images/dades-de-fora.svg){ width="800" loading=lazy }](assets/images/dades-de-fora.svg)

```python
>>> eval('2 + 2')                   # sembla còmode…
4
>>> eval("__import__('os').getcwd() != ''")      # …i executa el que sigui
True

```

| Mai amb dades de fora | En lloc seu |
| --- | --- |
| `eval`, `exec` | `json.loads` |
| `pickle.loads` | `json` |
| `yaml.load` sense carregador segur | `yaml.safe_load` |

```python
>>> import json
>>> json.loads('{"port": 22}')['port']
22
>>> json.loads("__import__('os')")
Traceback (most recent call last):
...
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

```

La documentació de Python avisa que `pickle` no és segur amb dades en què no confies: obrir-ne un pot executar qualsevol cosa. Molts **models d'IA** es distribueixen així: vegeu [IA segura](https://diegogonzalez48.github.io/IA-Segura/).

## Bases de dades: els interrogants

```python
>>> import sqlite3
>>> bd = sqlite3.connect(':memory:')
>>> _ = bd.execute('CREATE TABLE equips (nom, ip)')
>>> _ = bd.execute("INSERT INTO equips VALUES ('pc01', '10.0.0.1')")
>>> nom = "x' OR '1'='1"
>>> bd.execute(f"SELECT * FROM equips WHERE nom = '{nom}'").fetchall()     # MALAMENT
[('pc01', '10.0.0.1')]
>>> bd.execute('SELECT * FROM equips WHERE nom = ?', (nom,)).fetchall()    # BÉ
[]

```

Amb l'interrogant, la base de dades sap que allò és una **dada**. No intentis «netejar» les cometes tu.

## Camins de fitxer

```python
>>> from pathlib import Path
>>> base = Path('/srv/informes')
>>> def segur(nom):
...     cami = (base / nom).resolve()
...     return cami.is_relative_to(base)
>>> segur('gener.txt'), segur('../../etc/passwd'), segur('/etc/passwd')
(True, False, False)

```

La tercera sorprèn: `base / '/etc/passwd'` és `/etc/passwd`. La base desapareix.

## Fitxers comprimits

Un `.tar` pot portar fitxers que volen sortir de la carpeta. Des de **Python 3.14**, `extractall()` ho filtra per defecte. En versions anteriors (moltes encara en servei) demana-ho: `t.extractall(desti, filter='data')`. I limita la mida: 1 MB comprimit poden ser 10 GB.

## Contrasenyes i tokens

| Necessites | Fes servir | No |
| --- | --- | --- |
| Un token | `secrets.token_hex(32)` | `random` |
| Desar una contrasenya | `hashlib.scrypt` amb sal, o Argon2 | MD5, SHA-256 sol |
| Comparar secrets | `hmac.compare_digest` | `==` |

`random` és per a jocs i simulacions: si es coneix l'estat, es pot predir tot el que ve.

```python
>>> import random
>>> random.seed(1); a = random.random()
>>> random.seed(1); a == random.random()
True

```

## Comprova què has après

??? question "La configuració la fan només els administradors. Puc fer servir eval?"
    No. N'hi ha prou que algú pugui escriure aquell fitxer per executar codi amb els permisos del teu guió. JSON o TOML fan la mateixa feina.

??? question "Per què no val «treure les cometes» del text abans de posar-lo a la consulta?"
    Perquè sempre queda un cas: altres cometes, codificacions, números sense cometes. El paràmetre separa ordre i dada de debò.
