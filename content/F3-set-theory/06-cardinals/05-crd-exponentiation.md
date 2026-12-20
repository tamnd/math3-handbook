---
title: Exponentiation
---

A function from a set of $\lambda$ elements to a set of $\kappa$ elements makes $\lambda$ choices, each among $\kappa$ values. For finite sets there are $\kappa^\lambda$ such functions. This section defines the power of any two cardinals in this way, proves its laws, and computes the size of $\mathbb{R}$.

## The definition

The set of the functions from $B$ to $A$ is a set, by @prop:zrel-functions-set. Chapter 2 wrote it $A^B$. In this section we write it ${}^{B}A$, so that $\kappa^\lambda$ stays free for the cardinal.

From this section on, we use the axiom of choice in the form that Chapter 7 proves: each set has a well-order. The set ${}^{\omega}2$ of the binary sequences is equinumerous to $\mathbb{R}$, and ZF does not prove that it has a well-order. So the power needs choice even for $\kappa = 2$ and $\lambda = \aleph_0$.

::: definition def:crd-power (Power of cardinals)
For cardinals $\kappa$ and $\lambda$, the power is $\kappa^\lambda = |{}^{\lambda}\kappa|$, the size of the set of the functions from $\lambda$ to $\kappa$. This operation is **cardinal exponentiation**.
:::

::: lean def:crd-power
:::

As with the sum, the cardinal does not depend on the sets: if $A \approx \kappa$ and $B \approx \lambda$, then $|{}^{B}A| = \kappa^\lambda$. A bijection $g \colon A \to \kappa$ and a bijection $h \colon \lambda \to B$ give the bijection $f \mapsto g \circ f \circ h$.

For finite $m$ and $n$, a function from $n$ to $m$ is a list of $n$ values, each one of $m$, so there are $m^n$ of them, as in F1. @fig:crd-exponent-tree draws the $2^3 = 8$ functions from $3$ to $2$. The case $\lambda = 0$ gives $\kappa^0 = 1$, as the empty function is the one function from $\emptyset$. If $\lambda \ge 1$, then $0^\lambda = 0$.

::: figure fig:crd-exponent-tree {fig=f3-crd-exponent-tree width=0.7}
The functions from $3$ to $2$ as the leaves of a binary tree. The tree chooses $f(0)$, then $f(1)$, then $f(2)$, and each leaf is one function, written as the string of its values. There are $2^3 = 8$ leaves.
:::

## Power sets

A subset $S$ of $A$ is fixed by its characteristic function, which is $1$ on $S$ and $0$ off it. The map from $S$ to its characteristic function is a bijection from $\mathcal{P}(A)$ to ${}^{A}2$. So

$$
|\mathcal{P}(A)| = 2^{|A|}.
$$

Cantor's theorem, @thm:cantor-power-set, now reads $\kappa < 2^\kappa$ for each cardinal $\kappa$. So there is no largest cardinal, and the power set gives larger and larger cardinals. Hartogs' theorem gives the next cardinal $\kappa^+$, and $\kappa^+ \le 2^\kappa$, as $2^\kappa > \kappa$.

::: pitfall
As ordinals, $2^\omega = \omega$, by Chapter 5. As cardinals, $2^{\aleph_0} > \aleph_0$, by Cantor's theorem. The ordinal power $2^\omega$ counts the functions from $\omega$ to $2$ that are $0$ at all but finitely many places. The cardinal power counts all the functions.
:::

## The laws

::: proposition prop:crd-power-laws (Laws of powers)
For all cardinals $\kappa$, $\lambda$ and $\mu$:

1. $\kappa^{\lambda + \mu} = \kappa^\lambda \cdot \kappa^\mu$;
2. $(\kappa^\lambda)^\mu = \kappa^{\lambda \cdot \mu}$;
3. $(\kappa \cdot \lambda)^\mu = \kappa^\mu \cdot \lambda^\mu$;
4. if $\kappa \le \kappa'$ and $\lambda \le \lambda'$, and not $\kappa = \lambda = 0$, then $\kappa^\lambda \le \kappa'^{\lambda'}$.
:::

