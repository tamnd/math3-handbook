---
title: Discrete subgroups and tori
---

We keep the manifold $Y$, the fields $X_i$, the action $g^\tau$ and the point $x_0$ of @sec:larn-action. Two vectors $\tau$ and $\sigma$ have the same image under the orbit map $\Theta$ exactly when $\tau - \sigma$ moves $x_0$ to itself. So everything depends on the set
$$ \Gamma = \{\tau \in \mathbb{R}^n \mid g^\tau(x_0) = x_0\} . $$ {#eq:larn-stabilizer}

::: lemma lem:larn-stabilizer-discrete (The stabilizer is discrete)
$\Gamma$ is a closed subgroup of $\mathbb{R}^n$ that does not depend on the point $x_0 \in Y$. It is discrete: some ball about $0$ contains no element of $\Gamma$ except $0$.
:::

::: proof
First, $0 \in \Gamma$. For $\tau, \sigma \in \Gamma$ we have $g^{\tau - \sigma}(x_0) = g^{-\sigma}(g^\tau(x_0)) = g^{-\sigma}(x_0) = x_0$. So $\Gamma$ is a subgroup. It is closed as the inverse image of a point under the continuous map $\Theta$. Let $y = g^\sigma(x_0)$ be another point; by @lem:larn-open-orbit every point has this form. If $\tau \in \Gamma$, then $g^\tau(y) = g^\sigma(g^\tau(x_0)) = y$. By symmetry the stabilizers of $x_0$ and $y$ are equal. Finally, $\Theta$ is injective on a ball about $0$, since it is a local diffeomorphism. No $\tau \ne 0$ in this ball has $\Theta(\tau) = \Theta(0) = x_0$.
:::

::: lean lem:larn-stabilizer-discrete
:::

## All discrete subgroups of $\mathbb{R}^n$

::: proposition prop:larn-discrete-subgroups (Discrete subgroups)
Let $\Gamma$ be a discrete subgroup of $\mathbb{R}^n$. Then there are linearly independent vectors $v_1, \dots, v_d \in \Gamma$, with $0 \le d \le n$, such that
$$ \Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_d . $$ {#eq:larn-lattice}
:::

::: lean prop:larn-discrete-subgroups
:::

We call $v_1, \dots, v_d$ a basis of $\Gamma$. For $d = 0$ this means $\Gamma = \{0\}$. If $d = n$, then $\Gamma$ is a lattice in $\mathbb{R}^n$.

::: proof
First, a bounded set contains only finitely many elements of $\Gamma$. Otherwise some infinite sequence of different elements would converge, and the differences of its members would be elements of $\Gamma \setminus \{0\}$ as short as we like.

We use induction on $n$. For $n = 0$ there is nothing to prove, and for $\Gamma = \{0\}$ we take $d = 0$. Otherwise, let $v_1$ be a shortest vector of $\Gamma \setminus \{0\}$. It exists by the first step. Then $\Gamma \cap \mathbb{R}v_1 = \mathbb{Z}v_1$: if $cv_1 \in \Gamma$, subtract $mv_1$ with an integer $m$ such that $\lvert c - m\rvert \le \frac12$. The result is shorter than $v_1$, so it is $0$.

Let $\pi$ be the orthogonal projection of $\mathbb{R}^n$ onto the complement $v_1^\perp$, which has dimension $n - 1$. We claim that the group $\pi(\Gamma)$ is discrete. Let $w = \pi(\gamma) \ne 0$ with $\gamma \in \Gamma$. Then $\gamma = w + cv_1$, and after we subtract a multiple of $v_1$ we have $\lvert c\rvert \le \frac12$. Still $\gamma \ne 0$ is in $\Gamma$, so
$$ \lvert v_1\rvert^2 \le \lvert\gamma\rvert^2 = \lvert w\rvert^2 + c^2\lvert v_1\rvert^2 \le \lvert w\rvert^2 + \tfrac14\lvert v_1\rvert^2 . $$ {#eq:larn-projection}
So $\lvert w\rvert \ge \frac{\sqrt3}2\lvert v_1\rvert$ for all $w \ne 0$ in $\pi(\Gamma)$. This proves the claim.

By the induction hypothesis $\pi(\Gamma)$ has a basis $w_2, \dots, w_d$. Choose $v_j \in \Gamma$ with $\pi(v_j) = w_j$. The vectors $v_1, \dots, v_d$ are independent, since $w_2, \dots, w_d$ are independent and $\pi(v_1) = 0$. Let $\gamma \in \Gamma$. Then $\pi(\gamma) = \sum_{j \ge 2}m_jw_j$ with integers $m_j$. So $\gamma - \sum_{j \ge 2}m_jv_j$ lies in $\Gamma \cap \mathbb{R}v_1 = \mathbb{Z}v_1$.
:::

The step with the projection is the heart of the proof. The projection of a discrete group along a direction that contains no element of the group can fail to be discrete. For $\Gamma = \mathbb{Z}^2$, the projection onto the first axis along $(\sqrt2, -1)$ is $m_1 + m_2\sqrt2$, and these numbers are dense in $\mathbb{R}$. That is a consequence of @prop:vff-kronecker.

For $n = 1$ the proposition says that a discrete subgroup of $\mathbb{R}$ is $\mathbb{Z}v$. Every other subgroup of $\mathbb{R}$ is dense. You prove this with Lean in @exr:larn-lean.

Two bases $v$ and $v'$ of a lattice are related by $v_j = \sum_iA_{ij}v'_i$ with an integer matrix $A$ whose inverse is an integer matrix too. The group of these matrices is $\mathrm{GL}_n(\mathbb{Z})$. They are the integer matrices with determinant $\pm1$ (@fig:larn-lattice).

::: figure fig:larn-lattice {fig=c8-larn-lattice width=0.95}
(a) A lattice in $\mathbb{R}^2$ with the bases $v_1 = (2, 0.4)$, $v_2 = (0.6, 1.6)$ and $v_1$, $v_1 + v_2$. The two cells have the same area $2.96$. (b) The torus that arises when the opposite sides of the cell are glued. The sides become two closed curves.
:::

## The manifold is a torus times a plane

Let $T^d = (\mathbb{R}/2\pi\mathbb{Z})^d$, with the angles $\varphi_1, \dots, \varphi_d$ modulo $2\pi$.

::: theorem thm:larn-tori (Manifolds with n commuting fields)
Let $Y$ be a connected manifold of dimension $n$ with complete commuting fields $X_1, \dots, X_n$ that are independent at each point. Let $v_1, \dots, v_d$ be a basis of $\Gamma$, and let $v_{d + 1}, \dots, v_n$ complete it to a basis of $\mathbb{R}^n$. Then
$$ \Psi(\varphi, y) = g^{\tau(\varphi, y)}(x_0) , \qquad \tau(\varphi, y) = \sum_{j \le d}\frac{\varphi_j}{2\pi}v_j + \sum_{j > d}y_jv_j , $$ {#eq:larn-psi}
is a well-defined diffeomorphism from $T^d \times \mathbb{R}^{n - d}$ to $Y$. In the coordinates $(\varphi, y)$ each $X_i$ has constant components. $Y$ is compact if and only if $d = n$, and then $Y$ is diffeomorphic to $T^n$.
:::

::: proof
A change of $\varphi_j$ by $2\pi$ changes $\tau$ by $v_j \in \Gamma$, and the image does not change. So $\Psi$ is well defined. Let $\rho \colon \mathbb{R}^n \to T^d \times \mathbb{R}^{n - d}$ be the map that takes the first $d$ coordinates modulo $2\pi$, and let $L$ be the linear isomorphism $(\varphi, y) \mapsto \tau(\varphi, y)$ of $\mathbb{R}^n$. Then
$$ \Psi \circ \rho = \Theta \circ L . $$ {#eq:larn-psi-square}
Here $\rho$ and $\Theta \circ L$ are local diffeomorphisms, so $\Psi$ is smooth and a local diffeomorphism. It is surjective, since $\Theta$ is. It is injective: if $\Theta(L(z)) = \Theta(L(z'))$, then $L(z - z') \in \Gamma$. So $L(z - z')$ is an integer combination of $v_1, \dots, v_d$, that is $\rho(z) = \rho(z')$. A bijective local diffeomorphism is a diffeomorphism.

By @eq:larn-orbit-map the field $e_i$ on $\mathbb{R}^n$ is $\Theta$-related to $X_i$. The linear map $L^{-1}$ carries $e_i$ to a constant field. If $d < n$, the factor $\mathbb{R}^{n - d}$ is not compact, and so $Y$ is not compact.
:::

::: lean thm:larn-tori
:::

For the smoothness of $\Psi$ it is important that $\Theta$ is a local diffeomorphism. A smooth bijection need not have a smooth inverse, as $s \mapsto s^3$ shows.

::: example ex:larn-free-levels (Free motion on a torus and in space)
For the free particle in $\mathbb{R}^n$ the level $p = \text{const}$ has $\Gamma = \{0\}$ and $d = 0$. If the particle moves on the torus $Q = T^n$, the integrals $p_i$ are the same. But now $\Gamma = 2\pi\mathbb{Z}^n$, and the levels are tori. For $Q = \mathbb{R} \times S^1$ we get $d = 1$, a cylinder.
:::

::: check chk:larn-lattices
1. Is $\{m + n\sqrt2 \mid m, n \in \mathbb{Z}\}$ a discrete subgroup of $\mathbb{R}$? What does @prop:larn-discrete-subgroups say about it?
2. Find a basis of the group $\Gamma$ generated by $(2, 0)$, $(0, 2)$ and $(1, 1)$ in $\mathbb{R}^2$.
3. The sphere $S^2$ is compact, connected and of dimension 2. What does @thm:larn-tori say about fields on it?
:::
