from collections import OrderedDict
class Policy:
    """LRU (current production policy)."""
    def __init__(self, capacity): self.o=OrderedDict()
    def on_access(self, key, hit):
        self.o.pop(key,None); self.o[key]=1
    def choose_victim(self, key, cache):
        for k in self.o:
            if k in cache: return k
