---
title: The first Chern class
---

## The divisor of a section

Let $\mathcal{L}$ be an invertible sheaf on a variety $V$. A *rational section* of $\mathcal{L}$ is a nonzero element $s$ of the stalk of $\mathcal{L}$ at the generic point. Let $T \subset V$ have codimension $1$, and let $e$ be a generator of $\mathcal{L}$ near the generic point of $T$. Then $s = ge$ with $g \in K(V)^\times$. We put $\operatorname{ord}_T(s) = \operatorname{ord}_T(g)$. This does not depend on $e$. The divisor $\operatorname{div}(s) = \sum_T\operatorname{ord}_T(s)[T]$ is a finite sum, because finitely many open sets with a generator cover $V$. For another rational section $rs$ with $r \in K(V)^\times$ we have $\operatorname{div}(rs) = \operatorname{div}(s) + \operatorname{div}_V(r)$. So the class of $\operatorname{div}(s)$ depends only on $\mathcal{L}$.

::: definition def:chgr-first-chern (First Chern class of a line bundle) {lean="none: left to a later pass"}
Let $\mathcal{L}$ be an invertible sheaf on $X$. For a subvariety $V$ of dimension $k$ let $c_1(\mathcal{L}) \cap [V] \in A_{k-1}(X)$ be the class of $\operatorname{div}(s)$ for a rational section $s$ of $\mathcal{L}|_V$. This gives a homomorphism $c_1(\mathcal{L}) \cap {\cdot} : Z_k(X) \to A_{k-1}(X)$, the *first Chern class* of $\mathcal{L}$.
:::

::: proposition prop:chgr-chern-rules (Rules for the first Chern class) {lean="none: left to a later pass"}
Let $\mathcal{L}$ and $\mathcal{M}$ be invertible sheaves on $X$ and $f : X' \to X$ a morphism.

