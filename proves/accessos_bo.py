"""Una solució del lab 1."""
import collections, datetime as dt, json, re, sys

LINIA = re.compile(r'^(\S+) \S+ sshd\[\d+\]: (Failed|Accepted) password for .* from (\S+) port')


def sospitoses(linies, minim=5, finestra=dt.timedelta(minutes=10)):
    fallades, trobades = collections.defaultdict(collections.deque), set()
    for linia in linies:
        if not (m := LINIA.match(linia)):
            continue
        try:
            hora = dt.datetime.fromisoformat(m[1])
        except ValueError:
            continue
        cua = fallades[m[3]]
        while cua and hora - cua[0] > finestra:
            cua.popleft()
        if m[2] == 'Failed':
            cua.append(hora)
        elif len(cua) >= minim:
            trobades.add(m[3])
    return sorted(trobades)


if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8', errors='replace') as f:
            r = sospitoses(f)
    except (OSError, IndexError) as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(2)
    print(json.dumps(r))
    sys.exit(1 if r else 0)
