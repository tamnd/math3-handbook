---
title: Goodstein's theorem
---

This section returns to the numbers of the chapter opening. Their rule uses only natural numbers, but the proof that they reach $0$ uses the ordinals below $\varepsilon_0$.

## Hereditary notation

Fix a natural number $b \ge 2$. To write $n$ in *hereditary base-$b$ notation*, write it in base $b$ as $n = b^{e_1} \cdot d_1 + \dots + b^{e_k} \cdot d_k$, with $e_1 > \dots > e_k$ and digits $0 < d_i < b$, and then write each exponent $e_i$ in hereditary base-$b$ notation in the same way. The exponents are smaller than $n$, as $e < b^e \le n$, so the process ends. For example, in base 2,

$$
35 = 2^5 + 2 + 1 = 2^{2^2 + 1} + 2 + 1 .
$$

Two operations act on this notation. The *bump* $B_b(n)$ replaces each $b$ by $b + 1$, and evaluates. The *ordinal* $o_b(n)$ replaces each $b$ by $\omega$:

$$
B_2(35) = 3^{3^3 + 1} + 3 + 1 , \qquad o_2(35) = \omega^{\omega^\omega + 1} + \omega + 1 .
$$

In symbols, $B_b(0) = o_b(0) = 0$, and for $n$ written as above,

