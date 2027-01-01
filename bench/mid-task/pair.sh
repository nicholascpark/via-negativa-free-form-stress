# A record of how the pairs were run. It needs files that are not here: <job>.t1, plain.t2, skill.t2 and a/ with the skill installed.
# The second prompts are in round-1.json.
k=$1; cd "$(dirname "$0")"; mkdir -p p/$k/.claude/skills; cd p/$k; id=$(python3 -c "import uuid;print(uuid.uuid4())"); T="Read,Write,Edit,Skill,Bash(python3:*)"
timeout 280 claude -p "$(cat ../../$k.t1)" --session-id $id --output-format json --allowedTools "$T" > 1.json 2>1.err </dev/null; cp design.md start.md
timeout 280 claude -p "$(cat ../../plain.t2)" --resume $id --fork-session --output-format stream-json --verbose --allowedTools "$T" > plain.jsonl 2>plain.err </dev/null; mv design.md plain.md; cp start.md design.md; cp -r ../../a/.claude/skills/via-negativa-exploration .claude/skills/
timeout 280 claude -p "$(cat ../../skill.t2)" --resume $id --fork-session --output-format stream-json --verbose --allowedTools "$T" > skill.jsonl 2>skill.err </dev/null; mv design.md skill.md
