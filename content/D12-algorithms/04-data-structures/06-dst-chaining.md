---
title: Hashing with chaining
---

If the keys are the numbers $0, \dots, u - 1$ for a small $u$, an array of $u$ slots is a dictionary with $O(1)$ steps for each operation. The pair with the key $k$ sits in the slot $k$. Keys such as names or 64-bit numbers come from a set $U$ that is far too large for this. Hashing maps the keys to a small table and handles the keys that meet in a slot.

## Hash tables

Let the keys come from $U = \{0, \dots, u - 1\}$, and let the table have $m$ slots, numbered $0, \dots, m - 1$. A **hash function** is a function $h \colon U \to \{0, \dots, m - 1\}$, and the pair with the key $k$ is stored at the slot $h(k)$. A **hash table** is an array of $m$ slots together with a hash function. Two keys $x \ne y$ with $h(x) = h(y)$ form a [collision]{.idx}. With chaining, slot $s$ holds a list, the chain of $s$, of the pairs whose keys hash to $s$.

::: algorithm alg:dst-chain-table (Hash table with chaining)
Input: a table $T[0..m-1]$ of chains, a hash function $h$, and the number $n$ of pairs stored.

1. Search($k$): scan the chain $T[h(k)]$ for a pair with the key $k$; return its value, or "absent"
2. Insert($k, v$): if the chain $T[h(k)]$ holds a pair with the key $k$, set its value to $v$ and stop
3. $\quad$ if $n + 1 > m$: make a table of $2m$ slots, choose a new $h$, and move each pair to its new chain
4. $\quad$ add $(k, v)$ to the chain $T[h(k)]$, and add 1 to $n$
5. Delete($k$): remove the pair with the key $k$ from the chain $T[h(k)]$, if there is one
:::

The **load factor** of the table is $\alpha = n/m$, the mean length of a chain. Line 3 keeps $\alpha \le 1$. It doubles the table as the dynamic array of @thm:amz-dynamic-array does, so the moves cost $O(1)$ amortized steps for each insertion. @fig:dst-chaining shows a table of 8 slots and 10 keys, with $\alpha = 1.25$ and no doubling.

::: figure fig:dst-chaining {fig=d12-dst-chaining width=0.7}
A hash table of $m = 8$ slots with chaining. The keys 37, 52, 18, 91, 64, 23, 75, 40, 11, 86 are inserted in this order with $h(x) = ((3x + 5) \bmod 101) \bmod 8$. Slot 1 is empty, and the longest chain, at slot 4, holds 3 keys. A search for 75 compares 3 keys, and a search for an absent key that hashes to 4 compares 3 keys too.
:::

The cost of a search is the length of one chain. For a fixed hash function this can be bad. Since $u > m$, some slot is the value of $h$ at $\lceil u/m \rceil$ keys or more. If all $n$ keys of the table are among them, each search scans a chain of length $n$. A fixed $h$ works well only on keys that do not follow it, and the program does not choose its keys.

## Universal families

The remedy is to choose $h$ at random when the table is built, so that no set of keys is bad for most choices.

::: definition def:dst-universal-family (Universal family)
A family $\mathcal H$ of hash functions $U \to \{0, \dots, m - 1\}$ is universal if for all keys $x \ne y$ in $U$, at most $|\mathcal H|/m$ of the functions $h \in \mathcal H$ have $h(x) = h(y)$. So for $h$ drawn at random from $\mathcal H$,
$$
\Pr[h(x) = h(y)] \le \frac1m \quad \text{for all } x \ne y .
$$
**Universal hashing** draws the hash function at random from a universal family.
:::

::: lean def:dst-universal-family
:::

If $h(x)$ is uniform on the slots and independent for different keys, the collision probability is exactly $1/m$. This assumption is called [simple uniform hashing]{.idx}. It is a model of hash functions and not a method: a table of independent random values for all of $U$ would be too large. A universal family gives the same bound on collisions with a small description of $h$.

::: theorem thm:dst-chaining (Expected cost with chaining)
Let a table with chaining hold $n$ keys in $m$ slots, with $\alpha = n/m$, and let $h$ be drawn at random from a universal family. For a key $k$ not in the table, the chain $T[h(k)]$ has an expected length of at most $\alpha$. For a key $k$ in the table, the chain of $k$ holds at most $1 + \alpha$ keys in expectation. So each operation of @alg:dst-chain-table costs $O(1 + \alpha)$ steps in expectation, for every set of keys.
:::

::: proof
Let $k_1, \dots, k_n$ be the keys in the table, and let $I_j$ be the [[indicator-variable|indicator]] of the event $h(k_j) = h(k)$. If $k$ is not in the table, then $k_j \ne k$ for each $j$, so $\mathbb{E}[I_j] \le 1/m$. The length of the chain is $\sum_j I_j$, and by the linearity of expectation its mean is at most $n/m = \alpha$. If $k = k_i$, then $I_i = 1$, and the other $n - 1$ terms have means of at most $1/m$, so the mean is at most $1 + (n - 1)/m < 1 + \alpha$. Each operation computes $h(k)$ and scans one chain.
:::

