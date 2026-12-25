---
title: Tori
---

By a torus we mean a Lie group that is isomorphic to $U(1)^r$ for some $r \ge 0$. By @thm:gexp-abelian these are the compact connected abelian Lie groups. The trivial group is the torus with $r = 0$.

## Lattices and characters

Let $T$ be a torus with the Lie algebra $\mathfrak{t}$ of dimension $r$. By @thm:gexp-abelian the map $\exp \colon \mathfrak{t} \to T$ is a homomorphism onto $T$ with a discrete kernel. For a group of unitary matrices the elements of $\mathfrak{t}$ have imaginary eigenvalues. So it is better to work with the real vector space $i\mathfrak{t} \subset \mathfrak{t}_{\mathbb{C}}$, where the eigenvalues are real. Put
$$ X_*(T) = \{ H \in i\mathfrak{t} : \exp(2\pi iH) = e \} , \qquad X^*(T) = \{ \lambda \in i\mathfrak{t}^* : \lambda(H) \in \mathbb{Z} \text{ for all } H \in X_*(T) \} . $$ {#eq:mtor-lattices}
Here $i\mathfrak{t}^*$ is the space of the linear maps $\lambda \colon \mathfrak{t}_{\mathbb{C}} \to \mathbb{C}$ with real values on $i\mathfrak{t}$. For $T = U(1)^r$ the first set consists of the diagonal matrices with integer entries. So $X_*(T)$ has a basis $H_1, \dots, H_r$ that is also a basis of $i\mathfrak{t}$, and $X^*(T)$ is the set of the $\lambda$ with integer values $m_j = \lambda(H_j)$. The elements of $X_*(T)$ are the [cocharacters]{.idx} of $T$: such an $H$ gives the homomorphism $e^{is} \mapsto \exp(isH)$ from $U(1)$ to $T$.

Let $\chi \colon T \to U(1)$ be a continuous homomorphism. It is smooth by @thm:gexp-continuous-smooth, so $\chi(\exp H) = e^{\lambda(H)}$ for $H \in \mathfrak{t}$, with a linear map $\lambda$ that has imaginary values on $\mathfrak{t}$. We extend $\lambda$ to a complex linear map on $\mathfrak{t}_{\mathbb{C}}$. Then $\lambda$ is real on $i\mathfrak{t}$. For $H \in X_*(T)$ we get $e^{2\pi i\lambda(H)} = \chi(e) = 1$, so $\lambda \in X^*(T)$. Conversely each $\lambda \in X^*(T)$ gives a homomorphism in this way. We write it as $e^\lambda$. So
$$ e^\lambda(\exp H) = e^{\lambda(H)} \;\; (H \in \mathfrak{t}) , \qquad e^\lambda\Big( \exp\Big( 2\pi i \sum_j x_jH_j \Big) \Big) = e^{2\pi i(m_1x_1 + \dots + m_rx_r)} . $$ {#eq:mtor-character}
The elements of $X^*(T)$ are the integral [weights]{.idx} of $T$, and $e^{\lambda + \mu} = e^\lambda e^\mu$.

::: example ex:mtor-diagonal (Diagonal matrices)
Let $T$ be the group of the diagonal matrices in $U(n)$. Then $i\mathfrak{t}$ consists of the real diagonal matrices $H$, and we write $\theta_j(H)$ for the entry number $j$. So $\exp(iH) = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. $X_*(T)$ consists of the $H$ with integer entries. $X^*(T)$ consists of the $m_1\theta_1 + \dots + m_n\theta_n$ with integers $m_j$. For $SU(n)$ the sum of the entries of $H$ is $0$. Then $\theta_1 + \dots + \theta_n = 0$ on $i\mathfrak{t}$, so different integers $m_j$ can give the same weight.
:::

## One element that generates a torus

::: definition def:mtor-generator (Topological generator)
An element $t$ of a torus $T$ is a **topological generator** of $T$ if the set of its powers $t^n$, $n \in \mathbb{Z}$, is dense in $T$.
:::

::: lean def:mtor-generator
:::

::: theorem thm:mtor-kronecker (Kronecker's theorem) {lean="none: Mathlib has no Kronecker theorem for tori"}
Let $T$ be a torus of dimension $r$, and let $t = \exp(2\pi i\sum_j x_jH_j)$ with $x \in \mathbb{R}^r$.

1. The element $t$ is a topological generator of $T$ exactly if $e^\lambda(t) \ne 1$ for each $\lambda \ne 0$ in $X^*(T)$. This holds exactly if the numbers $1, x_1, \dots, x_r$ are linearly independent over $\mathbb{Q}$.
2. The elements that are not topological generators form a set of measure $0$ for the Haar measure of $T$. In particular each torus has a topological generator, and the topological generators are dense.
:::

::: proof
*Part 1.* Let $S$ be the closure of the set of the powers of $t$. This is a closed subgroup. If $e^\lambda(t) = 1$ with $\lambda \ne 0$, then $e^\lambda = 1$ on $S$. But $e^\lambda$ is not constant on $T$, so $S \ne T$.

Now let $S \ne T$. The group $T/S$ is a compact connected abelian Lie group (@cor:gsub-quotient-group), so it is a torus. It is not trivial, so it is isomorphic to $U(1)^k$ with $k \ge 1$, and it has a continuous homomorphism to $U(1)$ that is not constant. Its composition with $T \to T/S$ is an $e^\lambda$ with $\lambda \ne 0$ and $e^\lambda(t) = 1$.

By @eq:mtor-character $e^\lambda(t) = 1$ means that $m_1x_1 + \dots + m_rx_r$ is an integer. Such a relation with integers $m_j$ that are not all $0$ exists exactly if $1, x_1, \dots, x_r$ are linearly dependent over $\mathbb{Q}$. To see this, multiply a rational relation by a common denominator. In it not all $x_j$ have the coefficient $0$.

*Part 2.* Let $\lambda \ne 0$. The map $e^\lambda \colon T \to U(1)$ is onto, because its image is connected and contains more than one point. For $k = 1, 2, 3, \dots$ choose $c_k$ with $e^\lambda(c_k) = e^{2\pi i/k}$. The cosets $c_k\ker e^\lambda$ are disjoint, and they have the same measure, because the measure of $T$ is invariant. The total mass is $1$, so $\ker e^\lambda$ has the measure $0$. The set $X^*(T)$ is countable. By part 1 the set in question is the union of the countably many sets $\ker e^\lambda$ with $\lambda \ne 0$. A nonempty open set has a positive measure (@thm:lhaa-haar), so it contains a topological generator.
:::

For $r = 1$ this is a fact about the circle: the powers of $e^{2\pi ix}$ are dense exactly if $x$ is irrational. @fig:mtor-kronecker shows what a hidden relation does.

::: figure fig:mtor-kronecker {fig=g12-mtor-kronecker width=1.0}
The first $200$ powers of $t$ in the torus $U(1)^2$, drawn as a square whose opposite sides are glued. Left: $x = (\sqrt2, \sqrt3)$, a topological generator. Right: $x = (\sqrt2, \sqrt2 + \frac12)$. Here $2x_1 - 2x_2$ is an integer, so the powers stay on two closed curves.
:::

If $t$ is a topological generator, then $t^k$ is one for each $k \ne 0$, because $1, kx_1, \dots, kx_r$ are independent too. We shall use this for $k = 2$.

## Maximal tori

Let $G$ be a compact Lie group. A torus in $G$ is a closed subgroup of $G$ that is a torus.

::: definition def:mtor-maximal-torus (Maximal torus)
A **maximal torus of a compact group** $G$ is a torus $T \subseteq G$ such that no torus in $G$ contains $T$ except $T$.
:::

::: lean def:mtor-maximal-torus
:::

::: proposition prop:mtor-maximal (Maximal tori and maximal abelian subalgebras) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $G$ be a compact Lie group.

1. If $\mathfrak{a}$ is a maximal abelian subalgebra of $\mathfrak{g}$, then $\exp\mathfrak{a}$ is a maximal torus of $G$ with the Lie algebra $\mathfrak{a}$.
2. A torus $T \subseteq G$ is maximal exactly if $\mathfrak{t}$ is a maximal abelian subalgebra of $\mathfrak{g}$.
3. Each torus in $G$ lies in a maximal torus, and each $X \in \mathfrak{g}$ lies in the Lie algebra of a maximal torus.
:::

::: proof
*Part 1.* By @lem:gexp-commuting the set $\exp\mathfrak{a}$ is an abelian subgroup, and it is connected. Its closure $A$ is a compact connected abelian group, and it is a Lie group by @thm:gsub-closed-subgroup. So $A$ is a torus. Its Lie algebra is abelian and contains $\mathfrak{a}$. As $\mathfrak{a}$ is maximal, the two are equal. Now $A = \exp\mathfrak{a}$ by @thm:gexp-abelian, so the set $\exp\mathfrak{a}$ was closed. If a torus $T'$ contains $A$, then its Lie algebra is abelian and contains $\mathfrak{a}$, so it is $\mathfrak{a}$. Hence $T' = \exp\mathfrak{a} = A$.

*Parts 2 and 3.* If $\mathfrak{t}$ is maximal abelian, then $T = \exp\mathfrak{t}$ is a maximal torus by part 1. Let $T$ be any torus in $G$. Among the abelian subalgebras that contain $\mathfrak{t}$ take one of the largest dimension, $\mathfrak{a}$. It is maximal abelian, and $T = \exp\mathfrak{t} \subseteq \exp\mathfrak{a}$. This is a maximal torus. If $T$ itself is maximal, then $T = \exp\mathfrak{a}$ and $\mathfrak{t} = \mathfrak{a}$. For $X \in \mathfrak{g}$ use the abelian subalgebra $\mathbb{R}X$ in the place of $\mathfrak{t}$.
:::

::: example ex:mtor-classical-tori (Tori of the classical groups)
These groups are maximal tori:

- in $U(n)$ and $SU(n)$, the diagonal matrices;
- in $SO(2n)$ and $SO(2n + 1)$, the matrices $R(\theta_1, \dots, \theta_n)$;
- in $Sp(n)$, the diagonal matrices with entries $e^{i\theta_1}, \dots, e^{i\theta_n}$ in $\mathbb{C} \subset \mathbb{H}$.

By @prop:mtor-maximal it is enough to show that a matrix $X \in \mathfrak{g}$ that commutes with $\mathfrak{t}$ is in $\mathfrak{t}$. For $U(n)$ and $SU(n)$ let $D \in \mathfrak{t}$ have different entries. A matrix that commutes with $D$ keeps its eigenspaces, so it is diagonal. For $SO(m)$ let $D \in \mathfrak{t}$ turn the coordinate planes with different speeds $\theta_j > 0$. Then $X$ keeps the eigenspaces of $D^2$, which are the coordinate planes and for odd $m$ the last axis. A skew $2 \times 2$ matrix is a multiple of the derivative of $R(\theta)$, and a skew $1 \times 1$ matrix is $0$. So $X \in \mathfrak{t}$. For $Sp(n)$ let $D$ have the entries $i\theta_j$ with different $\theta_j > 0$. The entry of $X$ in the row $p$ and the column $q$ is $a + b\mathbf{j}$ with $a, b \in \mathbb{C}$. As $\mathbf{j}i = -i\mathbf{j}$, the equation $DX = XD$ says $\theta_pa = \theta_qa$ and $\theta_pb = -\theta_qb$. So $b = 0$, and $a = 0$ for $p \ne q$.
:::

The bracket of $\mathfrak{so}(3)$ is the cross product, so two elements commute exactly if they are parallel. Hence the maximal abelian subalgebras are the lines, and the maximal tori of $SO(3)$ are the groups of the turns about one axis. @fig:mtor-tori shows three of them.

::: figure fig:mtor-tori {fig=g12-mtor-tori width=0.75}
Three maximal tori of $SO(3)$. A turn by $\theta$ about the unit vector $u$ is drawn as the point $\theta u$ of a ball of radius $\pi$. Opposite points of the sphere are the same rotation, so each diameter is a closed curve. A rotation $g$ takes the torus of the axis $u$ to the torus of the axis $gu$.
:::

::: pitfall pit:mtor-four-group (A commutative group need not lie in a torus)
The four matrices $\operatorname{diag}(\pm1, \pm1, \pm1)$ with determinant $1$ form an abelian subgroup of $SO(3)$. The three of them that are not $I$ are the turns by $180^\circ$ about the three coordinate axes. A maximal torus of $SO(3)$ contains one turn by $180^\circ$ and no other. So no torus contains this group, and the theorems below fail for commutative subgroups that are not connected.
:::

::: check chk:mtor-tori
1. Is $(e^i, e^{2i})$ a topological generator of $U(1)^2$? Is $e^i$ one of $U(1)$?
2. Find $X_*(T)$ and $X^*(T)$ for the diagonal torus of $SU(2)$.
3. What are the maximal tori of a finite group, and of a torus?
:::
