"""Eines d'inventari. ESTÀ MAL FET A PROPÒSIT: és el material del lab 2. No ho facis servir."""
import hashlib, os, pickle, random, subprocess

CLAU_API = 'sk-lab-4f9a1c77e2'


def fes_ping(equip):
    return subprocess.run(f'echo ping -c 1 {equip}', shell=True, capture_output=True, text=True).stdout


def llegeix_config(text):
    return eval(text)


def busca_equip(bd, nom):
    return bd.execute(f"SELECT nom, ip FROM equips WHERE nom = '{nom}'").fetchall()


def llegeix_informe(carpeta, nom):
    with open(os.path.join(carpeta, nom), encoding='utf-8') as f:
        return f.read()


def desa_contrasenya(contrasenya):
    return hashlib.md5(contrasenya.encode()).hexdigest()


def comprova_contrasenya(contrasenya, desada):
    return desa_contrasenya(contrasenya) == desada


def desa_sessio(dades):
    return pickle.dumps(dades)


def obre_sessio(cru):
    return pickle.loads(cru)


def token_nou():
    return ''.join(random.choice('abcdef0123456789') for _ in range(32))


def clau_api():
    return CLAU_API
