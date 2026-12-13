#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('https://goldfamilyjp.github.io/madina-menu/','https://menu.goldfamily.jp/')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
