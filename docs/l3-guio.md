# L3 · Un guió que es pot deixar sol

!!! abstract "En 1 minut"
    Quan l'executi `cron` a les tres, no hi haurà ningú mirant. Ha de dir què ha passat amb el **codi de sortida**, escriure els errors on toca i no quedar-se penjat.

## L'esquelet

```python
#!/usr/bin/env python3
"""Què fa, en una línia."""
import argparse, sys

def calcula(linies):
    ...                      # la feina, sense print ni fitxers

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('fitxer')
    p.add_argument('--minim', type=int, default=5)
    a = p.parse_args()
    try:
        with open(a.fitxer, encoding='utf-8') as f:
            r = calcula(f)
    except OSError as e:
        print(f'Error: {e}', file=sys.stderr)
        return 2
    print(r)
    return 1 if r else 0

if __name__ == '__main__':
    sys.exit(main())
```

`argparse` et regala `--help`, comprova que `--minim` sigui un número i dona un error clar.

## Codis de sortida

| Codi | Al nostre curs |
| --- | --- |
| 0 | Tot bé, res a dir |
| 1 | He trobat alguna cosa |
| 2 | No he pogut fer la feina |

La diferència entre 1 i 2 és vital: **«no he trobat atacs» i «no he pogut llegir el fitxer» no poden ser el mateix**.

## Excepcions

```python
>>> def a_port(text):
...     try:
...         p = int(text)
...     except ValueError:
...         return None
...     return p if 0 < p < 65536 else None
>>> a_port('443'), a_port('hola'), a_port('99999')
(443, None, None)

```

!!! danger "🔒 L'except que ho amaga tot"
    ```python
    try:
        comprova_copia()
    except:
        pass
    ```
    La còpia pot portar sis mesos fallant. Captura **només** l'error que esperes, i si no el saps resoldre, deixa'l pujar.

## Registrar

`print` és per al resultat. Per explicar què passa, `logging`:

```python
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logging.info('Processats %d fitxers', n)
```

Va a l'error estàndard, i `systemd` ho recull. **Mai** no hi escriguis contrasenyes, tokens ni peticions senceres.

## Escriure fitxers sense mig fer

Si es talla la llum mentre escrius, queda un fitxer a mitges. Escriu-ne un de nou i canvia'l de cop:

```python
import os, tempfile
with tempfile.NamedTemporaryFile('w', dir=carpeta, delete=False, encoding='utf-8') as f:
    f.write(text)
os.replace(f.name, desti)
```

## Comprova què has après

??? question "El guió torna 0 quan el fitxer no existeix. Quin risc té?"
    La vigilància ho pren per «tot bé». Un registre que ha desaparegut pot ser justament el senyal d'un intrús.

??? question "Per què separar calcula() de main()?"
    Per poder-la provar amb quatre línies inventades, i per fer-la servir des d'un altre guió.
