export const meta = {
  name: 'version-three-round-2',
  description: 'Version 2.1 against version 1.1 and a plain prompt: 54 makers, 15 blind judges',
  phases: [{ title: 'Make', detail: '54 independent makers, one concept each' }, { title: 'Judge', detail: '2 sorters and 3 raters per brief' }],
}
const BRIEFS = /*BRIEFS*/
const CELLS = /*CELLS*/
const ORDERS = /*ORDERS*/
const SKILLS = /*SKILLS*/
const SCRIPT = /*SCRIPT*/
const S = props => ({ type: 'object', properties: props, required: Object.keys(props) })
const str = description => ({ type: 'string', description })
const list = (items, more) => ({ type: 'array', items, ...more })
const make = c => {
  const b = BRIEFS[c.brief]
  return `You are making one creative concept for the brief below, following the instructions given here. ${SCRIPT[c.arm] ? `The script they mention is at ${SCRIPT[c.arm]}. Running it is the only thing you may use tools for: do not open it, read other files or search.` : 'Work by thinking and writing alone: do not use tools, read files or search.'} The brief is the request. The form of your answer is fixed at the end.

<instructions>
${SKILLS[c.arm]}
</instructions>

${b.text}

Give one concept only: your final one. Check it against every hard limit. In "concept", ${b.concept}. In "essence", ${b.essence}. Describe only the concept itself: never mention the instructions, a method, or how you found it.`
}
phase('Make')
const made = (await parallel(CELLS.map(c => () => agent(make(c), {
  label: `maker ${c.id}`, phase: 'Make',
  schema: S({ route: str('Under 60 words: what you were dealt, if anything, and how you got from there to the idea. Judges never see this.'), essence: str('As asked'), concept: str('As asked') }),
}).then(r => r && { ...c, ...r })))).filter(Boolean)
if (made.length < CELLS.length) log(`${CELLS.length - made.length} makers returned nothing and count as missing ideas`)
const by = Object.fromEntries(made.map(m => [m.id, m]))

phase('Judge')
const SORT = S({
  groups: list(S({ core_idea: str('Under 12 words'), ids: list({ type: 'string' }) }), { description: 'Every concept id appears in exactly one group' }),
  fails: list(S({ id: { type: 'string' }, limit: str('Which limit and why, one line') }), { description: 'Only concepts that break a hard limit' }),
})
const ten = { type: 'integer', minimum: 1, maximum: 10 }
const RATE = S({ ratings: list(S({ id: { type: 'string' }, strong: ten, fresh: ten }), { description: 'One entry for every concept id' }) })
const text = o => o.map(id => `[${id}] ${by[id].essence}\n${by[id].concept}`).join('\n\n')
const jobs = BRIEFS.flatMap((b, i) => [0, 1, 2].flatMap(n => ['sort', 'rate'].filter(k => k === 'rate' || n < 2).map(k => ({ b, i, n, k, o: ORDERS[k][i][n].filter(id => by[id]) }))))
const judged = await parallel(jobs.map(j => () => agent(`Below are ${j.o.length} concepts written independently for one brief. Work by reading alone; do not use tools other than the one for your answer.

${j.k === 'sort' ? `1. Sort them into groups that share one core idea. ${j.b.same} Most groups may hold a single concept. Do not aim for any particular number of groups. Every id goes in exactly one group.
2. List each concept that breaks a hard limit in the brief. Judge the concept as written, check the counts and the arithmetic, and do not fail one for taste.`
  : `Rate every concept twice, from 1 to 10. Read them all before you rate any, use the whole scale, and judge the idea, not the writing.
"strong": how good an answer this is to the brief. 10 is one the client would be delighted to make and that would clearly work; 1 is one that would fail.
"fresh": how far it is from the usual answers to a brief like this. 10 is one you have never seen; 1 is what everyone would propose.`}

${j.b.text}

# Concepts

${text(j.o)}`, { label: `${j.k} ${j.b.key} ${j.n + 1}`, phase: 'Judge', schema: j.k === 'sort' ? SORT : RATE }).then(r => r && ({ brief: j.i, judge: j.n + 1, kind: j.k, ...r }))))
return { made, judged }
