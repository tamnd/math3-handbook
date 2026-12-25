---
title: The index of the norm group
---

Let $L/K$ be a finite extension of local fields. The norms of the elements of $L^\times$ form a subgroup $N_{L/K}(L^\times)$ of $K^\times$, the norm group. How large is it? For an unramified extension of degree $n$ the index is $n$ (@prop:lunr-norm-units). The proof went through the levels of the units. We now do this for all cyclic extensions of prime degree.

::: theorem thm:lrmg-norm-index (The norm index in prime degree) {lean="none: the proof is long and is left to a later pass"}
Let $L/K$ be a Galois extension of local fields of prime degree $r$. Then
$$ [K^\times : N_{L/K}(L^\times)] = r . $$ {#eq:lrmg-norm-index}
If $L/K$ is totally ramified with the break $t \geq 0$, then $N_{L/K}(L^\times)$ contains $U_K^{(t + 1)}$ and does not contain $U_K^{(t)}$.
:::

We have $e f = r$, so $L/K$ is unramified or totally ramified. The first case is done. In the second case $\ell = k$, with $q$ elements. We write $N$ and $\operatorname{Tr}$ for the norm and the trace of $L/K$. Since $L = K(\Pi)$ is totally ramified, $\pi = N(\Pi)$ is a uniformizer of $K$. Each element of $K^\times$ is $\pi^mu$ with a unit $u$, and each element of $L^\times$ is $\Pi^mw$ with a unit $w$. So
$$ [K^\times : N(L^\times)] = [U_K : N(U_L)] . $$ {#eq:lrmg-units-index}

*The tame case.* Let $r$ differ from the residue characteristic $p$. Then $G_1 = 1$, so $t = 0$, and $r$ divides $q - 1$ by @cor:lrmg-structure. A unit $w$ of $L$ satisfies $\sigma(w) \equiv w \pmod \Pi$ for all $\sigma$, so $N(w) \equiv w^r$. Hence the class of $N(w)$ in $k^\times$ is an $r$-th power. Conversely, let $u$ be a unit of $K$ whose class is an $r$-th power. The polynomial $x^r - \bar u$ has a simple root in $k$, so $u = y^r$ with $y \in U_K$ by @prop:lhen-newton. So $u = N(y)$. Thus $N(U_L)$ is the inverse image of $k^{\times r}$. The group $k^\times$ is cyclic of order $q - 1$, so $k^{\times r}$ has the index $r$. This proves the theorem in the tame case, since $U_K^{(1)}$ is contained in $N(U_L)$ and $U_K$ is not.

## The trace of the powers of $\Pi$

Now let $r = p$. The group $G$ is a $p$-group, so $G = G_1$ and $t \geq 1$. All $\sigma \neq 1$ have $i_G(\sigma) = t + 1$. We need to know how large the trace is.

::: lemma lem:lrmg-trace (The trace of $\Pi^m\mathcal{O}_L$) {lean="none: the proof needs the different of a totally ramified extension of degree p, which this library has not stated yet"}
For $m \geq 0$ we have $\operatorname{Tr}(\Pi^m\mathcal{O}_L) = \pi^{s(m)}\mathcal{O}_K$ with
$$ s(m) = \Bigl\lfloor \frac{m + (p - 1)(t + 1)}p \Bigr\rfloor = t + \Bigl\lceil \frac{m - t}p \Bigr\rceil . $$ {#eq:lrmg-trace}
:::

::: proof
Let $g(x)$ be the minimal polynomial of $\Pi$ over $K$. Then $g'(\Pi) = \prod_{\sigma \neq 1}(\Pi - \sigma(\Pi))$ has the valuation $d = (p - 1)(t + 1)$. Euler's formula @eq:ramk-euler comes from the partial fractions of $\frac1{g(x)}$, so it holds over $K$ too: the trace of $\frac{\Pi^j}{g'(\Pi)}$ is $0$ for $0 \leq j \leq p - 2$ and $1$ for $j = p - 1$. The same partial fractions at $x = 0$ give
$$ \operatorname{Tr}\Bigl( \frac1{\Pi\,g'(\Pi)} \Bigr) = -\frac1{g(0)} , $$ {#eq:lrmg-euler-zero}
an element of valuation $-1$. The powers $\Pi^j$ with $0 \leq j < p$ are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$. So
$$ \operatorname{Tr}\bigl( g'(\Pi)^{-1}\mathcal{O}_L \bigr) = \mathcal{O}_K , \qquad \operatorname{Tr}\bigl( \Pi^{-1}g'(\Pi)^{-1}\mathcal{O}_L \bigr) \not\subseteq \mathcal{O}_K . $$

Let $s = \lfloor \frac{m + d}p \rfloor$. Then $\Pi^m\mathcal{O}_L = \Pi^{m + d}g'(\Pi)^{-1}\mathcal{O}_L$ is contained in $\pi^sg'(\Pi)^{-1}\mathcal{O}_L$, so its trace lies in $\pi^s\mathcal{O}_K$. On the other hand $m + d \leq p(s + 1) - 1$. So $\Pi^m\mathcal{O}_L$ contains $\pi^{s + 1}\Pi^{-1}g'(\Pi)^{-1}\mathcal{O}_L$, and its trace is not contained in $\pi^{s + 1}\mathcal{O}_K$. The trace is an $\mathcal{O}_K$-submodule of $K$, so it is $\pi^s\mathcal{O}_K$. The second form of $s(m)$ follows from $\lfloor \frac{x + p - 1}p \rfloor = \lceil \frac xp \rceil$ for whole numbers $x$.
:::

The values that we need are $s(m) > m$ for $m < t$, then $s(t) = t$, and $s(t + p(m - t)) = m$ for $m \geq t$.

## The norm level by level

Let $\psi = \psi_{L/K}$. The function $\varphi_{L/K}$ has the slope $1$ up to $t$ and then the slope $\frac1p$. So for whole numbers $m$
$$ \psi(m) = m \quad (0 \leq m \leq t) , \qquad \psi(m) = t + p(m - t) \quad (m \geq t) . $$ {#eq:lrmg-psi-prime}

::: lemma lem:lrmg-norm-filtration (The norm on the levels) {lean="none: the proof needs the trace of the powers of the maximal ideal, which this library has not stated yet"}
Let $L/K$ be totally ramified and cyclic of degree $p$ with the break $t$, and $\pi = N(\Pi)$. For each $m \geq 0$ the norm maps $U_L^{(\psi(m))}$ into $U_K^{(m)}$ and $U_L^{(\psi(m) + 1)}$ into $U_K^{(m + 1)}$. So it gives a homomorphism $N_m$ of the quotients. For $m = 0$ it is the map $x \mapsto x^p$ on $k^\times$. For $m \geq 1$ we identify the class of $1 + a\Pi^{\psi(m)}$ and the class of $1 + a\pi^m$ with $\bar a \in k$. Then
$$ N_m(x) = \begin{cases} x^p & \text{for } 1 \leq m < t , \\ x^p - \beta x & \text{for } m = t , \\ \beta_mx & \text{for } m > t , \end{cases} $$ {#eq:lrmg-norm-levels}
with $\beta, \beta_m \in k^\times$. The map $N_m$ is bijective for $m \neq t$. For $m = t$ its kernel and its cokernel have $p$ elements.
:::

::: proof
Let $y \in \Pi^n\mathcal{O}_L$ with $n \geq 1$. The norm of $1 + y$ is the product of the $1 + \sigma(y)$. We expand it into the sum over the subsets $S$ of $G$ of the products $\prod_{\sigma \in S} \sigma(y)$. The empty set gives $1$, the sets with one element give $\operatorname{Tr}(y)$, and $S = G$ gives $N(y)$. Let $S$ have $j$ elements with $1 < j < p$. The group $G$ of order $p$ acts on these subsets by translation, and no subset is fixed. So the subsets form orbits with $p$ elements, and the sum over an orbit is the trace of an element of $\Pi^{jn}\mathcal{O}_L \subseteq \Pi^{2n}\mathcal{O}_L$. Hence
$$ N(1 + y) \equiv 1 + \operatorname{Tr}(y) + N(y) \pmod{\pi^{s(2n)}} . $$ {#eq:lrmg-norm-expansion}
Here $\operatorname{Tr}(y) \in \pi^{s(n)}\mathcal{O}_K$ and $N(y) \in \pi^n\mathcal{O}_K$. For $y = a\Pi^n$ with $a \in \mathcal{O}_K$ we have $N(y) = a^p\pi^n$ and $\operatorname{Tr}(y) = a\operatorname{Tr}(\Pi^n)$.

*Level $0$.* A unit $w$ satisfies $N(w) \equiv w^p \pmod \Pi$, and @eq:lrmg-norm-expansion with $n = 1$ shows that $U_L^{(1)}$ goes into $U_K^{(1)}$. The map $x \mapsto x^p$ is bijective on the finite field $k$.

*Levels $1 \leq m < t$.* Take $n = m$. Then $s(2m) \geq s(m) \geq m + 1$. So $N(1 + a\Pi^m) \equiv 1 + a^p\pi^m \pmod{\pi^{m + 1}}$.

*Level $t$.* Here $s(t) = t$ and $s(2t) \geq s(t + 1) = t + 1$. Each element of $\Pi^t\mathcal{O}_L$ is the sum of some $a\Pi^t$ with $a \in \mathcal{O}_K$ and an element of $\Pi^{t + 1}\mathcal{O}_L$. The trace of $\Pi^{t + 1}\mathcal{O}_L$ is $\pi^{t + 1}\mathcal{O}_K$, but the trace of $\Pi^t\mathcal{O}_L$ is $\pi^t\mathcal{O}_K$. So $\operatorname{Tr}(\Pi^t) = -b\pi^t$ with a unit $b$ of $K$. With $\beta = \bar b$ we get the formula $x^p - \beta x$.

*Levels $m > t$.* Take $n = \psi(m) = t + p(m - t)$. Then $n > m$, so $N(y) \in \pi^{m + 1}\mathcal{O}_K$. Also $s(n) = m$ and $s(2n) \geq s(n + 1) = m + 1$. As at level $t$ the trace of $\Pi^n$ has exactly the valuation $m$, and this gives $\beta_mx$.

In all cases $N(1 + y) \in U_K^{(m + 1)}$ for $y \in \Pi^{\psi(m) + 1}\mathcal{O}_L$, by the same estimates of $s(n)$. So $N_m$ is well defined.

*The kernel for $m = t$.* It is the set of the roots of $x^p - \beta x$ in $k$, so it has at most $p$ elements. For $\sigma \in G$ the element $\frac{\sigma(\Pi)}\Pi$ lies in $U_L^{(t)}$ and has the norm $1$. So $\theta_t(\sigma)$ lies in the kernel. By @thm:lrmg-quotients $\theta_t$ is injective on $G = G_t$, and this gives $p$ elements. The map $N_t$ is a homomorphism from $k$ to $k$, so its image has the index $p$.
:::

The kernel is the group $\theta_t(G)$. So the Galois group itself sits at the level where the norm loses a factor $p$, as @fig:lrmg-norm shows.

::: figure fig:lrmg-norm {fig=t5-lrmg-norm width=0.95}
The norm on the levels of the units for the break $t = 2$ and $p = 2$, as for $\mathbb{Q}_2(\sqrt2)$. The level $\psi(m)$ of $L$ goes to the level $m$ of $K$. The map is bijective at each level except at $m = t$. There the kernel and the cokernel have $p$ elements.
:::

::: proof of=thm:lrmg-norm-index
There remains the case of a totally ramified extension with $r = p$.

*The group $U_K^{(t + 1)}$ consists of norms.* Let $u \in U_K^{(m)}$ with $m > t$. Since $N_m$ is surjective, there is a $w_m \in U_L^{(\psi(m))}$ with $u \cdot N(w_m)^{-1} \in U_K^{(m + 1)}$. We continue with this quotient. The product $w = w_mw_{m + 1} \cdots$ converges by @prop:lcdv-filtration. The norm is continuous, because it is a product of the continuous maps $\sigma$. So $N(w) = u$.

*The index.* The maps $N_m$ with $m < t$ are surjective. So each $u \in U_K$ is a product of a norm and an element of $U_K^{(t)}$, and
$$ [U_K : N(U_L)] = [U_K^{(t)} : U_K^{(t)} \cap N(U_L)] . $$
Let $w \in U_L$ with $N(w) \in U_K^{(t)}$. The maps $N_m$ with $m < t$ are injective, so $w \in U_L^{(t)}$. Hence $U_K^{(t)} \cap N(U_L) = N(U_L^{(t)})$. This group contains $U_K^{(t + 1)}$, and its image in $U_K^{(t)}/U_K^{(t + 1)}$ is the image of $N_t$. So the index is $p$. With @eq:lrmg-units-index this proves the theorem.
:::

::: example ex:lrmg-norms-three (The norms from $\mathbb{Q}_2(\sqrt3)$)
The break is $t = 1$. So the norm group contains $U^{(2)} = 1 + 4\mathbb{Z}_2$, and it has the index $2$ in $\mathbb{Q}_2^\times$. It contains the squares. The norms of $\sqrt3$, $1 + \sqrt3$ and $3 + \sqrt3$ are $-3$, $-2$ and $6$. In the notation of @ex:lcdv-square-classes-two these are the classes $5$, $14$ and $6$. So the norm group is the union of the classes
$$ 1, 5, 6, 14 . $$
The numbers $-1$, $2$ and $3$ are not norms: the equation $x^2 - 3y^2 = -1$ has no solution in $\mathbb{Q}_2$. The field $\mathbb{Q}_2(\sqrt3)$ is ramified, and still half of the units are norms.
:::

::: example ex:lrmg-norms-two (The norms from $\mathbb{Q}_2(\sqrt2)$)
Here $t = 2$. So $1 + 8\mathbb{Z}_2$ consists of norms, and $1 + 4\mathbb{Z}_2$ does not. Hence $5$ is not a norm. The norms $-1$ of $1 + \sqrt2$ and $2$ of $2 + \sqrt2$ show that the classes are $1, 2, 7, 14$. Since $3 \equiv -5 \pmod 8$, the number $3$ is $-5$ times a square, so it is no norm either.
:::

Two different quadratic extensions of $\mathbb{Q}_2$ have different norm groups. This is no accident. For a local field $K$ the map $L \mapsto N_{L/K}(L^\times)$ is a bijection between the finite abelian extensions of $K$ and the open subgroups of finite index in $K^\times$, and the index is $[L : K]$. This is the main theorem of local class field theory, and T6 proves it. For a group that is not abelian the index of the norm group is smaller than the degree. Chapter 11 uses the quadratic case for the Hilbert symbol.

::: check chk:lrmg-norm-index
1. Find the norm group of $\mathbb{Q}_3(\sqrt3)$ in $\mathbb{Q}_3^\times$.
2. Compute $s(m)$ for $p = 3$, $t = 1$ and $m = 0, 1, 2, 3, 4$.
3. Where does the proof use that $k$ is finite?
:::
