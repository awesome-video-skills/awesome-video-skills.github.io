#!/usr/bin/env python3
"""Writes the site. Run: python3 build.py"""
import json, html, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"docs"))
def src(f): return open("../src/"+f,encoding="utf8").read()
BASE='https://awesome-video-skills.github.io/'
REPO='https://github.com/awesome-video-skills/awesome-video-skills'
VERIFY='' # search engine verification <meta> tags for the home page
REL=REPO+'/releases/download/'
YT='https://youtu.be/DCE_Y5snzQM'
DAY='2026-12-27'
EDITED={'':'2026-12-31','install/':'2026-12-31','how-it-works/':'2026-12-29','compare/':'2026-12-31','agents/':'2026-12-31'} # pages changed since DAY
NAV=[('','Home'),('install/','Install'),('examples/','Examples'),('how-it-works/','How it works'),('agents/','Agents'),('compare/','Compare')]
FILMS=[
 ('awesome-video-launch','Launch film',32,'v1.1.0/launch.mp4','launch','2026-12-27','One day, from dawn to dusk, while a single video gets made. A request is typed, a button is pressed, and everything after that is the answer. It took several rounds of review. The coffee app in it is invented and the photographs are CC0.'),
 ('solar-shadow','Solar shadow',30,'v1.0.0/solar-shadow.mp4','solar-shadow','2026-12-26','The price of solar power, told with a shadow. The length of the shadow is the price of one watt, drawn to scale from Our World in Data (CC BY 4.0). Made from one short prompt.'),
 ('broken-tiles','Broken tiles',37,'v1.0.0/broken-tiles.mp4','broken-tiles','2026-12-26','Why a damaged QR code still scans. The code in the film is real, and a barcode reader reads it straight from the video after the smash. Made from one short prompt.'),
 ('one-dot','One dot',30,'v1.0.0/one-dot.mp4','one-dot','2026-12-26','A dot becomes shapes, a path, mountains and type. It shows the morphs, masks and springs in the engine.'),
 ('sky-pinball','Sky pinball',22,'v1.0.0/sky-pinball.mp4','sky-pinball','2026-12-26','Why the sky is blue, as a pinball machine. Made from this prompt: "make me a 20-ish second vertical video for tiktok that explains why the sky is blue, with a voiceover. make it look really good".'),
]
ALT={'awesome-video-launch':'The words Awesome Video behind a mountain peak at dawn','solar-shadow':'A solar panel in 1975 casts a long shadow marked $132.38','broken-tiles':'A QR code made of tiles with damaged blocks crossed out, beside the numbers 9 and 17','one-dot':'The word Depth between layers of blue mountains and a city skyline','sky-pinball':'A red line runs straight down between round nitrogen and oxygen molecules'}
GUIDE={'awesome-video-launch':('examples/launch-video/','How it was made'),'solar-shadow':('examples/csv-to-video/','From CSV to film'),'sky-pinball':('examples/sky-pinball/','With and without the skill')}
FAQ=[
 ('Can Claude make videos?','Yes, in two ways. Claude Motion makes short animations and can export MP4, on Team and Enterprise plans. Claude Code can write a video as code, which is what Awesome Video helps it do: it plans the film, draws and renders every frame, adds voice, music and effects, and saves an MP4.'),
 ('What is a video skill?','A folder of instructions and scripts that an agent such as Claude Code or Codex loads when you ask for a video. Awesome Video is one skill that covers motion graphics, launch videos, explainers, editing, captions, voiceover and sound.'),
 ('Is there a video skill for Codex?','Yes, this one. Add -a codex to the install command, then ask Codex for a video. It also works in Cursor.'),
 ('Is this for making videos or watching them?','Making them. It can also cut, reframe, grade and caption footage that you already have.'),
 ('Can Claude edit a video of me talking?','Yes. The skill transcribes the clip on your computer and proposes which pauses, filler words and false starts to cut. You can change the list. Then it cuts the picture and sound together and adds captions. It is tested in English only.'),
 ('Can it use my real website or app?','Yes. Give it the address of a public page or an app running on your computer. It captures the real screens, colours, type and wording. It does not sign in or fill in forms.'),
 ('What does it cost?','The skill is free and MIT licensed. You need your own access to Claude.'),
 ('Can I add a voiceover without an API key?','Yes. The voice model runs on your computer. It needs uv, and it downloads about 340 MB the first time. You still need your own access to Claude.'),
 ('Where does it run?','Rendering, narration and sound run on your computer. Claude reads whatever you show it, as in any Claude Code session.'),
 ('Do I need After Effects or Remotion?','No. The skill has its own small timeline and renders with a Chromium browser and ffmpeg.'),
 ('Can it make realistic footage of people or places?','No. It draws and edits. Bring your own footage, or make clips with a video model and edit them here.'),
]
FONT='data:font/woff2;base64,'+__import__('base64').b64encode(open('fonts/archivo.woff2','rb').read()).decode()
def e(s): return html.escape(s,quote=True)
def clip(f,label='Play'):
    r=' style="--r:9/16"' if f[0]=='sky-pinball' else ''
    return f'<button class="clip" type="button"{r} data-src="/media/{f[0]}.mp4" aria-label="Play {e(f[1])}"><img src="/media/{f[0]}.webp" alt="{e(ALT[f[0]])}" loading="lazy" decoding="async"><span>{label} 0:{f[2]}</span></button>'
