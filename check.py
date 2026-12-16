import base64, hashlib, json, re, subprocess, sys
from pathlib import Path
html = Path('public/index.html').read_text()
script, = re.findall('<script>(.*?)</script>', html, re.S)
if re.search(r'\\bon\\w+\\s*=', html, re.I):
    sys.exit('Inline event handler found')
subprocess.run(['node', '--check'], input=script, text=True, check=True)
digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
headers = {
    'Content-Security-Policy': f"default-src 'none'; script-src 'sha256-{digest}'; style-src 'unsafe-inline'; connect-src https://en.wikipedia.org https://www.wikidata.org https://openlibrary.org https://api.crossref.org; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
    'Referrer-Policy': 'no-referrer',
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()'
}
config = {'outputDirectory':'public','headers':[{'source':'/(.*)','headers':[{'key':k,'value':v} for k,v in headers.items()]}]}
p = Path('vercel.json')
if '--update' in sys.argv:
    p.write_text(json.dumps(config, indent=2)+'\n')
if json.loads(p.read_text()) != config:
    sys.exit('Security configuration or script hash mismatch')
print('Syntax and security configuration OK')
