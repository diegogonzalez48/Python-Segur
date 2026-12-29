# Lab 2 · El guió heretat

**90 minuts, en parelles.** `heretat.py` porta tres anys en marxa i «mai ha donat problemes». Hi ha **vuit forats**.

```python
--8<-- "exemples/lab2/heretat.py"
```

## Part A · Llegeix (20 min)

Sense executar res, marca els vuit i digues **què podria fer algú** amb cadascun.

## Part B · Ataca (10 min)

```bash
python3 exemples/lab2/ataca.py exemples/lab2/heretat.py
```

```text
ENTRA  ordre injectada al ping
ENTRA  codi dins de la configuració
…
Entren 8 de 8 atacs; 0 coses trencades
```

Els atacs només creen un fitxer buit en una carpeta temporal.

## Part C · Arregla (60 min)

```bash
cp exemples/lab2/heretat.py meu.py
python3 exemples/lab2/ataca.py meu.py
```

L'objectiu: `Entren 0 de 8 atacs; 0 coses trencades`. La segona part importa igual: una funció que sempre dona error és seguríssima i no serveix de res.

??? tip "Pistes"
    | Forat | Lliçó |
    | --- | --- |
    | Ordre | [L4](../l4-ordres.md) |
    | Configuració, sessió, SQL, carpeta | [L6](../l6-dades.md) |
    | Contrasenya i token | [L6](../l6-dades.md), última taula |
    | Clau | [L5](../l5-api.md) |

??? success "Una solució"
    ```python
    --8<-- "proves/heretat_bo.py"
    ```

## Part D · I ara què?

1. La clau `sk-lab-…` ha estat tres anys al repositori. N'hi ha prou de treure-la del codi?
2. Les contrasenyes estan desades en MD5. Com passes a `scrypt` sense demanar a tothom que la canviï?

??? success "Respostes"
    1. No: continua a l'historial de Git i als portàtils de tothom. Cal **anul·lar-la** i fer-ne una de nova.
    2. Quan algú entra bé, tens la contrasenya un moment: la tornes a desar amb `scrypt`. Als que no entrin en uns mesos, els la fas canviar. Una alternativa immediata és passar `scrypt` per sobre del MD5 desat.

!!! note "Per al docent"
    La solució és pública. Per avaluar, afegeix-hi un forat propi (per exemple, un `except: pass`) i demana que expliquin cada canvi.
