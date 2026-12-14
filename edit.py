"""Split the eight inline game modules for editing and reassemble index.html."""
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parent
PLAYER = ROOT / 'index.html'
FOLDER = ROOT / 'edit'
SCRIPTS = re.compile(rb'<script>(.*?)</script>',re.S)
NAMES = ['routes','assets','court','simulation','pitch','sound','take','controls']


def extract(source):
    scripts=SCRIPTS.findall(source)
    if len(scripts)!=len(NAMES):
        raise ValueError('Expected eight executable scripts.')
    parts={name+'.js':data for name,data in zip(NAMES,scripts)}
    names=iter(NAMES)
    parts['layout.html']=SCRIPTS.sub(lambda m:b'<script><!-- %s --></script>'%next(names).encode(),source)
    return parts


def join(parts):
    source=parts['layout.html']
    for name in NAMES:
        target=b'<script><!-- %s --></script>'%name.encode()
        if source.count(target)!=1:
            raise ValueError('Missing or repeated script position for '+name)
        source=source.replace(target,b'<script>'+parts[name+'.js']+b'</script>')
    if extract(source)!=parts:
        raise ValueError('Unexpected changes to script elements')
    return source


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['split','build','check'])
    mode=p.parse_args().command
    if mode=='split':
        parts=extract(PLAYER.read_bytes())
        FOLDER.mkdir(exist_ok=False)
        for name,value in parts.items():
            (FOLDER/name).write_bytes(value)
        print('Extracted eight scripts and layout.html into edit/')
    elif mode=='build':
        parts={name:(FOLDER/name).read_bytes() for name in ['layout.html']+[n+'.js' for n in NAMES]}
        page=join(parts)
        tmp=PLAYER.with_suffix('.part')
        tmp.write_bytes(page)
        tmp.replace(PLAYER)
        print('Updated index.html')
    else:
        source=PLAYER.read_bytes()
        if join(extract(source))!=source:
            raise ValueError('Round trip changed player bytes')
        print('PASS byte-for-byte split and rebuild')
