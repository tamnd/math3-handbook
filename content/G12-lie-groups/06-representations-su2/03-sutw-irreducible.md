---
title: The representations V_m
---

The group $SU(2)$ consists of the matrices
$$ g = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix} , \qquad |a|^2 + |b|^2 = 1 . $$ {#eq:sutw-element}
It acts on the column vectors $z = (z_1, z_2)$ of $\mathbb{C}^2$, and so on functions of $z$. For $m \ge 0$ let $V_m$ be the space of the homogeneous polynomials of degree $m$ in $z_1, z_2$, with
$$ (gp)(z) = p(g^{-1}z) = p(\bar a z_1 - bz_2, \; \bar b z_1 + az_2) . $$ {#eq:sutw-action}
We met this space in @ex:lcor-su2-reps. The inverse makes it a representation: $(g(hp))(z) = (hp)(g^{-1}z) = p(h^{-1}g^{-1}z) = ((gh)p)(z)$. Its dimension is $m + 1$. We take the basis
$$ p_j = \frac{z_2^{m - j}(-z_1)^j}{\sqrt{(m - j)! \, j!}} , \qquad j = 0, 1, \dots, m . $$ {#eq:sutw-basis}

The diagonal matrices $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ form a circle $T$ in $SU(2)$. They replace $z_1$ by $e^{-it}z_1$ and $z_2$ by $e^{it}z_2$, so
$$ d(t)p_j = e^{i(m - 2j)t}p_j . $$ {#eq:sutw-torus-action}
The numbers $m, m - 2, \dots, -m$ are the [weights]{.idx} of $V_m$, and $p_j$ is a weight vector of the weight $m - 2j$.

## The action of the Lie algebra

For $X \in \mathfrak{su}(2)$ and $v$ in a representation we write $Xv$ for the derivative of $\exp(tX)v$ at $t = 0$. This is a [[lie-representation|representation]] of $\mathfrak{su}(2)$. Each matrix in $\mathfrak{sl}(2, \mathbb{C})$ is $X + iY$ with unique $X, Y \in \mathfrak{su}(2)$ (@eq:gliea-skew-hermitian), and by $(X + iY)v = Xv + i(Yv)$ the algebra $\mathfrak{sl}(2, \mathbb{C})$ acts too. On $V_m$ the chain rule gives $Xp = -(Xz)_1\,\partial p/\partial z_1 - (Xz)_2\,\partial p/\partial z_2$. For the matrices $H, E, F$ of @eq:lgp-sl2-brackets this is
$$ H = -z_1\frac{\partial}{\partial z_1} + z_2\frac{\partial}{\partial z_2} , \qquad E = -z_2\frac{\partial}{\partial z_1} , \qquad F = -z_1\frac{\partial}{\partial z_2} . $$ {#eq:sutw-operators}
We apply this to the basis and get
$$ Hp_j = (m - 2j)p_j , \quad Ep_j = \sqrt{j(m - j + 1)}\,p_{j-1} , \quad Fp_j = \sqrt{(j + 1)(m - j)}\,p_{j+1} , $$ {#eq:sutw-ladder}
where $p_{-1} = p_{m+1} = 0$ (@fig:sutw-weights). The sign in @eq:sutw-basis makes these factors positive, and the square roots make $E$ and $F$ adjoint to each other.

::: figure fig:sutw-weights {fig=g12-sutw-weights width=0.9}
The weights of $V_4$ on a line. $E$ goes two steps up and $F$ goes two steps down. The numbers are the factors of @eq:sutw-ladder.
:::

::: proposition prop:sutw-scalar-product (The scalar product)
The scalar product on $V_m$ for which $p_0, \dots, p_m$ is an orthonormal basis is invariant under $SU(2)$.
:::

::: proof
By @eq:sutw-ladder $H$ is self-adjoint and $E^* = F$. A matrix in $\mathfrak{su}(2)$ is $X = isH + \beta E - \bar\beta F$ with $s \in \mathbb{R}$ and $\beta \in \mathbb{C}$. So $X^* = -isH + \bar\beta F - \beta E = -X$ on $V_m$. Hence $\exp X$ acts by a unitary map. The exponentials generate the connected group $SU(2)$ (@lem:lgp-generated).
:::

## The classification

::: theorem thm:sutw-irreducible (The irreducible representations)
1. Each $V_m$ is an irreducible representation of $SU(2)$.
2. Each irreducible complex representation of $SU(2)$ of finite dimension is isomorphic to exactly one $V_m$.
3. The representation $V_m$ comes from a representation of $SO(3)$ exactly if $m$ is even. The spaces $V_{2l}$ with $l \ge 0$, of dimension $2l + 1$, are all irreducible complex representations of $SO(3)$ of finite dimension.
:::

::: proof
*Part 1.* Let $U \ne 0$ be an invariant subspace of $V_m$. For $u \in U$ the derivative $Xu$ of a curve in $U$ is in $U$. So $H$, $E$ and $F$ keep $U$. An eigenvector of $H$ in $U$ is a multiple of some $p_j$, because the eigenvalues $m - 2j$ are different. By @eq:sutw-ladder $E$ and $F$ lead from $p_j$ to all other $p_k$. So $U = V_m$.

*Part 2.* Let $V$ be irreducible of finite dimension. The homomorphism $SU(2) \to GL(V)$ is smooth (@thm:gexp-continuous-smooth), so $\mathfrak{sl}(2, \mathbb{C})$ acts on $V$. If this algebra keeps a subspace $U$, then each $\exp X$ with $X \in \mathfrak{su}(2)$ keeps $U$. These elements generate $SU(2)$, because it is connected, so $U = 0$ or $U = V$. Hence $V$ is an irreducible module of $\mathfrak{sl}(2, \mathbb{C})$. By part 1, applied to the algebra, $V_m$ is irreducible too. By @thm:sltw-classification there is one irreducible module in each dimension up to isomorphism. So with $m = \dim V - 1$ there is a linear bijection $A \colon V_m \to V$ that commutes with the algebra. Then $A$ commutes with $\exp X$ for $X \in \mathfrak{su}(2)$, and so with all of $SU(2)$. Different $m$ give different dimensions.

*Part 3.* The homomorphism $\rho \colon SU(2) \to SO(3)$ is onto and has the kernel $\{1, -1\}$ (@thm:lgp-su2-so3). The element $-1$ acts on $V_m$ by $p(z) \mapsto p(-z) = (-1)^mp(z)$. If the action of $g$ depends only on $\rho(g)$, then $-1$ acts as $1$, so $m$ is even. Conversely, let $m$ be even. Then $\rho(g) \mapsto (g \text{ on } V_m)$ is a well-defined homomorphism. It is continuous, because $SU(2)$ is compact, so a set in $SO(3)$ is closed if its preimage under $\rho$ is closed. A representation of $SO(3)$ and its composite with $\rho$ have the same invariant subspaces, so part 2 gives the last claim.
:::

Two steps connect the group and the algebra, and they have different needs. A subspace that the algebra keeps is kept by the group, because $SU(2)$ is connected. The other step, from a representation of an algebra to one of a group, needs a simply connected group (@thm:lcor-integrate). The proof does not use it, because the polynomials already give the representations of the group.

By @cor:lhaa-complete-reducibility each representation $V$ of $SU(2)$ of finite dimension is a sum of spaces $V_m$. We write $V \cong \bigoplus_m a_mV_m$, where $a_m$ is the multiplicity of $V_m$. The theorem speaks about finite dimension only. Chapter 7 proves that a compact group has no irreducible unitary representation of infinite dimension. We do not use this here.

## The rotations

We fix the map $\rho$. To the point $(x, y, z) \in \mathbb{R}^3$ belongs the matrix
$$ M(x, y, z) = \begin{pmatrix} iz & -y + ix \\ y + ix & -iz \end{pmatrix} \in \mathfrak{su}(2) , \qquad M(\rho(g)v) = g\,M(v)\,g^{-1} . $$ {#eq:sutw-rotation}
This is the map of @thm:lgp-su2-so3 for the right-handed orthonormal basis $-k, j, i$ of the imaginary quaternions: $M(x, y, z)$ is the matrix of the quaternion $-xk + yj + zi$ in @eq:lgp-quaternion-matrix. So $\cos\frac\theta2 + \sin\frac\theta2\,\mathbf{n}$ goes to the turn by $\theta$ about $\mathbf{n}$. In particular
$$ d(t) \mapsto \text{the turn by } 2t \text{ about the } z\text{-axis} , \qquad r(\beta) = \begin{pmatrix} \cos\frac\beta2 & -\sin\frac\beta2 \\ \sin\frac\beta2 & \cos\frac\beta2 \end{pmatrix} \mapsto \text{the turn by } \beta \text{ about the } y\text{-axis} . $$ {#eq:sutw-turns}

::: pitfall pit:sutw-half-angle (The factor 2)
The parameter $t$ of $d(t)$ is half of the angle of the rotation. The weight $m - 2j$ of $V_m$ belongs to $e^{i(m - 2j)t}$. In terms of the angle $\theta = 2t$ this is $e^{i(m/2 - j)\theta}$, and $m/2 - j$ is an integer exactly if $m$ is even.
:::

::: example ex:sutw-small ($V_1$ and $V_2$)
For $m = 1$ the basis is $p_0 = z_2$, $p_1 = -z_1$. By @eq:sutw-action $gp_0 = \bar bz_1 + az_2 = ap_0 - \bar bp_1$ and $gp_1 = bp_0 + \bar ap_1$. So the matrix of $g$ is $g$ itself, and $V_1 \cong \mathbb{C}^2$.

For $m = 2$ the space $V_2$ is isomorphic to $\mathbb{C}^3$ with the rotations $\rho(g)$. Written as linear functions on $\mathbb{R}^3$, the basis is
$$ p_0 = -\tfrac{1}{\sqrt2}(x - iy) , \qquad p_1 = z , \qquad p_2 = \tfrac{1}{\sqrt2}(x + iy) . $$ {#eq:sutw-linear-functions}
The turn by $\theta$ about the $z$-axis takes the function $x - iy$ to $e^{i\theta}(x - iy)$, so its weight is $2$.
:::

::: check chk:sutw-irreducible
1. Which $V_m$ are representations of $SO(3)$, and what are their dimensions?
2. Find the weights of $V_3$, and compute $EFp_0$.
3. Is the real space of the real polynomials of degree $m$ in $z_1, z_2$ invariant under $SU(2)$?
:::
