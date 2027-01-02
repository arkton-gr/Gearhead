"""Ανανεώνει την πολιτική ασφαλείας (CSP) του index.html. Τρέχει μετά από κάθε αλλαγή στον κώδικα: επιτρέπεται μόνο το script με αυτό ακριβώς το αποτύπωμα."""
import base64, hashlib, re, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = p.read_text()
js = re.findall(r'<script>(.*?)</script>', s, re.S)
assert len(js) == 1 and not re.search(r'\son[a-z]+="', s), 'θέλει ένα μόνο inline script και κανένα on…=""'
h = base64.b64encode(hashlib.sha256(js[0].encode()).digest()).decode()
csp = ("default-src 'none'; script-src 'self' 'sha256-%s'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; media-src 'self' data: blob:; "
       "connect-src 'self' https://goqmjxzoewxltzyyufvr.supabase.co; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'none'" % h)
tag = f'<meta http-equiv="Content-Security-Policy" content="{csp}"><meta name="referrer" content="strict-origin-when-cross-origin">'
s = re.sub(r'<meta http-equiv="Content-Security-Policy".*?<meta name="referrer"[^>]*>', '', s)
p.write_text(s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + tag, 1))
print(h)