$$
B_b(n) = \sum_i (b + 1)^{B_b(e_i)} \cdot d_i , \qquad o_b(n) = \sum_i \omega^{o_b(e_i)} \cdot d_i .
$$ {#eq:oar-bump}

@fig:oar-hereditary-base shows the bump of 35 as a change of labels on one tree.

::: figure fig:oar-hereditary-base {fig=f3-oar-hereditary-base width=0.95}
The bump from base 2 to base 3. The tree of the hereditary base-2 notation of $35 = 2^{2^2 + 1} + 2 + 1$ stays the same; only the base at each node changes. Read with base 2, the tree is 35. Read with base 3, it is $3^{28} + 4$, about $2.3 \cdot 10^{13}$. Read with $\omega$, it is the ordinal $\omega^{\omega^\omega + 1} + \omega + 1$.
:::

::: lemma lem:oar-hereditary (The ordinal of a notation)
Let $b \ge 2$.

1. If $m < n$, then $o_b(m) < o_b(n)$, and $B_b(m) < B_b(n)$.
2. The hereditary base-$(b + 1)$ notation of $B_b(n)$ is the notation of $n$ with $b + 1$ in place of $b$. So $o_{b + 1}(B_b(n)) = o_b(n)$.
:::

::: proof
1. We use strong induction on $n$. The base-$b$ notation of $n$ is its base-$b$ normal form in the sense of @def:oar-normal-form, and the proof of @prop:oar-normal-compare works in each base $b \ge 2$. So $m < n$ exactly when the notations of $m$ and $n$ satisfy one of the two cases of that proposition. By the hypothesis, $o_b$ and $B_b$ keep the order of the exponents, which are smaller than $n$. So the forms @eq:oar-bump of $m$ and $n$ satisfy the same case, in base $\omega$ and in base $b + 1$. As their digits are below $b < b + 1 < \omega$, these forms are normal forms, and @prop:oar-normal-compare gives the claim.
2. By part 1, the exponents $B_b(e_i)$ in @eq:oar-bump strictly decrease, and the digits $d_i$ are below $b + 1$. So the sum is the base-$(b + 1)$ normal form of $B_b(n)$. By induction on $n$, the notation of each exponent $B_b(e_i)$ is the notation of $e_i$ with $b + 1$ in place of $b$. Reading the bases as $\omega$ gives $o_{b + 1}(B_b(n)) = o_b(n)$.
:::

## Goodstein sequences

::: definition def:oar-goodstein (Goodstein sequence)
The *Goodstein sequence* of a natural number $n$ is $g_0, g_1, g_2, \dots$, where $g_0 = n$ and

$$
g_{k + 1} = \begin{cases} B_{k + 2}(g_k) - 1 & \text{if } g_k > 0, \\ 0 & \text{if } g_k = 0. \end{cases}
$$

So term $k$ is written in base $k + 2$, bumped to base $k + 3$, and lowered by one.
:::

::: example ex:oar-goodstein (Two sequences)
1. For $n = 3$: $3 = 2 + 1$ in base 2. The bump gives $3 + 1 = 4$, so $g_1 = 3$. In base 3, $3 = 3^1$, which bumps to $4$, so $g_2 = 3$. In base 4, $3$ is a digit, and the sequence goes on as $3, 2, 1, 0$. So the sequence is $3, 3, 3, 2, 1, 0$, and it reaches $0$ after 5 steps. The ordinals are $\omega + 1$, $\omega$, $3$, $2$, $1$, $0$.
2. For $n = 4$: $4 = 2^2$, with ordinal $\omega^\omega$. Then $g_1 = 3^3 - 1 = 26 = 3^2 \cdot 2 + 3 \cdot 2 + 2$, with ordinal $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. The next terms are $41 = 4^2 \cdot 2 + 4 \cdot 2 + 1$, $60 = 5^2 \cdot 2 + 5 \cdot 2$, $83 = 6^2 \cdot 2 + 6 + 5$ and $109 = 7^2 \cdot 2 + 7 + 4$. Their ordinals $\omega^2 \cdot 2 + \omega \cdot 2 + 1$, $\omega^2 \cdot 2 + \omega \cdot 2$, $\omega^2 \cdot 2 + \omega + 5$ and $\omega^2 \cdot 2 + \omega + 4$ fall at each step.
:::

::: theorem thm:oar-goodstein (Goodstein's theorem)
Each Goodstein sequence reaches $0$.
:::

::: proof
Let $o_k = o_{k + 2}(g_k)$, the ordinal of term $k$ read in its own base. Each $o_k$ is a finite tree, so $o_k < \varepsilon_0$ by @prop:oar-epsilon-zero. Suppose $g_k > 0$, and let $b = k + 2$. Then $g_{k + 1} = B_b(g_k) - 1 < B_b(g_k)$, so by @lem:oar-hereditary,

$$
o_{k + 1} = o_{b + 1}(g_{k + 1}) < o_{b + 1}(B_b(g_k)) = o_b(g_k) = o_k .
$$

So the ordinals strictly decrease as long as the terms are positive. A strictly decreasing sequence of ordinals is finite, by @prop:wo-basic-facts. So some term $g_k$ is $0$.
:::

The bump makes the numbers grow, but it does not change the tree. The subtraction then lowers the tree a little, and the trees are well-ordered. For $n = 4$ the numbers grow for a long time: the first term equal to $0$ is $g_k$ with $k = 3 \cdot 2^{402653211} - 3$ [@oeisa056193]. @fig:oar-goodstein-growth shows the start.

::: figure fig:oar-goodstein-growth {fig=f3-oar-goodstein-growth width=0.9}
The first 40 terms of the Goodstein sequence of 4, on a log scale. The terms increase at each of these steps. The sequence reaches its peak far beyond the figure, and only then falls to $0$.
:::

::: algorithm alg:oar-goodstein (Goodstein step)
1. input: a term $g > 0$ and its base $b$
2. write $g$ in hereditary base $b$, as a tree $T$
3. evaluate $T$ with $b + 1$ in place of $b$; call the value $h$
4. return $h - 1$, the next term, in base $b + 1$
:::

The Go function `GoodsteinStep` builds the tree with `Hereditary`, which returns the ordinal $o_b(g)$ in the form of the package, and evaluates it with `Eval` in base $b + 1$. The values grow fast, so they are of the type `*big.Int` of the package `math/big`:

```go file=examples/F3/cnf/cnf.go region=goodstein
if n.Sign() == 0 {
    return new(big.Int)
}
bumped := Eval(Hereditary(n, b), big.NewInt(b+1))
return bumped.Sub(bumped, big.NewInt(1))
```

The tests check that the sequence of 3 is $3, 3, 3, 2, 1, 0$, that the sequence of 4 starts with $4, 26, 41, 60, 83, 109$, and that the ordinals `Hereditary(g, b)` strictly fall along the sequences of 3, 4 and 5.

## What Peano arithmetic cannot prove

The statement of Goodstein's theorem is about natural numbers only: for each $n$ there is a $k$ with $g_k = 0$. Kirby and Paris proved in 1982 that this statement cannot be proved in Peano arithmetic, the first-order theory of the natural numbers with induction [@kirby1982]. We state this result and do not prove it; F2 treats first-order theories and their models. Each proof of the theorem must therefore use something beyond induction on $\mathbb{N}$. The proof above uses the well-order of the ordinals below $\varepsilon_0$.

::: check chk:oar-goodstein
1. Write $100$ in hereditary base-$3$ notation, and give $o_3(100)$ and $B_3(100)$.
2. Compute the Goodstein sequence of $2$, with the ordinal of each term.
3. In the sequence of 4, the term $g_3 = 60$ has ordinal $\omega^2 \cdot 2 + \omega \cdot 2$, a limit. What is $g_4$ in base 6, and which digit of the notation took the place of the $\omega$-term?
:::
