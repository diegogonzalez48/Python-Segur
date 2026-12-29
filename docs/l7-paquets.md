# L7 · Paquets d'altres

!!! abstract "En 1 minut"
    `pip install` baixa i **executa codi** d'un desconegut amb els teus permisos. Instal·la'n pocs, coneguts, amb versió fixada i **no el mateix dia que surten**.

## Un cas de fa pocs dies

El 22 de desembre de 2026, algú va publicar una versió dolenta de `pymilvus`, un paquet oficial i molt baixat. No era un nom semblant: era **el de debò**, publicat pel **mecanisme automàtic del projecte**. La 3.0.6 robava credencials només de fer `import`. La van retirar en poc més de mitja hora.

Dos dies després va passar amb `adalflow`. Què ho hauria evitat?

| Mesura | Ho atura? |
| --- | --- |
| Mirar que el nom estigui ben escrit | No: era el bo |
| Mirar que sigui un projecte conegut | No |
| Comprovar que ve del repositori oficial | No |
| **Esperar una setmana** abans d'instal·lar una versió nova | **Sí** |
| **Versions i empremtes fixades** | **Sí**, si ja en tenies una de bona |

## Esperar

Amb un pip recent:

```bash
pip install --uploaded-prior-to P7D requests
```

`P7D` vol dir «publicat fa més de 7 dies». Dependabot té el mateix amb `cooldown`, i és com estan configurats els repositoris d'aquests cursos.

L'excepció són els pegats de seguretat urgents: aquests, mirant-los.

## Fixar

```bash
pip install pip-tools
echo "requests" > requirements.in
pip-compile --generate-hashes requirements.in         # fa requirements.txt
pip install --require-hashes -r requirements.txt
```

Amb `--require-hashes`, si el fitxer del servidor canvia encara que sigui un byte, no s'instal·la.

## Abans d'afegir-ne un

- [ ] **Cal?** Per a una petició HTTP, `urllib`. Cada paquet en porta d'altres.
- [ ] Nom **exacte**, copiat de la documentació oficial. Hi ha noms gairebé iguals esperant una falta.
- [ ] Te l'ha dit una IA? Comprova que existeixi. A vegades se'ls inventen, i hi ha qui registra el nom inventat.
- [ ] Qui el manté? Quan va ser l'última versió?
- [ ] És a `apt`? `python3-…` el revisa i l'actualitza la distribució.

## Vigilar

```bash
pip install pip-audit && pip-audit -r requirements.txt
```

Diu si alguna versió té fallades **conegudes**. No detecta un paquet dolent d'avui.

!!! danger "🔒 Si n'has instal·lat un de dolent"
    Desinstal·lar-lo **no n'hi ha prou**: el codi ja s'ha executat. Tracta-ho com un [incident](https://diegogonzalez48.github.io/Incidents-Segurs/): aïlla l'equip i canvia **totes** les credencials que tenia a l'abast (claus SSH, tokens, núvol, navegador).

## Comprova què has après

??? question "Per què esperar una setmana funciona?"
    Perquè aquests casos se solen descobrir en hores o dies. Deixes que ho trobin els que ho miren tot, i tu instal·les el que ha sobreviscut.

??? question "Tens versions fixades sense empremtes. Què et falta?"
    La garantia que el fitxer és el mateix que vas provar. La versió és un nom; l'empremta és el contingut.
