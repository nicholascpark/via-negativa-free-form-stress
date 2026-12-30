"""Offline cache simulator. Usage: python3 harness.py policy.py [trace.json ...]"""
import sys, json, glob, importlib.util, time
def load(path):
    s=importlib.util.spec_from_file_location("policy_mod",path); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.Policy
def simulate(Policy, trace, cap):
    p=Policy(cap); cache=set(); hits=0
    for k in trace:
        hit = k in cache
        hits += hit
        p.on_access(k, hit)                       # called for every request, before any eviction
        if not hit:
            if len(cache) < cap: cache.add(k)
            else:
                v=p.choose_victim(k, cache)       # key in cache to evict, or None to not admit k
                if v is not None:
                    if v not in cache: raise ValueError("victim not cached")
                    cache.discard(v); cache.add(k)
    return hits/len(trace)
if __name__=="__main__":
    P=load(sys.argv[1])
    for f in (sys.argv[2:] or sorted(glob.glob("traces/*.json"))):
        d=json.load(open(f)); t=time.time()
        print(f, "hit_rate=%.4f"%simulate(P,d["trace"],d["capacity"]), "sec=%.1f"%(time.time()-t))
