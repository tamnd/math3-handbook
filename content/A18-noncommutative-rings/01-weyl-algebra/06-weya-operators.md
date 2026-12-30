---
title: Differential operators on a commutative algebra
---

A second definition of $A_n(k)$ needs no generators. It describes an operator by the way it fails to commute with multiplications, and it applies to every commutative algebra.

## Operators by commutators

Let $S$ be a commutative $k$-algebra. For $s \in S$ we also write $s$ for the map $t \mapsto st$ in $\operatorname{End}_k(S)$. For $\varphi \in \operatorname{End}_k(S)$, the commutator $[\varphi, s]$ is the map $t \mapsto \varphi(st) - s \varphi(t)$. A derivation $\delta$ of $S$, a linear map with $\delta(st) = \delta(s) t + s \delta(t)$, has $[\delta, s] = \delta(s)$, a multiplication. The definition below starts from this observation.

::: definition def:weya-differential-operators (Ring of differential operators) {lean="none: Mathlib has Derivation, the operators of order one, but no ring of differential operators"}
Let $S$ be a commutative $k$-algebra. Let $D_0(S)$ be the set of $\varphi \in \operatorname{End}_k(S)$ with $[\varphi, s] = 0$ for all $s \in S$. For $m \geq 1$ let $D_m(S)$ be the set of $\varphi \in \operatorname{End}_k(S)$ with $[\varphi, s] \in D_{m-1}(S)$ for all $s \in S$. The elements of $D_m(S)$ are the differential operators of order at most $m$. The union $D(S)$ of all the $D_m(S)$ is the **ring of differential operators** of $S$.
:::

Each $D_m(S)$ is a subspace, because $[\varphi, s]$ is linear in $\varphi$. Induction on $m$ gives $D_{m-1}(S) \subseteq D_m(S)$. We list three facts.

1. $D_0(S) = S$. A multiplication commutes with every multiplication, since $S$ is commutative. Conversely, if $\varphi \in D_0(S)$, then $\varphi(s) = \varphi(s \cdot 1) = s\, \varphi(1)$, so $\varphi$ is the multiplication by $\varphi(1)$.
2. Every derivation lies in $D_1(S)$, by the remark above.
3. $D_i(S)\, D_j(S) \subseteq D_{i+j}(S)$, so $D(S)$ is a subring of $\operatorname{End}_k(S)$. We prove this by induction on $i + j$. For $i + j = 0$ it is the first fact. In general, @eq:weya-leibniz gives $[\varphi \psi, s] = \varphi [\psi, s] + [\varphi, s] \psi$. For $\varphi \in D_i(S)$ and $\psi \in D_j(S)$, the two terms lie in $D_i D_{j-1}$ and $D_{i-1} D_j$, read as $0$ when an index is $-1$. By induction both lie in $D_{i+j-1}(S)$.

## Polynomial rings in characteristic zero

Now let $S = k[x_1, \dots, x_n]$, and let $\theta \colon A_n(k) \to \operatorname{End}_k(S)$ be the map of @prop:weya-operators. We first show that an operator of order at most $m$ is fixed by its values on polynomials of degree at most $m$. This step holds in every characteristic.

::: lemma lem:weya-low-degree (Operators are fixed by low degrees) {lean="none: Mathlib has no ring of differential operators"}
Let $k$ be any field and $S = k[x_1, \dots, x_n]$. If $\psi \in D_m(S)$ and $\psi(x^c) = 0$ for all $c$ with $\lvert c \rvert \leq m$, then $\psi = 0$.
:::

::: proof
We use induction on $m$. For $m = 0$, $\psi$ is the multiplication by $\psi(1) = 0$. Let $m \geq 1$ and fix $i$. The map $\psi_i = [\psi, x_i]$ lies in $D_{m-1}(S)$. For $\lvert c \rvert \leq m - 1$ we have $\psi_i(x^c) = \psi(x^{c + e_i}) - x_i \psi(x^c) = 0 - 0$. By induction $\psi_i = 0$. So $\psi$ commutes with each $x_i$, hence with every polynomial, and $\psi \in D_0(S)$. Then $\psi$ is the multiplication by $\psi(1) = 0$.
:::

