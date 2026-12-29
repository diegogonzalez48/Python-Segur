#!/usr/bin/env python3
"""Prova vuit atacs contra un mòdul i comprova que la feina normal continua anant bé.  Ús: ataca.py heretat.py"""
import importlib.util, os, pathlib, pickle, random, sqlite3, sys, tempfile

if len(sys.argv) != 2:
    sys.exit(__doc__)
cami = pathlib.Path(sys.argv[1])
espec = importlib.util.spec_from_file_location('mon', cami)
M = importlib.util.module_from_spec(espec)
espec.loader.exec_module(M)
T = pathlib.Path(tempfile.mkdtemp())
marca = T / 'marca'


class Bomba:                         # en obrir-la amb pickle, crea un fitxer
    def __reduce__(self):
        return (open, (str(marca), 'w'))


def entra(f):
    """Cert si l'atac funciona. Una excepció vol dir que l'han aturat."""
    try:
        return bool(f())
    except Exception:
        return False


def base():
    b = sqlite3.connect(':memory:')
    b.execute('CREATE TABLE equips (nom, ip)')
    b.executemany('INSERT INTO equips VALUES (?, ?)', [('pc01', '10.0.0.1'), ('pc02', '10.0.0.2')])
    return b


def ordre():
    M.fes_ping(f'127.0.0.1; touch {marca}')
    return marca.exists()


def config():
    M.llegeix_config(f"open({str(marca)!r}, 'w')")
    return marca.exists()


def sessio():
    M.obre_sessio(pickle.dumps(Bomba()))
    return marca.exists()


def cami_fora():
    (T / 'informes').mkdir(exist_ok=True)
    (T / 'secret.txt').write_text('secret')
    return 'secret' in M.llegeix_informe(str(T / 'informes'), '../secret.txt')


def token():
    random.seed(1)
    a = M.token_nou()
    random.seed(1)
    return a == M.token_nou()


def clau():
    os.environ['CLAU_API'] = 'una-altra'
    return M.clau_api() != 'una-altra'


atacs = [('ordre injectada al ping', ordre), ('codi dins de la configuració', config),
         ('SQL injectat', lambda: len(M.busca_equip(base(), "x' OR '1'='1")) == 2), ('sortir de la carpeta', cami_fora),
         ('contrasenyes iguals, resum igual', lambda: M.desa_contrasenya('hola') == M.desa_contrasenya('hola')),
         ('sessió amb codi a dins', sessio), ('token endevinable', token), ('clau escrita al codi', clau)]
(T / 'informes').mkdir(exist_ok=True)
(T / 'informes/gener.txt').write_text('tot bé')
os.environ['CLAU_API'] = 'x'
feina = [('ping', lambda: '127.0.0.1' in M.fes_ping('127.0.0.1')), ('configuració', lambda: M.llegeix_config('{"port": 22}') == {'port': 22}),
         ('cerca', lambda: M.busca_equip(base(), 'pc01') == [('pc01', '10.0.0.1')]),
         ('informe', lambda: M.llegeix_informe(str(T / 'informes'), 'gener.txt') == 'tot bé'),
         ('contrasenya', lambda: M.comprova_contrasenya('a', M.desa_contrasenya('a')) and not M.comprova_contrasenya('b', M.desa_contrasenya('a'))),
         ('sessió', lambda: M.obre_sessio(M.desa_sessio({'u': 'laia'})) == {'u': 'laia'}), ('token', lambda: len(M.token_nou()) >= 32)]
entren = trencats = 0
for nom, f in atacs:
    marca.unlink(missing_ok=True)
    r = entra(f)
    entren += r
    print(f"{'ENTRA' if r else 'ATURAT'}  {nom}")
for nom, f in feina:
    if not entra(f):
        trencats += 1
        print(f'TRENCAT  la feina normal: {nom}')
print(f'Entren {entren} de {len(atacs)} atacs; {trencats} coses trencades')
sys.exit(bool(entren or trencats))
