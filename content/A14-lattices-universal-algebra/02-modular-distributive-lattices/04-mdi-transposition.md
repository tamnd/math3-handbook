---
title: Transposed intervals
---

For normal subgroups $A$ and $B$ of a group, the second isomorphism theorem gives $AB/A \cong B/(A \cap B)$ (@thm:hom-second-isomorphism). Its shadow in the lattice is a match between the normal subgroups from $A \cap B$ to $B$ and those from $A$ to $AB$. This section proves the match in each modular lattice, and uses it to measure chains.

Intervals $[u, v]$ are as in @def:ltc-down-set, and each interval of a lattice is a sublattice. Two intervals $[a \wedge b, b]$ and $[a, a \vee b]$ are called *transposed*. @fig:mdi-transposition shows a pair.

::: figure fig:mdi-transposition {fig=a14-mdi-transposition width=0.6}
Two transposed intervals $[a \wedge b, b]$ and $[a, a \vee b]$. The map $x \mapsto x \vee a$ sends the first onto the second, and $y \mapsto y \wedge b$ sends it back.
:::

::: theorem thm:mdi-transposition (Transposed intervals) {lean="none: Mathlib has the order isomorphism infIccOrderIsoIccSup' of part 1 at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a lattice. For $a, b \in L$ define $\varphi(x) = x \vee a$ on $[a \wedge b, b]$ and $\psi(y) = y \wedge b$ on $[a, a \vee b]$.

1. If $L$ is modular, then $\varphi$ and $\psi$ are inverse lattice isomorphisms between $[a \wedge b, b]$ and $[a, a \vee b]$.
2. If $\psi(\varphi(x)) = x$ for all $a, b$ and all $x \in [a \wedge b, b]$, then $L$ is modular.
:::

::: proof
For part 1, $\varphi$ maps into $[a, a \vee b]$, since $a \le x \vee a \le b \vee a$, and in the same way $\psi$ maps into $[a \wedge b, b]$. Both preserve order. Let $x \in [a \wedge b, b]$. Since $x \le b$, the modular law gives $\psi(\varphi(x)) = (x \vee a) \wedge b = x \vee (a \wedge b) = x$. Let $y \in [a, a \vee b]$. Since $a \le y$, the modular law gives $\varphi(\psi(y)) = a \vee (b \wedge y) = (a \vee b) \wedge y = y$. So $\varphi$ and $\psi$ are inverse bijections that preserve order, and they are lattice isomorphisms by @prop:ltc-order-iso.

For part 2, let $x \le z$ and $y$ be given. Put $a = y$, $b = z$ and $u = x \vee (y \wedge z)$. Then $y \wedge z \le u \le z$, so $u \in [a \wedge b, b]$, and $\psi(\varphi(u)) = u$ says $(u \vee y) \wedge z = u$. Since $u \vee y = x \vee y$, this is the modular law $(x \vee y) \wedge z = x \vee (y \wedge z)$.
:::

## Chains of one length

An element $v$ *covers* $u$ when $u < v$ and no element lies strictly between them. A chain with $k + 1$ elements has *length* $k$. A lattice has *finite length* when the lengths of its chains are bounded. Then it has a least element $0$. Indeed, let $m$ be the least element of a longest chain. If $x \wedge m < m$ for some $x$, then the chain with $x \wedge m$ added is longer; so $m \le x$ for each $x$. In such a lattice a maximal chain from $u$ to $v$ is a finite sequence $u = x_0, x_1, \dots, x_n = v$ in which each $x_k$ covers $x_{k-1}$. For all $u \le v$ such a chain exists: a longest chain from $u$ to $v$ is maximal. Now let $L$ be modular. If $b$ covers $a \wedge b$, then $a \vee b$ covers $a$, since the two intervals are isomorphic by @thm:mdi-transposition.

::: proposition prop:mdi-jordan-dedekind (Jordan-Dedekind chain condition) {lean="none: Mathlib at commit fc4f59e577f has no statement in this form; planned for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a modular lattice of finite length, and let $u \le v$. Then all maximal chains from $u$ to $v$ have the same length. Let $h(a)$ be the length of the maximal chains from $0$ to $a$. Then for all $a, b \in L$
$$ h(a) + h(b) = h(a \vee b) + h(a \wedge b) . $$ {#eq:mdi-height}
:::

::: proof
We prove a claim by induction on $n$. The claim says that for all $u \le v$, if one maximal chain from $u$ to $v$ has length $n$, then each one has length $n$. The induction hypothesis is the claim for all $u' \le v'$ with a maximal chain of length less than $n$. For $n = 0$ we have $u = v$, and each chain from $u$ to $u$ has length $0$. Let $n \ge 1$, and let $u = x_0, \dots, x_n = v$ and $u = y_0, \dots, y_m = v$ be maximal chains; then $m \ge 1$. If $x_1 = y_1$, the hypothesis for $[x_1, v]$ gives $m - 1 = n - 1$. Otherwise $x_1 \wedge y_1 = u$. Indeed $u \le x_1 \wedge y_1 \le x_1$, and $x_1$ covers $u$. If $x_1 \wedge y_1 = x_1$, then $u < x_1 \le y_1$, and $x_1 = y_1$, since $y_1$ covers $u$. Put $w = x_1 \vee y_1$. By the remark above, $w$ covers $x_1$ and $y_1$. Since $L$ has finite length, there is a maximal chain from $w$ to $v$; let $k$ be its length. Then $x_1, w, \dots, v$ is a maximal chain from $x_1$ to $v$ of length $k + 1$. The interval $[x_1, v]$ also has the maximal chain $x_1, \dots, x_n$ of length $n - 1$, so the hypothesis gives $k + 1 = n - 1$. Then $y_1, w, \dots, v$ is a maximal chain from $y_1$ to $v$ of length $n - 1$. By the hypothesis for $[y_1, v]$, each maximal chain from $y_1$ to $v$ has length $n - 1$. So $m - 1 = n - 1$.

Now we prove @eq:mdi-height. Put a maximal chain from $a$ to $a \vee b$ after a maximal chain from $0$ to $a$. The result is a maximal chain from $0$ to $a \vee b$. So the maximal chains of $[a, a \vee b]$ have length $h(a \vee b) - h(a)$. In the same way, those of $[a \wedge b, b]$ have length $h(b) - h(a \wedge b)$. The two intervals are isomorphic by @thm:mdi-transposition, so the two numbers are equal.
:::

::: example ex:mdi-subspaces (Subspaces of a space of dimension 3)
The subspaces of $\mathbb{F}_2^3$ form a modular lattice by @prop:mdi-modular-examples. There are $16$ of them: $1$ of dimension $0$, $7$ lines, $7$ planes and the space. A maximal chain adds one dimension at each step, so $h(U) = \dim U$, and @eq:mdi-height is the formula $\dim U + \dim W = \dim(U + W) + \dim(U \cap W)$. The three lines in a plane, with $0$ and the plane, form a copy of $M_3$, so the lattice is not distributive. The package counts the subspaces, and it checks that the lattice is modular and not distributive. Its test also finds the height of each subspace from the order of the lattice. It checks that the height is the dimension and that @eq:mdi-height holds, and it finds a copy of $M_3$.
:::

In $N_5$ the chains $0 < a < b < 1$ and $0 < c < 1$ are maximal and have lengths $3$ and $2$. So the proposition needs the modular law. For a finite group, the normal subgroups form a modular lattice of finite length. So all maximal chains of normal subgroups have the same length. The theorem of Jordan and Hölder (@thm:jh-jordan-holder) says more about the composition series of the group: their factor groups agree up to order and isomorphism. It is also about a different family, since a composition series uses subgroups that need not be normal in the whole group.

::: check chk:mdi-transposition

1. In the divisors of $60$, show that $h(n)$ is the number of prime factors of $n$, counted with multiplicity. Check @eq:mdi-height for $a = 12$ and $b = 10$.
2. In $M_3$, write out the maps $\varphi$ and $\psi$ for the two atoms $a$ and $b$.
:::
