---
title: The theorem of Riemann and Roch
---

## The theorem

The degree tells us $\chi(\mathcal{E})$. Duality tells us what the unwanted term $h^1(\mathcal{E})$ is. Together they give the theorem. Recall that each nonempty projective scheme has a [[dualizing-sheaf|dualizing sheaf]] $\omega^\circ$ (@def:sdua-dualizing) and that $p_a = 1 - \chi(\mathcal{O}_C)$ is the arithmetic genus (@def:sfin-arithmetic-genus). We first note what embedded points do.

::: lemma lem:rrcv-cm (Embedded points) {lean="none: the statement is left to a later pass, with the results on curves that use it"}
A curve $C$ has no embedded points if and only if it is Cohen-Macaulay. In particular a reduced curve is Cohen-Macaulay.
:::

::: proof
If $C$ is Cohen-Macaulay, it has no embedded points by part 2 of @prop:sdua-cm-rules. Now assume that $C$ has none, and let $P$ be a closed point. All associated primes of $B = \mathcal{O}_{C, P}$ are minimal. The maximal ideal $\mathfrak{n}$ is not minimal, because all components of $C$ have dimension $1$. By prime avoidance (@prop:kpit-avoidance) $\mathfrak{n}$ has an element outside of the associated primes, which is a nonzerodivisor (@thm:pdec-zero-divisors). So $B$ has depth $1 = \dim B$. Part 5 of @prop:sdua-cm-rules gives the rest. A reduced ring has no embedded primes.
:::

The next statement is the **Riemann-Roch theorem for sheaves** on a curve.

::: theorem thm:rrcv-riemann-roch (Riemann-Roch for sheaves) {lean="none: the statement uses the dualizing sheaf of a curve, which Mathlib does not have"}
Let $C$ be a curve over a field $k$ with the dualizing sheaf $\omega^\circ$. Let $\mathcal{E}$ be a locally free sheaf of rank $r$ and $\mathcal{L}$ an invertible sheaf on $C$.

