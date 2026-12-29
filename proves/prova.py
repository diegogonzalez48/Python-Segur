"""Prova els guions i els exemples «>>>» de les lliçons.  Ús: python3 proves/prova.py   (només biblioteca estàndard)"""
import doctest, os, pathlib, subprocess, sys, threading
import http.server

arrel = pathlib.Path(__file__).resolve().parent.parent
os.chdir(arrel)
sys.path[:0] = ['exemples/api', 'exemples/registres']
import client, resum, servidor

n = 0


def be(cond, text):
    global n
    if not cond:
        sys.exit(f'FALLA · {text}')
    n += 1
    print(f'BÉ {n} · {text}')


def codi(*a):
    return subprocess.run([sys.executable, *a], capture_output=True, text=True)


exemples = 0
for f in sorted(pathlib.Path('docs').rglob('*.md')):
    r = doctest.testfile(str(f.resolve()), module_relative=False, optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE, encoding='utf-8')
    if r.failed:
        sys.exit(f'FALLA · {f}: {r.failed} exemples')
    exemples += r.attempted
be(exemples >= 40, f'{exemples} exemples de les lliçons donen el que hi diu')
linies = ['x sshd[1]: Failed password for invalid user admin from 198.51.100.1 port 5 ssh2'] * 3 + ['soroll', 'x sshd[1]: Failed password for root from 2001:db8::1 port 5 ssh2']
be(resum.compta(linies) == [('198.51.100.1', 3, 1), ('2001:db8::1', 1, 1)], 'resum: IPv4, IPv6 i soroll')
trampa = ['x sshd[1]: Failed password for invalid user x from 10.0.0.9 port 1 ssh2 from 198.51.100.7 port 51022 ssh2']
be(resum.compta(trampa) == [('198.51.100.7', 1, 1)], "resum: l'atacant no pot acusar una altra adreça")
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), servidor.API)
threading.Thread(target=s.serve_forever, daemon=True).start()
url, pauses = f'http://127.0.0.1:{s.server_port}', []
be(len(list(client.tots(url, servidor.TOKEN, espera=pauses.append))) == 47, 'client: els 47 equips, amb errors pel mig')
be(any(p >= 1 for p in pauses), 'client: respecta Retry-After')
pauses.clear()
try:
    list(client.tots(url, 'dolent', espera=pauses.append))
    be(False, '401')
except client.ErrorAPI as e:
    be('401' in str(e) and not pauses and 'dolent' not in str(e), 'client: amb un 401 no insisteix ni ensenya el token')
be(codi('exemples/lab1/comprova.py', 'proves/accessos_bo.py').returncode == 0, 'lab 1: la solució passa')
be(codi('exemples/lab1/comprova.py', 'exemples/registres/resum.py').returncode == 1, 'lab 1: un guió que no toca suspèn')
r = codi('exemples/lab2/ataca.py', 'exemples/lab2/heretat.py')
be('Entren 8 de 8 atacs; 0 coses' in r.stdout, 'lab 2: al codi heretat hi entren els vuit')
r = codi('exemples/lab2/ataca.py', 'proves/heretat_bo.py')
be('Entren 0 de 8 atacs; 0 coses' in r.stdout, 'lab 2: a la solució, cap')
print(f'{n} de 10')
