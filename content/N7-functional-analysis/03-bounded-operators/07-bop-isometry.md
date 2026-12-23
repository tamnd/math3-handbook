---
title: Isometries and isomorphisms
---

The duals of Section 3.4 were found up to a linear bijection that keeps norms. Such a map makes two normed spaces the same for every question about norms.

::: definition def:bop-isometric-iso (Isometric isomorphism)
Let $X$ and $Y$ be normed spaces. An **isometric isomorphism** is a linear bijection $U \colon X \to Y$ with $\lVert U x \rVert = \lVert x \rVert$ for all $x \in X$. If one exists, $X$ and $Y$ are isometrically isomorphic, and we write $X \cong Y$.
:::

::: lean def:bop-isometric-iso
:::

An isometric isomorphism is an isomorphism of normed spaces with the constants $a = b = 1$ (@def:bsp-isomorphism). It is also an isometry of metric spaces (@def:ms-isometry), since $\lVert U x - U x' \rVert = \lVert x - x' \rVert$. Both $U$ and $U^{-1}$ have the norm $1$ when $X \ne \{0\}$. So far we have
$$ c_0^* \cong \ell^1 , \qquad (\ell^1)^* \cong \ell^\infty , \qquad (\ell^p)^* \cong \ell^q \ \ (1 < p < \infty) , $$
and $C(K)^*$ is isometrically isomorphic to the space of signed Radon measures on $K$.

## $\ell^2$ and $L^2[0, 1]$

A sequence space and a function space can be the same Hilbert space. The functions
$$ u_1 = 1 , \qquad u_{2k} = \sqrt2 \cos(2\pi k x) , \qquad u_{2k+1} = \sqrt2 \sin(2\pi k x) \qquad (k \ge 1) $$
form an orthonormal system in $L^2[0, 1]$. It is complete, by the completeness of the trigonometric system (@thm:hilb-trig-complete) after the change of variable $t = 2\pi x - \pi$, since $\cos nt$ and $\sin nt$ are linear combinations of $e^{int}$ and $e^{-int}$.

::: example ex:bop-ell2-l2 (An isometric isomorphism of $\ell^2$ onto $L^2[0, 1]$)
For $a \in \ell^2$ let $U a = \sum_{n \ge 1} a_n u_n$. By Parseval's identity (@thm:hilb-parseval), the series converges in $L^2[0, 1]$ and $\lVert U a \rVert = \lVert a \rVert_2$. Each $f \in L^2[0, 1]$ is $f = \sum_n \langle f, u_n \rangle u_n$, so $f = U a$ with $a_n = \langle f, u_n \rangle$, and $U$ is onto. So $U$ is an isometric isomorphism, and $\ell^2 \cong L^2[0, 1]$. For $f(x) = x$, $\langle f, u_1 \rangle = \frac12$, $\langle f, u_{2k} \rangle = 0$ and $\langle f, u_{2k+1} \rangle = -\sqrt2/(2\pi k)$. Then $\lVert a \rVert_2^2 = \frac14 + \sum_k 1/(2\pi^2 k^2) = \frac14 + \frac1{12} = \frac13 = \lVert f \rVert^2$.
:::

The same proof works for each separable Hilbert space of infinite dimension, with any complete orthonormal sequence (@thm:hilb-separable). Through $U$, each operator $T$ on $L^2[0, 1]$ becomes the operator $U^{-1} T U$ on $\ell^2$, an infinite matrix with the entries $\langle T u_j, u_i \rangle$. Another basis gives another matrix. Chapter 10 shows that the functions $\sqrt2 \sin(n\pi x)$ form a complete orthonormal system too, and in that basis $K$ is the diagonal matrix with the entries $1/(n^2 \pi^2)$.

The space $L^2[0, 1]$ is not isometrically isomorphic to $L^1[0, 1]$ or to $C[0, 1]$. An isometric isomorphism keeps strict convexity, which $L^2$ has and the other two do not (@prop:bsp-not-strictly-convex).

