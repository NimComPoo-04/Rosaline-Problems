import sys
import os
import ast

import random
import base64

import inspect
from importlib import import_module

# FIXME: this piece of shit here is more fragile than a antique glass cup, don't be surprised if it breaks.

#TODO: consider coloring the damn sources
def templatize(filename, metas, comments, functions):
    return f'''<div class=solution>
<div class='header'>{filename}</div>
<article>
<div class='separator'></div>
    <header><a href={metas['url']}>{metas['name']}</a></header>
    <div class='comments-header'>Comments: </div>
    <section class='comments'>
{'<br>\n'.join(comments)}
    </section>
    <div class='comments-header'>Relevant Source: </div>
    <div class='code'><pre>{'\n'.join([src for fn, src in functions.items()])}</pre></div>
</article></div>'''

def createhtml(temps):
    return f'''
<html>
    <!-- {base64.b64encode(random.randbytes(32)).decode()} -->
    <head>
        <title>File Docs and stuff</title>
        <style>

* {{
    box-sizing: border-box;
}}

.solution article {{
    height: 0px;
    transition: height 0.3s ease;
    overflow-y: hidden;
}}

.solution .header {{
    font-size: 1.2em;
    padding: 0.5em;
    background: aliceblue;
}}

.solution .separator {{
    transition: max-width 0.3s ease;
    border-bottom: 3px seagreen solid;
    max-width: 0%;
}}

.shown .separator {{
    max-width: 100%;
}}

.solution {{
    border: 3px solid goldenrod;
    margin-bottom: 3px;
    border-radius: 10px;
    padding: 0.1em;
}}

.solution header {{
    font-size: 1.6em;
    padding: 0.1em;
    text-align: center;
}}

.comments-header {{
    font-size: 1.2em;
    font-weight: 600;
}}

.comments {{
    padding: 10px;
}}

.solution article > * {{
    padding-inline: 10px;
}}

pre {{
    font-size: 1.2em;
    margin: 0px;
}}

.code {{
    padding: 20px;
}}
        </style>
        <script>
        window.onload = () => {{
    document.querySelectorAll('.solution').forEach((e) => {{
        e.addEventListener('click', (f) => {{

            if(!f.target.classList.contains('header'))
                return;

            const bottom = e.querySelector('article')

            if(e.classList.contains('shown')) {{
                e.classList.remove('shown')
                bottom.style.height = '0px';
            }}
            else {{
                e.classList.add('shown')
                console.log(e.clientHeight, e.scrollHeight)
                bottom.style.height = bottom.scrollHeight + 'px'
            }}
        }})
    }})
}}
        </script>
    </head>
    <body>
    <h1>Source Listings: </h1>
{'\n'.join([k for k in temps])}
    </body>
</html>
'''

templs = []

for d in os.scandir('.'):

    if d.name == os.path.basename(__file__):
        continue

    if os.path.splitext(d.path)[1] != '.py':
        continue

    with open(d.path) as f:
        lines = f.readlines()

        mod = import_module(d.name.split('.')[0])

        objs = [getattr(mod, x) for x in dir(mod)]
        functions = dict([(fn.__name__, inspect.getsource(fn)) for fn in objs if inspect.isfunction(fn)])

        comments = []
        #functions = {}
        metas = {}
        for l in lines:
            if l.find('##') == 0:
                comments.append(l[2:].strip())
            elif l.find('#-') == 0:
                key, value = l[2:].split(':', maxsplit=1)
                metas[key.strip().lower()] = value.strip()
            #elif l.find('def') >= 0:
            #    fn = l.strip().split('(')[0].replace('def', '').strip()
            #    functions[fn] = inspect.getsource(mod.__dict__[fn])

        k = templatize(d.name, metas, comments, functions)
        templs.append(k)

html = createhtml(templs)

with open('pages/index.html', 'w') as f:
    f.write(html)
