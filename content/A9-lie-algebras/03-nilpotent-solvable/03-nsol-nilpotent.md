---
title: Nilpotent Lie algebras
---

The second way to repeat the bracket takes the bracket with all of $L$ at each step.

::: definition def:nsol-lower-central (Lower central series of a Lie algebra)
Let $L$ be a Lie algebra. Put $L^0 = L$ and $L^{i+1} = [L, L^i]$ for $i \ge 0$. The chain $L = L^0 \supseteq L^1 \supseteq L^2 \supseteq \dots$ is the **lower central series of a Lie algebra** $L$.
:::

Each $L^i$ is an ideal, by the remark at the start of @sec:nsol-solvable and induction on $i$. The chain goes down: $L^1 \subseteq L^0$, and if $L^i \subseteq L^{i-1}$ then $L^{i+1} = [L, L^i] \subseteq [L, L^{i-1}] = L^i$. A3 writes the lower central series of a group as $\gamma_1(G) = G$ and $\gamma_{i+1}(G) = [G, \gamma_i(G)]$ (@def:solv-lower-central). So our $L^i$ matches $\gamma_{i+1}(G)$, and the index starts at $0$ here, as in [@humphreys1972, Section 3.2] and in Mathlib. @fig:nsol-lower-central-n4 shows the series of $\mathfrak{n}_4$ from @ex:nsol-n4-lower.

::: figure fig:nsol-lower-central-n4 {fig=a9-nsol-lower-central-n4 width=0.9}
The lower central series of $\mathfrak{n}_4$ as a staircase of the cells above the diagonal of a $4 \times 4$ matrix. The term $L^i$ is the span of the cells of level at least $i + 1$, so the four terms $L^0, L^1, L^2, L^3$ have $6$, $3$, $1$ and $0$ cells.
:::

::: definition def:nsol-nilpotent (Nilpotent Lie algebra)
A Lie algebra $L$ is a **nilpotent Lie algebra** when $L^n = 0$ for some $n \ge 0$.
:::

So $L$ is nilpotent when every bracket $[x_1, [x_2, [\dots, [x_n, y] \dots]]]$ of a fixed length $n + 1$ vanishes. A3 calls a group nilpotent when it has a central series (@def:solv-nilpotent). In the same way, $L$ is nilpotent exactly when it has a chain of ideals $L = L_0 \supseteq L_1 \supseteq \dots \supseteq L_n = 0$ with $[L, L_i] \subseteq L_{i+1}$. If such a chain exists, then $L^i \subseteq L_i$ by induction, and the lower central series is such a chain.

::: example ex:nsol-nilpotent-examples (Nilpotent and not nilpotent)
1. An abelian Lie algebra has $L^1 = 0$, so it is nilpotent.
2. In $\mathfrak{n}_n$, the rule of levels gives $L^i \subseteq N_{i+1}$, and $N_n = 0$. So $\mathfrak{n}_n$ is nilpotent with $L^{n-1} = 0$. For $n = 3$ this is the Heisenberg algebra of Chapter 1, with $[E_{12}, E_{23}] = E_{13}$ and $E_{13}$ central.
3. Take $L = \mathfrak{b}_2$, with basis $E_{11}, E_{22}, E_{12}$. The brackets are $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ and $[E_{11}, E_{22}] = 0$. So $L^1 = k E_{12}$ and $L^2 = [L, k E_{12}] = k E_{12}$ again. The lower central series stays at $k E_{12}$, and $\mathfrak{b}_2$ is not nilpotent. Its derived series is $\mathfrak{b}_2, k E_{12}, 0$, so it is solvable.
4. In the same way $[\mathfrak{b}_n, \mathfrak{n}_n] = \mathfrak{n}_n$ for $n \ge 2$, since $[E_{ii}, E_{ij}] = E_{ij}$ for $i < j$. So $\mathfrak{b}_n$ is not nilpotent.
:::

::: algorithm alg:nsol-lower-central (The lower central series of a Lie algebra of matrices)
Input: matrices $x_1, \dots, x_m$ in $\mathfrak{gl}_n(\mathbb{Q})$ whose span $L$ is a Lie algebra. Output: the dimensions of $L^0, L^1, \dots$, up to the first term that is $0$ or equal to the term before.

1. Row reduce the $x_j$ to a basis $A$ of $L$, and put $B = A$.
2. Form the brackets $[a, b]$ for all $a$ in $A$ and $b$ in $B$, and row reduce them to a basis $B'$ of $[L, L^i]$.
3. Record $|B'|$. If $B'$ is empty or $|B'| = |B|$, stop. Otherwise replace $B$ by $B'$ and go to step 2.
:::

As for @alg:nsol-derived-series, equal dimensions mean that the series is constant from there on, and then $L$ is not nilpotent. The only change from that algorithm is that the left factor of each bracket runs over the whole basis $A$.

```go file=examples/A9/series/series.go region=lower-central
```

Comparing the two series term by term gives the link between the two notions. It follows A3, @prop:solv-nilpotent-solvable.

::: proposition prop:nsol-nilpotent-solvable (Nilpotent algebras are solvable)
Let $L$ be a Lie algebra. Then $L^{(i)} \subseteq L^i$ for all $i$. So every nilpotent Lie algebra is solvable.
:::

::: proof
For $i = 0$ both sides are $L$. If $L^{(i)} \subseteq L^i$, then $L^{(i+1)} = [L^{(i)}, L^{(i)}] \subseteq [L, L^i] = L^{i+1}$. If $L^n = 0$, then $L^{(n)} = 0$.
:::

