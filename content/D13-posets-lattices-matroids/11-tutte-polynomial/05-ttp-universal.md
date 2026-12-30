---
title: The universal invariant
---

Many functions of matroids obey a rule of deletion and contraction with other weights. The chromatic polynomial is one of them, and the reliability of a network below is another. This section proves that each such function is a value of $T$, after a change of variables and a factor. So $T$ is the most general function with such a rule.

## Invariants with a rule

Let $\mathcal{C}$ be a class of matroids that is *closed under minors and isomorphism*. This means that each minor of a matroid in $\mathcal{C}$ is in $\mathcal{C}$, and each matroid isomorphic to a matroid in $\mathcal{C}$ is in $\mathcal{C}$. Examples are all matroids, the cycle matroids of multigraphs (by @sec:mdm-minors), and the matroids representable over a field $\mathbb{K}$ (by part 3 of @prop:mdm-representable-dual). Let $\Lambda$ be a commutative ring with $1$.

::: definition def:ttp-invariant (Tutte-Grothendieck invariant) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract` but no invariants defined by a recursion; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $a, b, x_0, y_0 \in \Lambda$. A **Tutte-Grothendieck invariant** on $\mathcal{C}$ with these *parameters* is a map $f$ from $\mathcal{C}$ to $\Lambda$ that takes the same value on isomorphic matroids and obeys the rules below. The rules hold for each $M$ in $\mathcal{C}$ and each element $e$ of $M$:

1. $f(M) = 1$ if $M$ is the empty matroid;
2. $f(M) = y_0 \, f(M \setminus e)$ if $e$ is a loop;
3. $f(M) = x_0 \, f(M / e)$ if $e$ is a coloop;
4. $f(M) = a \, f(M \setminus e) + b \, f(M / e)$ if $e$ is neither a loop nor a coloop.
:::

By @thm:ttp-recursion, $T$ is such an invariant with $\Lambda = \mathbb{Z}[x, y]$, $a = b = 1$, $x_0 = x$ and $y_0 = y$. Rule 4 asks for the same $a$ and $b$ for each element. If $a$ or $b$ is $0$, or is not a unit of $\Lambda$, we cannot divide by it, so the theorem below gives a formula with no division.

::: theorem thm:ttp-universal (The universal property) {lean="none: Mathlib has no Tutte polynomial and no invariants defined by a recursion; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $a, b, x_0, y_0 \in \Lambda$. On each class $\mathcal{C}$ closed under minors and isomorphism there is exactly one Tutte-Grothendieck invariant $f$ with these parameters. For $M$ in $\mathcal{C}$ on $E$, with rank function $r$,
$$ f(M) = \sum_{A \subseteq E} a^{\lvert E \setminus A \rvert - r(E) + r(A)} \, b^{r(A)} \, (x_0 - b)^{r(E) - r(A)} \, (y_0 - a)^{\lvert A \rvert - r(A)} . $$ {#eq:ttp-universal}
If $a$ and $b$ are units of $\Lambda$, then $f(M) = a^{\lvert E \rvert - r(E)} \, b^{r(E)} \, T(M; x_0 / b, y_0 / a)$.
:::

::: proof
Uniqueness. Let $f$ and $g$ be two such invariants. We show $f(M) = g(M)$ by induction on $\lvert E \rvert$. If $E$ is empty, both are $1$. Otherwise pick $e \in E$. The minors $M \setminus e$ and $M / e$ are in $\mathcal{C}$ and have fewer elements, so $f$ and $g$ agree on them. One of the rules 2, 3 and 4 applies to $e$, and it gives $f(M) = g(M)$.

Existence. Define $f(M)$ by @eq:ttp-universal, with $0^0 = 1$ as in @def:ttp-tutte. The exponent of $a$ is $\ge 0$, since $r(E) \le r(A) + r(E \setminus A) \le r(A) + \lvert E \setminus A \rvert$ by (R1) and (R3) of @thm:mtd-rank. The sum uses only the rank function, so isomorphic matroids get the same value. The empty matroid has the one term $1$. Now let $e \in E$, put $E' = E \setminus \{e\}$, and split the sum into the sets $A \subseteq E'$ and the sets $A \cup \{e\}$. The proof of @thm:ttp-recursion found the ranks that we need.

Let $e$ be a loop. Then $r(E') = r(E)$ and $r(A \cup \{e\}) = r(A)$. A set $A \subseteq E'$ has one more element outside it in $E$ than in $E'$, so its term is $a$ times its term in $f(M \setminus e)$. The set $A \cup \{e\}$ has the same exponents of $a$, $b$ and $x_0 - b$ as $A$ has in $M \setminus e$, and one more factor $y_0 - a$. So $f(M) = (a + (y_0 - a)) \, f(M \setminus e) = y_0 \, f(M \setminus e)$.

Let $e$ be a coloop. Then $r(E') = r(E) - 1$, $r(A \cup \{e\}) = r(A) + 1$, and $M / e = M \setminus e$. For $A \subseteq E'$ the exponent of $a$ is $(\lvert E' \setminus A \rvert + 1) - (r(E') + 1) + r(A)$, the same as in $M \setminus e$, and the exponent of $x_0 - b$ is one more. The set $A \cup \{e\}$ has the same exponents of $a$, $x_0 - b$ and $y_0 - a$ as $A$ has in $M / e$, and one more factor $b$. So $f(M) = ((x_0 - b) + b) \, f(M / e) = x_0 \, f(M / e)$.

Let $e$ be neither. Then $r(E') = r(E)$, so the term of $A \subseteq E'$ is $a$ times its term in $f(M \setminus e)$. The contraction has the rank function $r''(A) = r(A \cup \{e\}) - 1$ with $r''(E') = r(E) - 1$. So the set $A \cup \{e\}$ has $r(E) - r(A \cup \{e\}) = r''(E') - r''(A)$ and $\lvert A \rvert + 1 - r(A \cup \{e\}) = \lvert A \rvert - r''(A)$, the exponent of $a$ is $\lvert E' \setminus A \rvert - r''(E') + r''(A)$, and $b^{r(A \cup \{e\})} = b \cdot b^{r''(A)}$. So its term is $b$ times the term of $A$ in $f(M / e)$, and $f(M) = a \, f(M \setminus e) + b \, f(M / e)$.

Units. If $a$ and $b$ are units, write $a^{\lvert E \setminus A \rvert - r(E) + r(A)} = a^{\lvert E \rvert - r(E)} \, a^{-(\lvert A \rvert - r(A))}$ and $b^{r(A)} = b^{r(E)} \, b^{-(r(E) - r(A))}$. Then @eq:ttp-universal becomes $a^{\lvert E \rvert - r(E)} b^{r(E)}$ times the sum @eq:ttp-tutte at $x - 1 = (x_0 - b)/b$ and $y - 1 = (y_0 - a)/a$.
:::

By @prop:ttp-characteristic and @thm:ttp-recursion, the characteristic polynomial obeys the rules with $a = 1$, $b = -1$, $x_0 = t - 1$ and $y_0 = 0$ in $\mathbb{Z}[t]$. For example, rule 4 reads $\chi(M, t) = \chi(M \setminus e, t) - \chi(M / e, t)$, since $M / e$ has rank $r - 1$. The program of @sec:ttp-recursion checks @eq:ttp-universal against the rules for each matroid on at most five elements, up to isomorphism, and for 200 random multigraphs, with parameters drawn from $\{-2, \dots, 2\}$, so that $0$ occurs.

## Reliability

Let $G$ be a connected multigraph, a network in which each edge *works* with probability $p$ and fails with probability $q = 1 - p$, each edge independently of the others. The *reliability* $\operatorname{Rel}(G; p)$ is the probability that the working edges connect all the vertices. A set $A$ of edges connects all the vertices exactly when $r(A) = r(E)$, by @eq:mtd-graph-rank. So for each matroid $M$ we put
$$ \operatorname{Rel}(M; p) = \sum_{A \text{ spanning}} p^{\lvert A \rvert} q^{\lvert E \setminus A \rvert} . $$
@fig:ttp-reliability shows this probability for three small networks.

::: figure fig:ttp-reliability {fig=d13-ttp-reliability width=0.9}
Three networks in which each edge works with probability $p$ and fails with probability $q = 1 - p$. Two edges in series give $p^2$. Two edges in parallel give $1 - q^2 = 2p - p^2$. The triangle gives $p^3 + 3p^2 q = 3p^2 - 2p^3$. On the right, the three curves for $0 \le p \le 1$: parallel edges on top, the triangle (dotted) in the middle, and the edges in series (dashed) at the bottom.
:::

::: proposition prop:ttp-reliability (Reliability) {lean="none: Mathlib has no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
$\operatorname{Rel}$ is the Tutte-Grothendieck invariant on all matroids with $\Lambda = \mathbb{Z}[p]$, $a = q$, $b = p$, $x_0 = p$ and $y_0 = 1$. For $0 < p < 1$ and each connected multigraph $G$ with $m$ edges and $n$ vertices,
$$ \operatorname{Rel}(G; p) = q^{m - n + 1} \, p^{n - 1} \, T(G; 1, 1/q) . $$
:::

::: proof
Put the parameters in @eq:ttp-universal. The factor $(x_0 - b)^{r(E) - r(A)} = 0^{r(E) - r(A)}$ keeps exactly the spanning sets $A$. For such a set the term is $q^{\lvert E \setminus A \rvert} p^{r(A)} (1 - q)^{\lvert A \rvert - r(A)} = p^{\lvert A \rvert} q^{\lvert E \setminus A \rvert}$. So @eq:ttp-universal is $\operatorname{Rel}(M; p)$, and @thm:ttp-universal shows that it obeys the rules. For $0 < p < 1$ the numbers $p$ and $q$ are units of $\mathbb{R}$, and the last part of the theorem with $r(E) = n - 1$ gives the formula.
:::

Here is the check at the two ends. At $p = 1$ each edge works, the sum has only the term of $A = E$, and $\operatorname{Rel} = 1$. At $p = 0$ only $A = \emptyset$ has a term that is not $0$, and $\emptyset$ is spanning only if $G$ has one vertex. So $\operatorname{Rel}(G; 0) = 0$ when $G$ has at least two vertices. For $K_4$, with $T(K_4; 1, y) = 6 + 6y + 3y^2 + y^3$, the proposition gives
$$ \operatorname{Rel}(K_4; p) = p^3 (6q^3 + 6q^2 + 3q + 1) = 16p^3 - 33p^4 + 24p^5 - 6p^6 , $$
which is $1$ at $p = 1$, as it must be.

::: check chk:ttp-universal

1. Which parameters give the number of bases of $M$ as a Tutte-Grothendieck invariant? Check them with rule 4 for the triangle.
2. Find $\operatorname{Rel}(C_n; p)$ for the cycle $C_n$ by @prop:ttp-reliability, and explain the answer in words.
3. Let $f$ be a Tutte-Grothendieck invariant with $a = 0$. Which sets $A$ have a term in @eq:ttp-universal?
:::
