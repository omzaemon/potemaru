# ぽてまる開発用アプリ（dev/index.html）を本体から作る。本体を直したら毎回実行する。
import re,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
s=(root/'index.html').read_text()
s=s.replace('<head>','<head><base href="../"><script>window.DEVAPP=1</script>',1)
s=s.replace('href="manifest.json"','href="dev-manifest.json"',1)
s=re.sub(r'<title>[^<]*</title>','<title>ぽてまる 開発</title>',s,1)
(root/'dev'/'index.html').write_text(s)
print('built dev/index.html')