## Maps that keep norms but are not onto

A linear map that keeps norms is one to one, but it need not be onto. N3 calls such a map an isometric embedding (@def:ms-isometry).

::: proposition prop:bop-shift-isometry (The shift is not onto)
1. Let $X$ be a normed space of finite dimension. Each linear map $T \colon X \to X$ that keeps norms is an isometric isomorphism.
2. The right shift $S$ on $\ell^2$ keeps norms and is not onto. Moreover $S^* S = I$, and $S S^*$ is the orthogonal projection onto the closed subspace $\{ x : x_1 = 0 \}$.
:::

::: proof
1. If $T x = 0$, then $\lVert x \rVert = 0$, so $T$ is one to one. By the rank-nullity theorem, $T$ is onto.
2. Section 3.1 showed that $S$ keeps norms, and $e_1$ is not in its range. Also $S^* S x = x$. The map $P = S S^*$ replaces $x_1$ by $0$, so $P^2 = P$, its range is $\{ x : x_1 = 0 \}$, and $x - P x = x_1 e_1$ is orthogonal to that range.
:::

::: lean prop:bop-shift-isometry
:::

So the step from finite dimension to infinite dimension breaks the rule that one to one means onto, even for maps that keep norms. The same happens in $L^2[0, 1]$. The map $(W f)(x) = \sqrt2 f(2x)$ for $x \le \frac12$, and $(W f)(x) = 0$ for $x > \frac12$, keeps norms, since $\int_0^{1/2} 2 f(2x)^2 \, dx = \int_0^1 f(t)^2 \, dt$. Its range is the subspace of the functions that are $0$ on $(\frac12, 1]$.

## Unitary operators

A2 calls an operator $U$ on a complex inner product space of finite dimension unitary when it keeps inner products (@def:cip-unitary). On a Hilbert space $H$ the same word is used for an operator $U \in B(H)$ that is onto and keeps inner products, as in Chapter 2. In real scalars such a $U$ is also called orthogonal. By the polarization identity (@prop:cip-polarization), and its real form $\langle x, y \rangle = \frac14 (\lVert x + y \rVert^2 - \lVert x - y \rVert^2)$, a linear map keeps inner products exactly when it keeps norms. So a unitary operator is an isometric isomorphism of $H$ onto itself.

::: example ex:bop-unitary (Unitary operators on $L^2[0, 1]$)
The reflection $(R f)(x) = f(1 - x)$ is unitary, and $R^2 = I$. The operator $M_g$ is unitary when $|g| = 1$ almost everywhere, for example $g = 1$ on $[0, \frac12)$ and $g = -1$ on $[\frac12, 1]$. The right shift $S$ on $\ell^2$ and the map $W$ above are not unitary, since they are not onto.
:::

## From matrices to operators

This chapter has met three facts about matrices that fail for operators. A one to one operator need not be onto. The range of an operator need not be closed. A functional need not be bounded, and the dual of a space can be larger than the space, as for $C[0, 1]$. Other facts survive with a new proof. The norm of $V$ is still attained at a test function, and the inverse of $I - \lambda V$ is still a geometric series.

Chapters 8 to 10 continue this comparison. Chapter 8 defines the adjoint and the spectrum, and shows that $V$ has no eigenvalues. Chapter 9 studies compact operators such as $V$ and $K$, for which most of the theory of matrices survives. Chapter 10 proves the spectral theorem for compact self-adjoint operators, which diagonalizes $K$.

::: check chk:bop-isometry
1. Show that $(x_1, x_2, \ldots) \mapsto (x_2, x_1, x_4, x_3, \ldots)$ is a unitary operator on $\ell^2$.
2. Is the left shift $S^*$ an isometric embedding of $\ell^2$?
3. Find $\langle f, u_n \rangle$ for $f = \mathbb{1}_{[0, 1/2]}$ and $n = 1, 2, 3$, with the system $u_n$ of @ex:bop-ell2-l2.
:::