1. We have
$$ h^0(\mathcal{E}) - \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ) = \deg\mathcal{E} + r(1 - p_a) . $$ {#eq:rrcv-riemann-roch}

2. If $\omega^\circ$ is invertible, then $\deg\omega^\circ = 2p_a - 2$ and
$$ h^0(\mathcal{L}) - h^0(\omega^\circ \otimes \mathcal{L}^\vee) = \deg\mathcal{L} + 1 - p_a . $$ {#eq:rrcv-riemann-roch-line}

3. If $C$ has no embedded points, then $h^1(\mathcal{E}^\vee \otimes \omega^\circ) = h^0(\mathcal{E})$, and $\chi(\omega^\circ) = -\chi(\mathcal{O}_C)$.
:::

::: proof

1. The definition of $\omega^\circ$ gives $h^1(\mathcal{E}) = \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ)$. Put this into @eq:rrcv-euler.
2. Here $\operatorname{Hom}(\mathcal{L}, \omega^\circ) = H^0(\omega^\circ \otimes \mathcal{L}^\vee)$, so the formula is part 1. For $\mathcal{L} = \mathcal{O}_C$ and for $\mathcal{L} = \omega^\circ$ it says
$$ h^0(\mathcal{O}_C) - h^0(\omega^\circ) = 1 - p_a , \qquad h^0(\omega^\circ) - h^0(\mathcal{O}_C) = \deg\omega^\circ + 1 - p_a . $$
   The sum of the two equations is $0 = \deg\omega^\circ + 2 - 2p_a$.
3. By @lem:rrcv-cm and @thm:sdua-duality duality holds in all degrees. So $H^1(\mathcal{E}^\vee \otimes \omega^\circ) \cong \operatorname{Ext}^1(\mathcal{E}, \omega^\circ)$ is dual to $H^0(\mathcal{E})$. For $\mathcal{E} = \mathcal{O}_C$ this gives $\chi(\omega^\circ) = h^1(\mathcal{O}_C) - h^0(\mathcal{O}_C)$.
:::

Part 1 holds also with embedded points, but part 3 does not. Let $X \subset \mathbb{P}^2_k$ have the ideal $(x_0^2, x_0x_1)$. This is the line $L$ with an embedded point $P$. The sequence $0 \to \kappa(P) \to \mathcal{O}_X \to \mathcal{O}_L \to 0$ gives $\chi(\mathcal{O}_X) = 2$. For each coherent $\mathcal{F}$ on $X$ the map $H^1(\mathcal{F}) \to H^1(\mathcal{F}|_L)$ is bijective, because its kernel sheaf is supported at $P$. So $\omega^\circ_X$ is $\omega_L \cong \mathcal{O}_L(-2)$, and $\chi(\omega^\circ_X) = -1$.

## The Gorenstein case

We call a curve *Gorenstein* if $\omega^\circ$ is invertible. Smooth curves are Gorenstein, with $\omega^\circ = \Omega_C$ (@cor:sdua-smooth). So are all plane curves and all complete intersections, by @eq:sdua-hypersurface and @eq:sdua-complete-intersection.

::: corollary cor:rrcv-vanishing (Large degree) {lean="none: the statement uses the dualizing sheaf of a curve, which Mathlib does not have"}
Let $C$ be an integral Gorenstein curve over a field $k$, and let $\mathcal{L}$ be invertible.

1. If $\deg\mathcal{L} > 2p_a - 2$, then $H^1(C, \mathcal{L}) = 0$ and $h^0(\mathcal{L}) = \deg\mathcal{L} + 1 - p_a$.
2. If $\deg\mathcal{L} = 2p_a - 2$, then $H^1(C, \mathcal{L}) \neq 0$ if and only if $\mathcal{L} \cong \omega^\circ$.
:::

::: proof
We have $h^1(\mathcal{L}) = h^0(\omega^\circ \otimes \mathcal{L}^\vee)$, and this sheaf has the degree $2p_a - 2 - \deg\mathcal{L}$. Now use @cor:rrcv-sections.
:::

Let $C$ be smooth and geometrically connected. Then $H^0(C, \mathcal{O}_C) = k$ (@prop:vlc-constants), and $p_a = h^1(\mathcal{O}_C) = h^0(\Omega_C)$. This number is the *genus* $g$ of $C$. A divisor $K$ with $\mathcal{O}_C(K) \cong \Omega_C$ is a *canonical divisor*. We write $h^i(D)$ for $h^i(\mathcal{O}_C(D))$ and $D \sim E$ for $\mathcal{O}_C(D) \cong \mathcal{O}_C(E)$. The theorem takes the form
$$ h^0(D) - h^0(K - D) = \deg D + 1 - g , \qquad \deg K = 2g - 2 . $$ {#eq:rrcv-divisor-form}

::: example ex:rrcv-genus-two (The opening curve)
On $y^2 = x^5 + 1$ the form $dx/y$ has only one zero, a double zero at $P$. So $K = 2P$, and $g = 2$. The theorem says $h^0(nP) - h^0((2 - n)P) = n - 1$. The second term is $2, 1, 1$ for $n = 0, 1, 2$ and $0$ for $n \geq 3$. This is the table in Section 6.1. On $y^2 = x^5$ the dualizing sheaf is again $\mathcal{O}_C(2P)$, by @eq:sdua-hypersurface on the chart $U$ and by degree. The numbers agree because $p_a$ agrees.
:::

## The proof in G7

Let $k$ be algebraically closed and $C$ integral and smooth, with the function field $K(C)$. G7 proves @eq:rrcv-divisor-form with [[repartition|repartitions]] and without sheaves (@thm:cdiv-riemann-roch). The two proofs meet in the space $\mathcal{R}/(\mathcal{R}(D) + K(C))$ of @def:cdiv-repartition. The class of a repartition in $\mathcal{R}/\mathcal{R}(D)$ is a family of principal parts for $\mathcal{O}_C(D)$. So @prop:sdua-repartitions says
$$ \mathcal{R}/(\mathcal{R}(D) + K(C)) \cong H^1(C, \mathcal{O}_C(D)) . $$ {#eq:rrcv-repartitions}
The dictionary is as follows.

- The index of speciality $i(D)$ of @def:cdiv-index is $h^1(D)$, by @prop:cdiv-index. In particular the genus of G7 is $h^1(\mathcal{O}_C)$.
- In G7 the linear forms on $\mathcal{R}$ that vanish on $\mathcal{R}(D) + K(C)$ take the place of the differentials. They are the dual space of $H^1(D)$. By @thm:sdua-residues they are the maps $(r_P)_P \mapsto \sum_P \operatorname{Res}_P(r_P\omega)$ for a unique $\omega \in H^0(\Omega_C(-D))$.

G7 proves the last statement in characteristic $0$ (@prop:cdiv-canonical). Now it holds in every characteristic. The proof in this section does not use the theorem of G7. Chapters 1 to 5 mention it only for comparison.

::: check chk:rrcv-riemann-roch

1. Let $C$ be a smooth curve of genus $g$ and $D$ a divisor of degree $g - 1$. What does the theorem say about $h^0(D)$ and $h^0(K - D)$?
2. A plane curve of degree $4$ has $\omega^\circ \cong \mathcal{O}_C(1)$. Check $\deg\omega^\circ = 2p_a - 2$.
3. Let $\mathcal{E}$ be locally free of rank $2$ on a smooth curve of genus $g$, with $H^1(\mathcal{E}) = 0$ and $H^0(\mathcal{E}) = 0$. Find $\deg\mathcal{E}$.
:::
