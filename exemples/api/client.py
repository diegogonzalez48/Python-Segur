#!/usr/bin/env python3
"""Llegeix tot l'inventari de l'API.  Ús: LAB_TOKEN=... client.py [http://127.0.0.1:8765]"""
import json, os, random, sys, time, urllib.error, urllib.request

TORNA_HI = {429, 502, 503, 504}


class ErrorAPI(Exception):
    pass


def demana(url, token, intents=5, espera=time.sleep):
    for i in range(intents):
        r = urllib.request.Request(url, headers={'Authorization': f'Bearer {token}'})
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code not in TORNA_HI:
                raise ErrorAPI(f'{e.code} a {url}') from None        # un 401 no s'arregla insistint
            pausa = float(e.headers.get('Retry-After') or 0)
        except (urllib.error.URLError, TimeoutError):
            pausa = 0
        if i < intents - 1:
            espera(max(pausa, min(2 ** i, 30) * random.uniform(.5, 1)))
    raise ErrorAPI(f'{url}: {intents} intents i no respon')


def tots(base, token, **k):
    pagina, vistes = 1, 0
    while pagina:
        d = demana(f'{base}/equips?pagina={pagina}', token, **k)
        yield from d['equips']
        pagina, vistes = d['seguent'], vistes + 1
        if vistes > 1000:
            raise ErrorAPI('massa pàgines: segurament és un bucle')


if __name__ == '__main__':
    token = os.environ.get('LAB_TOKEN')
    if not token:
        sys.exit('Falta la variable LAB_TOKEN')
    try:
        equips = list(tots(sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8765', token))
    except ErrorAPI as e:
        sys.exit(f'Error: {e}')
    print(f"{len(equips)} equips; sense suport: {', '.join(e['nom'] for e in equips if not e['suport'])}")
