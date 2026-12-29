#!/usr/bin/env python3
"""Una API d'inventari inventada i una mica antipàtica, només a 127.0.0.1.  Ús: servidor.py [PORT]
Demana un token, dona els resultats per pàgines, a vegades diu «massa peticions» i a vegades falla."""
import hmac, http.server, json, os, sys, urllib.parse

TOKEN = os.environ.get('LAB_TOKEN', 'token-del-laboratori')
EQUIPS = [{'id': i, 'nom': f'pc{i:02}', 'ip': f'10.10.20.{i}', 'suport': i % 7 != 0} for i in range(1, 48)]


class API(http.server.BaseHTTPRequestHandler):
    peticions = 0

    def respon(self, codi, cos, **cap):
        dades = json.dumps(cos).encode()
        self.send_response(codi)
        for k, v in {'Content-Type': 'application/json', 'Content-Length': len(dades), **cap}.items():
            self.send_header(k.replace('_', '-'), str(v))
        self.end_headers()
        self.wfile.write(dades)

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        if u.path != '/equips':
            return self.respon(404, {'error': 'no existeix'})
        if not hmac.compare_digest(self.headers.get('Authorization', ''), f'Bearer {TOKEN}'):
            return self.respon(401, {'error': 'token dolent'})
        API.peticions += 1
        if API.peticions % 4 == 2:
            return self.respon(429, {'error': 'massa peticions'}, Retry_After=1)
        if API.peticions % 4 == 0:
            return self.respon(503, {'error': 'torna-hi'})
        pag = int(urllib.parse.parse_qs(u.query).get('pagina', ['1'])[0])
        tros = EQUIPS[(pag - 1) * 10:pag * 10]
        self.respon(200, {'equips': tros, 'seguent': pag + 1 if pag * 10 < len(EQUIPS) else None})

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f'API a http://127.0.0.1:{port}/equips', flush=True)
    http.server.ThreadingHTTPServer(('127.0.0.1', port), API).serve_forever()
