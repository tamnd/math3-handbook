---
title: The goal
---

One direction of the main theorem is easy: a polynomial equation can be searched. This section proves it, states the converse, and draws the consequences that make the converse worth its proof.

## Diophantine sets are c.e.

::: theorem thm:mrdp-ce (Diophantine sets are c.e.) {lean="none: Mathlib has no proof that Diophantine sets are computably enumerable"}
Every Diophantine set $S \subseteq \mathbb{N}^n$ is c.e.
:::

::: proof
Let $p(a, x) = 0$ define $S$. The relation $p(a, x) = 0$ is decidable: evaluate $p$. So $S$ is a projection of a decidable relation, and it is c.e. by @prop:cenum-projection, used via the pairing function (@alg:rgm-pair).
:::

A program can list $S$ directly, by a search in growing boxes.

::: algorithm alg:mrdp-search (Listing a Diophantine set)
Input: a polynomial $p(a, x_1, \dots, x_k)$ and a bound $H$.

1. For $h = 0, 1, \dots, H$: for each tuple $(a, x)$ with $\max(a, x_1, \dots, x_k) = h$, if $p(a, x) = 0$ and $a$ is not yet listed, list $a$.
:::

```go file=examples/F5/dioph/search.go region=search
for h := 0; h <= H; h++ {
    forTuples(v, h, 0, false, func() { // max(a, x) = h
        if !seen[v[0]] && e.Zero(v[0], v[1:]) {
            seen[v[0]] = true
            out = append(out, v[0])
        }
    })
}
```

Each $a \in S$ is listed once $H$ reaches $\max(a, x_1, \dots, x_k)$ for one solution $x$ of $p(a, x) = 0$, so with no bound the search lists $S$. The test runs `Search` with $H = 30$ on the equations of the composites and the non-squares of @sec:mrdp-problem, and finds the $19$ composites and the $25$ non-squares up to $30$.

## The MRDP theorem

::: theorem thm:mrdp-mrdp (Matiyasevich, Robinson, Davis, Putnam) {lean="none: the proof needs the arithmetization of runs and the bounded quantifier theorem, which this library has not stated yet"}
A set $S \subseteq \mathbb{N}^n$ is Diophantine if and only if it is c.e.
:::

This is the **MRDP theorem**. One direction is @thm:mrdp-ce, and @sec:mrdp-theorem proves the other. It strengthens @thm:ginc-ce-sigma-one: a c.e. set is defined by a polynomial equation, with no bounded quantifiers at all. We draw four consequences now.