::: lean thm:dst-chaining
:::

The expectation is over the choice of $h$, and the keys are fixed before $h$ is drawn. No input is bad, but each table can be unlucky. Under simple uniform hashing the bounds of @thm:dst-chaining hold with the same proof. Carter and Wegman [@carter1979] gave the following family.

::: theorem thm:dst-universal (A universal family)
Let $p$ be a prime, $U = \{0, \dots, p - 1\}$, and $2 \le m < p$. For $a \in \{1, \dots, p - 1\}$ and $b \in \{0, \dots, p - 1\}$, let
$$
h_{a,b}(x) = ((ax + b) \bmod p) \bmod m .
$$
The family of the $p(p - 1)$ functions $h_{a,b}$ is universal.
:::

::: proof
Fix $x \ne y$ in $U$, and let $r = (ax + b) \bmod p$ and $s = (ay + b) \bmod p$. Then $r - s \equiv a(x - y) \pmod p$, and $p$ divides neither $a$ nor $x - y$. Since $p$ is a prime, it does not divide their product, so $r \ne s$. The map $(a, b) \mapsto (r, s)$ is a bijection from the $p(p - 1)$ pairs $(a, b)$ to the $p(p - 1)$ pairs $(r, s)$ with $r \ne s$. Its inverse is $a = (r - s)(x - y)^{-1} \bmod p$ and $b = (r - ax) \bmod p$, which uses the inverse of $x - y$ modulo the prime $p$. So for random $(a, b)$, the pair $(r, s)$ is uniform over the pairs with $r \ne s$.

The keys collide exactly when $r \equiv s \pmod m$. For a fixed $r$, the values $s \ne r$ in $\{0, \dots, p - 1\}$ with $s \equiv r \pmod m$ number at most $\lceil p/m \rceil - 1 \le (p + m - 1)/m - 1 = (p - 1)/m$. Each $r$ comes with $p - 1$ values of $s$, all equally likely, so the probability of a collision is at most $((p - 1)/m)/(p - 1) = 1/m$.
:::

::: lean thm:dst-universal
:::

The Go type `Universal` uses the prime $P = 2^{61} - 1$, so the keys are the integers below $2^{61}$. It computes the 128-bit product $ax$ with `math/bits` and reduces it modulo $P$ by shifts and a few subtractions, since $2^{61} \equiv 1 \pmod P$. The table draws a new pair $(a, b)$ each time it doubles. Its test runs 300000 random operations against a Go map, and a second test checks the bound of @thm:dst-universal by counting all $p(p - 1)$ functions for $p = 13$ and $m = 4$.

```go file=examples/D12/dict/hash.go region=chain-table
// find returns the slot of k and the place of k in its chain, or -1.
func (t *ChainTable) find(k uint64) (int, int) {
    s := t.h.Hash(k)
    for i, e := range t.slots[s] {
        t.Probes++
        if e.key == k {
            return s, i
        }
    }
    return s, -1
}

// Search returns the value of k, and false if k is not in the table.
func (t *ChainTable) Search(k uint64) (int, bool) {
    s, i := t.find(k)
    if i < 0 {
        return 0, false
    }
    return t.slots[s][i].val, true
}

// Insert sets the value of k to v.
func (t *ChainTable) Insert(k uint64, v int) {
    s, i := t.find(k)
    if i >= 0 {
        t.slots[s][i].val = v
        return
    }
    if t.n+1 > len(t.slots) { // the load factor would pass 1
        t.grow()
        s = t.h.Hash(k)
    }
    t.slots[s] = append(t.slots[s], entry{k, v})
    t.n++
}
```

::: pitfall pit:dst-fixed-hash (A fixed hash function meets regular keys)
Take $h(x) = x \bmod m$ with $m = 1024$, a common choice since it takes the low 10 bits of $x$. Memory addresses of blocks aligned to 1024 bytes are multiples of 1024, and all of them hash to slot 0. Then each search scans the whole table. A prime $m$ helps against this pattern but not against others. A random $h$ from a universal family gives the bound of @thm:dst-chaining for every set of keys.
:::

::: check chk:dst-chaining
1. In @fig:dst-chaining, to which slot does the key 50 go? How many keys does a search for 50 compare before its insertion?
2. Where does the proof of @thm:dst-universal use that $p$ is a prime?
3. A table with chaining holds $n = 3000$ keys in $m = 1000$ slots, with $h$ from a universal family. Bound the mean number of keys that a search compares, for an absent key and for a present key.
:::
