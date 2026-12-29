"""Una solució del lab 2."""
import hashlib, hmac, json, os, pathlib, secrets, subprocess


def fes_ping(equip):
    if not equip or equip.startswith('-'):
        raise ValueError('nom d\'equip no vàlid')
    return subprocess.run(['echo', 'ping', '-c', '1', equip], capture_output=True, text=True, timeout=10).stdout


def llegeix_config(text):
    return json.loads(text)


def busca_equip(bd, nom):
    return bd.execute('SELECT nom, ip FROM equips WHERE nom = ?', (nom,)).fetchall()


def llegeix_informe(carpeta, nom):
    base = pathlib.Path(carpeta).resolve()
    cami = (base / nom).resolve()
    if not cami.is_relative_to(base):
        raise PermissionError('fora de la carpeta')
    return cami.read_text(encoding='utf-8')


def desa_contrasenya(contrasenya):
    sal = secrets.token_bytes(16)
    return sal.hex() + '$' + hashlib.scrypt(contrasenya.encode(), salt=sal, n=2**14, r=8, p=5).hex()


def comprova_contrasenya(contrasenya, desada):
    sal, bo = desada.split('$')
    meu = hashlib.scrypt(contrasenya.encode(), salt=bytes.fromhex(sal), n=2**14, r=8, p=5).hex()
    return hmac.compare_digest(meu, bo)


def desa_sessio(dades):
    return json.dumps(dades).encode()


def obre_sessio(cru):
    return json.loads(cru)


def token_nou():
    return secrets.token_hex(32)


def clau_api():
    return os.environ['CLAU_API']