::: theorem thm:mrdp-tenth (Hilbert's tenth problem is unsolvable) {lean="none: the proof needs the theorem of Matiyasevich, Robinson, Davis and Putnam, which this library has not stated yet"}
No algorithm decides, for a polynomial $p(x_1, \dots, x_k)$ with integer coefficients, whether $p = 0$ has a solution in $\mathbb{N}^k$. No algorithm decides whether it has a solution in $\mathbb{Z}^k$.
:::

::: proof
$K$ is c.e. (@prop:cenum-k-ce), so by @thm:mrdp-mrdp there is $p(a, x)$ with $e \in K$ exactly when $p(e, x) = 0$ has a solution in $\mathbb{N}$. A method for Hilbert's problem over $\mathbb{N}$, applied to $p(e, x)$, would decide $K$, against @thm:halt-halting. The reductions of @sec:mrdp-problem carry this to $\mathbb{Z}$.
:::

The proof gives more: a single polynomial $p(e, x)$ for which no algorithm decides, given $e$, whether $p(e, x) = 0$ is solvable.

A polynomial $U(e, a, x_1, \dots, x_\nu)$ is a **universal Diophantine equation** if the sets $\{ a : U(e, a, x) = 0 \text{ for some } x \}$, for $e = 0, 1, 2, \dots$, are exactly the Diophantine subsets of $\mathbb{N}$. One exists. The relation $\{ (e, a) : P_e \text{ halts on } a \}$ is c.e. by @thm:halt-universal, so by @thm:mrdp-mrdp it is defined by some $U(e, a, x) = 0$, and its section at $e$ is $W_e$. So each $W_e$ is Diophantine. Each Diophantine set is c.e. by @thm:mrdp-ce, so it is $W_e$ for some $e$. Matiyasevich showed in 1975 that $\nu = 9$ unknowns suffice, at the price of a huge degree [@matiyasevich1993]. Jones wrote such equations out, among them one with $9$ unknowns and one of degree $4$ with $58$ unknowns [@jones1982].

::: proposition prop:mrdp-primes (A polynomial for the primes) {lean="none: the proof needs the Diophantine form of factorials, which this library has not stated yet"}
There is a polynomial $q(x_1, \dots, x_k)$ with integer coefficients whose positive values on $\mathbb{N}^k$ are exactly the prime numbers.
:::

::: proof
The primes form a decidable set, so a c.e. one, and by @thm:mrdp-mrdp there is $p$ with $a$ prime exactly when $p(a, x) = 0$ for some $x$. Let $q(a, x) = a \, (1 - p(a, x)^2)$. Where $p(a, x) = 0$, $q = a$, a prime. Elsewhere $p^2 \ge 1$ and $q \le 0$.
:::

The trick is Putnam's [@putnam1960]. Jones, Sato, Wada and Wiens wrote down such a polynomial [@jones1976]. It has $26$ unknowns $a, \dots, z$, degree $25$, and the form $(k + 2)(1 - \alpha_1^2 - \cdots - \alpha_{14}^2)$, where $\alpha_1 = 0, \dots, \alpha_{14} = 0$ are the $14$ equations of @fig:mrdp-primes. They hold for some values of the other $25$ unknowns exactly when $k + 2$ is prime.

::: figure fig:mrdp-primes {fig=f5-mrdp-primes width=1.0}
The $14$ equations of Jones, Sato, Wada and Wiens. The unknown $k$ is fixed, and $k + 2$ is prime exactly when all $14$ equations have a common solution in the other unknowns. Equations $4$ to $8$ and $10$, in colour, have the Pell form $D y^2 + 1 - x^2 = 0$ of @sec:mrdp-pell, and $12$ to $14$ are congruences of the form of part 3 of @prop:mrdp-congruences.
:::

The last consequence concerns proofs. There is a polynomial $p(x_1, \dots, x_k)$ such that $p = 0$ has no solution in $\mathbb{N}$, while $\mathsf{PA}$ does not prove the sentence $\forall x \, \neg (p^+(x) = p^-(x))$ that says so, where $p = p^+ - p^-$ with natural coefficients. Take $p(e, x)$ for $K$ as in the proof of @thm:mrdp-tenth. The set $T$ of the $e$ for which $\mathsf{PA}$ proves $\forall x \, \neg (p^+(\bar{e}, x) = p^-(\bar{e}, x))$ is c.e. by @thm:cenum-theories. $\mathsf{PA}$ is true in $\mathfrak{N}$, so $T \subseteq \overline{K}$. Since $\overline{K}$ is not c.e. (@prop:cenum-k-ce), some $e \in \overline{K}$ is not in $T$.

The proof of the hard direction has four steps (@fig:mrdp-opening). @sec:mrdp-pell studies the solutions of $x^2 - (a^2 - 1) y^2 = 1$. @sec:mrdp-exponential uses them to show that $m = n^k$ is Diophantine. @sec:mrdp-bounded removes bounded universal quantifiers, and @sec:mrdp-theorem puts the steps together.

::: check chk:mrdp-goal
1. Is the complement of a Diophantine set always Diophantine?
2. In Putnam's trick, why does $q$ have the factor $a$?
3. In the proof of @thm:mrdp-tenth, why does it suffice to treat solutions in $\mathbb{N}$?
:::
