#!/usr/bin/env python3
"""Compta contrasenyes fallides per adreça en un registre de SSH.

Ús: resum.py auth.log [--minim 5] [--csv sortida.csv]     («-» llegeix de l'entrada estàndard)
"""
import argparse, collections, contextlib, csv, re, sys

# «.*» i el «$» del final: si l'usuari es diu «x from 10.0.0.9 port 1», mana l'última adreça, que és la bona
FALLADA = re.compile(r'sshd\S*: Failed password for (?:invalid user )?(?P<usuari>.*) from (?P<ip>[0-9a-fA-F.:]+) port \d+ ssh2\s*$')


def compta(linies):
    """Rep qualsevol cosa que doni línies i no les guarda totes a la memòria."""
    per_ip = collections.Counter()
    usuaris = collections.defaultdict(set)
    for linia in linies:
        if m := FALLADA.search(linia):
            per_ip[m['ip']] += 1
            usuaris[m['ip']].add(m['usuari'])
    return [(ip, n, len(usuaris[ip])) for ip, n in per_ip.most_common()]


def main(args=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('fitxer')
    p.add_argument('--minim', type=int, default=5, help='no ensenya adreces amb menys fallades')
    p.add_argument('--csv', help='desa també un CSV')
    a = p.parse_args(args)
    with (contextlib.nullcontext(sys.stdin) if a.fitxer == '-' else open(a.fitxer, encoding='utf-8', errors='replace')) as f:
        files = [x for x in compta(f) if x[1] >= a.minim]
    for ip, n, u in files:
        print(f'{n:>6}  {u:>3} usuaris  {ip}')
    if a.csv:
        with open(a.csv, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows([('ip', 'fallades', 'usuaris'), *files])
    return 1 if files else 0


if __name__ == '__main__':
    sys.exit(main())
