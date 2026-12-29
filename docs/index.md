# Python segur

Tens quaranta mil línies de registre i una pregunta: «ha entrat algú?». Amb Bash s'hi arriba. Amb Python s'hi arriba, es pot provar i d'aquí a un any encara s'entendrà. CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    No és un curs per ser programador. És per **administrar sistemes**: llegir registres, parlar amb API i fer eines petites que no es puguin girar en contra teva. Només amb la biblioteca estàndard.

## Quan Python i quan no

| Feina | Millor |
| --- | --- |
| Encadenar tres ordres | [Bash](https://diegogonzalez48.github.io/Bash-Segur/) |
| Administrar Windows | [PowerShell](https://diegogonzalez48.github.io/PowerShell-Segur/) |
| Configurar vint servidors igual | [Ansible](https://diegogonzalez48.github.io/Ansible-Segur/) |
| Analitzar text, JSON, dates; parlar amb una API; més de 50 línies | **Python** |

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Començar | [L0 · Preparar l'equip](l0-equip.md) | Instal·lar sense trencar el sistema | 30 min |
| | [L1 · El mínim](l1-minim.md) | Llegir i escriure codi senzill | 2 h |
| | [L2 · Fitxers i registres](l2-registres.md) | Treure dades d'un text gran | 90 min |
| | [L3 · Un guió que es pot deixar sol](l3-guio.md) | Arguments, errors i codis de sortida | 75 min |
| 2 · Parlar amb altres | [L4 · Executar ordres](l4-ordres.md) | Fer-ho sense injeccions | 60 min |
| | [L5 · API i secrets](l5-api.md) | Demanar, esperar i no filtrar claus | 90 min |
| | [L6 · Dades de fora](l6-dades.md) | Desconfiar del que arriba | 75 min |
| 3 · Mantenir-ho | [L7 · Paquets d'altres](l7-paquets.md) | No instal·lar un robatori | 60 min |
| | [L8 · Proves](l8-proves.md) | Canviar codi sense por | 60 min |
| 4 · Laboratoris | [Lab 1 · Qui ha entrat?](labs/lab1.md) | Fer un detector, amb corrector | 2 h |
| | [Lab 2 · El guió heretat](labs/lab2.md) | Tancar vuit forats | 90 min |
| | [Lab 3 · L'API antipàtica](labs/lab3.md) | Un client que aguanta | 75 min |

Unes **15 hores**. Curs curt, de 7 hores, per a qui ja sap programar: L2, L3, L4, L6 i lab 2.

## Què necessites

Python 3.10 o posterior. Ubuntu 26.04 ja porta el 3.14.

```bash
git clone https://github.com/diegogonzalez48/Python-Segur && cd Python-Segur
python3 --version
```

!!! tip "Els exemples s'executen sols"
    Els blocs amb `>>>` d'aquestes pàgines es proven automàticament: el que hi diu que surt és el que surt. Copia'ls sense els `>>>`.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
