---
title: Open addressing
---

Chaining needs a list for each slot and a pointer for each pair. Open addressing stores the pairs in the slots themselves. A key that finds its slot full tries other slots in a fixed order until it finds a free one.

## Probe sequences

Collisions come early. If $n$ keys hash to $m$ slots at random, the probability that no two keys collide is at most $\exp(-n(n-1)/(2m))$, by the birthday problem (@prop:birthday). For $m = 10^6$ this is less than $\frac12$ once $n \ge 1178$, when the table is about 0.1 percent full. So every hash table must handle collisions, even a nearly empty one.

In **open addressing** each key $k$ has a probe sequence $h(k, 0), h(k, 1), \dots, h(k, m - 1)$, which is a permutation of the slots. An insertion puts $k$ in the first free slot of its sequence, and a search follows the same sequence until it finds $k$ or an empty slot. Two common sequences are:

- [linear probing]{.idx}: $h(k, i) = (h(k) + i) \bmod m$;
- [double hashing]{.idx}: $h(k, i) = (h_1(k) + i \, h_2(k)) \bmod m$, where $h_2(k)$ has no common factor with $m$, for example a prime $m$ and $1 \le h_2(k) < m$.

A deletion cannot empty its slot. A later search for a key whose sequence passed this slot would stop there and report the key as absent. So the slot gets a marker "deleted". A search passes over a marker, and an insertion can reuse it.

::: algorithm alg:dst-linear-probing (Hash table with linear probing)
Input: a table $T[0..m-1]$ whose slots are empty, full or deleted, and a hash function $h$.

1. Search($k$): for $s = h(k), h(k) + 1, \dots$ modulo $m$, at most $m$ slots:
2. $\quad$ if $T[s]$ is empty, return "absent"; if $T[s]$ is full and holds the key $k$, return its value
3. Insert($k, v$): search for $k$; if it is found, set its value to $v$ and stop
4. $\quad$ else put $(k, v)$ in the first slot of the search that was deleted or empty
5. Delete($k$): search for $k$; if it is found, mark its slot as deleted
:::

The Go type `ProbeTable` counts the used slots, full or deleted. When an insertion would make more than half of the slots used, it builds a new table of at least $4(n + 1)$ slots, with a new hash function and without the markers. The doubling argument of @thm:amz-dynamic-array applies again, so the rebuilds cost $O(1)$ amortized steps for each insertion.

```go file=examples/D12/dict/probe.go region=linear-probing
// find returns the slot of k, or -1 and the first slot on the probe
// path of k that a new key can take.
func (t *ProbeTable) find(k uint64) (int, int) {
    m := len(t.keys)
    free := -1
    for i, s := 0, t.h.Hash(k); i < m; i, s = i+1, (s+1)%m {
        t.Probes++
        switch t.state[s] {
        case empty:
            if free < 0 {
                free = s
            }
            return -1, free
        case deleted:
            if free < 0 {
                free = s
            }
        case full:
            if t.keys[s] == k {
                return s, free
            }
        }
    }
    return -1, free
}

// Insert sets the value of k to v.
func (t *ProbeTable) Insert(k uint64, v int) {
    s, free := t.find(k)
    if s >= 0 {
        t.vals[s] = v
        return
    }
    if t.state[free] == empty {
        if 2*(t.used+1) > len(t.keys) { // more than half would be used
            t.rebuild()
            _, free = t.find(k)
        }
        t.used++
    }
    t.keys[free], t.vals[free], t.state[free] = k, v, full
    t.n++
}

// Delete removes k and leaves a marker in its slot.
func (t *ProbeTable) Delete(k uint64) bool {
    s, _ := t.find(k)
    if s < 0 {
        return false
    }
    t.state[s] = deleted
    t.n--
    return true
}
```

## The expected number of probes

The analysis uses a model, as the chaining had simple uniform hashing. Under [uniform hashing]{.idx} the probe sequence of each key is a uniformly random permutation of the slots, independent of the sequences of the other keys. In the simulations of @fig:dst-probes double hashing follows this model, and linear probing does not.

::: theorem thm:dst-open-addressing (Expected probes with open addressing) {lean="none: the statement uses uniform hashing on the probe sequences, which this library has not stated yet"}
Under uniform hashing, let a table of $m$ slots hold $n$ keys, with $\alpha = n/m < 1$ and no markers. A search for a key that is not in the table makes at most $1/(1 - \alpha)$ probes in expectation, and so does the insertion of a new key.
:::

::: proof
Let $X$ be the number of probes. The search makes an $i$-th probe exactly when its first $i - 1$ probes all hit full slots. The first probe is uniform over the $m$ slots and hits a full slot with the probability $n/m$. Given that, the second probe is uniform over the other $m - 1$ slots, of which $n - 1$ are full, and so on. So
$$
\Pr[X \ge i] = \frac{n}{m} \cdot \frac{n-1}{m-1} \cdots \frac{n-i+2}{m-i+2} \le \alpha^{i-1} ,
$$
since $(n - j)/(m - j) \le n/m$ for $0 \le j < n$. Then $\mathbb{E}[X] = \sum_{i \ge 1} \Pr[X \ge i] \le \sum_{i \ge 1} \alpha^{i-1} = 1/(1 - \alpha)$. An insertion of a new key makes the probes of an unsuccessful search.
:::

At $\alpha = \frac12$ the bound is 2 probes, and at $\alpha = 0.9$ it is 10. A search for a key that is in the table repeats the probes of its insertion, which took place at a lower load. Knuth shows that it makes about $\frac1\alpha \ln \frac{1}{1 - \alpha}$ probes in expectation [@knuth1998, Section 6.4]. Linear probing forms clusters: a run of full slots grows by one whenever a key hashes into it or into the slot after it, and longer runs catch more keys. Knuth's analysis gives about $\frac12 (1 + 1/(1 - \alpha)^2)$ probes for an unsuccessful search and $\frac12 (1 + 1/(1 - \alpha))$ for a successful one [@knuth1998, Section 6.4]. @fig:dst-probes compares the three methods. Linear probing is still common at loads of one half or less, since its probes read slots that are next to each other in memory, and such reads are fast.

::: figure fig:dst-probes {fig=d12-dst-probes width=0.85}
The expected number of probes of an unsuccessful search against the load factor $\alpha$. The dashed line $1 + \alpha$ is chaining, which counts the slot and the keys of its chain. The thin curve $1/(1 - \alpha)$ is uniform hashing, and the thick curve $\frac12 (1 + 1/(1 - \alpha)^2)$ is linear probing. The points are simulations in a table of 4093 slots with random hash values, for linear probing and for double hashing.
:::

@thm:dst-open-addressing assumes uniform hashing, which is a stronger assumption than a universal family. The Go table uses the family of @thm:dst-universal, and its test checks that the operations are correct against a Go map, not the number of probes.

::: pitfall pit:dst-markers (Markers fill the table)
Deleted slots are not empty. After many insertions and deletions, a table can hold few keys but no empty slot, and then each unsuccessful search probes all $m$ slots. The load that matters for the probes is the fraction of used slots, full or deleted, and not $n/m$. A table with markers must count them and rebuild itself when they pile up, as `ProbeTable` does.
:::

::: check chk:dst-open-addressing
1. Insert 5, 16, 27, 6 into a table of $m = 11$ slots with $h(k) = k \bmod 11$ and linear probing. Where does each key go, and how many probes does each insertion make?
2. Delete 16 from this table and search for 27. Why does the search fail if the slot of 16 is made empty?
3. Under uniform hashing, how full can a table be if an unsuccessful search must make at most 4 probes in expectation?
:::
