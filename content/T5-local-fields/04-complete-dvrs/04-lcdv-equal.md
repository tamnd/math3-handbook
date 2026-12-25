---
title: Equal characteristic
---

If $K$ has characteristic $p > 0$, then $p = 0$ in $\mathcal{O}_K$ and in $k$. So $k$ has characteristic $p$ too. If $K$ has characteristic $0$, then $k$ can have characteristic $0$ or a prime $p$. We say that $K$ has **equal characteristic** if $K$ and $k$ have the same characteristic, and **mixed characteristic** if $K$ has characteristic $0$ and $k$ has characteristic $p > 0$.

| char $K$ | char $k$ | name | example |
| --- | --- | --- | --- |
| $0$ | $0$ | equal characteristic $0$ | $\mathbb{Q}((t))$ |
| $p$ | $p$ | equal characteristic $p$ | $\mathbb{F}_p((t))$ |
| $0$ | $p$ | mixed characteristic | $\mathbb{Q}_p$ |

In mixed characteristic no field $k_0 \subset \mathcal{O}_K$ can represent $k$. The field $k_0$ would contain $\mathbb{Q}$, but $\frac1p \notin \mathcal{O}_K$. In equal characteristic such a field exists.

::: theorem thm:lcdv-equal-characteristic (Equal characteristic) {lean="none: Mathlib has no coefficient fields of complete discrete valuation rings"}
Let $K$ and $k$ have the same characteristic, and let $k$ be perfect.

