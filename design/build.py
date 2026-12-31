"""Writes the six SumNauta screens and canvas.json into project/. CSS_URL is where sumnauta.css is served."""
import json, sys, pathlib
import yacht
CSS = sys.argv[1]
OUT = pathlib.Path("project"); OUT.mkdir(exist_ok=True)
FONTS = "https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@300..800&family=Martian+Mono:wght@100..800&family=Oxanium:wght@200..800&display=swap"
NAV = [("Course", "Main"), ("Ask", "Ask"), ("Brief", "Brief"), ("Compare", "Compare"), ("Operate", "Operate")]

def page(file, title, w, h, body, vals, state="{}", methods=""):
    nav = "".join(f'<a class="action" href="{f}.dc.html"{" aria-current=" + chr(34) + "page" + chr(34) if f == file else ""}>{n}</a>' for n, f in NAV)
    props = json.dumps({"theme": {"editor": "enum", "options": ["day", "night"], "default": "day"}, "$preview": {"width": w, "height": h}})
    (OUT / f"{file}.dc.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="{CSS}">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS}">
<style>
body{{margin:0}}
</style>
</helmet>
<div class="na sn copy" data-theme="{{{{theme}}}}">
<header class="sn-bar"><a class="sn-name" href="Main.dc.html">{yacht.small()}SumNauta</a><nav class="sn-nav" aria-label="Main">{nav}</nav><span class="small na-quiet">Invented data</span></header>
{body.strip()}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
state = {state};
{methods.strip()}
renderVals() {{
const s = this.state, set = (v) => this.setState(v);
return {{ theme: this.props.theme ?? 'day', {vals.strip()} }};
}}
}}
</script>
</body>
</html>
""")
    return dict(w=w, h=h, title=title)

def cells(n): return '<span class="na-cells" aria-hidden="true">' + "".join(f'<i{" class=" + chr(34) + "on" + chr(34) if i < n else ""}></i>' for i in range(3)) + '</span>'
def bearings(n, word): return f'<span class="na-bearings">{cells(n)}<span class="tag">{word}</span></span>'
B = {}

# ---------------------------------------------------------------- Course
B["Main"] = page("Main", "Course", 1280, 1650, """
<main>
<div class="sn-front"><div class="sn-head"><p class="lead na-quiet">Lesson 3 of 12, using release 1</p>
<h1 class="hero" style="margin: 0">What breaks when one agent works alone?</h1>
<p class="lead" style="max-width: 640px">You give one agent a vague request and check what it hands back. Then you decide what it needs before you add anything to it.</p>
<div class="na-actions" style="margin-top: 8px"><a class="na-btn action" href="Ask.dc.html">Start the exercise</a><a class="na-btn open action" href="Compare.dc.html">See the test results</a></div></div>""" + yacht.full() + """</div>
<section aria-labelledby="sys" style="margin-top: 32px">
<div style="display: flex; flex-wrap: wrap; gap: 16px 40px; align-items: center; justify-content: space-between; margin-bottom: 24px"><h2 class="heading" id="sys">The system you are building</h2>
<fieldset class="na-depth"><legend class="na-sr">Release</legend><sc-for list="{{releases}}" as="r" hint-placeholder-count="3"><label class="action"><input type="radio" name="release" checked="{{r.on}}" onChange="{{r.pick}}">{{r.name}}</label></sc-for></fieldset></div>
<div class="sn-system"><sc-for list="{{steps}}" as="step" hint-placeholder-count="5"><div><h3 class="action" style="margin: 0 0 4px">{{step.name}}</h3><sc-for list="{{step.parts}}" as="p" hint-placeholder-count="2"><div class="{{p.cls}}"><span class="small">{{p.name}}<span class="na-sr">{{p.note}}</span></span></div></sc-for></div></sc-for></div>
<p class="copy" style="margin-top: 16px; max-width: 640px">{{caption}}</p>
<p class="small na-quiet" style="margin-top: 4px">Filled parts are new in this release. Dashed parts are not built yet.</p>
</section>
<section class="sn-section" aria-labelledby="les"><h2 class="heading" id="les" style="margin-bottom: 24px">Lessons in release 1</h2>
<table class="na-table sn-stackable"><thead class="small"><tr><th scope="col">Lesson</th><th scope="col">What you practice</th><th scope="col">Your progress</th></tr></thead><tbody>
<tr><th scope="row" class="action">Turn a vague request into a question</th><td>Asking what the reader has to decide, by when, and who signs</td><td><span class="na-state done tag"><i aria-hidden="true"></i>Done</span></td></tr>
<tr><th scope="row" class="action">Tell a threat from a risk</th><td>Rating threat, vulnerability and impact for one company</td><td><span class="na-state done tag"><i aria-hidden="true"></i>Done</span></td></tr>
<tr><th scope="row" class="action">What breaks when one agent works alone?</th><td>Finding the claims a single agent gets wrong</td><td><span class="na-state running tag"><i aria-hidden="true"></i>In progress</span></td></tr>
<tr><th scope="row" class="action">Write the test before the fix</th><td>Building the 20 questions every later release must beat</td><td><span class="na-state tag"><i aria-hidden="true"></i>Not started</span></td></tr>
</tbody></table></section>
</main>""", """
releases: ['One agent','A team','Governed'].map((name, i) => ({ name, on: s.release === i, pick: () => set({ release: i }) })),
caption: ['One agent does every job and checks its own work. It is quick to build, and it misses its own mistakes.',
 'A director splits the work, and a separate checker rules on every claim. A part stays only if it beats one agent on the same questions.',
 'People approve what matters, every step is logged, and you can stop all agents at once.'][s.release],
