"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def linia():
    d = Dibuix("linia-a-linia", 410, "Cinc gigues passen per un portàtil de vuit",
        "Amb read, tot el fitxer es carrega a la memòria. Recorrent el fitxer línia a línia, només n'hi ha una a la memòria cada vegada, i es desa només el resum.")
    d.zona(28, 62, 744, 116, "f.read()", "v"); d.full(80, 124, VERMELL); d.text(80, 164, "5 GB", 14, pes=700); d.linia([(110, 124), (250, 124)], VERMELL, 9, fletxa=False); d.linia([(250, 124), (296, 124)], VERMELL, 4, fletxa=True); d.caixa(300, 88, 250, 76, VERMELL, VERMELL, 8); d.text(425, 122, "Memòria plena", 16, "#ffffff", pes=700); d.text(425, 144, "5 GB i més", 13, "#ffffff"); d.creu(590, 126); d.text(612, 131, "l'equip s'arrossega", 14, VERMELL, "start", 600)
    d.zona(28, 194, 744, 116, "for linia in f:", "t"); d.full(80, 256, TEAL); d.text(80, 296, "5 GB", 14, pes=700)
    for i in range(6): d.caixa(122 + i * 29, 250, 22, 10, TEAL, TEAL, 3)
    d.caixa(300, 220, 250, 76, FONS, TEAL, 8, 2); d.caixa(312, 232, 92, 52, TEAL_C, TEAL, 6); d.text(358, 262, "una línia", 14, TEAL, pes=700); d.text(476, 253, "comptador", 14, pes=600); d.text(476, 272, "per adreça", 13, SUAU); d.be(590, 258); d.text(612, 263, "gairebé no creix", 14, TEAL, "start", 600)
    d.nota(326, "with tanca el fitxer encara que hi hagi un error, i errors='replace' evita que un byte estrany aturi l'anàlisi.", "Si el que desa creix amb cada línia (una llista amb totes), torna a ser el cas de dalt.")
    return d


def fora():
    d = Dibuix("dades-de-fora", 420, "Entre el que ve de fora i el teu programa, una porta",
        "Fitxers, API, formularis i noms d'equip són dades de fora. Passen per una comprovació de format, tipus i valors permesos. Després, cap a una consulta amb paràmetres o una ordre amb llista, mai enganxades a una cadena.")
    for i, t in enumerate(("Fitxers", "Respostes d'API", "Formularis", "Noms d'equip")): y = 92 + i * 48; d.caixa(28, y - 18, 160, 36, VERMELL_C, VERMELL, 7, 1.6); d.text(108, y + 5, t, 14, VERMELL, pes=700); d.linia([(190, y), (258, 164 + (y - 164) * .5)], VERMELL, 2.4, fletxa=True)
    d.caixa(262, 74, 232, 180, TEAL_C, TEAL, 10, 2.2); d.text(378, 98, "Comprova en entrar", 16, TEAL, pes=700)
    for i, t in enumerate(("format: json.loads, safe_load", "tipus: és un nombre?", "valors: és a la llista?", "mida: no és massa gran?")): d.be(286, 124 + i * 32); d.text(306, 129 + i * 32, t, 13, anc="start")
    for y, t, s in ((104, "Base de dades", "WHERE nom = ?"), (164, "Ordre del sistema", "['ping', '-c1', nom]"), (224, "Pantalla o informe", "text, mai codi")): d.linia([(498, y), (556, y)], TEAL, 2.8, fletxa=True); d.caixa(560, y - 25, 212, 50, FONS, TEAL, 8, 1.7); d.text(666, y - 4, t, 14, TEAL, pes=700); d.text(666, y + 15, s, 13, mono=True)
    d.caixa(28, 272, 744, 44, VERMELL_C, VERMELL, 8, 1.7); d.creu(54, 294); d.text(78, 299, "eval, exec, pickle.loads i yaml.load poden executar el que hi ha a dins: mai amb dades de fora", 14, VERMELL, "start", 600)
    d.nota(332, "El que es passa a part no es pot convertir en ordre: ni a SQL ni al sistema.", "Si no compleix, es rebutja i s'apunta. No s'intenta «arreglar» el que ha enviat un desconegut.")
    return d


desa(linia, fora)
