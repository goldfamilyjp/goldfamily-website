#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('https://menu.goldfamily.jp/','https://goldfamilyjp.github.io/madina-menu/')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
