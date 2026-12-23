---
title: Spherical space forms
---

A **spherical space form** is a space form of curvature $1$. By @thm:scc-killing-hopf it is $S^n/\Gamma$ with a finite group $\Gamma \subset O(n+1)$ that acts freely on $S^n$. Conversely a free action of a finite group is a covering space action (@lem:covr-finite-free). A matrix $g$ has a fixed point on the sphere exactly if it has the eigenvalue $1$. So we look for finite groups of orthogonal matrices in which no $g \ne 1$ has the eigenvalue $1$. The projection has $|\Gamma|$ sheets, so $\mathrm{vol}(S^n/\Gamma) = \mathrm{vol}(S^n)/|\Gamma|$.

::: theorem thm:scc-even (Even dimension)
If $n$ is even, then the spherical space forms of dimension $n$ are $S^n$ and $\mathbb{R}P^n$.
:::

::: proof
Let $A \in SO(n+1)$. Since $A A^{T} = 1$ and $n + 1$ is odd,
$$ \det(A - 1) = \det A \cdot \det(1 - A^{T}) = \det(1 - A) = (-1)^{n+1}\det(A - 1) = -\det(A - 1) . $$
So $\det(A - 1) = 0$, and $A$ has the eigenvalue $1$. Hence $1$ is the only element of $\Gamma$ in $SO(n+1)$. For $g \in \Gamma$ we have $\det g^2 = 1$, so $g^2 = 1$. Then $g$ is diagonalizable with the eigenvalues $\pm 1$. For $g \ne 1$ the eigenvalue $1$ is not allowed, so $g = -1$. Thus $\Gamma$ is $\{1\}$ or $\{1, -1\}$.
:::

This agrees with the theorem of Synge (@cor:svar-even), which needs only $K > 0$ and gives the group, but not the metric. In odd dimension there are many groups. Two facts restrict them.

::: theorem thm:scc-cyclic (Abelian subgroups)
Let $\Gamma \subset O(n+1)$ be a finite group that acts freely on $S^n$, $n \ge 1$. Then each abelian subgroup of $\Gamma$ is cyclic. If $\Gamma$ has an element of order $2$, then it is $-1$, and there is no other one.
:::

::: proof
Let $H \subseteq \Gamma$ be abelian. The matrices of $H$ commute, and each is unitary on $\mathbb{C}^{n+1}$. So they have a common eigenvector $v \in \mathbb{C}^{n+1}$, $v \ne 0$, with $hv = \chi(h)v$. Here $\chi \colon H \to \mathbb{C}^*$ is a homomorphism. Let $\chi(h) = 1$. Then $hv = v$, and since $h$ is real, it fixes $\operatorname{Re} v$ and $\operatorname{Im} v$. One of them is not $0$, so $h$ has the eigenvalue $1$ and $h = 1$. Hence $\chi$ is injective, and $H$ is isomorphic to a finite subgroup of $\mathbb{C}^*$. If it has $m$ elements, they are the $m$ roots of $z^m = 1$, a cyclic group.

An element $g$ of order $2$ has eigenvalues $\pm 1$, and $1$ is not allowed. So $g = -1$.
:::

::: example ex:scc-excluded (Groups that cannot occur)
$\mathbb{Z}/3 \times \mathbb{Z}/3$ is abelian and not cyclic. So it acts freely by isometries on no sphere, of any dimension. All abelian subgroups of the symmetric group $S_3$ are cyclic. But it has three elements of order $2$, so it cannot occur either. The group $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ of unit quaternions passes both tests, and it acts freely on $S^3$ by multiplication.
:::

::: check chk:scc-spherical
1. Which manifolds with $K = 1$ and dimension $4$ are complete and orientable?
2. The rotation of $\mathbb{R}^4$ by $90°$ in the plane of $x_1$, $x_2$ and by $180°$ in the plane of $x_3$, $x_4$ has no eigenvalue $1$. Does the group that it generates act freely on $S^3$?
3. Can a group of order $4$ with three elements of order $2$ be the fundamental group of a spherical space form?
:::
