---
title: Coding sequences in arithmetic
---

The program of @prop:inc-derivation-check works with finite sequences: the sequence of symbols of a formula, and the nodes of a tree. A formula of $\mathcal{L}_A$ speaks only about numbers, with $0$, $S$, $+$, $\cdot$ and $<$. It has no symbol for the exponentiation in $p_i^{a_i + 1}$, and no direct way to say "there is a sequence". Gödel's $\beta$ function solves the problem. It codes a finite sequence of any length by two numbers, and it is defined with $+$ and $\cdot$ only.

::: definition def:inc-beta (Gödel's β function)
**Gödel's $\beta$ function** is the function $\beta : \mathbb{N}^3 \to \mathbb{N}$ with
$$ \beta(c, d, i) = \text{the remainder of } c \text{ divided by } 1 + (i + 1) d . $$
:::

::: lean def:inc-beta
:::

The graph of $\beta$ is defined in $\mathfrak{N}$ by a bounded formula. The formula $B(c, d, i, w)$ below says that $w = \beta(c, d, i)$:
$$ w < S(S(i) \cdot d) \wedge \exists q < S(c) \; \bigl( c = q \cdot S(S(i) \cdot d) + w \bigr) . $$
By @prop:pa-delta-zero-absolute, $\mathsf{Q}$ decides each instance of $B$ with numerals.

::: theorem thm:inc-beta (The β lemma)
For each finite sequence $a_0, a_1, \dots, a_k$ of natural numbers there are $c, d \in \mathbb{N}$ with $\beta(c, d, i) = a_i$ for each $i \leq k$.
:::

::: proof
Let $s$ be the largest of the numbers $k, a_0, \dots, a_k$, and let $d = s!$. Put $m_i = 1 + (i + 1) d$ for $i \leq k$.

First, the $m_i$ are pairwise coprime. Let $i < j \leq k$, and suppose that a prime $p$ divides $m_i$ and $m_j$. Then $p$ divides
$$ (j + 1) m_i - (i + 1) m_j = (j + 1) - (i + 1) = j - i . $$
So $p \leq j - i \leq k \leq s$, and $p$ divides $s! = d$. But $p$ divides $m_i = 1 + (i + 1) d$, so $p$ divides $1$, which is false.

Second, $a_i \leq s \leq d < m_i$ for each $i$. By the Chinese remainder theorem (@thm:chinese-remainder), applied $k$ times, there is $c$ with $c \equiv a_i \pmod{m_i}$ for each $i \leq k$. Since $0 \leq a_i < m_i$, the remainder of $c$ divided by $m_i$ is $a_i$, that is, $\beta(c, d, i) = a_i$.
:::

::: lean thm:inc-beta
:::

The $d$ of the proof is often far larger than needed. For the sequence $3, 1, 4, 1, 5$ the proof takes $s = 5$ and $d = 120$, and the moduli $121, 241, 361, 481, 601$. But $d = 6$ also works: the moduli $7, 13, 19, 25, 31$ are pairwise coprime and larger than the entries. @fig:inc-beta shows the decoding.

::: figure fig:inc-beta {fig=f2-inc-beta width=0.95}
The sequence $3, 1, 4, 1, 5$ coded by the two numbers $c = 763\,101$ and $d = 6$. The $i$-th entry is the remainder of $c$ divided by $1 + (i + 1) d$, so the five moduli are $7, 13, 19, 25, 31$. The number $c$ is the least number with these five remainders, found by the Chinese remainder theorem.
:::

::: algorithm alg:inc-beta (Parameters for the β function)
Input: a sequence $a_0, \dots, a_k$. Output: $c$ and $d$ with $\beta(c, d, i) = a_i$ for $i \leq k$.

1. let $s$ be the largest of $k, a_0, \dots, a_k$, and $d = s!$
2. let $c = 0$ and $M = 1$
3. for $i = 0, 1, \dots, k$: let $m = 1 + (i + 1) d$; find $t < m$ with $c + t M \equiv a_i \pmod{m}$, using the inverse of $M$ modulo $m$; replace $c$ by $c + t M$ and $M$ by $M m$
4. return $c$ and $d$
:::

After step 3 for $i$, the number $c$ has the right remainders for the moduli $m_0, \dots, m_i$, and $M$ is their product. The inverse exists because $M$ and $m$ are coprime. This is the proof of @thm:chinese-remainder done one modulus at a time.

```go file=examples/F2/godel/beta.go region=beta

// FindBeta returns c and d with β(c, d, i) = a[i] for each i, as in the proof of Theorem thm:inc-beta. It takes
// d = s! for s the largest of k and the entries, where a has k + 1 entries, so that the moduli 1 + (i + 1)d are
// pairwise coprime and larger than the entries. Then the Chinese remainder theorem gives c below their product.
func FindBeta(a []int64) (c, d *big.Int) {
    s := int64(len(a) - 1)
    for _, x := range a {
        s = max(s, x)
    }
    d = big.NewInt(1)
    for j := int64(2); j <= s; j++ {
        d.Mul(d, big.NewInt(j))
    }
    c, M := big.NewInt(0), big.NewInt(1) // c solves the congruences for the entries so far, modulo M
    for i, x := range a {
        m := new(big.Int).Mul(big.NewInt(int64(i)+1), d)
        m.Add(m, big.NewInt(1))
        // Find c' = c + tM with c' ≡ x (mod m): t = (x − c)·M⁻¹ mod m.
        t := new(big.Int).Sub(big.NewInt(x), c)
        t.Mul(t, new(big.Int).ModInverse(M, m))
        t.Mod(t, m)
        c.Add(c, t.Mul(t, M))
        M.Mul(M, m)
    }
    return c, d
}
```

The tests run @alg:inc-beta on each sequence of length at most $3$ with entries at most $20$, and on $3000$ random sequences of length $4$ to $6$, and check each entry with $\beta$.

## Recursion with addition and multiplication

The $\beta$ lemma lets a formula say "there is a finite sequence with these properties". A function defined by recursion is the value at the end of a sequence of computations, so its graph becomes definable. For example, $y = 2^x$ holds in $\mathfrak{N}$ if and only if there is a sequence $a_0, \dots, a_x$ with $a_0 = 1$, $a_{i + 1} = 2 a_i$ for $i < x$, and $a_x = y$. By @thm:inc-beta this holds if and only if
$$ \exists c \, \exists d \; \Bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \; \exists w < S(c) \; \bigl( B(c, d, i, w) \wedge B(c, d, S(i), w + w) \bigr) \wedge B(c, d, x, y) \Bigr) $$
is true at $x$ and $y$. The same method defines $p_i$, the code $\langle a_1, \dots, a_k \rangle$ and each step of the program of @prop:inc-derivation-check. The quantifier $\exists w$ is bounded, because $\beta(c, d, i) \leq c$. So the formula has the form $\exists c \, \exists d \; \theta$ with $\theta$ bounded, and it is equivalent in $\mathfrak{N}$ to a $\Sigma_1$ formula $\exists e \; \theta'$, where $e$ bounds $c$ and $d$. @sec:inc-representable states what follows.

::: check chk:inc-beta
1. Compute $\beta(100, 2, i)$ for $i = 0, 1, 2, 3$.
2. Why does the proof of @thm:inc-beta need $s \geq k$, and not only $s \geq a_i$ for each $i$?
3. Write a formula that defines the set $\{(x, y) : y = x!\}$ in $\mathfrak{N}$, in the style of the formula for $2^x$.
:::
