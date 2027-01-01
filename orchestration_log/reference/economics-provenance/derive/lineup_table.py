"""Draw one line for each Claude variant out of saved model pages of Artificial Analysis: score on Terminal-Bench 4.1, speed, and dollars, output tokens, and seconds a task of the Intelligence Index (ii), and dollars an attempt on Terminal-Bench 4.1 alone. Usage: lineup_table.py PAGE.html ..."""
import json, re, sys
WEIGHT = 0.3  # of Terminal-Bench 4.1 in the index, found at max: the weighted dollars over those an attempt on the suite's own page
rows = {}
for page in sys.argv[1:]:
    t = open(page, encoding='utf-8', errors='replace').read().replace('\\"', '"').replace('\\\\', '\\')
    for m in re.finditer(r'\{"id":"[0-9a-f-]{36}"', t):
        depth, i, instr = 0, m.start(), False
        while i < len(t):
            c = t[i]
            if c == '"' and t[i-1] != '\\': instr = not instr
            if not instr:
                depth += (c == '{') - (c == '}')
                if depth == 0: break
            i += 1
        try: o = json.loads(t[m.start():i+1])
        except ValueError: continue
        if 'laude' in str(o.get('name')) and 'terminalBench41' in o: rows[o['name']] = o
for n, o in sorted(rows.items()):
    c, k = o['intelligenceIndexCostPerTask']['cost'], o['intelligenceIndexOutputTokensPerTask']
    suite = next(e['weightedCostPerTask'] for e in o['intelligenceIndexCostPerTask']['evaluations'] if e['slug'] == 'terminalbench-4-1')
    print(f"{n:48} tb41 {o['terminalBench41']:.3f} speed {o['headline']['outputSpeed']:.1f} ii$ {c['total']:.2f} iitok {k['output']:.0f} iisec {o['intelligenceIndexTimePerTask']:.0f} tb41$ {suite / WEIGHT:.3f}")