::: proposition prop:weya-dkx (Differential operators on a polynomial ring) {lean="none: Mathlib has Polynomial.derivative and Derivation but no ring of differential operators"}
Let $k$ be a field of characteristic $0$ and $S = k[x_1, \dots, x_n]$. Then $\theta(F_m A_n) = D_m(S)$ for every $m \geq 0$, where $F_m A_n$ is the order filtration. Hence $\theta$ is an isomorphism of $A_n(k)$ onto $D(S)$.
:::

::: proof
First, $\theta(F_m A_n) \subseteq D_m(S)$, by induction on $m$. For $m = 0$, $F_0 A_n$ is the set of polynomials $f(x)$, and $\theta(f(x))$ is a multiplication. Let $m \geq 1$ and $P \in F_m A_n$. For $s \in S$, $[\theta(P), s] = \theta([P, s(x)])$. The polynomial $s(x)$ lies in $F_0 A_n$, and $\operatorname{gr} A_n$ is commutative, so $[P, s(x)] \in F_{m-1} A_n$ by @lem:weya-symbol-product. By induction $\theta([P, s(x)]) \in D_{m-1}(S)$, so $\theta(P) \in D_m(S)$.

Conversely, let $\varphi \in D_m(S)$. We look for $P = \sum_{\lvert b \rvert \leq m} g_b(x)\, \partial^b$ with $\theta(P)(x^c) = \varphi(x^c)$ for all $\lvert c \rvert \leq m$. Write $b \leq c$ when $b_i \leq c_i$ for every $i$. From the formula for $\theta(\partial^b)$ in @sec:weya-basis,

$$
\theta(P)(x^c) = \sum_{b \leq c} g_b\, \frac{c!}{(c - b)!}\, x^{c - b} .
$$

The term with $b = c$ is $c!\, g_c$. The other terms have $\lvert b \rvert < \lvert c \rvert$. So we choose the $g_c$ in order of increasing $\lvert c \rvert$:

$$
g_c = \frac{1}{c!} \Bigl( \varphi(x^c) - \sum_{b \leq c,\ b \neq c} g_b\, \frac{c!}{(c - b)!}\, x^{c - b} \Bigr) .
$$

Here we divide by the integer $c!$, which is not $0$ in $k$ because $k$ has characteristic $0$. With these $g_b$, $\theta(P)$ and $\varphi$ agree on every $x^c$ with $\lvert c \rvert \leq m$. Now $P \in F_m A_n$, so $\psi = \varphi - \theta(P)$ lies in $D_m(S)$ by the first part. By @lem:weya-low-degree, $\psi = 0$, and $\varphi = \theta(P)$.

So $\theta(F_m A_n) = D_m(S)$ for each $m$, and $\theta(A_n) = D(S)$. By @prop:weya-operators, $\theta$ is injective in characteristic $0$.
:::

By @prop:weya-dkx, an element of $A_n(k)$ has order at most $m$ exactly when its operator has order at most $m$ in the sense of @def:weya-differential-operators.

## Characteristic p

In characteristic $p$ the recipe fails at $c = p e_i$, since $c! = p!$ is $0$ in $k$. The Hasse derivative $\partial^{(p)}$, which sends $x^c$ to $\binom{c}{p} x^{c - p}$, lies in $D_p(k[x])$ but not in $\theta(A_1(k))$ (@exr:weya-hasse). The derivations of $k[x]$ are the maps $f \frac{d}{dx}$, and with $k[x]$ they generate only $\theta(A_1(k))$. So in characteristic $p$, for a commutative algebra $S$, the ring $D(S)$ need not be generated by $S$ and its derivations, and $D(k[x])$ is not even finitely generated (@exr:weya-not-fg). The two definitions agree only in characteristic $0$.

::: check chk:weya-operators
1. Show that $\frac{d}{dx}$ lies in $D_1(k[x])$ by computing $[\frac{d}{dx}, f]$.
2. Let $\varphi \in D_1(k[x])$ with $\varphi(1) = 0$ and $\varphi(x) = x^3$, over $\mathbb{Q}$. Find $P \in A_1(\mathbb{Q})$ with $\theta(P) = \varphi$.
3. Where does the proof of @prop:weya-dkx use characteristic $0$, and where does it not?
:::
