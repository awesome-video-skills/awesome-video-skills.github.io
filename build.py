#!/usr/bin/env python3
"""Writes the site. Run: python3 build.py"""
import json, html, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"docs"))
BASE='https://awesome-video-skills.github.io/'
REPO='https://github.com/awesome-video-skills/awesome-video-skills'
REL=REPO+'/releases/download/'
YT='https://youtu.be/DCE_Y5snzQM'
DAY='2026-12-27'
NAV=[('','Home'),('install/','Install'),('examples/','Examples'),('how-it-works/','How it works'),('compare/','Compare')]
FILMS=[
 ('awesome-video-launch','Launch film',32,'v1.1.0/launch.mp4','launch','2026-12-27','One day, from dawn to dusk, while a single video gets made. A request is typed, a button is pressed, and everything after that is the answer. It took several rounds of review. The coffee app in it is invented and the photographs are CC0.'),
 ('solar-shadow','Solar shadow',30,'v1.0.0/solar-shadow.mp4','solar-shadow','2026-12-26','The price of solar power, told with a shadow. The length of the shadow is the price of one watt, drawn to scale from Our World in Data (CC BY 4.0). Made from one short prompt.'),
 ('broken-tiles','Broken tiles',37,'v1.0.0/broken-tiles.mp4','broken-tiles','2026-12-26','Why a damaged QR code still scans. The code in the film is real, and a barcode reader reads it straight from the video after the smash. Made from one short prompt.'),
 ('one-dot','One dot',30,'v1.0.0/one-dot.mp4','one-dot','2026-12-26','A dot becomes shapes, a path, mountains and type. It shows the morphs, masks and springs in the engine.'),
 ('sky-pinball','Sky pinball',22,'v1.0.0/sky-pinball.mp4','sky-pinball','2026-12-26','Why the sky is blue, as a pinball machine. Made from this prompt: "make me a 20-ish second vertical video for tiktok that explains why the sky is blue, with a voiceover. make it look really good".'),
]
FAQ=[
 ('Can Claude make videos?','Yes, by writing them as code. With the Awesome Video skill, Claude Code plans the film, draws it as a web page, renders every frame, adds voice, music and effects, and saves an MP4.'),
 ('Is this for making videos or watching them?','Making them. It can also cut, reframe, grade and caption footage that you already have.'),
 ('What does it cost?','The skill is free and MIT licensed. You need your own access to Claude.'),
 ('Where does it run?','Rendering, narration and sound run on your computer. Claude reads whatever you show it, as in any Claude Code session.'),
 ('Do I need After Effects or Remotion?','No. The skill has its own small timeline and renders with a Chromium browser and ffmpeg.'),
 ('Can it make realistic footage of people or places?','No. It draws and edits. Bring your own footage, or make clips with a video model and edit them here.'),
]
def e(s): return html.escape(s,quote=True)
def video(f,load='none'):
    s,t=f[0],f[1]; tall=' class="tall"' if s=='sky-pinball' else ''
    w,h=(540,960) if tall else (1280,720)
    return f'<video{tall} controls playsinline preload="{load}" width="{w}" height="{h}" poster="/media/{s}.jpg" aria-label="{e(t)}"><source src="/media/{s}.mp4" type="video/mp4"></video>'
def vobj(f):
    return {'@type':'VideoObject','name':f[1]+', made with the Awesome Video skill for Claude Code','description':f[6],'thumbnailUrl':BASE+f'media/{f[0]}.jpg','uploadDate':f[5]+'T12:00:00+05:45','duration':f'PT{f[2]}S','contentUrl':BASE+f'media/{f[0]}.mp4'}
def page(path,title,desc,body,ld,hero=''):
    nav=''.join(f'<a href="/{p}"{" aria-current=page" if p==path else ""}>{n}</a>' for p,n in NAV)
    url=BASE+path
    graph=[{'@type':'WebPage','@id':url,'url':url,'name':title,'description':desc,'isPartOf':{'@id':BASE+'#site'}}]+ld
    out=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/media/logo.png">