1. $c_1(\mathcal{L} \otimes \mathcal{M}) \cap \alpha = c_1(\mathcal{L}) \cap \alpha + c_1(\mathcal{M}) \cap \alpha$, and $c_1(\mathcal{O}_X) \cap \alpha = 0$.
2. If $f$ is proper and $\alpha \in Z_k(X')$, then $f_\ast(c_1(f^\ast\mathcal{L}) \cap \alpha) = c_1(\mathcal{L}) \cap f_\ast\alpha$. If $X'$ and $X$ are varieties of the same dimension, $f$ is surjective and $s$ is a rational section of $\mathcal{L}$, then even $f_\ast\operatorname{div}(f^\ast s) = [K(X') : K(X)]\operatorname{div}(s)$ as cycles.
3. If $f$ is flat of relative dimension $n$ and $\alpha \in Z_k(X)$, then $f^\ast(c_1(\mathcal{L}) \cap \alpha) = c_1(f^\ast\mathcal{L}) \cap f^\ast\alpha$.
4. Let $D$ be an [[effective-cartier-divisor|effective Cartier divisor]] on $X$, and let all components of $X$ have dimension $k$. Then all components of $D$ have dimension $k - 1$, and $c_1(\mathcal{O}_X(D)) \cap [X] = [D]$.
:::

::: proof

1. If $s$ and $s'$ are rational sections of $\mathcal{L}|_V$ and $\mathcal{M}|_V$, then $\operatorname{div}(s \otimes s') = \operatorname{div}(s) + \operatorname{div}(s')$. For $\mathcal{O}_X$ take the section $1$.

2. The claim about cycles is local on $X$. On an open set $U$ where $\mathcal{L}$ has a generator $e$ write $s = ge$. Then @eq:chgr-norm for $f^{-1}(U) \to U$ and $N(f^\ast g) = g^d$ give it. For the first claim let $\alpha = [V]$. We may replace $X'$ by $V$ and $X$ by $Y = f(V)$. If $\dim Y = k$, we use the claim about cycles. If $\dim Y < k$, then $f_\ast\alpha = 0$. A subvariety of $V$ of dimension $k - 1$ has an image of dimension $k - 1$ only if $\dim Y = k - 1$ and the image is $Y$. In this case let $s$ be a rational section of $\mathcal{L}|_Y$. It is a generator at the generic point of $Y$. So $f^\ast s$ is a generator at the generic point of each $T$ with $f(T) = Y$, and $\operatorname{div}(f^\ast s)$ contains no such $T$. So $f_\ast\operatorname{div}(f^\ast s) = 0$.

3. Let $\alpha = [V]$ and $[f^{-1}(V)] = \sum_i m_i[X_i]$. For a rational section $s$ of $\mathcal{L}|_V$ let $s_i$ be its pull-back to $X_i$. By @eq:chgr-pull-div on open sets with a generator, $f^\ast\operatorname{div}(s) = \sum_i m_i\operatorname{div}(s_i)$.

4. Let $a = 0$ be the local equation of $D$ in $B = \mathcal{O}_{X,T}$, where $T$ is a component of $D$. Since $a$ is not a zero divisor, it lies in no minimal prime, and $\dim B = 1$ by @thm:kpit-principal. So $\dim T = k - 1$. Let $[X] = \sum_i m_i[X_i]$. The canonical section of $\mathcal{O}_X(D)$ is $a$ times a generator. It is not $0$ on any $X_i$. For $M = B$ @lem:chgr-length gives $\ell(B/aB) = \sum_i m_i\operatorname{ord}_T(a|_{X_i})$. The left side is the coefficient of $[T]$ in $[D]$.
:::

For $X = \mathbb{P}^n$ and $k \geq 1$ we get $c_1(\mathcal{O}(1)) \cap [L_k] = [L_{k-1}]$. The form $x_k$ is a section of $\mathcal{O}(1)$ on $L_k$, and its zeros are $L_{k-1}$.

::: example ex:chgr-conic-itself (A conic with itself)
Let $C \subset \mathbb{P}^2$ be the conic $xz = y^2$ over $\mathbb{Q}$. The ideal sheaf of $C$ is $\mathcal{O}(-2)$, so $\mathcal{O}(C) = \mathcal{O}(2)$. The product of $C$ with $C$ from Section 12.1 is $c_1(\mathcal{O}(2)) \cap [C]$. The form $x^2 - z^2$ is a section of $\mathcal{O}(2)$. At the point $(s^2 : st : t^2)$ it is $s^4 - t^4 = (s - t)(s + t)(s^2 + t^2)$. So the class is represented by $(1 : 1 : 1)$, $(1 : -1 : 1)$ and one point with the residue field $\mathbb{Q}(i)$. The degree is $1 + 1 + 2 = 4$. The form $z^2$ gives $4[(1 : 0 : 0)]$, the same class.
:::

## Two divisors

Let $D$ be a [[cartier-divisor|Cartier divisor]] on a variety $W$, with the local equations $f_i$. Its cycle is $[D] = \sum_V\operatorname{ord}_V(D)[V]$ with $\operatorname{ord}_V(D) = \operatorname{ord}_V(f_i)$. The sheaf $\mathcal{O}_W(D)$ has the generators $f_i^{-1}$, so the function $1$ is a rational section of it with the divisor $[D]$. For a cycle $\alpha$ on $W$ we write $D \cdot \alpha = c_1(\mathcal{O}_W(D)) \cap \alpha$. This is additive in $D$.

An effective divisor gives more: a class on $D$ and not only on $W$. We need this in the proof below.

::: definition def:chgr-divisor-product (Product with an effective divisor) {lean="none: left to a later pass"}
Let $D$ be an effective Cartier divisor on a scheme $X$. For a subvariety $V$ of $X$ of dimension $k$ we define $D \cdot [V]$ in $A_{k-1}(D \cap V)$.

- If $V \not\subseteq D$, it is the class of the cycle $[D \cap V]$. Here $D \cap V$ is an effective Cartier divisor on $V$.
- If $V \subseteq D$, then $D \cap V = V$, and it is $c_1(\mathcal{O}_X(D)|_V) \cap [V]$.

Let $S \subseteq X$ be closed and $\alpha = \sum_i n_i[V_i]$ a $k$-cycle with $V_i \subseteq S$ for all $i$. Then $D \cdot \alpha = \sum_i n_i\,D \cdot [V_i]$ in $A_{k-1}(D \cap S)$. For $S = X$ this is a homomorphism $Z_k(X) \to A_{k-1}(D)$.
:::

The set $D \cap S$ may have any structure of a closed subscheme, since the Chow groups do not depend on it. The next lemma shows that the old $D \cdot \alpha$ is the image of the new one. So we use one symbol and name the group.

::: lemma lem:chgr-divisor-product (Rules for the product) {lean="none: left to a later pass"}
Let $D$, $S$ and $\alpha$ be as in the definition.

1. The image of $D \cdot \alpha$ in $A_{k-1}(S)$ is $c_1(\mathcal{O}_X(D)|_S) \cap \alpha$.
2. If $D_1$ and $D_2$ are effective Cartier divisors on $X$, then $(D_1 + D_2) \cdot \alpha = D_1 \cdot \alpha + D_2 \cdot \alpha$ in $A_{k-1}((D_1 \cup D_2) \cap S)$.
3. Let $f : X' \to X$ be a proper morphism for which $f^\ast D = f^{-1}(D)$ is an effective Cartier divisor on $X'$. Let $\alpha' \in Z_k(X')$ have its subvarieties in a closed set $S'$. Then $f_\ast(f^\ast D \cdot \alpha') = D \cdot f_\ast\alpha'$ in $A_{k-1}(D \cap f(S'))$.
:::

