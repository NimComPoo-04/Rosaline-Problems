import sys
import os
import ast

import random
import base64

import inspect
from importlib import import_module

# FIXME: this piece of shit here is more fragile than a antique glass cup, don't be surprised if it breaks.

#TODO: consider coloring the damn sources
def templatize(filename, metas, comments, functions, qq):

    if len(qq) > 0:
        question = f'''
        <div class='comments-header'>Question: </div>
        <section class='comments'>
    {'<br>\n'.join(qq)}
        </section>'''
    else:
        question = ''

    return f'''<div class=solution id={filename}>
<div class='header'>{filename}</div>
<article>
<div class='separator'></div>
    <header><a href={metas['url']}>{metas['name']}</a></header>
    <div class='comments-header'>Comments: </div>
    <section class='comments'>
{'<br>\n'.join(comments)}
    </section>
    {question}
    <div class='comments-header'>Relevant Source: </div>
    <div class='code'><pre>{'\n'.join([src for fn, src in functions.items()])}</pre></div>
</article></div>'''

def createhtml(temps, questions):
    return f'''
<html>
    <!-- {base64.b64encode(random.randbytes(32)).decode()} -->
    <head>
        <title>File Docs and stuff</title>
        <style>
* {{
    box-sizing: border-box;
}}

.foo {{
    font-size: 1.1em;
    margin: 10px;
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

        function fold(e) {{
            const bottom = e.querySelector('article')

            if(e.classList.contains('shown')) {{
                e.classList.remove('shown')
                bottom.style.height = '0px';
            }}
            else {{
                e.classList.add('shown')
                console.log(e.clientHeight, e.scrollHeight)
                bottom.style.height = bottom.scrollHeight + 'px'
                e.scrollIntoView({{
                    behavior: "smooth",
                    block: "start"
                }})
            }}
        }}

        window.onload = () => {{
    document.querySelectorAll('.solution').forEach((e) => {{
        e.addEventListener('click', (f) => {{

            if(!f.target.classList.contains('header'))
                return;

            fold(e)
        }})
    }})
}}
        </script>
    </head>
    <body>
    <h1>Source Listings: </h1>
    <h2>Questions</h2>
    {'\n'.join([f'<a class=foo href=\'javascript:fold(document.getElementById("{k}"))\'>In {k}</a>' for k, v in questions.items() if len(v) > 0])}
<br>
    <h2>Solutions</h2>
{'\n'.join([k for k in temps])}
    </body>
</html>
'''

templs = []
questions = {}

for d in os.scandir('.'):

    if d.name == os.path.basename(__file__):
        continue

    if os.path.splitext(d.path)[1] != '.py':
        continue

    with open(d.path) as f:
        lines = f.readlines()

        mod = import_module(d.name.split('.')[0])

        objs = [getattr(mod, x) for x in dir(mod)]
        functions = dict([(fn.__name__, inspect.getsource(fn)) for fn in objs if inspect.isfunction(fn) or inspect.isclass(fn)])

        comments = []
        qq = []
        #functions = {}
        metas = {}
        for l in lines:
            if l.find('##') == 0:
                comments.append(l[2:].strip())
            elif l.find('#-') == 0:
                key, value = l[2:].split(':', maxsplit=1)
                metas[key.strip().lower()] = value.strip()
            elif l.find('#?') >= 0:
                qq.append(l[2:].strip())

        questions[d.name] = qq

        k = templatize(d.name, metas, comments, functions, qq)
        templs.append(k)


html = createhtml(templs, questions)

with open('pages/index.html', 'w') as f:
    f.write(html)
