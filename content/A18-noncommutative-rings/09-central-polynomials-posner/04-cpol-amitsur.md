---
title: The radical of a polynomial ring
---

Rowen's theorem in @sec:cpol-rowen needs many primitive quotients. We get them from $R[t]$: if $R$ has no nonzero nil ideal, then $R[t]$ is semiprimitive.

## The statement

In this section $R$ is a $k$-algebra with $1$, and $S = R[t]$ is the polynomial ring in one variable $t$ that commutes with $R$. Its elements are the sums $\sum_i a_i t^i$ with $a_i \in R$ and finitely many $a_i \neq 0$. We regard $R$ as a subring of $S$. The radical $J(S)$ is a two-sided ideal of $S$ (A6, @thm:jrad-characterizations). Since $k \cdot 1$ lies in the center of $S$, it is also a $k$-subspace.

::: theorem thm:cpol-amitsur (Amitsur's theorem on $R[t]$) {lean="none: Mathlib has Ring.jacobson_polynomial_eq_bot_of_jacobson_eq_bot for commutative rings only"}
Let $k$ be a field, $R$ a $k$-algebra with $1$, $S = R[t]$, and $N = J(S) \cap R$.

1. $N$ is a nil ideal of $R$, and $J(S) = N[t]$, the set of polynomials with all coefficients in $N$.
2. If $R$ has no nil ideal other than $0$, then $S$ is semiprimitive: $J(S) = 0$.
:::

We write $N$ for this nil ideal in the rest of the chapter. Smoktunowicz reports that Amitsur proved in 1956 [@amitsur1956b] that $J(R[x]) = I[x]$ for a nil ideal $I$ of $R$ [@smoktunowicz2017, Section 1]. We give a complete proof, and @fig:cpol-amitsur shows its plan.

::: figure fig:cpol-amitsur {fig=a18-cpol-amitsur width=0.9}
The plan of the proof. An element $f = a_0 + a_1 t + a_2 t^2$ of $J(S)$ is moved by the substitutions $t \mapsto c t$, which multiply the part $a_i t^i$ by $c^i$. Enough of them separate the three parts. The substitution $t \mapsto t + 1$ then moves $a_i t^i$ to $a_i (t + 1)^i$, whose part of degree $0$ is $a_i$.
:::

## Homogeneous parts

::: lemma lem:cpol-graded (The radical of $T[t]$ is graded) {lean="none: Mathlib has Polynomial.aeval but not this lemma"}
Let $K$ be a field, $T$ a $K$-algebra with $1$, and $f = \sum_{i=0}^{d} b_i t^i \in J(T[t])$ with $b_i \in T$. If $K$ has at least $d + 2$ elements, then $b_i \in J(T[t])$ for $i = 0, \dots, d$.
:::

::: proof
*Substitutions.* The variable $t$ commutes with $T$. So for $u \in T[t]$ there is exactly one homomorphism of $T$-algebras $T[t] \to T[t]$ that sends $t$ to $u$. For $c \in K$ with $c \neq 0$, let $\theta_c$ send $t$ to $ct$. Then $\theta_c \theta_{c^{-1}}$ and $\theta_{c^{-1}} \theta_c$ fix $t$, so they are the identity, and $\theta_c$ is an automorphism. In the same way, $\tau$ with $\tau(t) = t + 1$ is an automorphism with the inverse $t \mapsto t - 1$. A ring automorphism maps the radical onto itself, because condition 4 of A6, @thm:jrad-characterizations, uses only the ring operations.

*The parts $b_i t^i$.* The field $K$ has $d + 1$ distinct nonzero elements $c_0, \dots, c_d$. We have $\theta_{c_j}(f) = \sum_i c_j^i b_i t^i \in J(T[t])$. Let $V$ be the matrix with the entries $V_{ji} = c_j^i$, for $0 \leq i, j \leq d$. If $V \beta = 0$ for a column $\beta \in K^{d+1}$, then the polynomial $\sum_i \beta_i z^i$ of degree at most $d$ has the $d + 1$ roots $c_0, \dots, c_d$. So $\beta = 0$ (A4, @thm:pring-roots). Hence $V$ is invertible; let $W = V^{-1}$. Then
$$ \sum_{j} W_{ij} \, \theta_{c_j}(f) = \sum_{l} \Bigl( \sum_j W_{ij} V_{jl} \Bigr) b_l t^l = b_i t^i . $$
The left side lies in $J(T[t])$, since the radical is a $K$-subspace. So $b_i t^i \in J(T[t])$ for each $i$.

*The coefficients.* Fix $i$. Then $\tau(b_i t^i) = b_i (t + 1)^i = \sum_{j=0}^{i} \binom{i}{j} b_i t^j$ lies in $J(T[t])$, and its degree is at most $d$. Apply the previous step to this element. Its part of degree $0$ is $b_i$, so $b_i \in J(T[t])$.
:::

For an infinite field $K$ the lemma says that $J(T[t])$ is spanned by its elements of the form $b t^i$. Bergman proves a stronger fact without the field: for every ring graded by $\mathbb{Z}$, the radical is a homogeneous ideal [@bergman1975, Corollary 2]. His note also derives $J(R[t]) = I[t]$ with $I$ a nil ideal [@bergman1975, Corollary 3]. It is an unpublished draft of 1975.

## Small fields

If $k$ is finite, @lem:cpol-graded needs a larger field. Let $K \supseteq k$ be a field with $\dim_k K$ finite. For a $k$-algebra $T$ with $1$, put $T_K = T \otimes_k K$. It is a $K$-algebra, and $T \to T_K$, $a \mapsto a \otimes 1$, is one to one (A6, @thm:tnsm-free). We regard $T$ as a subring of $T_K$.

::: lemma lem:cpol-extension (The radical and a finite extension) {lean="none: Mathlib has Algebra.TensorProduct but not this lemma"}
Let $k$ be a field, $K \supseteq k$ a field with $\dim_k K$ finite, and $T$ a $k$-algebra with $1$. Then $J(T_K) \cap T = J(T)$.
:::

::: proof
Let $e_1 = 1, e_2, \dots, e_D$ be a basis of $K$ over $k$. Every element of $T_K$ is $\sum_i w_i \otimes e_i$ with unique $w_i \in T$ (A6, @thm:tnsm-free). The elements $1 \otimes \alpha$ with $\alpha \in K$ are central in $T_K$.

*$J(T) \subseteq J(T_K)$.* Let $M$ be a simple left $T_K$-module and $m \in M$ with $m \neq 0$. Then $M = T_K m = \sum_i T (1 \otimes e_i) m$, so $M$ is a finitely generated $T$-module. Let $J(T) M$ be the set of sums $\sum_j y_j m_j$ with $y_j \in J(T)$ and $m_j \in M$. For $s \in T$ and $\alpha \in K$ we have $(s \otimes \alpha) \, y_j m_j = (s y_j) \bigl( (1 \otimes \alpha) m_j \bigr)$, and $s y_j \in J(T)$. So $J(T) M$ is a $T_K$-submodule of $M$, and it is $0$ or $M$. If it were $M$, then $M = 0$ by A6, @thm:jrad-nakayama, part 1. So $J(T) M = 0$. This holds for every simple $M$, so $J(T) \subseteq J(T_K)$ by condition 2 of A6, @thm:jrad-characterizations.

*$J(T_K) \cap T \subseteq J(T)$.* Let $x \in T$ with $x \in J(T_K)$, and let $r \in T$. By condition 4 of A6, @thm:jrad-characterizations, there is $w \in T_K$ with $w (1 - rx) = 1$. Let $\pi : T_K \to T$ send $\sum_i w_i \otimes e_i$ to $w_1$. For $s \in T$ we have $\bigl( \sum_i w_i \otimes e_i \bigr) s = \sum_i w_i s \otimes e_i$, so $\pi(ws) = \pi(w) s$. Hence $\pi(w) (1 - rx) = \pi(1) = 1$. So $1 - rx$ has a left inverse in $T$ for every $r$, and $x \in J(T)$ by condition 3 of the same theorem.
:::

## The proof of the theorem

::: proof
*The field.* Let $f = \sum_{i=0}^{d} a_i t^i \in J(S)$. We need a field $K \supseteq k$ with at least $d + 2$ elements and $\dim_k K$ finite. If $k$ has at least $d + 2$ elements, take $K = k$. Let $k$ be finite. There are only finitely many polynomials in $k[z]$ of degree less than $d + 2$. There are infinitely many monic irreducible polynomials in $k[z]$. If $h_1, \dots, h_r$ were all of them, an irreducible factor of $h_1 \cdots h_r + 1$ would be another one (A4, @prop:noeth-factorization-exists). So there is an irreducible $h$ with $\deg h \geq d + 2$. Then $K = k[z]/(h)$ is a field (A4, @prop:rquo-irreducible-maximal), and $\dim_k K = \deg h$. It has at least $2^{d+2} > d + 2$ elements.

*$J(S) \subseteq N[t]$.* Put $R_K = R \otimes_k K$. Every element of $S_K = S \otimes_k K$ is a sum $\sum_i b_i t^i$ with unique $b_i \in R_K$, since $S$ is the direct sum of the spaces $R t^i$ (A6, @prop:tnsm-direct-sums). Also $t$ commutes with $R_K$. So $S_K = R_K[t]$. By @lem:cpol-extension with $T = S$, we have $f \in J(S_K)$. By @lem:cpol-graded with $T = R_K$, each $a_i \in J(S_K)$. So $a_i \in J(S_K) \cap S = J(S)$, again by @lem:cpol-extension. Thus $a_i \in J(S) \cap R = N$.

*$N[t] \subseteq J(S)$.* For $a \in N$ we have $a t^i \in J(S)$, since $J(S)$ is an ideal of $S$. Sums of such elements lie in $J(S)$. So $J(S) = N[t]$. For $r \in R$ and $a \in N$, the products $ra$ and $ar$ lie in $J(S) \cap R$. So $N$ is an ideal of $R$.

*$N$ is nil.* Let $a \in N$. Then $a t \in J(S)$, so $u = 1 - a t$ is a unit of $S$ by condition 4 of A6, @thm:jrad-characterizations. Let $R[[t]]$ be the ring of formal power series $\sum_{i \geq 0} r_i t^i$ with $r_i \in R$ and the same rule of multiplication. It contains $S$. In $R[[t]]$, the element $v = \sum_{i \geq 0} a^i t^i$ satisfies $u v = v u = 1$, since $a$ commutes with $t$. A two-sided inverse is unique. So $v = u^{-1} \in S$ is a polynomial, and $a^i = 0$ for $i$ large.

Part 2 follows: if $R$ has no nonzero nil ideal, then $N = 0$ and $J(S) = N[t] = 0$.
:::

::: example ex:cpol-dual-numbers (Dual numbers)
Let $R = k[\varepsilon]$ with $\varepsilon^2 = 0$. The ideal $k \varepsilon$ is nil. The ideal $\varepsilon k[t]$ of $S$ has square $0$, so it lies in $J(S)$ (A6, @prop:jrad-nil-in-radical). So $k \varepsilon \subseteq N$. The element $1$ is not nilpotent, and the only ideals of $R$ are $0$, $k \varepsilon$ and $R$. Hence $N = k \varepsilon$ and $J(S) = \varepsilon k[t]$.
:::

The radical of $R$ itself can be larger than $N$. For the ring $k[[x]]$ of power series, $J(k[[x]]) = x k[[x]]$, but $J(k[[x]][t]) = 0$ (@exr:cpol-power-series). Amitsur's other theorem on the radical, @thm:prmt-amitsur-nil, makes $J(R)$ nil under a condition on the size of $k$. Here no condition is needed, but we learn about $J(R[t])$ instead of $J(R)$.

::: check chk:cpol-amitsur

1. Let $R = k$. Use @thm:cpol-amitsur to find $J(k[t])$.
2. Let $k = \mathbb{F}_2$ and $f = a_0 + a_1 t + a_2 t^2$. Why can @lem:cpol-graded not be used over $k$ itself?
3. Let $a \in R$ with $a^3 = 0$. Put $v = 1 + a t + a^2 t^2$ and check that $(1 - a t) v = 1$.
:::