MARK='<svg viewBox="0 0 328 330" aria-hidden="true">'+''.join(f'<rect x="{i*68}" y="{(330-h)//2}" width="56" height="{h}" fill="{c}"/>' for i,(h,c) in enumerate(zip((330,262,194,126,58),('#0e1036','#2338e0','#0e1036','#ff6548','#0e1036'))))+'</svg>'
def cmd(c): return f'<div class="cmd"><code>{e(c).replace("skills add ","skills add <span>")}</span></code><button type="button" data-copy="{e(c)}">Copy</button></div>'
def player(f):
    w,h=(540,960) if f[0]=='sky-pinball' else (1280,720)
    return f'<video class="watch{" upright" if h>w else ""}" controls playsinline preload="none" width="{w}" height="{h}" poster="/media/{f[0]}.webp" src="/media/{f[0]}.mp4" aria-label="{e(f[1])}"></video>'
def guide(f):
    return f'<a href="/{GUIDE[f[0]][0]}">{GUIDE[f[0]][1]}</a>' if f[0] in GUIDE else ''
def links(f): return f'<p><a href="{REPO}/tree/main/examples/{f[4]}">Source</a> &nbsp; <a href="{REL}{f[3]}">Full quality MP4</a></p>'
def table(head,rows): return '<div class="scroll"><table><thead><tr>'+''.join(f'<th>{c}</th>' for c in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in rows)+'</tbody></table></div>'
PAGES=[]
def vobj(f):
    return {'url':BASE+(GUIDE[f[0]][0] if f[0] in GUIDE else 'examples/'),'@type':'VideoObject','name':f[1]+', made with the Awesome Video skill for Claude Code','description':f[6],'thumbnailUrl':BASE+f'media/{f[0]}.webp','uploadDate':f[5]+'T12:00:00+05:45','duration':f'PT{f[2]}S','contentUrl':BASE+f'media/{f[0]}.mp4'}