::: proof
1. Let $B$ and $C$ be disjoint. A function on $B \cup C$ is a pair of functions, one on $B$ and one on $C$. The map $f \mapsto (f \restriction B, f \restriction C)$ is a bijection from ${}^{B \cup C}A$ to ${}^{B}A \times {}^{C}A$.
2. A function $F$ from $C$ to ${}^{B}A$ gives the function $(b, c) \mapsto F(c)(b)$ on $B \times C$. Each function on $B \times C$ comes from exactly one $F$, so this is a bijection from ${}^{C}({}^{B}A)$ to ${}^{B \times C}A$.
3. A function into $A \times A'$ is a pair of functions, one into $A$ and one into $A'$, by its two coordinates.
4. If $\kappa = 0$, then $\lambda \ge 1$ and $\kappa^\lambda = 0$. Otherwise fix $a_0 \in \kappa$. Send $f \in {}^{\lambda}\kappa$ to the function on $\lambda'$ that is $f$ on $\lambda$ and $a_0$ off $\lambda$. This is an injection into ${}^{\lambda'}\kappa'$.
:::

::: lean prop:crd-power-laws
:::

Part 2 is the rule of F1 that a function of two variables is a function of one variable whose values are functions. Programmers call it currying.

## The size of the reals

::: proposition prop:crd-continuum (The cardinal of the continuum)
$|\mathbb{R}| = 2^{\aleph_0} = \aleph_0^{\aleph_0}$. This cardinal is written $\mathfrak{c}$, the cardinal of the continuum.
:::

::: proof
Each real $x$ is fixed by the set $\{q \in \mathbb{Q} : q < x\}$, the cut of $x$. So $\mathbb{R} \preceq \mathcal{P}(\mathbb{Q})$, and $|\mathcal{P}(\mathbb{Q})| = 2^{\aleph_0}$, as $|\mathbb{Q}| = \aleph_0$. In the other direction, send a set $S \subseteq \omega$ to the real

$$
x_S = \sum_{n \in S} \frac{2}{3^{n + 1}}.
$$

Two different sets $S$ and $T$ give different reals. Let $n$ be the least element of one set and not the other, say $n \in S$. The terms before $n$ agree. The term of $n$ adds $2/3^{n + 1}$ to $x_S$, and all the later terms of $x_T$ add at most $1/3^{n + 1}$. So $x_S > x_T$, and $\mathcal{P}(\omega) \preceq \mathbb{R}$. By @thm:schroeder-bernstein, $|\mathbb{R}| = 2^{\aleph_0}$.

For the second equation, $2 \le \aleph_0 \le 2^{\aleph_0}$. Part 4 and part 2 of @prop:crd-power-laws give

$$
2^{\aleph_0} \le \aleph_0^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0},
$$

with $\aleph_0 \cdot \aleph_0 = \aleph_0$ from @sec:crd-arithmetic.
:::

::: lean prop:crd-continuum
:::

The same calculation gives $|\mathbb{R}^n| = \mathfrak{c}^n = 2^{\aleph_0 \cdot n} = \mathfrak{c}$ for $n \ge 1$, and $|\mathbb{R}^{\omega}| = \mathfrak{c}^{\aleph_0} = \mathfrak{c}$. So the plane, and the space of all real sequences, have as many points as the line. Cantor proved the first of these facts in 1878.

By Cantor's theorem, $\aleph_0 < \mathfrak{c}$, so $\aleph_1 \le \mathfrak{c}$. The continuum hypothesis says that $\mathfrak{c} = \aleph_1$. Chapter 8 shows that $\mathfrak{c} \ne \aleph_\omega$, which is one of the few things ZFC proves about the value of $\mathfrak{c}$.

::: example ex:crd-finite-powers ($\aleph_0^n$ and $n^{\aleph_0}$)
For each natural $n \ge 1$, $\aleph_0^n = \aleph_0$, by @thm:crd-hessenberg. For each natural $n \ge 2$, $n^{\aleph_0} = 2^{\aleph_0}$, as $2^{\aleph_0} \le n^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$. There are as many sequences of the digits $0$ to $9$ as binary sequences.
:::

::: check chk:crd-exponentiation
1. Compute $3^2$, $2^3$, $1^{\aleph_0}$ and $\aleph_0^2$ as cardinals.
2. Show that $(2^{\aleph_0})^{\aleph_1} = 2^{\aleph_1}$.
3. Which is larger, the ordinal $2^\omega$ of Chapter 5 or the cardinal $2^{\aleph_0}$?
:::
