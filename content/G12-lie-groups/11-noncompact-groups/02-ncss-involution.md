---
title: Cartan involutions
---

A real matrix is the sum of a skew part and a symmetric part. The map $\theta X = -X^T$ is $1$ on the first part and $-1$ on the second one, and it is an automorphism of $\mathfrak{sl}(n, \mathbb{R})$. We look for such a map on each semisimple algebra $\mathfrak{g}$. The Killing form says what "symmetric" means.

::: definition def:ncss-cartan-involution (Cartan involution)
A **Cartan involution** of $\mathfrak{g}$ is an automorphism $\theta$ with $\theta^2 = 1$ for which the symmetric form
$$ \kappa_\theta(X, Y) = -\kappa(X, \theta Y) $$ {#eq:ncss-kappa-theta}
is positive definite. Its eigenspaces are $\mathfrak{k} = \{X : \theta X = X\}$ and $\mathfrak{p} = \{X : \theta X = -X\}$.
:::

::: lean def:ncss-cartan-involution
:::

The form $\kappa_\theta$ is symmetric because automorphisms keep $\kappa$ (@prop:kill-iso). The identity is a Cartan involution exactly if $\kappa$ is negative definite. Then $\mathfrak{p} = 0$. By @thm:lhaa-compact-algebra this is the case of a compact Lie algebra.

::: lemma lem:ncss-brackets (The two parts) {lean="none: the proof is long and is left to a later pass"}
Let $\theta$ be a Cartan involution of $\mathfrak{g}$.

1. $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$, with $[\mathfrak{k}, \mathfrak{k}] \subseteq \mathfrak{k}$, $[\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p}$ and $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$.
2. $\kappa$ is negative definite on $\mathfrak{k}$ and positive definite on $\mathfrak{p}$, and $\kappa(\mathfrak{k}, \mathfrak{p}) = 0$.
3. The transpose of $\operatorname{ad} X$ for $\kappa_\theta$ is $-\operatorname{ad}\theta X$. So $\operatorname{ad} X$ is skew for $X \in \mathfrak{k}$ and symmetric for $X \in \mathfrak{p}$.
4. $\theta$ keeps each simple ideal of $\mathfrak{g}$, and it is $1$ on an ideal exactly if this ideal is compact.
:::

::: proof
1\. Write $X = \frac12(X + \theta X) + \frac12(X - \theta X)$. The brackets follow from $\theta[X, Y] = [\theta X, \theta Y]$.

2\. On $\mathfrak{k}$ we have $\kappa = -\kappa_\theta$, and on $\mathfrak{p}$ we have $\kappa = \kappa_\theta$. For $X \in \mathfrak{k}$ and $Y \in \mathfrak{p}$ the number $\kappa(X, Y) = \kappa(\theta X, \theta Y) = -\kappa(X, Y)$ is $0$.

3\. By the invariance of $\kappa$ we get $\kappa_\theta([X, Y], Z) = -\kappa([X, Y], \theta Z) = \kappa(Y, [X, \theta Z]) = \kappa(Y, \theta[\theta X, Z]) = \kappa_\theta(Y, -[\theta X, Z])$.

4\. Let $\mathfrak{s}$ be a simple ideal. Then $\theta\mathfrak{s}$ is a simple ideal. If it is not $\mathfrak{s}$, then $\kappa(\mathfrak{s}, \theta\mathfrak{s}) = 0$ (@thm:kill-simple-ideals), so $\kappa_\theta = 0$ on $\mathfrak{s}$, a contradiction. If $\theta = 1$ on $\mathfrak{s}$, then $\kappa$ is negative definite there. Conversely, let $\kappa$ be negative definite on $\mathfrak{s}$. By part 2 no $X \ne 0$ in $\mathfrak{s}$ has $\theta X = -X$, so $\theta = 1$ on $\mathfrak{s}$.
:::

For matrices there is a formula for $\theta$.

::: proposition prop:ncss-star (Algebras of matrices) {lean="none: the proof is long and is left to a later pass"}
Let $\mathfrak{g} \ne 0$ be a real Lie algebra of complex $n \times n$ matrices with center $0$ that contains $X^*$ with each $X$. Then $\mathfrak{g}$ is semisimple, and $\theta X = -X^*$ is a Cartan involution.
:::

::: proof
The map $\theta$ is an automorphism of $\mathfrak{g}$, since $-[X, Y]^* = [X^*, Y^*]$. On $\mathfrak{g}$ use the inner product $\langle X, Y \rangle = \operatorname{Re}\operatorname{tr}(XY^*)$. Then $\langle [X, Y], Z \rangle = \operatorname{Re}\operatorname{tr}(XYZ^* - YXZ^*) = \langle Y, [X^*, Z] \rangle$, so $\operatorname{ad} X^*$ is the transpose of $\operatorname{ad} X$. Hence $-\kappa(X, \theta X) = \operatorname{tr}(\operatorname{ad} X\,(\operatorname{ad} X)^T)$ is the sum of the squares of the entries of $\operatorname{ad} X$ in an orthonormal basis. It is positive unless $X$ is in the center $0$. So $\kappa$ is not degenerate, $\mathfrak{g}$ is semisimple (@thm:kill-cartan-semisimple), and $\kappa_\theta$ is positive definite.
:::

::: example ex:ncss-involutions (Two involutions)
1. In $\mathfrak{sl}(2, \mathbb{R})$ write $X = \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix}$. By @prop:kill-sl-n
$$ \kappa(X, X) = 4\operatorname{tr}(X^2) = 8(x^2 + y^2 - z^2) . $$ {#eq:ncss-kappa-sl2}
Here $\mathfrak{k}$ is the $z$-axis and $\mathfrak{p}$ is the plane $z = 0$ (@fig:ncss-involution). Any other line inside the cone $\kappa = 0$, with its orthogonal plane for $\kappa$, belongs to another Cartan involution.
2. The complex algebra $\mathfrak{sl}(n, \mathbb{C})$ is also a real algebra. There $\mathfrak{k} = \mathfrak{su}(n)$, and $\mathfrak{p} = i\,\mathfrak{su}(n)$ is the space of the Hermitian matrices of trace $0$.
:::

::: figure fig:ncss-involution {fig=g12-ncss-involution width=0.62}
The algebra $\mathfrak{sl}(2, \mathbb{R})$ in the coordinates of @eq:ncss-kappa-sl2, with the cone $\kappa(X, X) = 0$. The line $\mathfrak{k}$ lies inside the cone, where $\kappa < 0$. The plane $\mathfrak{p}$ meets it only in $0$.
:::

## Existence {#sec:ncss-existence}

The complexification of $\mathfrak{g}$ has a [[compact-real-form]] (@thm:ccls-compact-form). We turn this form until it fits $\mathfrak{g}$.

::: theorem thm:ncss-exists (Cartan involutions exist) {lean="none: the proof needs the compact real form of a complex Lie algebra, which this library has not stated yet"}
Each real semisimple Lie algebra $\mathfrak{g} \ne 0$ has a Cartan involution.
:::

*Plan:* $\mathfrak{g}$ and the compact form give two conjugations $\sigma$ and $\tau$ of $\mathfrak{g}_{\mathbb{C}}$. If they commute, $\tau$ keeps $\mathfrak{g}$ and is the involution. If not, their product $N = \sigma\tau$ is not its own inverse. It is self-adjoint, and a root of $N^2$ repairs $\tau$.

::: proof
*The two conjugations.* Let $\mathfrak{l} = \mathfrak{g}_{\mathbb{C}}$. Its Killing form is the complex bilinear extension of $\kappa$, and we write $\kappa$ for it. It is not degenerate, so $\mathfrak{l}$ is semisimple. Let $\sigma(X + iY) = X - iY$ for $X, Y \in \mathfrak{g}$. By @thm:ccls-compact-form there is a real subalgebra $\mathfrak{u}$ with $\mathfrak{l} = \mathfrak{u} \oplus i\mathfrak{u}$ on which $\kappa$ is negative definite. Let $\tau(U + iV) = U - iV$ for $U, V \in \mathfrak{u}$. Both maps are antilinear, keep brackets and have the square $1$. If $\omega$ is one of them, then $\operatorname{ad}\omega x = \omega\operatorname{ad} x\,\omega$, so $\kappa(\omega x, \omega y) = \overline{\kappa(x, y)}$. The form $\langle x, y \rangle = -\kappa(x, \tau y)$ is Hermitian, and $\langle U + iV, U + iV \rangle = -\kappa(U, U) - \kappa(V, V)$. So it is positive definite.

*The operator $N$.* The map $N = \sigma\tau$ is a complex linear automorphism of $\mathfrak{l}$, and $N^{-1} = \tau\sigma$. It is self-adjoint: $\langle Nx, y \rangle = -\kappa(Nx, \tau y) = -\kappa(x, \tau\sigma\tau y) = \langle x, Ny \rangle$. So there is a basis $x_1, \dots, x_m$ of $\mathfrak{l}$ with $Nx_i = \lambda_ix_i$ and real $\lambda_i \ne 0$. For $t \in \mathbb{R}$ let $P^t$ be the linear map with $P^tx_i = |\lambda_i|^{2t}x_i$. Then $P^sP^t = P^{s + t}$, $P^1 = N^2$, and $P^t$ commutes with $N$.

*$P^t$ is an automorphism.* Let $[x_i, x_j] = \sum_k c_{ijk}x_k$. Apply $N$: if $c_{ijk} \ne 0$, then $\lambda_i\lambda_j = \lambda_k$. So $|\lambda_i|^{2t}|\lambda_j|^{2t} = |\lambda_k|^{2t}$, and $P^t[x_i, x_j] = [P^tx_i, P^tx_j]$.

*Conjugation by $\sigma$ and $\tau$.* We have $\tau N\tau = \tau\sigma = N^{-1}$ and $\sigma N\sigma = \tau\sigma = N^{-1}$. So $\tau$ and $\sigma$ take the eigenspace of $N^2$ for the number $\mu > 0$ to the one for $\mu^{-1}$. Hence $\tau P^t\tau = P^{-t}$ and $\sigma P^t\sigma = P^{-t}$.

*The repaired conjugation.* Let $\tau' = P^{1/4}\tau P^{-1/4}$. This is the conjugation for the compact real form $P^{1/4}\mathfrak{u}$. As $\tau P^{-1/4} = P^{1/4}\tau$, we get $\tau' = P^{1/2}\tau$. Therefore $\sigma\tau' = \sigma P^{1/2}\tau = P^{-1/2}N$ and $\tau'\sigma = P^{1/2}\tau\sigma = P^{1/2}N^{-1}$. The two are equal, because $N^2 = P$. So $\tau'$ commutes with $\sigma$ and keeps $\mathfrak{g} = \{x : \sigma x = x\}$. Let $\theta$ be the restriction of $\tau'$ to $\mathfrak{g}$, an automorphism with $\theta^2 = 1$. For $X \ne 0$ in $\mathfrak{g}$ let $y = P^{-1/4}X$. Then $-\kappa(X, \theta X) = -\kappa(P^{1/4}y, P^{1/4}\tau y) = \langle y, y \rangle > 0$.
:::

## Uniqueness {#sec:ncss-uniqueness}

The same trick, now inside $\mathfrak{g}$, compares two Cartan involutions.

::: theorem thm:ncss-conjugate (Cartan involutions are conjugate) {lean="none: the proof is long and is left to a later pass"}
Let $\theta$ and $\theta'$ be Cartan involutions of $\mathfrak{g}$. There is an $X \in \mathfrak{g}$ with $\theta' = \varphi\theta\varphi^{-1}$ for $\varphi = e^{\operatorname{ad} X}$.
:::

::: proof
*The operator.* Let $N = \theta'\theta$, so $N^{-1} = \theta\theta'$. As above, $\kappa_\theta(NY, Z) = -\kappa(Y, \theta\theta'\theta Z) = \kappa_\theta(Y, NZ)$. So $N$ has a basis of eigenvectors in $\mathfrak{g}$, and as above we get automorphisms $P^t$ of $\mathfrak{g}$ with $P^1 = N^2$. The derivative $D$ of $P^t$ at $t = 0$ is a derivation, so $D = \operatorname{ad} Z$ with $Z \in \mathfrak{g}$ (@thm:kill-derivations-inner), and $P^t = e^{t\operatorname{ad} Z}$. Let $X = \frac14Z$ and $\varphi = P^{1/4} = e^{\operatorname{ad} X}$.

*Commuting involutions.* Both $\theta$ and $\theta'$ conjugate $N$ to $N^{-1}$, and so $P^t$ to $P^{-t}$. Hence $\theta'' = \varphi\theta\varphi^{-1} = P^{1/2}\theta$. Now $\theta'\theta'' = P^{-1/2}N$ and $\theta''\theta' = P^{1/2}N^{-1}$ are equal. So $\theta''$ and $\theta'$ commute, and both are Cartan involutions.

*They are equal.* If not, there is a vector $Y \ne 0$ on which one of them is $1$ and the other one is $-1$. The first says that $\kappa(Y, Y) < 0$, and the second says that $\kappa(Y, Y) > 0$. This is a contradiction, so $\theta' = \theta''$.
:::

So the numbers $\dim\mathfrak{k}$ and $\dim\mathfrak{p}$ depend only on $\mathfrak{g}$, and by @lem:ncss-brackets they are the signature of $\kappa$.

::: corollary cor:ncss-compact-forms (Compact real forms are conjugate) {lean="none: the proof needs the conjugacy of Cartan involutions, which this library has not stated yet"}
Let $\mathfrak{u}_1$ and $\mathfrak{u}_2$ be compact real forms of a complex semisimple Lie algebra $\mathfrak{l} \ne 0$. There is an $x \in \mathfrak{l}$ with $e^{\operatorname{ad} x}\mathfrak{u}_1 = \mathfrak{u}_2$.
:::

::: proof
Let $\mathfrak{l}_{\mathbb{R}}$ be $\mathfrak{l}$ as a real Lie algebra. The trace of a complex linear map over $\mathbb{R}$ is twice the real part of its trace over $\mathbb{C}$. So the Killing form of $\mathfrak{l}_{\mathbb{R}}$ is $2\operatorname{Re}\kappa$. It is not degenerate. The algebra $\mathfrak{u}_j$ is compact with center $0$, so $\kappa$ is negative definite on it (@thm:lhaa-compact-algebra). Let $\tau_j$ be the conjugation of $\mathfrak{l}$ for $\mathfrak{u}_j$. It is an automorphism of $\mathfrak{l}_{\mathbb{R}}$ with $\tau_j^2 = 1$, and $-2\operatorname{Re}\kappa(x, \tau_jx) > 0$ for $x \ne 0$, as in the proof of @thm:ncss-exists. So $\tau_1$ and $\tau_2$ are Cartan involutions of $\mathfrak{l}_{\mathbb{R}}$. By @thm:ncss-conjugate $\tau_2 = \varphi\tau_1\varphi^{-1}$ with $\varphi = e^{\operatorname{ad} x}$, and $\mathfrak{u}_2$, the fixed set of $\tau_2$, is $\varphi\mathfrak{u}_1$.
:::

::: check chk:ncss-involution
1. Find $\mathfrak{k}$ and $\mathfrak{p}$ for $\mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$.
2. Show that $X \mapsto DXD$ with $D = \operatorname{diag}(1, -1)$ is an involution of $\mathfrak{sl}(2, \mathbb{R})$ but not a Cartan involution.
:::
