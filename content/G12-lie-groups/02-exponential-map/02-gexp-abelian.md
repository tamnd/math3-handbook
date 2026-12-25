---
title: Abelian groups
---

Suppose first that the brackets vanish. Two facts from Chapter 1 are used in the whole chapter (@thm:gliea-ad, @eq:gliea-ad-exp). For $g \in G$ and $X \in \mathfrak{g}$ we have $g \exp(X) g^{-1} = \exp(\operatorname{Ad}(g) X)$, and
$$ \operatorname{Ad}(\exp X) = e^{\operatorname{ad} X} , \qquad \operatorname{ad} X(Y) = [X, Y] . $$ {#eq:gexp-ad}

::: lemma lem:gexp-commuting (Commuting elements) {lean="none: Mathlib has the exponential map only for matrices and normed algebras, not for a Lie group"}
Let $X, Y \in \mathfrak{g}$ with $[X, Y] = 0$. Then $\exp X \exp Y = \exp(X + Y) = \exp Y \exp X$.
:::

::: proof
By @eq:gexp-ad, $\operatorname{Ad}(\exp sX) Y = e^{s \operatorname{ad} X} Y = Y$ for each $s$. So $\exp(sX) \exp(tY) \exp(-sX) = \exp(tY)$, and $\exp(sX)$ commutes with $\exp(tY)$ for all $s$ and $t$. Then $\gamma(t) = \exp(tX) \exp(tY)$ is a homomorphism from $\mathbb{R}$ to $G$. It is smooth and its velocity at $0$ is $X + Y$. By @thm:lgp-exponential, $\gamma(t) = \exp(t(X + Y))$. Put $t = 1$.
:::

In an abelian group the lemma holds for all $X$ and $Y$, so $\exp$ is a homomorphism from the vector space $\mathfrak{g}$ to $G$. Its kernel is a subgroup of $\mathfrak{g}$, and $\exp$ is injective near $0$, so the kernel is discrete. We need these subgroups.

## Discrete subgroups of a vector space

A subgroup $\Gamma$ of a Lie group is discrete if some neighborhood of $e$ contains no element of $\Gamma$ except $e$. Let $\Gamma$ be a discrete subgroup of $\mathbb{R}^n$. Each ball contains only finitely many elements of $\Gamma$. If there were infinitely many, two of them would be as near to each other as we like, and their difference would be a short element of $\Gamma$.

::: lemma lem:gexp-discrete (Discrete subgroups of a vector space)
Let $\Gamma$ be a discrete subgroup of $\mathbb{R}^n$. Then there are linearly independent vectors $v_1, \dots, v_k$ with $\Gamma = \mathbb{Z} v_1 + \dots + \mathbb{Z} v_k$.
:::

::: proof
We use induction on the dimension $n$ of the Euclidean space. If $\Gamma = \{0\}$, take $k = 0$. Otherwise let $v_1$ be a shortest vector of $\Gamma$ other than $0$. It exists, since each ball holds finitely many elements of $\Gamma$. Let $p$ be the [[orthogonal-projection|orthogonal projection]] onto the space $W$ orthogonal to $v_1$.

*The group $p(\Gamma)$ is discrete in $W$.* Let $\gamma \in \Gamma$ with $p(\gamma) \ne 0$. Subtract from $\gamma$ a multiple $m v_1$ with $m \in \mathbb{Z}$, so that the part of $\gamma$ along $v_1$ has a length of at most $\frac{1}{2} |v_1|$. This does not change $p(\gamma)$, and $\gamma$ is still not $0$. As $v_1$ is a shortest vector, $|v_1|^2 \le |\gamma|^2 \le |p(\gamma)|^2 + \frac{1}{4} |v_1|^2$. So $|p(\gamma)| \ge \frac{\sqrt{3}}{2} |v_1|$.

*A basis.* By induction there are $v_2, \dots, v_k \in \Gamma$ for which $p(v_2), \dots, p(v_k)$ are independent and span $p(\Gamma)$ over $\mathbb{Z}$. Then $v_1, \dots, v_k$ are independent. For $\gamma \in \Gamma$ there are integers $m_i$ with $p(\gamma) = \sum_{i \ge 2} m_i p(v_i)$, so $\delta = \gamma - \sum_{i \ge 2} m_i v_i$ lies in $\Gamma \cap \mathbb{R} v_1$. Subtract a multiple $m_1 v_1$ of $v_1$, so that a vector of length at most $\frac{1}{2} |v_1|$ is left. It lies in $\Gamma$, so it is $0$. So $\gamma = \sum_{i \ge 1} m_i v_i$.
:::

::: lean lem:gexp-discrete
:::

@fig:gexp-discrete shows the step from $v_1$ to $v_2$. The lemma needs that $\Gamma$ is discrete. The subgroup $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ of $\mathbb{R}$ contains $(\sqrt{2} - 1)^m$ for each $m \ge 1$, and these elements tend to $0$. A4 proves that each subgroup of $\mathbb{Z}^n$ is free of rank at most $n$ (@thm:snf-submodule-free). Here $\Gamma$ is not given inside a group $\mathbb{Z}^n$.

::: figure fig:gexp-discrete {fig=g12-gexp-discrete width=0.8}
A discrete subgroup of $\mathbb{R}^2$. No element except $0$ lies inside the circle through a shortest vector $v_1$. The elements lie on parallel lines, and the distance of the lines is at least $\frac{\sqrt{3}}{2} |v_1|$. Any element $v_2$ on the next line completes the basis.
:::

## The connected abelian groups

::: theorem thm:gexp-abelian (Connected abelian Lie groups) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $G$ be a connected abelian Lie group of dimension $n$.

1. The map $\exp \colon \mathfrak{g} \to G$ is a homomorphism onto $G$, a local diffeomorphism at each point, and its kernel $\Gamma$ is discrete.
2. $G$ is isomorphic to $T^k \times \mathbb{R}^{n - k}$, where $k$ is the number of vectors in a basis of $\Gamma$.
3. The number $k$ is the largest $l$ for which there is an injective homomorphism of Lie groups $T^l \to G$. So the groups $T^k \times \mathbb{R}^{n - k}$ with $0 \le k \le n$ are not isomorphic to each other.
:::

::: proof
1. The Lie algebra of an abelian group has the bracket $0$ (@cor:gliea-center), so $\exp$ is a homomorphism by @lem:gexp-commuting. Its image is a subgroup that contains a neighborhood of $e$ (@prop:lgp-exp-local). By @lem:lgp-generated it is $G$. Near $0$ the map $\exp$ is a diffeomorphism. Since $\exp(X_0 + X) = \exp(X_0) \exp(X)$, it is one near each $X_0$. In particular it is injective near $0$, so $\Gamma$ is discrete.
2. Let $v_1, \dots, v_k$ be the vectors of @lem:gexp-discrete for $\Gamma$, and complete them to a basis $v_1, \dots, v_n$ of $\mathfrak{g}$. The map
$$ (e^{2\pi i t_1}, \dots, e^{2\pi i t_k}, t_{k + 1}, \dots, t_n) \longmapsto \exp(t_1 v_1 + \dots + t_n v_n) $$
is well defined, since $\exp v_i = e$ for $i \le k$. It is a homomorphism onto $G$. It is injective, because $\sum t_i v_i \in \Gamma$ means that $t_i \in \mathbb{Z}$ for $i \le k$ and $t_i = 0$ for $i > k$. Both $(t_i) \mapsto (e^{2\pi i t_1}, \dots, t_n)$ and $\exp$ are local diffeomorphisms, so the map is one too. A bijective local diffeomorphism is a diffeomorphism.
3. Let $F \colon T^l \to T^k \times \mathbb{R}^{n - k}$ be an injective homomorphism of Lie groups. The projection of its image to $\mathbb{R}^{n - k}$ is a compact subgroup. It is $\{0\}$, because the multiples $mv$ of a vector $v \ne 0$ are not bounded. So $F$ maps into $T^k$. By $F \circ \exp = \exp \circ \, dF_e$ (@thm:lgp-homomorphism) and since $\exp$ is injective near $0$, the map $dF_e$ is injective, so $l \le k$. The inclusion of $T^k$ gives $l = k$.
:::

Together with the point and the line, @fig:gexp-abelian is the full list up to dimension $2$. The group $\mathbb{C}^\times$ is the cylinder: its exponential map is $e^z$, with the kernel $2\pi i \mathbb{Z}$, so $\mathbb{C}^\times \cong S^1 \times \mathbb{R}$.

::: figure fig:gexp-abelian {fig=g12-gexp-abelian width=1.0}
The connected abelian Lie groups of dimension $1$ and $2$, without the line $\mathbb{R}$: the circle $S^1$, the plane $\mathbb{R}^2$, the cylinder $S^1 \times \mathbb{R}$ and the torus $T^2$. On the last three the images of the coordinate lines of $\mathfrak{g}$ are drawn.
:::

In the same way each quotient $\mathbb{C}/\Lambda$ by a discrete subgroup with two independent generators is the torus $T^2$, as a real Lie group.

The theorem needs a connected group: $\mathbb{R}^\times \cong \{\pm 1\} \times \mathbb{R}$ has two components.

::: check chk:gexp-abelian
1. The vectors $(2, 0)$, $(1, 1)$ and $(0, 2)$ generate a subgroup of $\mathbb{Z}^2$. Find a shortest vector and a basis as in the proof of @lem:gexp-discrete.
2. Which of the groups of @thm:gexp-abelian is the group of invertible diagonal $2 \times 2$ matrices with positive entries?
3. Is the converse of @lem:gexp-commuting true? Suppose that $\exp(sX)$ and $\exp(tY)$ commute for all $s, t \in \mathbb{R}$. What is $[X, Y]$?
:::
