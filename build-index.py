"""Turn the Claude artifact page (leaderboard.html) into a standalone public page.
Without window.claude the page reads snapshot.json read-only, and the Add games tab
and delete buttons stay hidden. Usage: python3 build-index.py path/to/leaderboard.html"""
import sys,re,os
src=open(sys.argv[1],encoding='utf8').read()
src=re.sub(r'<meta name="claude:[^>]*>\n?','',src)
head='''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Commander Sesh: wins, decks and ELO for our Magic: The Gathering Commander group (DR and MX).">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%2309090b'/%3E%3Cpath d='M16 5l3.4 7 7.6 1.1-5.5 5.3 1.3 7.6L16 22.4 9.2 26l1.3-7.6L5 13.1l7.6-1.1z' fill='%23e3b04b'/%3E%3C/svg%3E">
<style>body{margin:0;background:#09090b}[hidden]{display:none!important}</style>
'''
out=head+src.replace('<title>','<title>',1)
# close head before first body content
out=out.replace('<header class="top">','</head><body>\n<header class="top">',1)
out=out.rstrip()+'\n</body></html>\n'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'index.html'),'w',encoding='utf8').write(out)
print('index.html written',len(out))
