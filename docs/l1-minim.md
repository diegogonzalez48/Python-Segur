# L1 · El mínim per llegir codi

!!! abstract "En 1 minut"
    Variables, llistes, diccionaris, `if`, `for` i funcions. Amb això es fa el 90 % de les eines d'administració.

## Valors

```python
>>> port = 22
>>> servidor = 'srv01'
>>> f'{servidor}:{port}'
'srv01:22'
>>> port == '22'
False

```

L'última línia és l'error més habitual: el **número** 22 no és el **text** `'22'`. El que ve d'un fitxer sempre és text:

```python
>>> int('22') == port
True

```

## Llistes i diccionaris

```python
>>> ports = [22, 80, 443]
>>> ports[0], ports[-1], len(ports)
(22, 443, 3)
>>> 80 in ports
True
>>> serveis = {'ssh': 22, 'https': 443}
>>> serveis['ssh']
22
>>> print(serveis.get('ftp'))
None

```

`serveis['ftp']` donaria un error; `.get('ftp')` dona `None`. Fes servir el primer si **hi ha de ser** i el segon si **pot no ser-hi**.

## Decidir i repetir

El que va a dins s'escriu quatre espais a la dreta. No és estètica: és la sintaxi.

```python
>>> for p in [22, 23, 443]:
...     if p == 23:
...         print(p, 'Telnet: malament')
...     else:
...         print(p, 'bé')
22 bé
23 Telnet: malament
443 bé

```

Filtrar una llista en una línia:

```python
>>> [p for p in [22, 8080, 443, 3000] if p < 1024]
[22, 443]

```

## Text

```python
>>> linia = '  laia:x:1001:1001::/home/laia:/bin/bash\n'
>>> camps = linia.strip().split(':')
>>> camps[0], camps[-1]
('laia', '/bin/bash')
>>> '/bin/bash'.endswith('sh')
True

```

## Funcions

```python
>>> def es_privada(ip):
...     """Cert si l'adreça és privada."""
...     import ipaddress
...     return ipaddress.ip_address(ip).is_private
>>> es_privada('10.10.10.11')
True
>>> es_privada('8.8.8.8')
False

```

!!! tip "No escriguis el que ja existeix"
    `ip.startswith('10.')` s'oblida de 172.16.x i d'IPv6. `ipaddress` ja ve amb Python i ho sap tot. Abans d'escriure una comprovació, busca-la a la biblioteca estàndard.

## Dues trampes

```python
>>> def afegeix(x, llista=[]):      # MALAMENT: la llista es comparteix entre crides
...     llista.append(x)
...     return llista
>>> afegeix('a')
['a']
>>> afegeix('b')
['a', 'b']

```

Fes servir `llista=None` i crea-la a dins. I l'altra:

```python
>>> a = [1, 2]
>>> b = a
>>> b.append(3)
>>> a
[1, 2, 3]

```

`b = a` no copia: són dos noms per a la mateixa llista. Per copiar, `b = a.copy()`.

## Exercicis

1. De `/etc/passwd`, ensenya els usuaris amb UID de 1000 o més.
2. Fes una funció que rebi una llista de ports i digui quins són de xifrat obligatori (22, 443, 993, 465).

??? success "Una solució del primer"
    ```python
    with open('/etc/passwd', encoding='utf-8') as f:
        for linia in f:
            nom, _, uid, *_ = linia.split(':')
            if int(uid) >= 1000:
                print(nom, uid)
    ```
