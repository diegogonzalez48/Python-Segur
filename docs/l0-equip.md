# L0 · Preparar l'equip

!!! abstract "En 1 minut"
    El Python del sistema és **del sistema**: Ubuntu el fa servir per a les seves eines. Els teus paquets van a part, en un entorn virtual.

## Mirar què hi ha

```bash
python3 --version
which python3
```

## Un entorn per projecte

```bash
sudo apt install python3-venv
mkdir eines && cd eines
python3 -m venv .venv
source .venv/bin/activate        # a Windows: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
deactivate                       # per sortir
```

`.venv` és una carpeta. Si s'espatlla, l'esborres i la tornes a fer. No la pugis a Git.

!!! danger "🔒 Dues coses que no es fan"
    - **`sudo pip install`**: executa codi de desconeguts com a administrador i barreja fitxers amb els d'`apt`.
    - **`--break-system-packages`**: el nom ja ho diu.

    Per instal·lar una eina que faràs servir com a ordre, `pipx install nom`.

## Escriure i executar

Tres maneres:

| Manera | Per a què |
| --- | --- |
| `python3` i prou | Provar una línia. Surt amb `exit()` |
| `python3 guio.py` | Un guió desat |
| Visual Studio Code | Quan passi de deu línies |

Fes el primer, `hola.py`:

```python
#!/usr/bin/env python3
nom = input('Com et dius? ')
print(f'Hola, {nom}')
```

## Comprova què has après

??? question "Has trencat l'entorn virtual provant coses. Què fas?"
    Esborrar la carpeta `.venv` i crear-la de nou. El sistema no se n'ha assabentat.

??? question "Un tutorial diu «sudo pip install X». Què fas tu?"
    Un entorn virtual i `pip install X` a dins, sense `sudo`. I abans, mirar què és X: [L7](l7-paquets.md).