1. The ring $\mathcal{O}_K$ contains a field $k_0$ that is mapped isomorphically to $k$ by the reduction.
2. For each such $k_0$, with the inverse isomorphism $s: k \to k_0$, and for each uniformizer $\pi$, the map
$$ k[[t]] \to \mathcal{O}_K , \qquad \sum_{i \geq 0} a_it^i \mapsto \sum_{i \geq 0} s(a_i)\pi^i , $$ {#eq:lcdv-equal}
is an isomorphism of rings. It extends to an isomorphism $k((t)) \cong K$.
3. If the characteristic is $p > 0$, there is only one $k_0$, and $s(a) = [a]$.
:::

::: proof
**The field in characteristic $p$.** By part 4 of @thm:lcdv-teichmuller the map $a \mapsto [a]$ respects sums and products. So its image is a field $k_0$ as in part 1. For each field as in part 1 the map $s$ is multiplicative, so $s(a) = [a]$ by the uniqueness in that theorem.

**The field in characteristic $0$.** Each integer $n \neq 0$ is not $0$ in $k$, so it is a unit in $\mathcal{O}_K$, and $\mathbb{Q} \subset \mathcal{O}_K$. The union of a chain of fields in $\mathcal{O}_K$ is a field in $\mathcal{O}_K$. By Zorn's lemma (@thm:cho-zorn) there is a maximal field $k_0$ in $\mathcal{O}_K$ that contains $\mathbb{Q}$. The reduction is injective on $k_0$. Let $k_1 \subseteq k$ be its image, and suppose that some $a \in k$ is not in $k_1$. We extend $k_0$, which is a contradiction.

If $a$ is transcendental over $k_1$, let $x \in \mathcal{O}_K$ be in the class $a$. For each nonzero polynomial $g$ over $k_0$ the class of $g(x)$ is $\bar g(a) \neq 0$. So $g(x)$ is a unit, and the field $k_0(x)$ lies in $\mathcal{O}_K$.

If $a$ is algebraic over $k_1$, let $\bar g$ be its minimal polynomial over $k_1$, and let $g$ be the monic polynomial over $k_0$ with the reduction $\bar g$. In characteristic $0$ the root $a$ of $\bar g$ is simple. By @prop:lhen-newton there is a root $\xi \in \mathcal{O}_K$ of $g$ in the class $a$. The ring $k_0[\xi]$ is a field, since $g$ is irreducible over $k_0$, and it lies in $\mathcal{O}_K$. It is larger than $k_0$, because $a \notin k_1$.

**The isomorphism.** The field $k_0$ is a set of representatives of $k$ that contains $0$. So the map @eq:lcdv-equal is bijective by @thm:lcmp-expansion. It respects sums, since $s$ does and limits do. By the product formula for series (@cor:lcmp-product),
$$ \Bigl( \sum_i s(a_i)\pi^i \Bigr) \Bigl( \sum_j s(b_j)\pi^j \Bigr) = \sum_n \Bigl( \sum_{i + j = n} s(a_i)s(b_j) \Bigr) \pi^n = \sum_n s \Bigl( \sum_{i + j = n} a_ib_j \Bigr) \pi^n , $$
so it respects products. The fields are the fraction fields of the two rings.
:::

A field $k_0$ as in part 1 is called a *coefficient field*. @fig:lcdv-equal compares the two cases. The digits in $\mathbb{F}_5((t))$ are added place by place, and those in $\mathbb{Q}_5$ have carries.

::: figure fig:lcdv-equal {fig=t5-lcdv-equal width=0.95}
The sum of two elements with the digits $3, 4$ and $4, 3$. Left: in $\mathbb{F}_5((t))$ the digits lie in a field, and $(3 + 4t) + (4 + 3t) = 2 + 2t$. Right: in $\mathbb{Q}_5$ the same digits give $23 + 19 = 42 = 2 + 3 \cdot 5 + 1 \cdot 5^2$, with a carry at each place.
:::

::: example ex:lcdv-completion-quadratic (A completion of $\mathbb{Q}(t)$)
Let $K$ be the completion of $\mathbb{Q}(t)$ at the irreducible polynomial $P = t^2 - 2$. The residue field is $\mathbb{Q}[t]/(t^2 - 2) = \mathbb{Q}(\sqrt2)$, and the class of $t$ is a square root of $2$. The element $t$ is not a square root of $2$ in $K$, since $t^2 = 2 + P$. We correct it. The series
$$ \Bigl( 1 + \frac P2 \Bigr)^{-1/2} = 1 - \frac P4 + \frac{3P^2}{32} - \cdots $$
converges, because its terms have valuation at least $0, 1, 2, \ldots$ The product $\theta$ of $t$ and this series satisfies $\theta^2 = (2 + P)(1 + \frac P2)^{-1} = 2$. So $k_0 = \mathbb{Q}(\theta)$ is a coefficient field, and $K = \mathbb{Q}(\theta)((P)) \cong \mathbb{Q}(\sqrt2)((X))$.
:::

::: example ex:lcdv-completion-function-field (Completions of $\mathbb{F}_q(t)$)
Let $K$ be the completion of $\mathbb{F}_q(t)$ at a monic irreducible polynomial $P$ of degree $d$. The residue field has $q^d$ elements. By the theorem $K \cong \mathbb{F}_{q^d}((X))$, where $P$ corresponds to $X$. The place at infinity has the residue field $\mathbb{F}_q$ and the uniformizer $1/t$, so there $K = \mathbb{F}_q((1/t))$. This proves what @ex:lcmp-better-digits promised. The field of digits is the set of $[a]$, and $[a] = \lim x^{q^{dn}}$ for any $x$ in the class $a$.
:::

In characteristic $0$ the coefficient field is in general not unique (@exr:lcdv-other-coefficient-field). The hypothesis that $k$ is perfect is not necessary for part 1. Cohen proved in 1946 that each complete Noetherian local ring that contains a field contains a coefficient field [@cohen1946]. For $k$ not perfect of characteristic $p$ the Teichmüller map is not defined on $k$, and the proof chooses lifts of a basis of $k$ in a suitable sense. The coefficient field is not unique then. We do not use this result.

::: check chk:lcdv-equal
1. Why does $\mathbb{Q}_p$ contain no field that is isomorphic to $\mathbb{F}_p$?
2. Let $K$ be the completion of $\mathbb{F}_2(t)$ at $P = t^2 + t + 1$. What is $K$, and how do you compute an element of order $3$ in $K$?
3. Is the completion of $\mathbb{Q}(t)$ at $t^2 - 2$ isomorphic to $\mathbb{Q}((X))$?
:::
