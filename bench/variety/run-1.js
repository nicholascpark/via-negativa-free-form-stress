export const meta = {
  name: 'variety-test',
  description: 'Dice vs self-made image vs plain prompt: how many distinct useful ideas from 10 runs each',
  phases: [{ title: 'Make', detail: '30 independent makers, one concept each' }, { title: 'Judge', detail: '3 blind judges group all 30' }],
}
const BRIEF = `# Brief
A twelve-room hotel in an old building in a mid-sized town wants one signature thing that every guest meets on arrival: something they notice, remember, and mention to a friend later. It can be an object, a gesture, a space, a sound, a ritual, or anything else.

Hard limits:
- At most $4,000 to make, and at most $5 per arriving guest to run
- One member of staff is on duty at arrival, and it takes them under two minutes per guest
- No screens and no phones
- It works every day of the year, and for guests who are tired, late, or do not speak the language
- Nobody has to explain it`
const FORM = `Give one concept only: your final one. Work it out by thinking alone: do not use tools, read files or search. In "concept", write 110 to 150 plain words saying exactly what the guest meets, what it looks, sounds or feels like, how it is run each day, and roughly what it costs. In "essence", say in under 20 words what the guest actually experiences.`
const STEP2 = {
  dice: d => `Your image was drawn for you by chance: "${d}". Keep it. Never redraw it or swap it.`,
  own: () => `Think of an image yourself: one phrase in which something is perceived through the wrong sense, followed by one thing to remove. The form is "the [sensation] of [thing], [perceived as something else]; remove [something]". Keep the first one you think of. Never swap it.`,
}
const process = c => `You are making one creative concept. Follow this process.

1. Take away. In one line, write the idea you would give right now. Name what it cannot live without. Give both up. The removal must be real: the same idea in other clothes does not count. Keep what the brief truly requires.
2. Receive. ${STEP2[c.arm](c.draw)}
3. Unsay. Write what the image is not: its literal subject, its cliché, the first idea it suggests. Give those up too. Say in one sentence what remains: a behaviour, a proportion, a way of appearing or fading.
4. Make. Build from that sentence into something a person could see, hold, enter or use. Choose materials, form, colour, words or timing exactly. Look for what to leave out before adding anything. Then compare it with the idea from step 1. If the skeleton is the same, go back to step 3 once. The finished concept never mentions or explains the image.
5. Check it against the brief as a stranger would. The image has authority to make you look somewhere unusual, and none to excuse a concept that fails the guest.

${BRIEF}

${FORM}`
const plain = `You are an excellent creative director making one concept. Do not settle for the first idea or a familiar hotel gesture. Aim for something original, specific, beautiful and truly buildable, and check it against every limit in the brief.

${BRIEF}

${FORM}`
const S = (props) => ({ type: 'object', properties: props, required: Object.keys(props) })
const str = d => ({ type: 'string', description: d })
const OUT = { essence: str('Under 20 words'), concept: str('110 to 150 words') }
const STEPS = { given_up: str('Step 1: the idea you gave up, one line'), image: str('Step 2: the image, word for word'), remains: str('Step 3: the one sentence that remains') }

phase('Make')
const made = (await parallel(args.cells.map(c => () =>
  agent(c.arm === 'plain' ? plain : process(c), { label: `maker ${c.id}`, phase: 'Make', schema: S(c.arm === 'plain' ? OUT : { ...STEPS, ...OUT }) })
    .then(r => r && { id: c.id, arm: c.arm, draw: c.draw, ...r })))).filter(Boolean)
if (made.length < args.cells.length) log(`${args.cells.length - made.length} makers returned nothing; those cells count as missing`)
const by = Object.fromEntries(made.map(m => [m.id, m]))

phase('Judge')
const JUDGE = S({
  groups: { type: 'array', description: 'Every concept id appears in exactly one group', items: S({ core_idea: str('What the guest meets, in under 12 words'), ids: { type: 'array', items: { type: 'string' } } }) },
  fails: { type: 'array', description: 'Only concepts that break a hard limit', items: S({ id: { type: 'string' }, limit: str('Which limit and why, one line') }) },
})
const judged = await parallel(args.orders.map((order, i) => () => {
  const list = order.filter(id => by[id]).map(id => `[${id}] ${by[id].essence}\n${by[id].concept}`).join('\n\n')
  return agent(`Below are ${made.length} concepts written independently for one brief. Work by reading alone; do not use tools other than the one for your answer.

1. Sort them into groups that share one core idea. Two concepts belong together when a guest would describe both to a friend as basically the same thing, even if the materials, wording or mood differ. They belong apart when the guest does or meets something basically different. Most groups may hold a single concept. Do not aim for any particular number of groups. Every id goes in exactly one group.
2. List each concept that breaks a hard limit in the brief. Judge the concept as written, do the arithmetic, and do not fail one for taste.

${BRIEF}

# Concepts

${list}`, { label: `judge ${i + 1}`, phase: 'Judge', schema: JUDGE })
}))
return { made, judged }