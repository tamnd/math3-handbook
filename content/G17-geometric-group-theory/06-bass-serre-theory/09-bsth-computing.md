---
title: "Computing"
---

Britton's lemma and the normal form of an amalgam become programs with a stack.

::: algorithm alg:bsth-reduce (Britton's reduction in BS(m, n))
Input: a word $a^{k_0}t^{\varepsilon_1}a^{k_1} \cdots t^{\varepsilon_r}a^{k_r}$. Output: a reduced word for the same element of $BS(m, n)$.

1. Begin with $a^{k_0}$, and add the pairs $t^{\varepsilon_i}a^{k_i}$ one after the other.
2. Before each step look at the end $t^{\delta}a^k$ of the word so far. If $\delta = 1$, $\varepsilon_i = -1$ and $m$ divides $k$, then replace $t^{\delta}a^kt^{\varepsilon_i}$ by $a^{kn/m}$. If $\delta = -1$, $\varepsilon_i = 1$ and $n$ divides $k$, then replace it by $a^{km/n}$. Then join the powers of $a$ at the end.
:::

After each step the word is reduced, since only its end can contain a pinch. By @thm:bsth-britton the element is $1$ exactly if the output is $a^0$. The word of @ex:bsth-not-one does not change, and the program reduces its image under $a \mapsto a^2$ to $a^0$. The exponents can grow exponentially, for $t^rat^{-r} = a^{2^r}$ in $BS(1, 2)$.

```go file=examples/G17/trees/trees.go region=reduce
// Reduce removes all pinches from w.
func (g BS) Reduce(w Word) Word {
    r := Word{A: []int{w.A[0]}}
    for i, e := range w.T {
        k := len(r.T)
        from, to := g.N, g.M // for t^-1 a^from t = a^to
        if e == -1 {
            from, to = g.M, g.N
        }
        if k > 0 && r.T[k-1] == -e && r.A[k]%from == 0 {
            c := r.A[k] / from * to
            r = Word{r.A[:k], r.T[:k-1]}
            r.A[k-1] += c + w.A[i+1]
            continue
        }
        r = Word{append(r.A, w.A[i+1]), append(r.T, e)}
    }
    return r
}
```

::: algorithm alg:bsth-sl2 (A matrix as a word)
Input: $M \in SL(2, \mathbb{Z})$. Output: the normal form of $M$ in $S$ and $U$.

1. Let $c$ be the entry below the entry $a$ in the first column of $M$. As long as $c \neq 0$, divide $a = qc + r$ with $0 \leq |r| < |c|$, write down $R^qS$, and replace $M$ by $S^{-1}R^{-q}M$.
2. At the end $M = \pm R^q$. Write down this factor.
3. Replace $R$ by $-SU$ and $R^{-1}$ by $-U^2S$. Join neighbours with $S^2 = U^3 = -I$, and collect the signs.
:::

In step 1 the first column becomes $(c, -r)$, so $|c|$ decreases, and the algorithm stops. For the matrix of @ex:bsth-matrix it gives the word that we found there.

::: check chk:bsth-computing
1. Run @alg:bsth-reduce by hand for $t^{-1}a^3ta^2t^{-1}$ in $BS(2, 3)$.
2. Two people write the same matrix as a word, in different ways, and bring their words to normal form. What do they get?
:::