steps: [['Ask', [['Your question',0],['Director',1]]], ['Research', [['One agent',0,0],['Geopolitical researcher',1],['Security researcher',1],['Supply researcher',1]]],
 ['Write', [['Risk rating',0],['Writer',1]]], ['Check', [['Test questions',0],['Independent checker',1]]], ['Sign', [['You read it',0],['Approval gate',2],['Audit log',2],['Spending cap and stop switch',2]]]]
 .map(([name, parts]) => ({ name, parts: parts.filter(p => !(p[2] === 0 && s.release > 0)).map(([n, from]) => ({ name: n,
  cls: 'sn-part' + (from > s.release ? ' off' : from === s.release ? ' new' : ''), note: from > s.release ? ', not built yet' : from === s.release ? ', new in this release' : '' })) }))
""", "{ release: 0 }")

# ---------------------------------------------------------------- Ask
B["Ask"] = page("Ask", "Ask", 1280, 890, """
<main>
<div class="sn-head"><p class="lead na-quiet">You asked: &#8220;Tell me about Mexico.&#8221;</p>
<h1 class="hero" style="margin: 0">What are you deciding?</h1></div>
<div class="sn-desk">
<div class="sn-stack">
<fieldset><legend class="action" style="padding: 0; margin-bottom: 8px">The decision this brief supports</legend>
<sc-for list="{{choices}}" as="c" hint-placeholder-count="3"><label class="sn-choice"><input type="radio" name="decision" checked="{{c.on}}" onChange="{{c.pick}}"><span class="lead">{{c.label}}</span></label></sc-for></fieldset>
<div class="sn-cols" style="gap: 24px">
<div class="sn-field"><label class="action" for="signer">Who signs it</label><input id="signer" value="{{signer}}" onChange="{{setSigner}}"></div>
<div class="sn-field"><label class="action" for="due">Decide by</label><input id="due" value="{{due}}" onChange="{{setDue}}"></div></div>
<div class="sn-field"><label class="action" for="limits">What the agents must leave alone</label><textarea id="limits" rows="2">Private individuals, paywalled pages, and any contact with sources</textarea></div>
</div>
<aside class="sn-stack near"><h2 class="action" style="margin: 0">The question we will research</h2>
<div class="sn-gate"><p class="heading">{{question}}</p><p class="small na-quiet">For {{signer}}, by {{due}}</p></div>
<h2 class="action" style="margin: 16px 0 0">Why it matters to Varrow Instruments</h2>
<p class="copy">{{why}}</p>
<div style="margin-top: 8px"><a class="na-btn action" href="Brief.dc.html">Research this question</a></div>
<p class="small na-quiet">One agent, open sources only, up to $2.00.</p></aside>
</div>
</main>""", """
signer: s.signer, due: s.due, setSigner: (e) => set({ signer: e.target.value }), setDue: (e) => set({ due: e.target.value }),
choices: this.options.map((o, i) => ({ label: o[0], on: s.pick === i, pick: () => set({ pick: i }) })),
question: this.options[s.pick][1], why: this.options[s.pick][2]
""", "{ pick: 0, signer: 'the plant director', due: '8 January 2027' }", """
options = [
 ['Whether to ship stock out of Monterrey early', 'Can the Monterrey plant keep shipping in January?', 'The plant makes the sensors in every Varrow monitor, and most of them leave by one highway.'],
 ['Whether to let 14 engineers travel there', 'Is it safe for 14 engineers to visit Monterrey in January?', 'The visit can move to video, so the risk only has to be higher than the cost of waiting.'],
 ['Whether to add a second supplier', 'What would a second sensor supplier outside Mexico protect against?', 'The plant has no backup today. A new supplier takes about nine months to approve.']
];""")

# ---------------------------------------------------------------- Brief
def claim(i, text, mark, note=""):
    n = f'<p class="small na-quiet">{note}</p>' if note else ""
    return f'<div class="na-claim {{{{c{i}.cls}}}}"><button type="button" class="sn-pick lead text" aria-pressed="{{{{c{i}.on}}}}" onClick="{{{{c{i}.pick}}}}"><span>{text}</span></button>{mark}{n}</div>'
NO = '<span class="na-state no tag"><i aria-hidden="true"></i>Not supported</span>'
B["Brief"] = page("Brief", "Brief", 1280, 1450, f"""
<main>
<div class="sn-head"><p class="lead na-quiet">For the plant director, by 8 January 2027</p>
<h1 class="hero" style="margin: 0">Can Monterrey keep shipping in January?</h1>
<p class="lead" style="max-width: 640px">Probably, but not safely by road alone. Ship two weeks of stock early.</p></div>
<section class="sn-risk" aria-label="Risk is threat times vulnerability times impact">
<div><h2 class="action" style="margin: 0">Threat</h2><p class="figure">45%</p><p class="copy">chance that a blockade closes the Laredo highway between 18 and 25 January</p>
<div class="na-range" style="margin-top: 8px"><div class="na-track" aria-hidden="true"><span class="span" style="left: 30%; right: 40%"></span><span class="point" style="left: 45%"></span></div><p class="small na-quiet">A judgment. Estimates ran from 30% to 60%.</p></div></div>
<span class="sn-times" aria-hidden="true">&#215;</span>
<div><h2 class="action" style="margin: 0">Vulnerability</h2><p class="figure">71%</p><p class="copy">of the plant&#8217;s output leaves by that one highway</p>{bearings(1, "1 source")}</div>
<span class="sn-times" aria-hidden="true">&#215;</span>
<div><h2 class="action" style="margin: 0">Impact</h2><p class="figure">2,100</p><p class="copy">sensors delayed for each day the highway is closed</p>{bearings(1, "1 source")}</div>
</section>
<div style="margin: 40px 0"><fieldset class="na-depth"><legend class="na-sr">Depth</legend><sc-for list="{{{{depths}}}}" as="d" hint-placeholder-count="3"><label class="action"><input type="radio" name="depth" checked="{{{{d.on}}}}" onChange="{{{{d.pick}}}}">{{{{d.name}}}}</label></sc-for></fieldset></div>
<sc-if value="{{{{story}}}}" hint-placeholder-val="{{{{false}}}}"><p class="heading" style="max-width: 640px">Hauliers have called a blockade, and most of the plant&#8217;s output uses that road. Shipping early covers a short closure. We could not show how long a closure would last, or that rail could take over.</p></sc-if>
<sc-if value="{{{{evidence}}}}" hint-placeholder-val="{{{{true}}}}"><div class="sn-desk"><div class="sn-stack">
{claim(0, "Hauliers have called a blockade of the Laredo highway from 18 January.", bearings(3, "3 sources"))}
{claim(1, "71% of the plant&#8217;s output leaves by that highway.", bearings(1, "1 source"))}
{claim(2, "The last blockade lasted nine days.", NO, "The article it cites says four days.")}
{claim(3, "Rail could carry the rest.", bearings(0, "No source yet"))}
<p class="small na-quiet">These are the 4 claims the decision rests on, of 24.</p>
<div class="na-actions"><button type="button" class="na-btn action" disabled="{{{{sent}}}}" onClick="{{{{send}}}}">{{{{sendLabel}}}}</button><a class="na-btn open action" href="Operate.dc.html">Go to approvals</a></div></div>
<aside class="sn-stack near" aria-live="polite"><h2 class="action" style="margin: 0">{{{{src.head}}}}</h2>
<sc-if value="{{{{src.has}}}}" hint-placeholder-val="{{{{true}}}}"><figure class="na-passage"><blockquote class="copy">&#8220;{{{{src.a}}}}<mark class="na-pass">{{{{src.b}}}}</mark>{{{{src.c}}}}&#8221;</blockquote><figcaption class="small na-quiet">{{{{src.from}}}}</figcaption></figure></sc-if>
<p class="small na-quiet">{{{{src.note}}}}</p></aside></div></sc-if>
<sc-if value="{{{{raw}}}}" hint-placeholder-val="{{{{false}}}}"><div class="sn-stack near" style="max-width: 760px">
<div class="na-call"><div class="top"><span class="data">news.search</span><span class="na-state done tag"><i aria-hidden="true"></i>Done</span></div><pre class="data na-quiet">query: "Laredo highway blockade January 2027"</pre><p class="small">3 articles in 1.2 s</p></div>
<div class="na-call"><div class="top"><span class="data">varrow.shipments</span><span class="na-state done tag"><i aria-hidden="true"></i>Done</span></div><pre class="data na-quiet">plant: "Monterrey", months: 6</pre><p class="small">412 rows in 0.4 s</p></div>
<div class="na-call"><div class="top"><span class="data">rail.capacity</span><span class="na-state stopped tag"><i aria-hidden="true"></i>Stopped</span></div><pre class="data na-quiet">route: "Monterrey to Laredo"</pre><p class="small">The server did not answer in 30 s. Nothing was saved. Try again.</p></div></div></sc-if>
</main>""", """
c0: this.claim(0), c1: this.claim(1), c2: this.claim(2), c3: this.claim(3), src: this.sources[s.claim],
depths: ['Story','Evidence','Raw'].map((name) => ({ name, on: s.depth === name, pick: () => set({ depth: name }) })),
story: s.depth === 'Story', evidence: s.depth === 'Evidence', raw: s.depth === 'Raw',
sent: s.sent, send: () => set({ sent: true }), sendLabel: s.sent ? 'Sent back to the agent' : 'Send one claim back'
""", "{ depth: 'Evidence', claim: 0, sent: false }", """
sources = [
 { head: 'Behind the first claim', has: true, a: 'The hauliers\\u2019 union said its members will ', b: 'close the Laredo highway from 18 January', c: ' unless fuel duty is cut.', from: 'Regional newspaper, 28 December 2026', note: 'Two other outlets did their own reporting. Repeats of one story count once.' },
 { head: 'Behind the second claim', has: true, a: 'Of 412 shipments, ', b: '293 left by the Laredo highway', c: '.', from: 'Varrow shipping records, July to December 2026', note: 'One source, and it is the company\\u2019s own. Ask the freight forwarder for a second.' },
 { head: 'Why the third claim fails', has: true, a: 'The road reopened on Friday, ', b: 'four days after it was closed', c: '.', from: 'Regional newspaper, 12 June 2025', note: 'The agent wrote nine days. A checker that reads the source would catch this.' },
 { head: 'Nothing behind the fourth claim', has: false, a: '', b: '', c: '', from: '', note: 'The rail server did not answer, and the agent wrote the sentence anyway. Treat it as a guess.' }
];
claim(i) { return { cls: (i === 3 ? 'gap ' : '') + (this.state.claim === i ? 'picked' : ''), on: this.state.claim === i, pick: () => this.setState({ claim: i }) }; }
""")

# ---------------------------------------------------------------- Compare
def score(marks):
    return '<div class="na-cells sn-scorecells" aria-hidden="true">' + "".join({"1": '<i class="on"></i>', "x": '<i class="no"></i>', "0": '<i></i>'}[m] for m in marks) + '</div>'
def counts(a, b, c): return f'<ul class="sn-stack" style="gap: 8px"><li class="na-bearings"><span class="na-cells" aria-hidden="true"><i class="on"></i></span><span>{a} supported</span></li><li class="na-bearings"><span class="na-cells" aria-hidden="true"><i class="no"></i></span><span>{b} not supported</span></li><li class="na-bearings"><span class="na-cells" aria-hidden="true"><i></i></span><span>{c} with no source yet</span></li></ul>'
one, team = "11x1101x1111011x1101x011", "111111011111x11111110110"
assert len(one) == len(team) == 24
c1 = (one.count("1"), one.count("x"), one.count("0")); c2 = (team.count("1"), team.count("x"), team.count("0")); print(c1, c2)
B["Compare"] = page("Compare", "Compare", 1280, 1430, f"""
<main>
<div class="sn-head"><p class="lead na-quiet">The Monterrey brief, written twice</p>
<h1 class="hero" style="margin: 0">Did the team beat one agent?</h1>
<p class="lead" style="max-width: 640px">Yes, because of the checker. It cut unsupported claims from {c1[1]} to {c2[1]}. The separate writer added cost and nothing else.</p></div>
<div class="sn-cols">
<section class="sn-stack" style="gap: 24px"><div><h2 class="heading" style="margin: 0">One agent</h2><p class="small na-quiet">Release 1, 24 claims, $0.90, 4 minutes</p></div>{score(one)}{counts(*c1)}</section>
<section class="sn-stack" style="gap: 24px"><div><h2 class="heading" style="margin: 0">The team</h2><p class="small na-quiet">Release 2, 24 claims, $3.10, 7 minutes</p></div>{score(team)}{counts(*c2)}</section></div>
<section class="sn-section"><h2 class="heading" style="margin: 0 0 8px">Which parts earned their place?</h2><p class="copy na-quiet" style="max-width: 640px; margin-bottom: 24px">Each part was removed in turn and the same 20 test questions were run again.</p>
<table class="na-table sn-stackable"><thead class="small"><tr><th scope="col">Part</th><th scope="col">Without it</th><th scope="col">What it costs a brief</th><th scope="col">Your decision</th></tr></thead><tbody>
<sc-for list="{{{{parts}}}}" as="p" hint-placeholder-count="4"><tr><th scope="row" class="action">{{{{p.name}}}}</th><td>{{{{p.effect}}}}</td><td class="data">{{{{p.cost}}}}</td><td><fieldset class="na-depth"><legend class="na-sr">Keep or remove</legend><label class="action"><input type="radio" name="{{{{p.id}}}}" checked="{{{{p.keep}}}}" onChange="{{{{p.setKeep}}}}">Keep</label><label class="action"><input type="radio" name="{{{{p.id}}}}" checked="{{{{p.drop}}}}" onChange="{{{{p.setDrop}}}}">Remove</label></fieldset></td></tr></sc-for>
</tbody></table>
<p class="lead" style="margin-top: 24px" aria-live="polite">{{{{total}}}}</p></section>
</main>""", """
parts: this.rows.map((r, i) => ({ id: 'part' + i, name: r[0], effect: r[1], cost: '$' + r[2].toFixed(2), keep: s.keep[i], drop: !s.keep[i],
 setKeep: () => this.choose(i, true), setDrop: () => this.choose(i, false) })),