::: proof
All claims are additive in the cycle, so let $\alpha = [V]$ and $\alpha' = [V]$.

1. It is enough to compare the classes in $A_{k-1}(V)$. For $V \subseteq D$ they are equal by definition. For $V \not\subseteq D$ the divisor of the section $1$ of $\mathcal{O}_X(D)|_V = \mathcal{O}_V(D \cap V)$ is $[D \cap V]$.

2. If $V$ lies in neither divisor, the local equations on $V$ are multiplied and the orders are added. So the claim holds even for cycles. Otherwise $(D_1 \cup D_2) \cap V = V$. By part 1 the claim is part 1 of @prop:chgr-chern-rules on $V$.

3. The surjection from $f^\ast\mathcal{O}_X(-D)$ to the ideal sheaf of $f^{-1}(D)$ is a map between invertible sheaves, so it is an isomorphism. Hence $\mathcal{O}_{X'}(f^\ast D) \cong f^\ast\mathcal{O}_X(D)$. Let $Y = f(V)$. If $Y \subseteq D$, then $V \subseteq f^{-1}(D)$, and we use part 2 of @prop:chgr-chern-rules for $V \to Y$. Let $Y \not\subseteq D$. Then $V \not\subseteq f^{-1}(D)$. If $\dim Y = k$, the claim about cycles in the same part, for the section $1$, gives $f_\ast[f^{-1}(D) \cap V] = [K(V) : K(Y)][D \cap Y]$. If $\dim Y < k$, then $f_\ast[V] = 0$. The components of $f^{-1}(D) \cap V$ have dimension $k - 1$, and they map into $D \cap Y$, of dimension at most $k - 2$. So their images are $0$ too.
:::

::: theorem thm:chgr-commute (Commutation) {lean="none: left to a later pass"}

1. Let $D$ and $D'$ be Cartier divisors on a variety $W$ of dimension $k + 1$. Then $D \cdot [D'] = D' \cdot [D]$ in $A_{k-1}(W)$. If $D$ is effective, then even $D \cdot [D'] = c_1(\mathcal{O}_W(D')|_D) \cap [D]$ in $A_{k-1}(D)$. If $D$ and $D'$ are effective, then $D \cdot [D'] = D' \cdot [D]$ in $A_{k-1}(D \cap D')$.
2. Let $\mathcal{L}$ be an invertible sheaf on $X$. If $\alpha \in Z_k(X)$ and $\alpha \sim 0$, then $c_1(\mathcal{L}) \cap \alpha = 0$. So $c_1(\mathcal{L}) \cap {\cdot}$ is defined as a homomorphism $A_k(X) \to A_{k-1}(X)$.
3. Let $\mathcal{L}$ and $\mathcal{M}$ be invertible sheaves on $X$. For $\alpha \in A_k(X)$ we have $c_1(\mathcal{L}) \cap (c_1(\mathcal{M}) \cap \alpha) = c_1(\mathcal{M}) \cap (c_1(\mathcal{L}) \cap \alpha)$.
:::

::: proof
First we take effective divisors without a common component, then all effective divisors, then an effective $D$ and any $D'$, then all Cartier divisors. Parts 2 and 3 follow from part 1.

*Step 1. $D$ and $D'$ are effective and have no common component.* Both sides are represented by cycles on $D \cap D'$, and we show that the cycles are equal. Let $V \subset W$ be a subvariety of dimension $k - 1$, and let $a, a' \in A = \mathcal{O}_{W,V}$ be the local equations. If one of them is a unit, then $[V]$ has the coefficient $0$ on both sides. Otherwise let $B = A/a'A$. Its minimal primes $\mathfrak{p}$ belong to the components $T \supset V$ of $D'$. We have $\ell(B_{\mathfrak{p}}) = \operatorname{ord}_T(D')$ and $\dim B/\mathfrak{p} = 1$, and $a \notin \mathfrak{p}$ because $T \not\subseteq D$. So @lem:chgr-length for $M = B$ says that the coefficient $\sum_T\operatorname{ord}_T(D')\operatorname{ord}_V(a|_T)$ of $[V]$ in $D \cdot [D']$ is $\ell(A/(a, a')) - \ell(B[a])$. The coefficient in $D' \cdot [D]$ is $\ell(A/(a, a')) - \ell((A/aA)[a'])$. If $ax = a'y$ in $A$, then the class of $x$ is in $B[a]$, and the class of $y$ is in $(A/aA)[a']$. The map $x \mapsto y = ax/a'$ sends $a'A$ onto $aA$. So it is an isomorphism $B[a] \to (A/aA)[a']$, and the coefficients are equal.

*Step 2. $D$ and $D'$ are effective.* We prove the equality in $A_{k-1}(D \cap D')$. Let $\varepsilon(D, D')$ be the largest value of $\operatorname{ord}_V(D)\operatorname{ord}_V(D')$ for $V \subset W$ of codimension $1$. We use induction on this number, for all varieties $W$ of dimension $k + 1$ at once. If it is $0$, we are in Step 1. Let $\varepsilon(D, D') > 0$, and let $\pi : W' \to W$ be the blow-up of the closed subscheme $D \cap D'$, with the exceptional divisor $E$. Then $W'$ is a variety, $\pi$ is proper and birational (@prop:prj-blow-up-pieces), and $E$ is an effective Cartier divisor (@thm:lbd-blow-up). Locally the ideal $(a, a')$ becomes $(e)$ on $W'$, with $a = ec$ and $a' = ec'$. So $c$ and $c'$ generate the unit ideal. This gives $\pi^\ast D = E + C$ and $\pi^\ast D' = E + C'$ with effective divisors $C$ and $C'$, and $C \cap C' = \emptyset$ (@fig:chgr-commute). *We claim that $\varepsilon(C, E) < \varepsilon(D, D')$, and the same for $C'$.* Let $V \subset W'$ have codimension $1$ with $m = \operatorname{ord}_V(E) > 0$ and $l = \operatorname{ord}_V(C) > 0$. Over an affine open set of $W$ on which $a$ and $a'$ are defined, $W'$ is a closed subscheme of $W \times \mathbb{P}^1$, and the point of $\mathbb{P}^1$ is $(c : c')$. On $V$ we have $c = 0$, so there $V$ lies in $W \times \{(0 : 1)\}$. Hence $V \to V_0 = \pi(V)$ is birational, and $V_0$ has codimension $1$ in $W$. By part 2 of @prop:chgr-chern-rules $\pi_\ast[\pi^\ast D] = [D]$. All coefficients are nonnegative, so $\operatorname{ord}_{V_0}(D) \geq \operatorname{ord}_V(\pi^\ast D) = m + l$. In the same way $\operatorname{ord}_{V_0}(D') \geq m$, because $V \not\subseteq C'$. So $\varepsilon(D, D') \geq (m + l)m > lm$. This proves the claim for $C$. For $C'$ exchange $D$ and $D'$.

By induction $C \cdot [E] = E \cdot [C]$ in $A_{k-1}(C \cap E)$, and $C' \cdot [E] = E \cdot [C']$ in $A_{k-1}(C' \cap E)$. Moreover $C \cdot [C']$ and $C' \cdot [C]$ lie in $A_{k-1}(C \cap C') = 0$. The sets $\pi^\ast D$ and $\pi^\ast D'$ have the intersection $E \cup (C \cap C') = E$. So by part 2 of @lem:chgr-divisor-product $(E + C) \cdot [E + C']$ and $(E + C') \cdot [E + C]$ are both $E \cdot [E] + E \cdot [C'] + C \cdot [E]$ in $A_{k-1}(E)$. This says $\pi^\ast D \cdot [\pi^\ast D'] = \pi^\ast D' \cdot [\pi^\ast D]$ there. Now we apply $\pi_\ast$ for $E \to D \cap D'$. We have $\pi_\ast[\pi^\ast D'] = [D']$. So by part 3 of the lemma the image of the left side in $A_{k-1}(D \cap D')$ is $D \cdot [D']$, and the image of the right side is $D' \cdot [D]$.

*Step 3. $D$ is effective and $D'$ is any Cartier divisor.* If $D'$ has the equation $r$ on $\operatorname{Spec}A \subseteq W$, let $J = \{x \in A : xr \in A\}$. This ideal is not $0$. It does not depend on the choice of $r$, and it is compatible with localization. So we get a coherent ideal sheaf on $W$. Let $\pi : W' \to W$ be the blow-up of its closed subscheme, with the exceptional divisor $F$. Locally the ideal of $F$ has one generator $j = \sum x_ib_i$ with $x_i \in J$ and functions $b_i$. Then $rj = \sum(rx_i)b_i$ is a regular function. So $G = \pi^\ast D' + F$ is effective, and $\pi^\ast D' = G - F$.

We use Step 2 for $\pi^\ast D$ and $G$, and for $\pi^\ast D$ and $F$. We map both equalities to $A_{k-1}(\pi^{-1}(D))$, where part 1 of @lem:chgr-divisor-product describes the right sides. The difference is
$$ \pi^\ast D \cdot [\pi^\ast D'] = c_1(\pi^\ast\mathcal{O}_W(D')|_{\pi^{-1}(D)}) \cap [\pi^\ast D] $$
in $A_{k-1}(\pi^{-1}(D))$. Now we apply $\pi_\ast$ for $\pi^{-1}(D) \to D$. We have $\pi_\ast[\pi^\ast D'] = [D']$ and $\pi_\ast[\pi^\ast D] = [D]$ as cycles, by part 2 of @prop:chgr-chern-rules. So the left side becomes $D \cdot [D']$ by part 3 of the lemma. The right side becomes $c_1(\mathcal{O}_W(D')|_D) \cap [D]$ by part 2 of the proposition.

