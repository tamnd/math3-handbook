---
title: Regular local rings of dimension 2
---

## Every curve has a local equation

So far we worked with effective Cartier divisors. Is every curve on a surface such a divisor? It is, if each prime ideal of height $1$ in a local ring $\mathcal{O}_{X, P}$ is principal. For a Noetherian domain this is the same as unique factorization (@prop:kpit-ufd).

::: theorem thm:rrsf-factorial (Regular rings of dimension 2 are factorial) {lean="none: Mathlib has no such theorem for regular local rings"}
Let $(A, \mathfrak{m}, \kappa)$ be a Noetherian regular local ring of dimension at most $2$. Then $A$ is a unique factorization domain.
:::

::: proof
The ring $A$ is a domain (@thm:rlr-domain). In dimension $0$ it is a field, and in dimension $1$ a discrete valuation ring (@prop:rlr-dimension-one). Let the dimension be $2$ and $\mathfrak{m} = (u, v)$. Let $\mathfrak{p}$ be a prime of height $1$. By @prop:kpit-ufd it is enough to show that $\mathfrak{p}$ is principal.

*A vanishing Tor.* The sequence $u, v$ is regular, because $A$ and $A/(u)$ are domains (@prop:rlr-quotient). So the Koszul complex
$$ 0 \to A \xrightarrow{\ (-v, u)\ } A^2 \xrightarrow{\ (u, v)\ } A \to \kappa \to 0 $$
is exact (@thm:exto-koszul-regular). We tensor it with $B = A/\mathfrak{p}$ and get
$$ \operatorname{Tor}_2^A(\kappa, B) = \{\, b \in B : ub = vb = 0 \,\} . $$
The ring $B$ is a domain and not a field, since $\mathfrak{p} \neq \mathfrak{m}$. So $u$ or $v$ is not $0$ in $B$, and this group is $0$. From $0 \to \mathfrak{p} \to A \to B \to 0$ we get the exact sequence $\operatorname{Tor}_2^A(\kappa, B) \to \operatorname{Tor}_1^A(\kappa, \mathfrak{p}) \to \operatorname{Tor}_1^A(\kappa, A) = 0$. So $\operatorname{Tor}_1^A(\kappa, \mathfrak{p}) = 0$.

*The ideal is free.* Let $n = \dim_\kappa \mathfrak{p}/\mathfrak{m}\mathfrak{p}$. By Nakayama's lemma (@thm:jrad-nakayama) there is an exact sequence $0 \to N \to A^n \to \mathfrak{p} \to 0$ in which $\kappa^n \to \mathfrak{p}/\mathfrak{m}\mathfrak{p}$ is bijective. The group $\operatorname{Tor}_1^A(\kappa, \mathfrak{p}) = 0$ maps onto the kernel of $N/\mathfrak{m}N \to \kappa^n$, and the image of this map is $0$. So $N/\mathfrak{m}N = 0$, and $N = 0$ by Nakayama's lemma. Hence $\mathfrak{p} \cong A^n$. Over the fraction field of $A$ the ideal $\mathfrak{p} \neq 0$ has rank $1$, so $n = 1$ and $\mathfrak{p}$ is principal.
:::

A regular local ring of any dimension is factorial [@stacksproject2026, Tag 0AG0]. We need only the case above.

::: corollary cor:rrsf-divisors (Weil divisors and Cartier divisors) {lean="none: Mathlib has no divisors on schemes"}
Let $X$ be a surface.

1. Each curve on $X$ is an effective Cartier divisor. Each effective divisor is $\sum_i n_iC_i$ with curves $C_i$ and integers $n_i \geq 1$, in only one way. The map $\operatorname{Pic} X \to \operatorname{Cl} X$ is an isomorphism.
2. Let $x \in X$ be a closed point and $U = X \setminus \{x\}$. Then the restriction $\operatorname{Pic} X \to \operatorname{Pic} U$ is an isomorphism.
3. If $C$ is a curve on $X$ and $D$ an effective divisor that does not contain $C$, then $C \cdot D \geq 0$. In particular $C^2 \geq 0$ if $C \sim D$ for such a $D$.
:::

::: proof
The local rings of $X$ are regular of dimension at most $2$, so $X$ is locally factorial. Now part 1 is @thm:lbd-factorial, and part 2 follows from it and @prop:lbd-open. Part 3 is @prop:rrsf-local.
:::

So on a surface we can speak of a curve and of its class, and we use the words "divisor" and "Weil divisor" for the same thing. In particular each divisor is a difference of two effective divisors, and to know all numbers $D \cdot D'$ it is enough to know $D \cdot C$ for all curves $C$.

::: example ex:rrsf-cone (Half a point)
The hypothesis is needed. Let $Q \subset \mathbb{P}^3_k$ be the cone $uv = w^2$ and $L$ the line $u = w = 0$ on it. At the vertex the local ring is normal of dimension $2$, but its maximal ideal needs the three generators $u, v, w$. The prime ideal $(u, w)$ of $L$ is not principal: $\operatorname{div} u = 2L$ (@prop:lbd-cone).

A plane section $H$ has the degree $2$, so $H$ and another plane section $H'$ meet in $2$ points. By @ex:lbd-projective-cone $H \sim 2L$. An additive pairing on all Weil divisors would give $4L^2 = 2$, so $L^2 = \frac{1}{2}$. Two different lines on the cone meet only in the vertex, and there they would meet in half a point. No Euler characteristic has this value.
:::

::: check chk:rrsf-factorial

1. Let $A = k[x, y]_{(x, y)}$ and let $\mathfrak{p}$ be the prime ideal of the curve $t \mapsto (t^2, t^3)$. Give a generator of $\mathfrak{p}$.
2. At which step does the proof fail for the vertex of the cone $uv = w^2$?
3. Let $C$ and $D$ be two curves on a surface with $C \cdot D < 0$. What follows?
:::
