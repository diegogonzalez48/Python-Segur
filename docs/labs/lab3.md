# Lab 3 · L'API antipàtica

**75 minuts.** Una API d'inventari amb 47 equips que fa com les de debò: demana token, dona les dades de deu en deu, diu «massa peticions» i de tant en tant falla.

## Engega-la

```bash
LAB_TOKEN=prova python3 exemples/api/servidor.py
```

## Part A · Mira-la (15 min)

```bash
curl -i http://127.0.0.1:8765/equips
curl -i -H "Authorization: Bearer prova" http://127.0.0.1:8765/equips
```

Repeteix la segona cinc vegades. Quins codis surten? Què hi ha a la capçalera del 429? Com saps que hi ha més pàgines?

## Part B · El teu client (45 min)

**Sense mirar** `client.py`, fes un guió que escrigui quants equips hi ha i quins no tenen suport. Ha de:

- [ ] Llegir el token d'una variable d'entorn, i dir-ho clar si no hi és.
- [ ] Tenir `timeout`.
- [ ] Recórrer totes les pàgines.
- [ ] Respectar `Retry-After` i tornar a provar els 503.
- [ ] **No** insistir amb un 401.
- [ ] No ensenyar mai el token en un error.

Resultat correcte: **47 equips; sense suport: pc07, pc14, pc21, pc28, pc35 i pc42**.

## Part C · Trenca'l (15 min)

1. Atura el servidor a mig fer. El guió es queda penjat o ho explica?
2. Posa un token dolent. Quant triga a rendir-se?
3. `ps aux | grep client` mentre s'executa. S'hi veu el token?

Compara'l ara amb `exemples/api/client.py`. Què fa que el teu no faci, i al revés?

## Repte

Fes que desi el resultat en un CSV i que, l'endemà, digui **què ha canviat**: equips nous, desapareguts o que han perdut el suport.
