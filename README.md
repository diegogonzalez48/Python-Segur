# Python segur

**🌐 Web: <https://diegogonzalez48.github.io/Python-Segur/>**

Python per a qui administra sistemes: llegir registres, parlar amb API i fer eines que no es puguin girar en contra teva. Només biblioteca estàndard. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0373, 0374, 0376, C037, C038 i 0379). Unes 15 hores.

| Carpeta | Què fa |
| --- | --- |
| `exemples/registres` | Resum de contrasenyes fallides |
| `exemples/api` | API de laboratori que falla a posta, i un client que ho aguanta |
| `exemples/lab1` | Corrector del detector, amb registres nous cada vegada |
| `exemples/lab2` | Mòdul **mal fet a propòsit** i vuit atacs |
| `proves` | Proves i solucions |

## Proves

```bash
python3 proves/prova.py
```

També executa els exemples `>>>` de les lliçons. A GitHub, amb Ubuntu 26.04, quan canvien els guions i l'1 de cada mes.

**No provat:** Windows i macOS, i els laboratoris amb alumnat.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
