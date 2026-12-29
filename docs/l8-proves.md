# L8 · Proves

!!! abstract "En 1 minut"
    Una prova és un guió que diu si l'altre encara funciona. Sense, cada canvi és una aposta. Amb deu línies ja en tens una.

## Amb `unittest`

Ja ve amb Python. Desa-ho com a `test_resum.py` al costat de `resum.py`:

```python
import unittest
from resum import compta

FALLADA = 'x sshd[1]: Failed password for root from 10.0.0.1 port 5 ssh2'

class Proves(unittest.TestCase):
    def test_compta(self):
        self.assertEqual(compta([FALLADA, FALLADA]), [('10.0.0.1', 2, 1)])

    def test_soroll(self):
        self.assertEqual(compta(['', 'qualsevol cosa']), [])

if __name__ == '__main__':
    unittest.main()
```

```bash
python3 -m unittest
```

Fora d'aquí trobaràs molt `pytest`: la mateixa idea, amb menys lletra.

## Què provar

| Prova | Exemple |
| --- | --- |
| El cas normal | Dues fallades: compta 2 |
| Res | Fitxer buit |
| **La frontera** | Exactament 5 fallades, si el límit és 5 |
| El lleig | Línia trencada, IPv6, un byte estrany |
| **L'atac** | Un usuari que es diu `x from 10.0.0.9 port 1` |

L'última és la que converteix un curs de Python en un curs de Python **segur**. Els [vuit atacs del lab 2](labs/lab2.md) són això: proves que intenten fer mal.

!!! tip "Cada error, una prova"
    Quan trobis una fallada, escriu **primer** la prova que la demostra, mira com falla i després arregla-la. Aquella fallada ja no tornarà sense que te n'assabentis.

## Exemples que es comproven sols

Els blocs `>>>` d'aquestes pàgines els executa `doctest`:

```python
>>> def suma_ports(a, b):
...     """Prova petita."""
...     return a + b
>>> suma_ports(22, 80)
102

```

```bash
python3 -m doctest docs/l1-minim.md && echo "tot bé"
```

## Que ho faci una màquina

A GitHub, a cada canvi. És el que fa aquest repositori amb `.github/workflows/exemples.yml`. Com muntar-ho, a [Git segur](https://diegogonzalez48.github.io/Git-Segur/).

I dues revisions que troben errors sense executar res: `ruff check` (estil i errors) i `bandit` (seguretat). Passa el segon per `exemples/lab2/heretat.py`. Quants dels vuit problemes troba?

## Comprova què has après

??? question "Totes les proves passen. El codi és correcte?"
    És correcte per al que has provat. Les proves demostren que hi ha errors, no que no n'hi ha.

??? question "Per què la prova de la frontera és tan útil?"
    Perquè és on ens equivoquem: `>` en lloc de `>=`. Amb 4 i amb 60 funcionen tots dos.
