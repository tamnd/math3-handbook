---
title: The multiplicative group
---

## Powers of a uniformizer and units

Let $K$ have a discrete valuation, and let $U_K = \mathcal{O}_K^\times$ be the group of units, the $x$ with $\lvert x \rvert = 1$. For $n \geq 1$ put
$$ U_K^{(n)} = 1 + \pi^n\mathcal{O}_K , \qquad U_K^{(0)} = U_K . $$ {#eq:lcmp-unit-groups}
These sets are subgroups of $U_K$: if $\lvert x - 1 \rvert \leq \lvert \pi \rvert^n$ and $\lvert y - 1 \rvert \leq \lvert \pi \rvert^n$, then $xy - 1 = x(y - 1) + (x - 1)$ and $x^{-1} - 1 = -x^{-1}(x - 1)$ have the same bound. $K^\times$ is a topological group, since
$$ \bigl\lvert x^{-1} - y^{-1} \bigr\rvert = \frac{\lvert x - y \rvert}{\lvert x \rvert \lvert y \rvert} $$ {#eq:lcmp-inverse-distance}
shows that the inverse is continuous. The discs $U_K^{(n)}$ are a basis of the neighborhoods of 1.

::: proposition prop:lcmp-units (The structure of $K^\times$) {lean="none: the proof is long and is left to a later pass"}
Let $K$ have a discrete valuation with the uniformizer $\pi$.

1. The map $\mathbb{Z} \times U_K \to K^\times$, $(n, u) \mapsto \pi^nu$, is an isomorphism of topological groups, where $\mathbb{Z}$ is discrete.
2. $U_K$ is open and closed in $K$, and so is each $U_K^{(n)}$.
3. If $K$ is a local field, then $U_K$ and all $U_K^{(n)}$ are compact, $U_K^{(n)}$ has finite index in $U_K$, and $K^\times$ is locally compact.
:::

::: proof
1. Each $x \in K^\times$ is $\pi^nu$ with $n = v_K(x)$ and $u = x\pi^{-n} \in U_K$, and $n$ and $u$ are determined by $x$. The map is a continuous homomorphism. The inverse is continuous, because $v_K$ is constant on the disc of the $y$ with $\lvert y - x \rvert < \lvert x \rvert$.

2. $U_K$ is the union of the open classes $a + \mathfrak{m}_K$ with $a \notin \mathfrak{m}_K$, and it is the set $\lvert x \rvert = 1$, which is closed. For $n \geq 1$ the set $U_K^{(n)}$ is a disc.

3. These sets are closed in the compact space $\mathcal{O}_K$. The cosets of $U_K^{(n)}$ are an open cover of $U_K$ by disjoint sets, so there are finitely many. The sets $\pi^nU_K$ are open and compact, and they cover $K^\times$.
:::

@fig:lcmp-units draws $K^\times$ as a sequence of annuli. Each annulus is a copy of $U_K$, and $U_K$ has $q - 1$ classes modulo $\pi$. The isomorphism depends on the choice of $\pi$, and no choice is better than the others.

::: figure fig:lcmp-units {fig=t5-lcmp-units width=0.95}
(a) The group $K^\times$ for $K = \mathbb{Q}_5$ as a union of the annuli $v_K(x) = n$ for $n = -1, 0, 1, 2$. The annuli go on inside and outside. (b) The annulus $v_K(x) = 0$ is $U_K$. It has the four classes 1, 2, 3, 4 modulo 5. The class of 1 is $U_K^{(1)}$, and it has the five classes 1, 6, 11, 16, 21 modulo 25.
:::

::: example ex:lcmp-unit-index (Units of $\mathbb{Q}_5$ modulo 25)
The number 50 is $5^2 \cdot 2$, and $-\frac{3}{10} = 5^{-1} \cdot (-\frac32)$. The classes of units modulo 25 are the $25 - 5 = 20$ classes of integers that are prime to 5. So $U_K^{(2)}$ has the index 20 in $U_K$. The unit $-\frac32$ is in the class of 11, since $2 \cdot 11 = 22 \equiv -3 \pmod{25}$.
:::

## Open and closed subgroups

Class field theory will ask for the subgroups of finite index in $K^\times$. Topology sorts them.

::: lemma lem:lcmp-open-subgroups (Open subgroups and closed subgroups)
Let $G$ be a topological group and $H$ a subgroup.

1. If $H$ is open, then $H$ is closed. If also $G$ is compact, then $H$ has finite index.
2. If $H$ is closed and has finite index, then $H$ is open.
:::

::: proof
The cosets $gH$ are homeomorphic to $H$, by the multiplication with $g$. The complement of $H$ is the union of the other cosets. If $H$ is open, this union is open, so $H$ is closed. If $G$ is compact, the open cover by cosets has only finitely many members. If $H$ is closed with finite index, the complement is a finite union of closed sets, so it is closed.
:::

::: lean lem:lcmp-open-subgroups
:::

So an open subgroup $H$ of $K^\times$ contains some $U_K^{(n)}$, and a computation modulo $\pi^n$ decides if a unit is in $H$. For example, the squares in $\mathbb{Q}_2^\times$ have the index 8 and contain $U_K^{(3)}$, the units that are 1 modulo 8 (@prop:padl-squares).

::: example ex:lcmp-squares-char-two (Squares in characteristic 2)
Let $K = \mathbb{F}_2((t))$. In characteristic 2 we have $(\sum a_it^i)^2 = \sum a_it^{2i}$. So the squares are the series in which only even powers of $t$ occur. The set of these is closed. The unit $1 + t^{2n + 1}$ is not a square, and it goes to 1 for $n \to \infty$. So the group of squares in $K^\times$ is not open. By the lemma its index is infinite. In $\mathbb{Q}_2$ the index is 8.
:::

::: pitfall pit:lcmp-finite-index (A subgroup of finite index that is not open)
In part 2 of @lem:lcmp-open-subgroups the word "closed" is needed. Let $K = \mathbb{F}_2((t))$ and let $V$ be the set of the series with finitely many terms, a subspace of the vector space $K$ over $\mathbb{F}_2$. Since $V \neq K$, there is a linear map $\lambda \colon K \to \mathbb{F}_2$ that is 0 on $V$ and not 0 on $K$: extend a basis of $V$ to a basis of $K$. The kernel of $\lambda$ is a subgroup of index 2 of the additive group of $K$. It contains the dense set $V$, so it is not closed.
:::

::: check chk:lcmp-units
1. Write $\frac{18}{25}$ as $\pi^nu$ in $\mathbb{Q}_3$ for $\pi = 3$ and for $\pi = -3$.
2. What is the index of $U_K^{(1)}$ in $U_K$ for a local field with $q$ elements in its residue field?
3. Is the subgroup $\{5^n : n \in \mathbb{Z}\}$ of $\mathbb{Q}_5^\times$ closed? Is it open?
:::