*Step 4. All Cartier divisors.* As in Step 3 there is a blow-up $\pi : W' \to W$ with $\pi^\ast D = G - F$ for effective divisors $G$ and $F$. By Step 3 the equality in $A_{k-1}(W')$ holds for $G$ and $\pi^\ast D'$, and for $F$ and $\pi^\ast D'$. The difference is $\pi^\ast D \cdot [\pi^\ast D'] = \pi^\ast D' \cdot [\pi^\ast D]$. By part 2 of @prop:chgr-chern-rules $\pi_\ast$ gives $D \cdot [D'] = D' \cdot [D]$ in $A_{k-1}(W)$.

*Step 5. Parts 2 and 3.* For part 2 let $\alpha = \operatorname{div}_W(r)$ with a subvariety $W \subseteq X$ of dimension $k + 1$. By part 2 of @prop:chgr-chern-rules for $W \to X$ we may compute on $W$. By @thm:lbd-cartier-pic $\mathcal{L}|_W \cong \mathcal{O}_W(D)$ for a Cartier divisor $D$. Let $D'$ be the principal Cartier divisor of $r$. Then $[D'] = \operatorname{div}_W(r)$ and $\mathcal{O}_W(D') \cong \mathcal{O}_W$. So $c_1(\mathcal{L}) \cap \alpha = D \cdot [D'] = D' \cdot [D] = 0$.

For part 3 let $\alpha = [V]$. On $V$ we have $\mathcal{L}|_V \cong \mathcal{O}_V(D)$ and $\mathcal{M}|_V \cong \mathcal{O}_V(D')$. The two sides are $D \cdot [D']$ and $D' \cdot [D]$ in $A_{k-2}(V)$, and we use part 1 for $W = V$.
:::

::: figure fig:chgr-commute {fig=g14-chgr-commute width=0.95}
Left: $D = L + M$ and $D' = L + M'$ in the plane. Right: the blow-up of $D \cap D'$ with the new line $P$. The divisors $C$ and $C'$ do not meet.
:::

In the figure $D$ is $xy = 0$ and $D'$ is $x(y - x) = 0$. The ideal of $D \cap D'$ is $x \cdot (x, y)$, so $W'$ is the blow-up of the origin. With the strict transforms $L, M, M'$ we have $\pi^\ast D = L + M + 2P$ and $\pi^\ast D' = L + M' + 2P$. So $E = L + 2P$, $C = M$ and $C' = M'$. The number $\varepsilon$ falls from $1$ to $0$.

For effective divisors without a common component, part 1 of the theorem is an equality of cycles on $D \cap D'$. In general it is an equality of classes.

So the rules of @prop:chgr-chern-rules hold for classes $\alpha$ in $A_k$, and we may apply several $c_1(\mathcal{L}_i)$ in any order.

## The same numbers as before

The intersection numbers of Chapter 9 are the degrees of our classes.

::: proposition prop:chgr-agreement (Agreement with Euler characteristics) {lean="none: left to a later pass"}
Let $X$ be proper over $K$, $\mathcal{F}$ a coherent sheaf on $X$ with $\dim\operatorname{Supp}\mathcal{F} \leq n$, and $\mathcal{L}_1, \dots, \mathcal{L}_n$ invertible sheaves. With the number of @def:hpol-intersection on the right we have
$$ \deg\bigl(c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_n) \cap [\mathcal{F}]_n\bigr) = (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F}) . $$ {#eq:chgr-agreement}
:::

::: proof
We use induction on $n$. For $n = 0$ both sides are $\sum_P\ell(\mathcal{F}_P)[\kappa(P) : K] = \dim_KH^0(X, \mathcal{F}) = \chi(\mathcal{F})$. Let $n \geq 1$. Both sides are additive in exact sequences of sheaves with supports of dimension at most $n$ (@prop:hpol-intersection). By @lem:sfin-devissage, as in the proof of @thm:chgr-projective-space, we may assume that $\mathcal{F} = \mathcal{O}_Z$ for a subvariety $Z$ of dimension at most $n$. If $\dim Z < n$, both sides are $0$. Let $\dim Z = n$. We may assume $X = Z$.

The sheaf $\mathcal{L}_n$ is isomorphic to an invertible submodule $\mathcal{M}$ of the constant sheaf $K(Z)$ (@thm:lbd-cartier-pic). As in Section 9.3 let $\mathcal{I} \neq 0$ be the ideal sheaf of all $u$ with $u\mathcal{M} \subseteq \mathcal{O}_Z$, and $\mathcal{J} = \mathcal{I}\mathcal{M} \subseteq \mathcal{O}_Z$. Then $\mathcal{J} \cong \mathcal{I} \otimes \mathcal{L}_n$. Let $f(m) = \chi(\mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_n^{m_n})$. We take @eq:hpol-two-ideals for $m_n = 0$, that is, for $f(m + e_n) - f(m)$ as a polynomial in $m_1, \dots, m_{n-1}$, and compare the coefficients of $m_1 \cdots m_{n-1}$. The polynomial $f$ has degree at most $n$, so on the left only its term with $m_1 \cdots m_n$ contributes. We get
$$ (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot Z) = (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_Z/\mathcal{I} \otimes \mathcal{L}_n) - (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_Z/\mathcal{J}) . $$
The supports on the right have dimension at most $n - 1$. The factor $\mathcal{L}_n$ does not change the cycle of $\mathcal{O}_Z/\mathcal{I}$. So by induction the right side is the degree of $c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_{n-1}) \cap \beta$ with $\beta = [\mathcal{O}_Z/\mathcal{I}]_{n-1} - [\mathcal{O}_Z/\mathcal{J}]_{n-1}$.