The converse fails: $\mathfrak{b}_2$ is solvable and not nilpotent. @fig:nsol-series-table lists both series for $\mathfrak{b}_n$ and $\mathfrak{n}_n$. The derived series of $\mathfrak{n}_n$ runs through $N_1, N_2, N_4, N_8, \dots$, since $[N_a, N_a] = N_{2a}$, so it falls much faster than the lower central series $N_1, N_2, N_3, \dots$.

::: figure fig:nsol-series-table {fig=a9-nsol-series-table width=0.95}
The dimensions of the two series of $\mathfrak{b}_n$ and $\mathfrak{n}_n$ for $n = 3, 4, 5, 6$, as computed by @alg:nsol-derived-series and @alg:nsol-lower-central. A row that ends in $0$ belongs to a solvable or a nilpotent algebra. The lower central series of $\mathfrak{b}_n$ stops at $\mathfrak{n}_n$, of dimension $n(n-1)/2$.
:::

The center of a nonzero nilpotent algebra is never $0$, and nilpotency passes from $L/Z(L)$ up to $L$.

::: proposition prop:nsol-center (The center of a nilpotent algebra)
Let $L$ be a Lie algebra.

1. If $L$ is nilpotent and $L \ne 0$, then $Z(L) \ne 0$.
2. If $L/Z(L)$ is nilpotent, then $L$ is nilpotent.
:::

::: proof
1. Let $L^n = 0$, and let $m$ be the largest index with $L^m \ne 0$. Then $[L, L^m] = L^{m+1} = 0$, so every element of $L^m$ is central, and $0 \ne L^m \subseteq Z(L)$.
2. Let $\pi \colon L \to L/Z(L)$ be the quotient map. As in part 2 of @prop:nsol-solvable-closed, $\pi(L^i) = (L/Z(L))^i$ for all $i$. If $(L/Z(L))^n = 0$, then $L^n \subseteq Z(L)$, and $L^{n+1} = [L, L^n] \subseteq [L, Z(L)] = 0$.
:::

For the Heisenberg algebra $\mathfrak{n}_3$, the center is $k E_{13}$ and the quotient $\mathfrak{n}_3/kE_{13}$ is abelian of dimension $2$. Part 1 fails for solvable algebras: in the algebra with $[x, y] = y$, an element $ax + by$ commutes with $x$ only if $b = 0$ and with $y$ only if $a = 0$, so the center is $0$.

In a nilpotent $L$, each $\operatorname{ad} x$ is a nilpotent operator on $L$, since $(\operatorname{ad} x)^n y \in L^n$. This property of single elements gets a name.

::: definition def:nsol-ad-nilpotent (Ad-nilpotent element)
An element $x$ of a Lie algebra $L$ is an **ad-nilpotent element** when $\operatorname{ad} x \colon L \to L$ is a nilpotent operator (A2, @def:minp-nilpotent).
:::

In $\mathfrak{b}_2$ the element $E_{12}$ is ad-nilpotent, since $\operatorname{ad} E_{12}$ maps $E_{11}$ and $E_{22}$ to multiples of $E_{12}$ and $E_{12}$ to $0$. The element $E_{11}$ is not, since $\operatorname{ad} E_{11}$ fixes $E_{12}$. For matrices, nilpotent implies ad-nilpotent.

::: lemma lem:nsol-ad-of-nilpotent (The adjoint of a nilpotent matrix)
Let $x \in \mathfrak{gl}(V)$ be a nilpotent operator with $x^n = 0$. Then $(\operatorname{ad} x)^{2n - 1} = 0$ on $\mathfrak{gl}(V)$. So $x$ is an ad-nilpotent element of $\mathfrak{gl}(V)$, and of every subalgebra of $\mathfrak{gl}(V)$ that contains it.
:::

::: proof
Let $\lambda$ and $\rho$ be the maps $\lambda(y) = xy$ and $\rho(y) = yx$ on $\mathfrak{gl}(V)$. They commute, since $x(yx) = (xy)x$, and $\operatorname{ad} x = \lambda - \rho$. Also $\lambda^n(y) = x^n y = 0$ and $\rho^n(y) = y x^n = 0$. Since $\lambda$ and $\rho$ commute, the binomial expansion holds:

$$
(\operatorname{ad} x)^{2n-1} = \sum_{i=0}^{2n-1} \binom{2n-1}{i} (-1)^{2n-1-i} \lambda^i \rho^{2n-1-i}.
$$

In each term $i \ge n$ or $2n - 1 - i \ge n$, so each term is $0$. A subalgebra $K$ that contains $x$ is stable under $\operatorname{ad} x$, and $\operatorname{ad}_K x$ is the restriction.
:::

::: example ex:nsol-ad-e12 (The bound $2n - 1$ is reached)
Take $x = E_{12}$ in $\mathfrak{gl}_2$, so that $x^2 = 0$ and $n = 2$. Apply $\operatorname{ad} x$ to $E_{21}$ three times:

$$
E_{21} \mapsto [E_{12}, E_{21}] = E_{11} - E_{22} \mapsto [E_{12}, E_{11} - E_{22}] = -2E_{12} \mapsto [E_{12}, -2E_{12}] = 0.
$$

So $(\operatorname{ad} x)^2 \ne 0$ when the characteristic is not $2$, and $(\operatorname{ad} x)^3 = 0$, as the lemma says with $2n - 1 = 3$.
:::

The converse of the lemma fails. The identity $I$ of $\mathfrak{gl}(V)$ has $\operatorname{ad} I = 0$, but $I$ is not nilpotent for $V \ne 0$.

::: check chk:nsol-nilpotent
1. Find the lower central series of the algebra with basis $x, y$ and $[x, y] = y$. Is it nilpotent?
2. Is $E_{11} - E_{22}$ an ad-nilpotent element of $\mathfrak{b}_2$?
3. Give an element of $\mathfrak{gl}_2$ that is ad-nilpotent but not nilpotent.
:::
