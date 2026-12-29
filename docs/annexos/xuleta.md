# A · Full de referència

| Vull… | Codi |
| --- | --- |
| Llegir línia a línia | `with open(f, encoding='utf-8', errors='replace') as h: for l in h:` |
| Llegir i escriure JSON | `json.load(h)` · `json.dump(d, h, indent=2, ensure_ascii=False)` |
| Llegir CSV | `for fila in csv.DictReader(h):` |
| Configuració TOML | `tomllib.load(open(f, 'rb'))` |
| Comptar | `collections.Counter(x)` |
| Agrupar | `collections.defaultdict(list)` |
| Adreces i xarxes | `ip_address('10.0.0.5') in ip_network('10.0.0.0/24')` |
| Ara, amb fus | `datetime.now(timezone.utc)` |
| Empremta d'un fitxer | `hashlib.file_digest(open(f, 'rb'), 'sha256').hexdigest()` (3.11) |
| Variable d'entorn | `os.environ['NOM']` |
| Executar una ordre | `subprocess.run([...], check=True, timeout=10, capture_output=True, text=True)` |
| Token aleatori | `secrets.token_hex(32)` |

## Errors habituals

| Diu | Mira |
| --- | --- |
| `IndentationError` | Espais i tabuladors barrejats |
| `KeyError` | La clau no hi és: `.get()` |
| `TypeError: 'NoneType'…` | `re.search` no ha trobat res |
| `UnicodeDecodeError` | `encoding=` i `errors=` |
| `ModuleNotFoundError` | L'entorn virtual no està activat |
| `can't compare offset-naive and offset-aware datetimes` | Una data té fus i l'altra no |
| `externally-managed-environment` | Estàs fora de l'entorn virtual |

## Abans de donar un guió per bo

- [ ] `timeout` a cada petició i a cada ordre
- [ ] Cap `shell=True`, `eval` ni `pickle` amb dades de fora
- [ ] Cap secret al codi, als arguments ni als registres
- [ ] Codi de sortida diferent per a «res» i «no he pogut»
- [ ] Una prova amb dades lletges
