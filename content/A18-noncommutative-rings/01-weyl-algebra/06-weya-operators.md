---
title: Differential operators on a commutative algebra
---

We defined $A_n(k)$ by generators and relations. A second definition needs no generators. It describes the operators on a commutative algebra by the way they fail to commute with multiplications. Over $k[x_1, \dots, x_n]$ in characteristic $0$ it gives back $A_n(k)$, and over other algebras it gives new rings.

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

For example, let $n = 1$ and let $\varphi \in D_1(k[x])$ with $\varphi(1) = x$ and $\varphi(x) = 1 + x^2$. The recipe gives $g_0 = x$ and $g_1 = (1 + x^2) - x \cdot x = 1$. So $\varphi = \theta(x + \partial)$. The order of an element of $A_n(k)$ is thus the order of the operator in the sense of @def:weya-differential-operators.

## Characteristic p

In characteristic $p$ the recipe fails at $c = p e_i$, where $c! = p!$ is $0$ in $k$. The ring $D(k[x])$ is then larger than the image of $\theta$. The Hasse derivative $\partial^{(p)}$, which sends $x^c$ to $\binom{c}{p} x^{c - p}$, lies in $D_p(k[x])$ but not in $\theta(A_1(k))$ (@exr:weya-hasse). In fact $D(k[x])$ is not finitely generated as a ring in characteristic $p$ (@exr:weya-not-fg). So the two definitions of this section and of @sec:weya-basis agree only in characteristic $0$.

The definition by commutators applies to every commutative algebra, for instance to the coordinate ring of a curve. In general $D(S)$ is not generated by $S$ and the derivations. Already $k[x]$ in characteristic $p$ shows this: its derivations are the maps $f \frac{d}{dx}$, so $S$ and the derivations generate $\theta(A_1(k))$, which misses $\partial^{(p)}$. The study of these rings belongs to the theory of $\mathcal{D}$-modules.

::: check chk:weya-operators
1. Show that $\frac{d}{dx}$ lies in $D_1(k[x])$ by computing $[\frac{d}{dx}, f]$.
2. Let $\varphi \in D_1(k[x])$ with $\varphi(1) = 0$ and $\varphi(x) = x^3$, over $\mathbb{Q}$. Find $P \in A_1(\mathbb{Q})$ with $\theta(P) = \varphi$.
3. Where does the proof of @prop:weya-dkx use characteristic $0$, and where does it not?
:::
