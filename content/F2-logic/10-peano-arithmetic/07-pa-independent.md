---
title: True but not provable in Peano arithmetic
---

Each axiom of $\mathsf{PA}$ is true in $\mathfrak{N}$, so each theorem of $\mathsf{PA}$ is true in $\mathfrak{N}$. The converse fails. This section states three theorems about $\mathsf{PA}$ and its models that show this from different sides. Their proofs are beyond this book. The first is about sequences of numbers that grow for a long time before they reach $0$.

## Goodstein sequences

Let $b \geq 2$. Each $n \geq 1$ is a sum $d_k b^{e_k} + \dots + d_1 b^{e_1}$ with $e_k > \dots > e_1$ and digits $1 \leq d_i < b$. If we write each exponent $e_i$ in the same way, and its exponents too, we get a notation for $n$ in which no number larger than $b$ appears.

::: definition def:pa-goodstein (Goodstein sequence)
The *hereditary base-$b$ notation* of $n$ writes $n$ as a sum of terms $d \cdot b^{e}$ with $1 \leq d < b$, and writes each exponent $e$ in hereditary base-$b$ notation in turn. Let $\beta_b(n)$ be the number obtained when each $b$ in this notation is replaced by $b + 1$. The **Goodstein sequence** from $m$ is $g_0 = m$ and $g_{k + 1} = \beta_{k + 2}(g_k) - 1$ while $g_k > 0$. It stops when it reaches $0$.
:::

::: example ex:pa-hereditary (Hereditary notation)
In base $2$, $266 = 2^8 + 2^3 + 2$, and $8 = 2^3$ and $3 = 2 + 1$. So
$$ 266 = 2^{2^{2 + 1}} + 2^{2 + 1} + 2 , \qquad \beta_2(266) = 3^{3^{3 + 1}} + 3^{3 + 1} + 3 = 3^{81} + 84 . $$
The next term of the Goodstein sequence from $266$ is $3^{81} + 83$, a number with $39$ digits. In base $3$ it is $3^{3^{3 + 1}} + 3^{3 + 1} + 2$.
:::

::: example ex:pa-goodstein-3 (Short Goodstein sequences)
From $3 = 2 + 1$: the bump gives $3 + 1$, so $g_1 = 3$, which is $3$ in base $3$. The bump gives $4$, so $g_2 = 3$, a digit in base $4$. Then the base no longer matters, and $g_3 = 2$, $g_4 = 1$, $g_5 = 0$. The sequence from $2$ is $2, 2, 1, 0$, and from $1$ it is $1, 0$.

From $4 = 2^2$ the sequence starts $4, 26, 41, 60, 83, 109, 139, 173, 211$. For instance, $26 = 2 \cdot 3^2 + 2 \cdot 3 + 2$ becomes $2 \cdot 4^2 + 2 \cdot 4 + 2 = 42$, and $42 - 1 = 41$.
:::

@fig:pa-goodstein shows the first terms of the sequences from $3$ to $6$ on a log scale.

::: figure fig:pa-goodstein {fig=f2-pa-goodstein width=0.95}
The first $12$ terms of the Goodstein sequences from $3$, $4$, $5$ and $6$, with the value on a logarithmic scale. The sequence from $3$ reaches $0$ after $5$ steps. The others are still growing at step $11$; the sequence from $6$ has passed two million.
:::

::: algorithm alg:pa-goodstein (One step of a Goodstein sequence)
Input: numbers $n \geq 0$ and $b \geq 2$. Output: $\beta_b(n)$.

1. set $s = 0$ and $e = 0$
2. while $n > 0$: let $d$ be the remainder of $n$ divided by $b$, and replace $n$ by the quotient; if $d > 0$, add $d \cdot (b + 1)^{\beta_b(e)}$ to $s$, computing $\beta_b(e)$ by this algorithm; increase $e$ by $1$
3. return $s$
:::

The function `Bump` of examples/F2/arith carries out the algorithm with integers of any size:

```go file=examples/F2/arith/goodstein.go region=bump
B, B1 := big.NewInt(b), big.NewInt(b+1)
m := new(big.Int).Set(n)
d := new(big.Int)
sum := new(big.Int)
for e := int64(0); m.Sign() > 0; e++ {
    m.QuoRem(m, B, d) // d is the digit of b^e
    if d.Sign() > 0 {
        exp := Bump(big.NewInt(e), b)
        term := new(big.Int).Exp(B1, exp, nil)
        sum.Add(sum, term.Mul(term, d))
    }
}
return sum
```

The tests check that the sequences from $1$, $2$ and $3$ reach $0$ after $1$, $3$ and $5$ steps, and compare the first terms from $4$ with @ex:pa-goodstein-3.

::: theorem thm:pa-goodstein (Goodstein's theorem, stated)
1. Each Goodstein sequence reaches $0$ [@goodstein1944].
2. The sentence of $\mathcal{L}_A$ that expresses part 1 is not a theorem of $\mathsf{PA}$ [@kirby1982].
:::

R. Goodstein proved part 1 with ordinals. Replace the base $b$ by the ordinal $\omega$ in the hereditary notation. The bump does not change the ordinal, and subtracting $1$ makes it smaller. The ordinals are well ordered, so the sequence of ordinals cannot decrease for ever, and the numbers reach $0$. The sequence from $4$ does reach $0$, but only after more than $2^{400\,000\,000}$ steps.

Part 2 needs a sentence that expresses part 1. The function that sends $m$ and $k$ to $g_k$ is computed by a program, and Chapter 11 shows that each such function is defined by a formula of $\mathcal{L}_A$. With this formula, part 1 becomes a sentence $\forall m \, \exists k \, \gamma(m, k)$. L. Kirby and J. Paris proved that $\mathsf{PA}$ does not prove it.

## The Paris-Harrington theorem

The finite Ramsey theorem says: for all $n$, $k$ and $m$ there is $N$ with the following property. For each way to color the $n$-element subsets of $\{1, \dots, N\}$ with $k$ colors, some set $H$ with $m$ elements has all its $n$-element subsets of one color. $\mathsf{PA}$ proves this theorem. J. Paris and L. Harrington added one condition: the set $H$ must have at least $\min H$ elements. The strengthened statement is still true, by the infinite Ramsey theorem and compactness. But $\mathsf{PA}$ does not prove it [@paris1977].

## Tennenbaum's theorem

A countable model of $\mathsf{PA}$ can be given the universe $\mathbb{N}$. Then $+^{\mathfrak{M}}$ and $\cdot^{\mathfrak{M}}$ are functions on $\mathbb{N}$, and we can ask whether a program computes them. For $\mathfrak{N}$ it does. S. Tennenbaum proved that for nonstandard models no program does.

::: theorem thm:pa-tennenbaum (Tennenbaum's theorem, stated)
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$ with universe $\mathbb{N}$. Then neither $+^{\mathfrak{M}}$ nor $\cdot^{\mathfrak{M}}$ is computable [@kaye1991].
:::

So we can prove that nonstandard models exist, but we cannot write one down as a program. The proof uses overspill to code a set that no program decides into one nonstandard element. F5 defines computable functions.

These results leave $\mathsf{PA}$ in a middle position. It proves the laws of arithmetic that one meets in practice, and it decides each bounded sentence. But it does not decide each sentence. Goodstein's theorem and the Paris-Harrington theorem are true and not provable in $\mathsf{PA}$. Chapter 11 shows that this is no defect of these particular axioms. Each set of true axioms that a program can list leaves some true sentence unproved.

::: check chk:pa-independent
1. Write $35$ in hereditary base-$2$ notation, and compute $\beta_2(35)$.
2. Compute the Goodstein sequence from $2$, and check that it has the terms of @ex:pa-goodstein-3.
3. Goodstein's theorem is true in $\mathfrak{N}$, and $\mathsf{PA}$ does not prove it. What does the completeness theorem then say about the models of $\mathsf{PA}$?
:::
