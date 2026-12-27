# The three film guides and the 404 page. build.py runs this file.
L,SO,PI=FILMS[0],FILMS[1],FILMS[4]
page('examples/launch-video/','Make a launch video with Claude Code: how ours was made | Awesome Video','Watch a 32 second launch film that Claude wrote in code, then see its brief, beat sheet, scene code, photo credits and common mistakes to avoid.',f'''
<h1>How we made a launch video with Claude Code</h1>
<p class="lead">Claude wrote every move in this film as code, over public-domain photographs. It took several rounds of review, not one prompt.</p>
{player(L)}
<p>32 seconds, with music and effects and no voice. <a href="{YT}">Watch it on YouTube</a>, or get the <a href="{REL}{L[3]}">full quality MP4</a>, 1920x1080 at 60 frames a second.</p>
<h2>The brief came first</h2>
<p>Before drawing anything, the skill makes Claude write down three decisions. For this film they were:</p>
<ul>
<li><b>One sentence.</b> Ask for a video, get a finished film.</li>
<li><b>One world, with a rule.</b> A single day, from dawn to dusk and above the clouds. Every scene is a new hour.</li>
<li><b>One repeated device.</b> The playhead. It runs through the timeline and carries three changes of place.</li>
</ul>
<h2>The beat sheet</h2>
{table(('Time','Scene','What happens'),(('0:00','Dawn','The name rises behind a mountain'),('0:03','Field','A request is typed, and the camera follows the pointer to the button'),('0:07','Lake','The box opens into a timeline and the preview fills in'),('0:11','Coffee','The finished ad plays full screen'),('0:16','Fire','A list stops on “Colour grading”, and the slider changes the sky'),('0:22','Blue hour','One frame, four shapes'),('0:26','Above','The command, then the name')))}
<h2>The camera and the pointer</h2>
<p>This is the part at 0:03. The camera pushes in to the words, follows the pointer to the button, then lets go.</p>
<pre><code>s.camera([
  {{ at: 1.15, x: 0, y: 0, scale: 1 }},
  {{ at: 2.15, x: -760, y: -505, scale: 1.95,
    ease: 'inOutCubic' }},
  {{ from: 2.95, at: 4.05, x: -1290, y: -640,
    scale: 1.95, ease: 'inOutCubic' }},
  {{ from: 4.55, at: 5.55, x: 0, y: 0, scale: 1,
    ease: 'inOutQuart' }}, // and two more moves
]);

pointer(s, cur, [[2.7, 1180, 880], [4.1, 1436, 636],
  [4.6, 1436, 636], [5.3, 1530, 1130]], [CLICK]);</code></pre>
<h2>Mistakes to avoid</h2>
<p>We saw these in tests of the skill, and it now warns Claude about them:</p>
<ul>
<li>A panel that stays empty for more than 0.3 seconds while it opens. Start its contents before it has finished growing.</li>
<li>White type over a pale sky. Move the picture, not the type.</li>
<li>Text held for 0.3 seconds because the scene was too full. Cut a word, or give the scene half a second more.</li>
<li>A counter that ends on “0 min”. Decide what the last state says, such as “Ready now”.</li>
</ul>
<h2>Make one for your project</h2>
{CMD}
<p>Then open Claude Code in your project and ask:</p>
<blockquote>Make a 30 second launch video for this repo. Look at the README and the app first.</blockquote>
<p>Give it real screenshots if you have them. A real interface is more convincing than an invented one.</p>
<h2>Source and credits</h2>
<p>Read <a href="{REPO}/tree/main/examples/launch">the whole film</a> and its <a href="{REPO}/blob/main/examples/launch/CREDITS.md">photo credits</a>. The photographs are CC0. The coffee app is invented. The logo was made with an image generator.</p>
''',[SITE,vobj(L)],card='awesome-video-launch',alt=ALT[L[0]])
page('examples/csv-to-video/','Turn a CSV into a video with Claude Code: a worked example | Awesome Video','How 51 yearly solar prices became a 30 second narrated film: the data, the idea, the drawing scale, the script, and how to check the number it claims.',f'''
<h1>Turn a CSV into a video with Claude Code</h1>
<p class="lead">Claude made this 30 second film from a table of 51 prices and one short prompt. The voice was made on our own computer.</p>
{player(SO)}
{links(SO)}
<h2>The data</h2>
<p>The table has two columns: the year, and the price of one watt of solar panel in constant 2025 US dollars. These are five of its 51 rows.</p>
{table(('Year','Price of one watt'),(('1975','$132.38'),('1980','$36.60'),('1990','$12.09'),('2010','$2.51'),('2025','$0.12')))}
<p>The original CSV is not in our repository. All 51 values are in <a href="{REPO}/blob/main/examples/solar-shadow/data.js">data.js</a>.</p>
<h2>The idea: the picture is the chart</h2>
<p>The brief banned line charts, coins, leaves and lightbulbs. Instead, one solar panel casts a shadow, and the length of the shadow is the price. It is drawn at 11.5 pixels for each dollar, starting from zero, so $132.38 is a shadow 1,522 pixels long. As the price falls, the sun climbs and the shadow shrinks.</p>
<h2>The script</h2>
<ol>
<li>In 1975, one watt of solar panel cost $132.</li><li>This shadow is that price. Now, watch the sun.</li><li>By 1980, $37.</li><li>By 1990, $12.</li><li>By 2010, $2.50.</li><li>And in 2025? Twelve cents.</li><li>So the money that bought one watt now buys eleven hundred.</li><li>Same sun. Less than a thousandth of the price.</li>
</ol>
<h2>Check the number yourself</h2>
<p>132.3757 divided by 0.12021687 is 1,101, and the fall is 99.9%. Do this for any figure in your own film. The skill tells Claude to work the numbers out again, but its checker measures the layout and the sound, not the truth.</p>
<h2>What this data does not say</h2>
<p>These are prices for panels only, without installation. They are global estimates before 2010 and European market prices from 2010.</p>
<h2>Try it with your own file</h2>
<blockquote>Turn sales.csv into a vertical video about our best month.</blockquote>
<p>It helps to say what the units are, where the numbers come from, and the one point that the film should make.</p>
{CMD}
<p class="note">Data: IRENA (2025) and other sources, with major processing by <a href="https://ourworldindata.org/grapher/solar-pv-prices">Our World in Data</a>, CC BY 4.0.</p>
''',[SITE,vobj(SO)],card='solar-shadow',alt=ALT[SO[0]])
def side(n,cap): return f'<figure><video controls muted loop playsinline preload="none" width="360" height="640" poster="/media/{n}.webp" src="/media/{n}.mp4" aria-label="{cap}"></video><figcaption>{cap}</figcaption></figure>'
page('examples/sky-pinball/','Same prompt, with and without a video skill: one Claude test | Awesome Video','We gave Claude one prompt twice, with and without a video skill. Watch both results, read the brief behind the pinball film, and see how to avoid a generic look.',f'''
<h1>One prompt, with and without the skill</h1>
<p class="lead">Why is the sky blue? With the skill, Claude answered with a pinball machine.</p>
{player(PI)}
{links(PI)}
<h2>The prompt</h2>
<blockquote>make me a 20-ish second vertical video for tiktok that explains why the sky is blue, with a voiceover. make it look really good</blockquote>
<h2>Both results</h2>
<p>It was the same model, on the same computer. This is one run of each, not a benchmark. Claude can already make a good video without us.</p>
<div class="pair">{side('sky-with','With the skill: a pinball machine')}{side('sky-without','Without it: space and glowing waves')}</div>
<p>These two are short, silent previews.</p>
<h2>What the brief decided</h2>
<ul>
<li><b>Three worlds were considered:</b> a paint-shop swatch card, a coin-sorting machine and a pinball table. The pinball table explains scattering by itself: blue light bounces around, and red mostly rolls straight through.</li>
<li><b>One repeated device:</b> the ball.</li>
<li><b>A list of things to avoid:</b> glow, gradients, glass, cloud icons, a globe and a prism.</li>
<li><b>One fact to prove:</b> blue light scatters about six times more than red. So the red ball grazes once, and the blue ball bounces six times.</li>
</ul>
<h2>Why do videos made with Claude look generic?</h2>
<p>Our view is that a video can render without an error and still look generic, because nobody chose a look. The skill lists common defaults and asks for a decision instead:</p>
{table(('Default','Instead'),(('Purple-to-blue gradient, glowing blobs, empty glass cards','A real photograph, or flat colours that change from scene to scene'),('Near-black background with one neon accent','A palette taken from the subject'),('Centred title over a centred subtitle','Type that is cropped, stacked, or shares the frame with an object'),('Everything fades up a little','Motion that says something: it drops, slides, is cut out or is pushed'),('Three icon cards in a row','One example, shown large'),('Logo intro','The most interesting frame first, and the logo last')))}
<h2>You can do this without our skill</h2>
<ol>
<li>Ask Claude for three visual worlds that suit the subject, and choose one.</li>
<li>Fix three to five colours and about five text sizes before anything is drawn.</li>
<li>Write a short list of clichés that are not allowed.</li>
<li>Look at still frames before anything moves.</li>
</ol>
<h2>What the voice says</h2>
<p>The sky is a pinball machine. White sunlight is really every color at once. Red rolls almost straight through the air. Blue bounces. About six times more than red. So blue hits your eyes from everywhere. At sunset, there's more air, so the blue bounces away. Red is what's left.</p>
{CMD}
''',[SITE,vobj(PI)])
page('404.html','Page not found | Awesome Video','This page does not exist.','''
<h1>That page is not here</h1>
<p class="lead">Try one of these instead.</p>
<ul><li><a href="/">Home</a></li><li><a href="/install/">Install the skill</a></li><li><a href="/examples/">Watch the films</a></li><li><a href="/how-it-works/">How it works</a></li></ul>
''',[SITE])
