#!/usr/bin/env python3
"""Corregeix el lab 1: executa el teu guió amb registres nous cada vegada.  Ús: comprova.py el_teu_guio.py"""
import datetime as dt, json, pathlib, random, subprocess, sys, tempfile


def cas(r, atac=True, rar=False):
    """Registre inventat i la resposta correcta: adreces que encerten després de 5 fallades o més en 10 minuts."""
    base, linies, bones = dt.datetime(2027, 2, 5, 8, tzinfo=dt.timezone.utc), [], []

    def posa(seg, que, usuari, ip):
        t = base + dt.timedelta(seconds=seg)
        linies.append((t, f'{t.isoformat()} srv01 sshd[{r.randint(1000, 9999)}]: {que} password for {usuari} from {ip} port {r.randint(40000, 60000)} ssh2'))

    for i in range(3):                                      # soroll: molts errors i cap encert
        for _ in range(r.randint(10, 40)):
            posa(r.randint(0, 20000), 'Failed', 'invalid user admin', f'198.51.100.{i + 1}')
    for _ in range(3):
        posa(100 + _ * 20, 'Failed', 'laia', '10.10.20.8')  # una persona que s'equivoca
    posa(170, 'Accepted', 'laia', '10.10.20.8')
    for i in range(6):                                      # sis errors, però repartits en hores
        posa(i * 3000, 'Failed', 'pau', '10.10.20.9')
    posa(18100, 'Accepted', 'pau', '10.10.20.9')
    if atac:
        for k in range(r.randint(1, 3)):
            ip, ini, n = f'203.0.113.{k + 10}', r.randint(3000, 9000), r.randint(5, 60)
            for i in range(n):
                posa(ini + i * 5, 'Failed', 'suport', ip)
            posa(ini + n * 5, 'Accepted', 'suport', ip)
            bones.append(ip)
    if rar:
        linies.append((base, 'línia trencada \udcff sense hora'))
        linies.append((base, ''))
    return '\n'.join(t for _, t in sorted(linies, key=lambda x: x[0])) + '\n', sorted(bones)


def executa(guio, text):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / 'auth.log'
        f.write_text(text, encoding='utf-8', errors='surrogateescape')
        return subprocess.run([sys.executable, guio, str(f)], capture_output=True, text=True, timeout=20)


def main(guio):
    r = random.Random()
    proves = [('un atac', {}), ('cap atac', {'atac': False}), ('línies trencades', {'rar': True}), ('un altre cas', {})]
    be = 0
    for nom, k in proves:
        text, bones = cas(r, **k)
        p = executa(guio, text)
        try:
            meu = json.loads(p.stdout)
        except ValueError:
            meu = f"no és JSON: {(p.stdout or p.stderr)[-80:]!r}"
        ok = meu == bones and p.returncode == (1 if bones else 0)
        be += ok
        print(f'BÉ   {nom}' if ok else f'NO   {nom}: esperava {bones} i codi {1 if bones else 0}; has donat {meu} i codi {p.returncode}')
    p = subprocess.run([sys.executable, guio, '/no/existeix'], capture_output=True, text=True, timeout=20)
    ok = p.returncode == 2 and 'Traceback' not in p.stderr
    be += ok
    print('BÉ   fitxer que no existeix' if ok else 'NO   fitxer que no existeix: esperava codi 2 i un missatge clar, sense Traceback')
    print(f'{be} de 5')
    return be != 5


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