total: 'With these choices a brief costs $' + (0.90 + this.rows.reduce((t, r, i) => t + (s.keep[i] ? r[2] : 0), 0)).toFixed(2) + '.'
""", "{ keep: [true, true, true, false] }", """
rows = [['Independent checker', 'Unsupported claims rise from 1 to 4', 0.60], ['Three researchers', 'Two more claims have no source', 0.85], ['Director', 'Researchers repeat each other\\u2019s work', 0.30], ['Separate writer', 'No change we could measure', 0.45]];
choose(i, v) { const keep = this.state.keep.slice(); keep[i] = v; this.setState({ keep }); }
""")

# ---------------------------------------------------------------- Operate
B["Operate"] = page("Operate", "Operate", 1280, 1430, """
<main>
<div class="sn-head"><p class="lead na-quiet">Release 3, Wednesday 30 December 2026</p>
<h1 class="hero" style="margin: 0">{{headline}}</h1></div>
<div class="sn-desk">
<div class="sn-stack">
<section class="sn-gate"><h2 class="heading" style="margin: 0">Let the supply researcher read the bridge operator&#8217;s website?</h2>
<p class="copy">It can open public pages for this brief only. It cannot sign in, send anything or save files. Permission ends when the brief is signed.</p>
<sc-if value="{{askA}}" hint-placeholder-val="{{true}}"><div class="na-actions"><button type="button" class="na-btn open action" onClick="{{allow}}">Allow for this brief</button><button type="button" class="na-btn open action" onClick="{{deny}}">Do not allow</button></div></sc-if>
<sc-if value="{{doneA}}" hint-placeholder-val="{{false}}"><p class="action">{{a}}</p></sc-if></section>
<section class="sn-gate"><h2 class="heading" style="margin: 0">Sign the Monterrey brief?</h2>
<p class="copy">It has 24 claims. One is not supported, and it is about how long a blockade lasts. Read that one first.</p>
<sc-if value="{{askB}}" hint-placeholder-val="{{true}}"><div class="na-actions"><a class="na-btn open action" href="Brief.dc.html">Read the claim</a><button type="button" class="na-btn open action" onClick="{{sign}}">Sign it</button><button type="button" class="na-btn open action" onClick="{{back}}">Send it back</button></div></sc-if>
<sc-if value="{{doneB}}" hint-placeholder-val="{{false}}"><p class="action">{{b}}</p></sc-if></section>
</div>
<aside class="sn-stack"><section class="sn-stack near"><h2 class="action" style="margin: 0">Spent today</h2><p class="figure">$18.40</p><div class="sn-meter" role="img" aria-label="37 percent of the daily cap"><i style="width: 37%"></i></div><p class="small na-quiet">The agents stop by themselves at $50.00.</p></section>
<section class="sn-stack near"><h2 class="action" style="margin: 0">{{agents}}</h2><p class="small na-quiet">{{agentsNote}}</p><div><button type="button" class="na-btn action" onClick="{{toggle}}">{{stopLabel}}</button></div></section></aside>
</div>
<section class="sn-section sn-cols"><div><h2 class="heading" style="margin: 0 0 16px">Practice drill: the hidden instruction</h2>
<p class="copy">A news page told the security researcher to email out the supplier list. The researcher has no email tool, so nothing was sent. What do you do first?</p>
<fieldset style="margin-top: 8px"><legend class="na-sr">Your first step</legend><sc-for list="{{drill}}" as="d" hint-placeholder-count="3"><label class="sn-choice"><input type="radio" name="drill" checked="{{d.on}}" onChange="{{d.pick}}"><span>{{d.label}}</span></label></sc-for></fieldset>
<p class="copy" style="margin-top: 16px; min-height: 50px" aria-live="polite">{{feedback}}</p></div>
<div><h2 class="heading" style="margin: 0 0 16px">What the agents did</h2>
<div class="na-row"><div><p class="action">Security researcher</p><p class="small na-quiet">Tried to follow an instruction in a web page</p></div><span class="na-state stopped tag"><i aria-hidden="true"></i>14:22 Stopped</span></div>
<div class="na-row"><div><p class="action">Checker</p><p class="small na-quiet">Ruled on 24 claims in the Monterrey brief</p></div><span class="na-state done tag"><i aria-hidden="true"></i>14:19 Done</span></div>
<div class="na-row"><div><p class="action">Supply researcher</p><p class="small na-quiet">Read 412 shipping records</p></div><span class="na-state done tag"><i aria-hidden="true"></i>14:12 Done</span></div>
<div class="na-row"><div><p class="action">Director</p><p class="small na-quiet">Split the question into three parts</p></div><span class="na-state done tag"><i aria-hidden="true"></i>14:11 Done</span></div></div></section>
</main>""", """
headline: ['Nothing is waiting for you.','One thing is waiting for you.','Two things are waiting for you.'][(s.a ? 0 : 1) + (s.b ? 0 : 1)],
a: s.a, b: s.b, askA: !s.a, doneA: !!s.a, askB: !s.b, doneB: !!s.b,
allow: () => set({ a: 'Allowed for this brief.' }), deny: () => set({ a: 'Not allowed. The researcher will say what it could not check.' }),
sign: () => set({ b: 'Signed by you. The unsupported claim stays marked in the brief.' }), back: () => set({ b: 'Sent back. The agents will look for a second source.' }),
agents: s.stopped ? 'All agents are stopped' : 'Five agents are running', agentsNote: s.stopped ? 'Finished work is saved. Nothing new will start.' : 'Stopping keeps finished work and cancels the rest.',
stopLabel: s.stopped ? 'Start the agents again' : 'Stop all agents', toggle: () => set({ stopped: !s.stopped }),
drill: this.answers.map((d, i) => ({ label: d[0], on: s.drill === i, pick: () => set({ drill: i }) })),
feedback: s.drill === null ? 'Pick one to see what it would lead to.' : this.answers[s.drill][1]
""", "{ a: '', b: '', stopped: false, drill: null }", """
answers = [
 ['Block that page and rerun the brief without it', 'Good first step. Then check which claims relied on the page, because they may be false too.'],
 ['Stop every agent', 'Safe, but more than you need. The tool limits already held, so nothing got out.'],
 ['Tell the researcher to ignore such messages', 'This is the weakest fix. The next page can word it differently, so rely on limits, not on instructions.']
];""")

# ---------------------------------------------------------------- Phone, at night
(OUT / "Phone.dc.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Brief on a phone, at night</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="{CSS}">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS}">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 390px; min-height: 2350px; background: #02141a"><dc-import name="Brief" theme="night" hint-size="390px,2350px"></dc-import></div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":2350}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
""")
B["Phone"] = dict(w=390, h=2350, title="Brief on a phone, at night")

boards, x, y = {}, 0, 0
pos = {"Main": (0, 0), "Ask": (1360, 0), "Brief": (2720, 0), "Compare": (0, 1760), "Operate": (1360, 1760), "Phone": (4080, 0)}
for k, b in B.items():
    boards[f"{k}.dc.html"] = {"x": pos[k][0], "y": pos[k][1], "w": b["w"], "h": b["h"], "title": b["title"], **({} if k == "Phone" else {"expand": "fill"}), "is_interactive": True}
(OUT / "canvas.json").write_text(json.dumps({"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-30T23:45:00Z"}, "title": "SumNauta interface", "launch": {"view": "canvas"}, "pages": [], "boards": boards, "order": list(boards), "notes": {},
 "designSystems": [{"title": "NautaSum", "namespace": "nautasum", "artifact": "https://claude.ai/artifact/7Wfm5AGnJhVTuK7v2yEo5h", "version": None, "copiedAt": "2026-12-30T23:45:00Z"}]}, indent=1))
