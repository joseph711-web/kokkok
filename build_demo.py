# 체험판(demo/index.html)을 index.html에서 만들어요. index.html을 고친 뒤 꼭 다시 실행하세요.
s=open('index.html',encoding='utf-8').read()
rep=[('<title>콕콕콕</title>','<title>콕콕콕 체험판</title>'),
('<link rel="apple-touch-icon" href="apple-touch-icon.png">','<link rel="apple-touch-icon" href="../apple-touch-icon.png">'),
('<meta name="apple-mobile-web-app-title" content="콕콕콕">','<meta name="apple-mobile-web-app-title" content="콕콕콕 체험판">'),
("navigator.serviceWorker.register('sw.js')","navigator.serviceWorker.register('../sw.js')"),
('<script>\n{\nconst DEMO=','<script>window.KK_DEMO=true</script>\n<script>\n{\nconst DEMO=')]
for a,b in rep:
    assert s.count(a)==1,a; s=s.replace(a,b)
open('demo/index.html','w',encoding='utf-8').write(s)
print('demo built')
