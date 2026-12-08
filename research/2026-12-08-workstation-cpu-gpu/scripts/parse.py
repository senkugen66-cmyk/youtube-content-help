import json, sys, collections, statistics, pickle
path = sys.argv[1]
# key: (device_name, device_type, blender_version) -> list of scores
scores = collections.defaultdict(list)
cpu_scores = collections.defaultdict(list)
n=0
with open(path) as f:
    for line in f:
        n+=1
        try: d=json.loads(line)
        except: continue
        runs = d.get('data') or []
        if not isinstance(runs,list): continue
        grp = collections.defaultdict(dict)
        for r in runs:
            try:
                bv = r['blender_version']['version']
                di = r['device_info']; dt = di['device_type']
                devs = di['compute_devices']
                names = tuple(sorted((x['name'] if isinstance(x,dict) else x) for x in devs))
                scene = r['scene']['label']; spm = r['stats']['samples_per_minute']
                if dt=='CPU':
                    names = tuple(sorted(x['name'] for x in r['system_info']['devices'] if x.get('type')=='CPU'))
                grp[(names, dt, bv)][scene]=spm
            except Exception as e:
                continue
        for k,v in grp.items():
            if all(s in v for s in ('monster','junkshop','classroom')):
                tot = v['monster']+v['junkshop']+v['classroom']
                scores[k].append((tot, v['monster'], v['junkshop'], v['classroom']))
pickle.dump(dict(scores), open(sys.argv[2],'wb'))
print(n, len(scores))
