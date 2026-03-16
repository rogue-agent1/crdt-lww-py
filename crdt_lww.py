#!/usr/bin/env python3
"""Last-Writer-Wins Register and Set (CRDTs)."""
import time, sys

class LWWRegister:
    def __init__(self): self.value = None; self.ts = 0
    def set(self, val, ts=None):
        ts = ts or time.time()
        if ts >= self.ts: self.value = val; self.ts = ts
    def get(self): return self.value
    def merge(self, other):
        if other.ts > self.ts: self.value = other.value; self.ts = other.ts

class LWWSet:
    def __init__(self): self.add_set = {}; self.rem_set = {}
    def add(self, elem, ts=None):
        ts = ts or time.time(); self.add_set[elem] = max(self.add_set.get(elem, 0), ts)
    def remove(self, elem, ts=None):
        ts = ts or time.time(); self.rem_set[elem] = max(self.rem_set.get(elem, 0), ts)
    def lookup(self):
        return {e for e, t in self.add_set.items() if t > self.rem_set.get(e, 0)}
    def merge(self, other):
        for e, t in other.add_set.items(): self.add_set[e] = max(self.add_set.get(e, 0), t)
        for e, t in other.rem_set.items(): self.rem_set[e] = max(self.rem_set.get(e, 0), t)

if __name__ == "__main__":
    r1, r2 = LWWRegister(), LWWRegister()
    r1.set("alice", 1); r2.set("bob", 2); r1.merge(r2)
    print(f"LWW Register: {r1.get()} (bob wins, later ts)")
    s1, s2 = LWWSet(), LWWSet()
    s1.add("x", 1); s1.add("y", 1); s2.remove("x", 2); s1.merge(s2)
    print(f"LWW Set: {s1.lookup()}")