def page(path,title,desc,body,ld,js='',card='',alt='The words Awesome Video behind a mountain at dawn',day=DAY):
    PAGES.append((path,EDITED.get(path,day))); img,iw,ih=(f'media/{card}-card.jpg',1280,720) if card else ('media/social.png',1280,640)
    nav=''.join(f'<a href="/{p}"{" aria-current=page" if p==path else ""}>{n}</a>' for p,n in NAV[1:])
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
<link rel="icon" type="image/png" sizes="192x192" href="/favicon.png">{VERIFY if not path else ""}
<meta name="theme-color" content="#ffc531">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Awesome Video">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{img}">
<meta property="og:image:width" content="{iw}">
<meta property="og:image:height" content="{ih}">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}{img}">
{'<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>' if path else ''}
<style>{src('style.css').replace('FONT',FONT if not path else '/fonts/archivo.woff2')}</style>
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)}</script>
</head>
<body>
{'<div class="top">' if path else ''}<header class="hdr"{'' if path else ' style="background:var(--sun)"'}><a class="name" href="/">{MARK}Awesome Video</a>{nav}<a href="{REPO}">GitHub</a></header>{'</div>' if path else ''}
<main{' class="page"' if path else ''}>
{body}
</main>
<footer><p>Awesome Video is an independent, MIT licensed project. It is not affiliated with Anthropic.</p><a href="{REPO}">Source</a><a href="{REPO}/issues">Report a problem</a></footer>
<script>{src('all.js')}</script>{js}
</body>
</html>
'''
    if path=='404.html': PAGES.pop(); return open(path,'w',encoding='utf8').write(out.replace(f'<link rel="canonical" href="{url}">','<meta name="robots" content="noindex">'))
    os.makedirs(path or '.',exist_ok=True); open((path or './')+'index.html','w',encoding='utf8').write(out)
SITE={'@type':'WebSite','@id':BASE+'#site','url':BASE,'name':'Awesome Video','description':'A free video skill for Claude Code'}
APP={'@type':'SoftwareApplication','name':'Awesome Video','alternateName':['awesome-video-skills','Awesome Video Skills for Claude'],'applicationCategory':'MultimediaApplication','operatingSystem':'macOS, Linux','description':'A free, open-source video skill for Claude Code. It makes finished MP4 videos from code, on your own computer.','url':BASE,'downloadUrl':REPO,'license':'https://opensource.org/licenses/MIT','softwareVersion':'1.2.0','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}}
CMD=cmd('npx skills add awesome-video-skills/awesome-video-skills')
FILM,FJS=src('film.html').split('<!--js-->')
SCENES=[('Dot',0,2.5,'#0e1036','#fff',"""// a real fall: less height after each bounce
const hits = [.5, 1, 1.36, 1.6], tops = [470, 200, 84, 26];

s.tween('.ground', { scaleX: [0, 1] },
  { at: .5, dur: .5, ease: 'outExpo' });
s.sfx('riser', 2.5, { dur: .8, gain: .8 });"""),
('Shape',2.5,4,'#2338e0','#fff',"""// one outline, seven forms, a new one on each beat
const starts = [.5, 1, 1.5, 2, 2.5, 3];

const p = E('spring(.32)')(clamp((t - starts[k - 1]) / .46, 0, 1));
const now = a.map((q, i) =>
  [lerp(q[0], b[i][0], p), lerp(q[1], b[i][1], p)]);
s.$('#blob').setAttribute('d', poly(now));"""),
('Path',6.5,3.5,'#fff','#0e1036',"""// the plane rides the curve and the camera follows it
const d = f(t) * L, a = path.getPointAtLength(d);
path.style.strokeDasharray = d + ' ' + L * 2;

const look = clamp(a.x - 760, 0, 3100);
s.$('.world').style.transform =
  `translateX(${-look}px) scale(${zoom})`;"""),
('Depth and light',10,7,'#7a2f86','#fff',"""// seven layers, one camera, noon to night
s.camera([
  { at: 0, scale: 1.02, x: 130, y: 0 },
  { at: 2.6, scale: 1.14, x: 20, y: 0, ease: 'inOutSine' },
  { at: 7, scale: 1.34, x: 10, y: 40, ease: 'inOutSine' }]);
s.tween('#wa', { y: [420, 0], fontStretch: ['70%', '120%'] },
  { at: .35, dur: .9, ease: 'outExpo' });"""),
('Type',17,4,'#ff6548','#0e1036',"""// a drum of words that stops on the beat
const stops = [.5, 1.5, 2.5];

stops.forEach(h => {
  a += 45 * E('spring(.3)')(clamp((t - h) / .55, 0, 1)); });
drum.style.transform = `translateZ(${-R}px)
  rotateX(${a + go * 200}deg) scale(${1 - go * .96})`;"""),
('Sound',21,4,'#0e1036','#fff',"""// 72 bars on the same clock as the music
const beat = (t % B) / B, kick = Math.exp(-beat * 5);

s.$('#core').style.transform =
  `scale(${(1.6 + .5 * kick) * grow + go * 19})`;
s.sfx('riser', 4, { dur: .9, gain: .9 });"""),
('Name',25,5.5,'#fff','#0e1036',"""// five clips add up to a play button
s.tween(e, { scaleY: [0, 1], y: [i % 2 ? 260 : -260, 0] },
  { at: .05 + i * .09, dur: .65, ease: 'spring(.3)' });

s.sfx('pop', .1 + i * .09, { note: 62, gain: .8 });""")]
import re
def paint(c): return re.sub(r"(//[^\n]*)",r"<b>\1</b>",e(c).replace('&#x27;',"'"))
BITS=json.dumps([paint(x[5]) for x in SCENES],ensure_ascii=False).replace('</','<\\/')
page('','Video skills for Claude, Codex and other agents | Awesome Video','Free, open-source video skills for Claude Code, Codex and Cursor. Awesome Video turns a request into a finished MP4 with motion design, voice, music and sound, on your own computer.',f'''
<div class="top">
<div class="open"><div><h1>Make videos with Claude</h1>
<p>Awesome Video gives Claude Code, Codex and other agents video skills, free and in one install. Ask for a launch film, an explainer or a short, and get a finished MP4 with voice, music and sound.</p>
{CMD}</div>
<div class="film" role="img" aria-label="One dot, a 30 second film drawn live in your browser">{FILM}</div></div>
<div class="time"><button class="play" type="button">Play</button><div class="clips">{''.join(f'<button type="button" data-at="{x[1]}" style="--d:{x[2]};--c:{x[3]};--i:{x[4]}" aria-label="{x[0]}">{x[0]}</button> ' for x in SCENES)}<i class="head"></i></div></div>
</div>
<div class="draws"><div><h2>That is not a video file</h2><p>Your browser is drawing it now, from code that Claude wrote. This is part of the scene on screen. When you want an MP4, the skill photographs every frame and adds the sound.</p><p><a href="{REPO}/tree/main/examples/one-dot">Read the whole film</a></p></div>
<pre><code id="code">{paint(SCENES[0][5])}</code></pre></div>
<section class="plain"><h2>More films, each with its source</h2>
<div class="films">
<div class="card">{clip(FILMS[0])}<h3>Launch film</h3><p>One day, from dawn to dusk, while a video gets made. It took several rounds of review. {guide(FILMS[0])}</p></div>
<div class="card tall">{clip(FILMS[4])}<h3>Sky pinball</h3><p>Why the sky is blue. Made from one short prompt. {guide(FILMS[4])}</p></div>
<div class="card">{clip(FILMS[1])}<h3>Solar shadow</h3><p>The shadow is the price of one watt, to scale. {guide(FILMS[1])}</p></div>
<div class="card">{clip(FILMS[2])}<h3>Broken tiles</h3><p>Smashed on screen, and the QR code still scans.</p></div>
</div></section>
<section class="plain asks"><h2>Say it the way you would to an editor</h2><ul>
<li>Make a 30 second launch video for this repo. Look at the README and the app first.</li>
<li>Explain how QR codes survive damage, in a 40 second video with a voice.</li>
<li>Turn sales.csv into a vertical video about our best month.</li>
<li>Make a 25 second film about my site, example.com. Use the real screens.</li>
<li>Here is me talking for four minutes. Cut the pauses and mistakes, and make a vertical short with captions.</li>
<li>Cut interview.mov to the part from 0:40 to 1:25, make it vertical and warm it up a bit.</li></ul></section>
<section class="plain check"><h2>It checks its own work</h2><p>The checker measures the finished film and prints lines like these. Claude fixes what it finds, then looks again.</p>
<pre><code>0:01.0  overlap     "frame 0030 of 1029" collides with "this video."
0:32.3  contrast    "Free. MIT licence." has 3.0:1; it needs 4.5:1
0:10.6  small text  "script" is 26px; the minimum at this size is 28px</code></pre></section>
<section class="plain"><h2>Questions about video skills</h2>
<dl class="faq">{''.join(f'<div><dt>{e(q)}</dt><dd>{e(a)}</dd></div>' for q,a in FAQ)}</dl></section>
''',[SITE,APP,{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}],f'<script type="application/json" id="bits">{BITS}</script><script>{FJS}</script><script>{src("home.js")}</script>')
page('install/','Install video skills for Claude Code | Awesome Video','Install Awesome Video in Claude Code with one command. No account with us and no API key. Requirements, your first video and a local voice.',f'''
<h1>Install the video skills for Claude Code</h1>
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
<li><a href="https://docs.astral.sh/uv/">uv</a>, only if you want narration or want to cut a video of someone talking. The first narration downloads a voice model of about 340 MB, and the first transcript downloads a speech model of about 480 MB.</li>
</ul>
<h2>Make your first video</h2>
<p>Open Claude Code in any folder and ask:</p>
<ul><li>Make a 15 second video that introduces this project. Show me a few still frames before you animate it.</li></ul>
<p>Claude writes a brief, shows stills, animates them, builds the sound and checks the result. You get an MP4 in the project's build folder. To see a whole film taken apart, read <a href="/examples/launch-video/">how our launch video was made</a>.</p>
<h2>Which computers and agents</h2>
<p>It is tested on macOS and Linux. Windows should work but has not been tested yet. It is built for Claude Code and uses the open <a href="https://agentskills.io">Agent Skills</a> format. It also works in Codex and Cursor; see <a href="/agents/">video skills for Codex and other agents</a>. If something breaks, <a href="{REPO}/issues">open an issue</a>.</p>
<h2>Use it without an agent</h2>
<pre><code>git clone {REPO} &amp;&amp; cd awesome-video-skills
node skills/awesome-video/scripts/new.mjs my-video --format vertical
node skills/awesome-video/scripts/render.mjs my-video --draft</code></pre>
''',[SITE,APP])
page('examples/','Videos made with Claude Code: five examples with source | Awesome Video','Five videos made with Claude Code and the Awesome Video skill: a launch film, two explainers, a data story and a vertical short. Each has its full source.',f'''
<h1>Videos made with Claude Code</h1>
<p class="lead">Every film here is code. Play it, then open its source to see how it was made.</p>
<div class="films">'''+''.join(f'<div class="card{" tall" if f[0]=="sky-pinball" else ""}">{clip(f)}<h2>{f[1]}</h2><p>{e(f[6])}</p>{links(f).replace("<p>","<p>"+(guide(f)+" &nbsp; " if guide(f) else ""))}</div>\n' for f in [FILMS[0],FILMS[4],FILMS[1],FILMS[2],FILMS[3]])+'</div>',[SITE]+[vobj(f) for f in FILMS if f[0] not in GUIDE])
AGENTS=[('Codex','codex','Works'),('Cursor','cursor','Works'),('Gemini CLI','gemini-cli','Install only'),('GitHub Copilot','github-copilot','Install only'),('OpenCode','opencode','Install only'),('Windsurf','windsurf','Install only')]
page('agents/','Video skills for Codex, Cursor and other agents | Awesome Video','Install a free video skill in Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode or Windsurf. Commands, what we tested, and how to ask for a first video.',f'''
<h1>Video skills for Codex, Cursor and other agents</h1>
<p class="lead">Awesome Video is built for Claude Code, but it is an ordinary Agent Skill: a <code>SKILL.md</code> file, some references and some scripts. Other coding agents can use it too.</p>
<h2>Install it in Codex</h2>
{cmd('npx skills add awesome-video-skills/awesome-video-skills -a codex')}
<p>Run it in your project. The skill goes into <code>.agents/skills/awesome-video</code>. Then open Codex in the same folder and ask:</p>
<blockquote>Make a 15 second video that introduces this project. Show me a few still frames before you animate it.</blockquote>
<h2>Install it in another agent</h2>
<p>Use the same command and change the name at the end.</p>
{table(('Agent','End the command with','Tested'),[(n,f'<code>-a {a}</code>',t) for n,a,t in AGENTS])}
<p>“Install only” means that the command puts the skill in the right folder, but we have not made a film with that agent yet. If you try one, <a href="{REPO}/issues">tell us how it went</a>.</p>
<h2>What the agent must be able to do</h2>
<ul><li>Run commands on your computer, because Node, ffmpeg and a Chromium browser do the rendering.</li><li>Look at pictures, because it checks still frames and a contact sheet before it finishes.</li></ul>
<p>The full list of requirements is on the <a href="/install/">install page</a>. For Claude Code, use the command there.</p>
<h2>Does the agent change the result?</h2>
<p>The engine, sound tools and checker are the same everywhere. The idea, the drawing and the writing come from the model, so expect those to differ. All the <a href="/examples/">films on this site</a> were made with Claude.</p>
''',[SITE])
LIMITS=[('Small text','28 px at 1920x1080, 35 px at 1080x1920','Fails'),('Overlapping or cut-off text','Checked every 0.2 seconds, while the text is nearly still','Fails'),('Weak contrast','4.5:1, or 3:1 for very large text','Warns, and fails below 70% of the limit'),('Text that leaves too soon','0.4 seconds, plus 0.27 for each word','Warns, and fails below 60% of the limit'),('Nothing moving','1.6 seconds','Warns, and fails after 3 seconds'),('Scenes that stop like slides','Three or more longer scenes, and at least half of them stop after they arrive','Warns'),('Loudness','Within 1 LUFS of -14, true peak below -0.9 dBTP','Fails'),('Black frames and silence','0.25 seconds of black, 1.2 seconds of silence','Warns')]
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
<h2>Start from your real product</h2>
<p>Give Claude the address of a site or a local app. A script opens it in a browser and saves sharp screenshots, the logo, the colours, the type, the headings and the button labels. The film is then drawn from what is really there. It stays signed out and fills in no forms.</p>
<h2>Cut a video of someone talking</h2>
<p>Whisper runs on your computer and writes down each word with its time. The skill marks pauses, filler words and lines that were said twice, and gives a reason for each cut. Claude reads the list, and so can you. Then the picture and sound are cut at the same frames, and the word times are used for captions.</p>
<h2>How an HTML animation becomes an MP4</h2>
<p>The page can draw any moment on request, through one function called <code>seek(t)</code>. A headless browser asks for each frame in turn and takes its picture, with up to three workers sharing the frames. ffmpeg converts the colour for video and joins the pictures with the sound.</p>
<p>So the motion must depend only on the time. Ordinary CSS transitions, <code>@keyframes</code> and timers follow the real clock, and they will not record correctly. For a final render, <code>--blur 4</code> averages four pictures for each frame, which gives motion blur like a camera shutter.</p>
<h2>How long does a render take?</h2>
<p>Allow about 2 to 6 minutes for 30 seconds of finished film. It depends on your computer, and it does not count the time that Claude spends writing.</p>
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
{table(('It looks for','Limit','Result'),LIMITS)}
<p>It cannot see text drawn on a canvas, text inside your footage, words that collide only while moving fast, or whether a claim is true. It works on films made with this skill, not on any MP4. That is why Claude also looks at a sheet of frames.</p>
<h2>Limits</h2>
<ul>
<li>It draws and edits. It does not generate realistic people or places.</li>
<li>Rendering takes minutes, not seconds, because every frame is a picture.</li>
<li>Claude can measure the sound but cannot hear it. Listen once before you post.</li>
<li>The built-in music is simple. The skill can mix in a licensed track.</li>
<li>Cuts to a talking video are proposals. Claude can mistake a deliberate repeat for a mistake, so read what it removed. We have tested this in English only.</li>
<li>Voices are best in English.</li>
</ul>
''',[SITE])
rows=[('Awesome Video','A skill for Claude Code that covers the whole job, from brief to checked MP4','HTML, with a small timeline file','MIT'),
('<a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>','A larger framework and studio app from HeyGen, with a big catalogue of ready blocks','HTML','Apache 2.0'),
('<a href="https://github.com/remotion-dev/remotion">Remotion</a>','Teams that write React and want video as components','React','Free for individuals and small companies; larger companies need a licence'),
('<a href="https://github.com/motion-canvas/motion-canvas">Motion Canvas</a>','Hand-coded animation with a live editor','TypeScript','MIT'),
('<a href="https://github.com/ManimCommunity/manim">Manim</a>','Mathematics','Python','MIT'),
('<a href="https://support.claude.com/en/articles/17454997-get-started-with-claude-motion">Claude Motion</a>','Short animations made inside Claude, with no code to manage','Nothing','Part of Team and Enterprise plans')]
page('compare/','Video skills and tools for Claude Code, compared | Awesome Video','Ways to make videos with Claude Code: Awesome Video, HyperFrames, Remotion, Motion Canvas, Manim and Claude Motion. What each is best for, and its licence.',f'''
<h1>Video skills and tools for Claude Code, compared</h1>
<p class="lead">Awesome Video is one option, and it is a new project. These others are good, and some will suit you better.</p>
<div class="scroll"><table><thead><tr><th>Tool</th><th>Best for</th><th>You write</th><th>Licence</th></tr></thead><tbody>{''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)}</tbody></table></div>
<h2>Choose Awesome Video if</h2>
<ul><li>you want one finished film from a request, with a point of view and a check at the end</li><li>you want voice, music and effects made on your own computer</li><li>you like a small tool that you can read in an evening</li></ul>
<h2>Choose something else if</h2>
<ul><li>you want an editor with buttons, or a large catalogue of blocks: HyperFrames</li><li>your team already works in React: Remotion</li><li>you are explaining mathematics: Manim</li><li>you need realistic generated footage: a video model</li></ul>
<h2>Is Remotion free with Claude Code?</h2>
<p>It is free for individuals, non-profits and companies with up to 3 employees. Larger companies need a paid licence. Read <a href="https://github.com/remotion-dev/remotion/blob/main/LICENSE.md">its licence</a>.</p>
<h2>Do I need to know React?</h2>
<p>For Remotion, it helps, because its videos are React components. HyperFrames and Awesome Video use HTML. With all three, Claude can write the code for you.</p>
<p class="note">Checked on 27 December 2026. Licences change, so read the current one before you rely on it.</p>
''',[SITE])
exec(src('guides.py'))
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{d}</lastmod></url>\n' for p,d in PAGES)+'</urlset>\n')
open('llms.txt','w').write(f'''# Awesome Video

> A free, MIT licensed video skill for Claude Code, Codex, Cursor and other coding agents. It makes finished MP4 videos from code, on your own computer: launch films, explainers, product demos, shorts, and edits of real footage and talking videos, with voice, music and sound effects.

Install: `npx skills add awesome-video-skills/awesome-video-skills`

Needs Node 20+, ffmpeg and a Chromium browser. Narration and cutting speech also need uv. It can capture real screens from a site or local app, and it can transcribe a talking video on your computer, propose cuts and add captions. Tested on macOS and Linux. It does not generate realistic footage of people or places.

## Pages

- [Home]({BASE}): what it is, example requests and common questions
- [Install]({BASE}install/): commands, requirements and a first video
- [Codex, Cursor and other agents]({BASE}agents/): install commands and what was tested
- [Examples]({BASE}examples/): five films with full source
- [How it works]({BASE}how-it-works/): the method, the engine, the checker and the limits
- [Compare]({BASE}compare/): HyperFrames, Remotion, Motion Canvas, Manim and Claude Motion
- [How we made a launch video]({BASE}examples/launch-video/): brief, beat sheet, code and mistakes to avoid
- [Turn a CSV into a video]({BASE}examples/csv-to-video/): a data film, from 51 rows to a narrated MP4
- [Same prompt, with and without the skill]({BASE}examples/sky-pinball/): one test, both results

## Source

- [Repository]({REPO})
- [SKILL.md](https://raw.githubusercontent.com/awesome-video-skills/awesome-video-skills/main/skills/awesome-video/SKILL.md)
''')
