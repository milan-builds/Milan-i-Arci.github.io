python3 - <<'P'
import shutil,os,re,glob
D='/home/user/pregled-maks'
shutil.rmtree('/home/user/pregled-maks',ignore_errors=True)
shutil.copytree('/home/user/maks/sajt',D,ignore=shutil.ignore_patterns('*.md','deljenje.jpg'))
for f in glob.glob(D+'/*.html'):
    s=open(f).read();s=re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?','',s).replace('../../index.html','https://milan-i-arci.github.io/')
    s=s.replace('</title>','</title>\n<meta name="claude:search" content="Tri bođoša, restoran, Maks, meni, korpa, rezervacija">',1);open(f,'w').write(s)
P
find /home/user/pregled-maks -type f | sed 's#/home/user/pregled-maks/##'; du -sh /home/user/pregled-maks
