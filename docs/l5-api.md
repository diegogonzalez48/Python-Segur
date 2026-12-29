# L5 · API i secrets

!!! abstract "En 1 minut"
    Una API falla: va lenta, diu «massa peticions» o cau. Un bon client **posa límit de temps, torna a provar amb seny i no ensenya mai el token**.

## Una petició

```python
import json, os, urllib.request

token = os.environ['LAB_TOKEN']
r = urllib.request.Request('http://127.0.0.1:8765/equips',
                           headers={'Authorization': f'Bearer {token}'})
with urllib.request.urlopen(r, timeout=5) as resp:
    dades = json.load(resp)
```

La biblioteca `requests` és més còmoda i molt habitual. Aquí fem servir la que ja ve amb Python per no dependre de res. L'oblit típic és el mateix a totes dues: **`timeout`**. Sense, pot esperar per sempre.

## Què fer amb cada error

| Resposta | Vol dir | Torno a provar? |
| --- | --- | --- |
| 401, 403 | Token dolent o sense permís | **No.** Insistir et pot bloquejar |
| 404 | No existeix | No |
| 429 | Massa peticions | Sí, quan digui `Retry-After` |
| 502, 503, 504 | Té un mal moment | Sí, esperant cada cop més |
| Sense resposta | Xarxa | Sí, si és una **lectura** |

!!! warning "Compte amb repetir escriptures"
    Has enviat «crea l'usuari» i no ha contestat. S'ha creat o no? Repetir-ho pot crear-ne dos. Mira primer si hi és, o fes servir una clau d'idempotència si l'API en té.

Esperar 1, 2, 4, 8 segons, amb una mica d'**atzar**: si cent equips esperen exactament igual, tornen tots alhora i la tomben una altra vegada.

```python
--8<-- "exemples/api/client.py"
```

## On va el token

| Lloc | |
| --- | --- |
| Al codi | ❌ Acaba a Git, i a Git s'hi queda |
| Com a argument | ❌ Es veu amb `ps` i a l'historial |
| A l'adreça (`?token=…`) | ❌ Queda als registres del servidor i dels proxys |
| Variable d'entorn | ✔ Per a la majoria de casos |
| Fitxer amb permisos `600`, o credencials de `systemd` | ✔ Per a serveis |
| Gestor de secrets | ✔✔ Quan n'hi ha molts |

I que tingui el **mínim permís**: per llegir l'inventari, un token de només lectura.

!!! danger "🔒 verify=False i companyia"
    `requests.get(url, verify=False)` o `ssl._create_unverified_context()` accepten qualsevol servidor, i li **regales el token**. Si és una CA interna, digues-li quina: `ssl.create_default_context(cafile='arrel.crt')`. Detall a [Certificats segurs](https://diegogonzalez48.github.io/Certificats-Segurs/).

## Paginació

Moltes API donen els resultats de deu en deu. El guió que se n'oblida diu «hi ha 10 equips» i ningú sospita. Mira sempre si hi ha camp de «següent», i posa un **màxim** per si l'API et fa donar voltes.

## Comprova què has après

??? question "El client rep un 401 i torna a provar cinc vegades. Quin problema té?"
    No servirà de res i pot bloquejar el compte o fer saltar una alerta. Un error de permís s'explica i s'atura.

??? question "Al missatge d'error hi surt la petició sencera. Què hi ha a dins?"
    La capçalera `Authorization`, amb el token. El nostre client només diu el codi i l'adreça, i la prova ho comprova.