<meta name="theme-color" content="#1b1220">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Awesome Video">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}media/social.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="The words Awesome Video behind a mountain at dawn">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}media/social.png">
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)}</script>
</head>
<body>
<header class="bar"><a class="name" href="/">Awesome Video</a><nav aria-label="Pages">{nav}</nav><a class="gh" href="{REPO}">GitHub</a></header>
{hero}<main>
{body}
</main>
<footer><p>Awesome Video is an independent, MIT licensed project. It is not affiliated with Anthropic.</p><p><a href="{REPO}">Source on GitHub</a> <a href="{REPO}/issues">Report a problem</a> <a href="/llms.txt">llms.txt</a></p></footer>
</body>
</html>
'''
    os.makedirs(path or '.',exist_ok=True); open((path or './')+'index.html','w',encoding='utf8').write(out)
SITE={'@type':'WebSite','@id':BASE+'#site','url':BASE,'name':'Awesome Video','description':'A free video skill for Claude Code'}
APP={'@type':'SoftwareApplication','name':'Awesome Video','alternateName':'awesome-video-skills','applicationCategory':'MultimediaApplication','operatingSystem':'macOS, Linux','description':'A free, open-source video skill for Claude Code. It makes finished MP4 videos from code, on your own computer.','url':BASE,'downloadUrl':REPO,'license':'https://opensource.org/licenses/MIT','softwareVersion':'1.1.0','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}}
CMD='<pre><code>npx skills add awesome-video-skills/awesome-video-skills</code></pre>'
hero=f'''<div class="hero"><video autoplay muted loop playsinline preload="metadata" poster="/media/awesome-video-launch.jpg" aria-hidden="true" tabindex="-1"><source src="/media/awesome-video-launch.mp4" type="video/mp4"></video></div>
<script>if(matchMedia("(prefers-reduced-motion: reduce)").matches){{const v=document.querySelector(".hero video");v.removeAttribute("autoplay");v.pause()}}</script>
'''
page('','Awesome Video: a video skill for Claude Code','Make videos with Claude. Awesome Video is a free skill that turns a request into a finished MP4 with motion design, voice, music and sound, on your own computer.',f'''
<h1>Make videos with Claude</h1>
<p class="lead">Awesome Video is a free video skill for Claude Code. Ask for a launch film, an explainer or a short, and get a finished MP4 with motion, voice, music and sound. Claude wrote the film above in code. <a href="{YT}">Watch it with sound</a>.</p>
{CMD}
<p>Then ask, in your own words:</p>
<ul class="asks">
<li>Make a 30 second launch video for this repo. Look at the README and the app first.</li>
<li>Explain how QR codes survive damage, in a 40 second video with a voice.</li>
<li>Turn sales.csv into a vertical video about our best month.</li>
<li>Cut interview.mov down to the best 45 seconds, warm it up a bit and add captions.</li>
</ul>
<h2>Videos made with it</h2>
<div class="pair"><figure>{video(FILMS[1])}<figcaption><b>Solar shadow.</b> The shadow is the price of one watt, to scale.</figcaption></figure>
<figure>{video(FILMS[2])}<figcaption><b>Broken tiles.</b> Smashed on screen, and the QR code still scans.</figcaption></figure></div>
<p><a href="/examples/">See all five, with their source</a></p>
<h2>What the skill gives Claude</h2>
<dl>
<dt>A point of view</dt><dd>Before drawing, Claude writes the one sentence the video must say, picks a visual world from the subject, and lists the clichés it will not use.</dd>
<dt>Timing from the voice</dt><dd>Narration is made first, so the pictures land on the words.</dd>
<dt>Sound from the picture</dt><dd>Each landing on the timeline leaves a mark, and the soundtrack is built from those marks.</dd>
<dt>A checker</dt><dd>It measures the finished film for small text, weak contrast, words that collide, lines that leave too soon and bad loudness. Claude then fixes what it finds.</dd>
</dl>
<h2>Questions</h2>
<dl>{''.join(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>' for q,a in FAQ)}</dl>
''',[SITE,APP,vobj(FILMS[0]),{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}],hero)
page('install/','Install the video skill for Claude Code | Awesome Video','Install Awesome Video in Claude Code with one command, check the requirements, and make your first video with Claude.',f'''
<h1>Install the video skill for Claude Code</h1>
<p class="lead">One command adds it. There is no account, no API key and no watermark.</p>
{CMD}
<p>Or use the plugin commands inside Claude Code:</p>
<pre><code>/plugin marketplace add awesome-video-skills/awesome-video-skills
/plugin install awesome-video@awesome-video-skills</code></pre>
<h2>What you need</h2>
<ul>
<li><a href="https://nodejs.org">Node 20 or newer</a></li>
<li><a href="https://ffmpeg.org">ffmpeg</a></li>
<li>Chrome, Edge, Brave or Chromium</li>
<li><a href="https://docs.astral.sh/uv/">uv</a>, only if you want narration. The first narration downloads a voice model of about 340 MB.</li>
</ul>
<h2>Make your first video</h2>
<p>Open Claude Code in any folder and ask:</p>
<ul class="asks"><li>Make a 15 second video that introduces this project. Show me a few still frames before you animate it.</li></ul>
<p>Claude writes a brief, shows stills, animates them, builds the sound and checks the result. You get an MP4 in the project's build folder.</p>
<h2>Which computers and agents</h2>
<p>It is tested on macOS and Linux. Windows should work but has not been tested yet. It is built for Claude Code and uses the open <a href="https://agentskills.io">Agent Skills</a> format. It has also been run in Codex. If something breaks, <a href="{REPO}/issues">open an issue</a>.</p>
<h2>Use it without an agent</h2>
<pre><code>git clone {REPO} &amp;&amp; cd awesome-video-skills
node skills/awesome-video/scripts/new.mjs my-video --format vertical
node skills/awesome-video/scripts/render.mjs my-video --draft</code></pre>
''',[SITE,APP])
page('examples/','Videos made with Claude Code: five examples with source | Awesome Video','Five videos made with Claude Code and the Awesome Video skill: a launch film, two explainers, a data story and a vertical short. Each has its full source.',f'''
<h1>Videos made with Claude Code</h1>
<p class="lead">Every film here is code. Play it, then open its source to see how it was made.</p>
'''+''.join(f'<article{" class=side" if f[0]=="sky-pinball" else ""}>{video(f)}<div><h2>{f[1]}</h2><p>{e(f[6])}</p><p class="links"><a href="{REPO}/tree/main/examples/{f[4]}">Source</a> <a href="{REL}{f[3]}">Full quality MP4</a> <span>{f[2]} seconds</span></p></div></article>\n' for f in FILMS),[SITE]+[vobj(f) for f in FILMS])
page('how-it-works/','How Claude makes a video from code | Awesome Video','How the Awesome Video skill works: a brief, a voice, still frames, motion, sound and a checker. Also what it cannot do.',f'''
<h1>How Claude makes a video from code</h1>
<p class="lead">A film is one web page whose picture depends only on the time. A script photographs every frame, and ffmpeg joins them with the sound.</p>
<ol>
<li><b>Brief.</b> One sentence the video must say, the proof, and a visual world that suits the subject.</li>
<li><b>Script and voice.</b> Narration comes first, because it sets the timing.</li>
<li><b>Still frames.</b> Claude draws the key moments and looks at them before anything moves.</li>
<li><b>Motion.</b> Scenes, tweens, springs, morphs and a camera, on a single timeline.</li>
<li><b>Sound.</b> Music and effects are built from marks on that timeline and mixed to -14 LUFS.</li>
<li><b>Check.</b> The checker measures the film. Claude fixes the faults and looks again.</li>
</ol>
<h2>What a scene looks like</h2>
<pre><code>v.scene('hook', {{ dur: 2.4 }}, s =&gt; {{
  s.tween('h1', {{ fontStretch: ['62%', '125%'], y: [340, 0] }},
    {{ dur: .7, ease: 'outExpo', stagger: .07 }});
  s.sfx('thud', .12);
}});</code></pre>
<h2>What the checker says</h2>
<pre><code>FAIL  0:01.0  overlap     "frame 0030 of 1029" collides with "this video."
FAIL  0:32.3  contrast    "Free. MIT licence." has 3.0:1; it needs 4.5:1
FAIL  0:10.6  small-text  "script" is 26px; the minimum at this size is 28px</code></pre>
<h2>Limits</h2>
<ul>
<li>It draws and edits. It does not generate realistic people or places.</li>
<li>Rendering takes minutes, not seconds, because every frame is a picture.</li>
<li>Claude can measure the sound but cannot hear it. Listen once before you post.</li>
<li>The built-in music is simple. The skill can mix in a licensed track.</li>
<li>Voices are best in English.</li>
</ul>
''',[SITE])
rows=[('Awesome Video','A skill for Claude Code that covers the whole job, from brief to checked MP4','HTML, with a small timeline file','MIT'),
('<a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>','A larger framework and studio app from HeyGen, with a big catalogue of ready blocks','HTML','Apache 2.0'),
('<a href="https://github.com/remotion-dev/remotion">Remotion</a>','Teams that write React and want video as components','React','Free for individuals and small companies; larger companies need a licence'),
('<a href="https://github.com/motion-canvas/motion-canvas">Motion Canvas</a>','Hand-coded animation with a live editor','TypeScript','MIT'),
('<a href="https://github.com/ManimCommunity/manim">Manim</a>','Mathematics','Python','MIT')]
page('compare/','Awesome Video, HyperFrames and Remotion compared | Awesome Video','Ways to make videos with Claude Code: Awesome Video, HyperFrames, Remotion, Motion Canvas and Manim. What each is best for, and its licence.',f'''
<h1>Ways to make videos with Claude Code</h1>
<p class="lead">Awesome Video is one option, and it is a new project. These others are good, and some will suit you better.</p>
<div class="scroll"><table><thead><tr><th>Tool</th><th>Best for</th><th>You write</th><th>Licence</th></tr></thead><tbody>{''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)}</tbody></table></div>
<h2>Choose Awesome Video if</h2>
<ul><li>you want one finished film from a request, with a point of view and a check at the end</li><li>you want voice, music and effects made on your own computer</li><li>you like a small tool that you can read in an evening</li></ul>
<h2>Choose something else if</h2>
<ul><li>you want an editor with buttons, or a large catalogue of blocks: HyperFrames</li><li>your team already works in React: Remotion</li><li>you are explaining mathematics: Manim</li><li>you need realistic generated footage: a video model</li></ul>
<p class="note">Checked on 27 December 2026. Licences change, so read the current one before you rely on it.</p>
''',[SITE])
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{DAY}</lastmod></url>\n' for p,_ in NAV)+'</urlset>\n')
open('llms.txt','w').write(f'''# Awesome Video

> A free, MIT licensed video skill for Claude Code. It makes finished MP4 videos from code, on your own computer: launch films, explainers, product demos, shorts and edits of real footage, with voice, music and sound effects.

Install: `npx skills add awesome-video-skills/awesome-video-skills`

Needs Node 20+, ffmpeg and a Chromium browser. Narration also needs uv. Tested on macOS and Linux. It does not generate realistic footage of people or places.

## Pages

- [Home]({BASE}): what it is, example requests and common questions
- [Install]({BASE}install/): commands, requirements and a first video
- [Examples]({BASE}examples/): five films with full source
- [How it works]({BASE}how-it-works/): the method, the engine, the checker and the limits
- [Compare]({BASE}compare/): HyperFrames, Remotion, Motion Canvas and Manim

## Source

- [Repository]({REPO})
- [SKILL.md](https://raw.githubusercontent.com/awesome-video-skills/awesome-video-skills/main/skills/awesome-video/SKILL.md)
''')