It remains to show that $\beta$ is the divisor of the rational section $1$ of $\mathcal{M} \cong \mathcal{L}_n$. Let $T \subset Z$ have codimension $1$, $A = \mathcal{O}_{Z,T}$, and let $g$ generate $\mathcal{M}$ at $T$. Then $1 = g^{-1}g$ has the order $-\operatorname{ord}_T(g)$. If $I$ is the stalk of $\mathcal{I}$, then the stalk of $\mathcal{J}$ is $gI$. By @lem:chgr-lattice the coefficient of $[T]$ in $\beta$ is $d(A, I) - d(A, gI) = -d(I, gI) = -\operatorname{ord}_A(g)$.
:::

For a line bundle on a curve the number is the degree of Chapter 6, and on a surface it is the intersection number $\mathcal{L} \cdot \mathcal{M}$ of @def:rrsf-intersection (@prop:hpol-intersection).

::: check chk:chgr-first-chern

1. Compute $c_1(\mathcal{O}(3)) \cap [C]$ in $A_0(C)$ for a line $C$ and for a smooth conic $C$ with a rational point in $\mathbb{P}^2$.
2. On $\mathbb{P}^1 \times \mathbb{P}^1$ let $\mathcal{L} = \mathcal{O}(1, 1)$. Compute $c_1(\mathcal{L}) \cap (c_1(\mathcal{L}) \cap [X])$.
3. Let $D = D'$ be a line in $\mathbb{P}^2$. Follow Step 2 of the proof: what are $W'$, $E$, $C$ and $C'$?
:::
