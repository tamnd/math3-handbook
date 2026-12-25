---
title: Maps that keep the width
---

Linear symplectic maps do not squeeze balls. This section proves a converse: a linear isomorphism that never squeezes, in either direction, keeps $\omega_0$ up to the sign. The statement speaks only of balls, cylinders and inclusions, and it contains no form and no derivative. Chapter 11 uses it to show that a uniform limit of symplectic maps, if it is a diffeomorphism, is symplectic up to the sign.

## The theorem

A linear ball of radius $r$ is a set $A(B^{2n}(r))$ with $A \in \operatorname{Sp}(2n)$, and a linear cylinder of radius $R$ is a set $A(Z(R))$ with $A \in \operatorname{Sp}(2n)$. We say that a linear map $P$ squeezes if it maps some linear ball of radius $r$ into some linear cylinder of radius $R < r$. By @thm:slin-nonsqueezing a map with $P^*\omega_0 = \pm\omega_0$ does not squeeze, and neither does its inverse.

::: theorem thm:slin-rigidity (Linear rigidity) {lean="none: planned for the Lean file of this chapter"}
Let $n \ge 1$, and let $P$ be a linear isomorphism of $\mathbb{R}^{2n}$ such that neither $P$ nor $P^{-1}$ squeezes. Then $P^*\omega_0 = \omega_0$ or $P^*\omega_0 = -\omega_0$.
:::

Both conditions are needed. The map $P = 2 \cdot I$ does not squeeze, but $P^*\omega_0 = 4\omega_0$. Its inverse squeezes each ball. The next lemma deals with the sign.

::: lemma lem:slin-sign (One sign for all pairs) {lean="none: planned for the Lean file of this chapter"}
Let $T$ be a linear map of $\mathbb{R}^{2n}$ with $|\omega_0(Tu, Tv)| = |\omega_0(u, v)|$ for all $u$ and $v$. Then $T^*\omega_0 = \omega_0$ or $T^*\omega_0 = -\omega_0$.
:::

::: proof
The functions $f(u, v) = \omega_0(Tu, Tv)$ and $g(u, v) = \omega_0(u, v)$ are polynomials in the $4n$ coordinates of $u$ and $v$, and $(f - g)(f + g) = f^2 - g^2 = 0$ everywhere. If $f - g$ is not $0$ at some point, then it is not $0$ on a neighborhood of this point. There $f + g = 0$, and a polynomial that is zero on an open set is zero everywhere. So $f = g$ or $f = -g$.
:::

The plan for the theorem is as follows. If $P$ does not keep $|\omega_0|$, then its transposed matrix, or that of $P^{-1}$, lowers $\omega_0(u, v)$ from $1$ to $\pm\lambda^2$ with $0 < \lambda < 1$ for some pair. We take $u, v$ as the start of one symplectic basis, and their images, divided by $\lambda$, as the start of a second one. In these two bases $P$ multiplies the coordinates $q_1$ and $p_1$ by $\lambda$ and $\pm\lambda$. So it squeezes the unit ball into $Z(\lambda)$.

::: proof of thm:slin-rigidity
Let $T = P^{\mathsf T}$. If $T^*\omega_0 = \varepsilon\omega_0$ with $\varepsilon = \pm1$, then $PJ_0P^{\mathsf T} = \varepsilon J_0$. The inverse of both sides gives $J_0 = \varepsilon P^{\mathsf T}J_0P$, and so $P^*\omega_0 = \varepsilon\omega_0$. So by @lem:slin-sign it is enough to show that $|\omega_0(Tu, Tv)| = |\omega_0(u, v)|$ for all $u, v$. Suppose that this is false for a pair $u, v$.

*Step 1: the value goes down.* If $|\omega_0(Tu, Tv)| > |\omega_0(u, v)|$, we replace $P$ by $P^{-1}$ and the pair by $Tu, Tv$. The transposed matrix of $P^{-1}$ is $T^{-1}$, and it takes the new pair to $u, v$. The assumption on $P$ is the same for $P$ and $P^{-1}$. So we may assume that $|\omega_0(Tu, Tv)| < |\omega_0(u, v)|$.

*Step 2: the value is not zero.* The strict inequality stays true if we change $u$ and $v$ a little. The map $T$ is an isomorphism, so $\omega_0(Tu, Tv)$ is a polynomial in $u$ and $v$ that is not zero everywhere, and so it is not zero on any open set. After a small change of the pair $0 < |\omega_0(Tu, Tv)| < |\omega_0(u, v)|$. Divide $u$ by $\omega_0(u, v)$. Now
$$ \omega_0(u, v) = 1 , \qquad \omega_0(Tu, Tv) = \varepsilon\lambda^2 , \qquad 0 < \lambda < 1 , \quad \varepsilon = \pm1 . $$ {#eq:slin-rigidity-values}

*Step 3: two bases.* Let $e_1$ and $f_1$ be the vectors of the coordinates $q_1$ and $p_1$. By @thm:slin-adapted-basis the pair $u, v$ extends to a symplectic basis of $\mathbb{R}^{2n}$, so there is an $A \in \operatorname{Sp}(2n)$ with $Ae_1 = u$ and $Af_1 = v$. The vectors $Tu/\lambda$ and $\varepsilon Tv/\lambda$ also have the value $1$ under $\omega_0$. So there is an $A' \in \operatorname{Sp}(2n)$ with $A'e_1 = Tu/\lambda$ and $A'f_1 = \varepsilon Tv/\lambda$. Put $N = A^{\mathsf T}P(A'^{\mathsf T})^{-1}$. Then $N^{\mathsf T} = A'^{-1}TA$ satisfies
$$ N^{\mathsf T}e_1 = \lambda e_1 , \qquad N^{\mathsf T}f_1 = \varepsilon\lambda f_1 . $$ {#eq:slin-rigidity-rows}
The coordinate $q_1$ of $Nz$ is $\langle Nz, e_1 \rangle = \langle z, N^{\mathsf T}e_1 \rangle = \lambda q_1(z)$, and in the same way the coordinate $p_1$ of $Nz$ is $\varepsilon\lambda p_1(z)$. For $|z| < 1$ the sum of their squares is less than $\lambda^2$. So $N$ maps $B^{2n}(1)$ into $Z(\lambda)$, and
$$ P\bigl( (A'^{\mathsf T})^{-1}B^{2n}(1) \bigr) = (A^{\mathsf T})^{-1}N(B^{2n}(1)) \subseteq (A^{\mathsf T})^{-1}Z(\lambda) . $$
The matrices $(A'^{\mathsf T})^{-1}$ and $(A^{\mathsf T})^{-1}$ are symplectic. So $P$ squeezes, against the assumption.
:::

::: figure fig:slin-rigidity {fig=g16-slin-rigidity width=1.0}
The two bases in the proof of @thm:slin-rigidity, for $n = 1$. (a) The vectors $u$ and $v$ span a parallelogram of area $1$. (b) The images $Tu$ and $Tv$ span the small parallelogram of area $\lambda^2$. The vectors $Tu/\lambda$ and $Tv/\lambda$ span the large one of area $1$. (c) In the coordinates of the two bases $P$ maps the unit disc to the disc of radius $\lambda$.
:::

For $n = 1$ a cylinder is a disc, a linear ball is an ellipse, and the theorem says that $\det P = \pm1$. Areas are enough there. For $n \ge 2$ the volume does not give the result, as $\operatorname{diag}(\frac13, \frac13, 3, 3)$ in the order $(q_1, p_1, q_2, p_2)$ shows. In the notation of the proof, $T$ takes the pair of the vectors of $q_1$ and $p_1$ to a pair with the value $\frac19$, so $\lambda = \frac13$, and this map squeezes the unit ball into $Z(\frac13)$.

## Maps that keep the width of ellipsoids

::: corollary cor:slin-width-rigidity (Width and form) {lean="none: rests on the theorem of Williamson"}
Let $P$ be a linear isomorphism of $\mathbb{R}^{2n}$. Then $w_L(P(E)) = w_L(E)$ for each ellipsoid $E$ with the center $0$ exactly if $P^*\omega_0 = \omega_0$ or $P^*\omega_0 = -\omega_0$.
:::

::: proof
Let $P$ keep the width of the ellipsoids with the center $0$. For such an $E$ the set $P^{-1}(E)$ is an ellipsoid too, and $w_L(P^{-1}(E)) = w_L(P(P^{-1}(E))) = w_L(E)$. So $P^{-1}$ has the same property. Suppose that $P$ or $P^{-1}$, call it $K$, maps a linear ball $E$ of radius $r$ into a linear cylinder of radius $R$. A linear ball is an ellipsoid with the center $0$ and the width $\pi r^2$. The width of the cylinder is $\pi R^2$ by @eq:slin-width-ball. So $\pi r^2 = w_L(E) = w_L(K(E)) \le \pi R^2$, and $K$ does not squeeze. By @thm:slin-rigidity $P^*\omega_0 = \pm\omega_0$.

Conversely, a map in $\operatorname{Sp}(2n)$ keeps the width. Let $P^*\omega_0 = -\omega_0$, and let $C(q, p) = (q, -p)$. Then $PC$ is in $\operatorname{Sp}(2n)$. The map $C$ keeps the width: if $z \mapsto Az + b$ is affine symplectic and sends $B^{2n}(r)$ into $E$, then $z \mapsto CACz + Cb$ is affine symplectic and sends $B^{2n}(r) = C(B^{2n}(r))$ into $C(E)$. Since $C^2 = 1$, the widths of $E$ and $C(E)$ are equal. So $P = (PC)C$ keeps the width.
:::

The condition of the corollary is an equality of numbers, and such a condition can pass to a limit of maps. The condition $P^*\omega_0 = \pm\omega_0$ for the derivatives of a sequence of maps says nothing about a uniform limit, because the derivatives need not converge. This is the reason why the width is the better tool in Chapter 11.

::: check chk:slin-rigidity
1. Does $P = \operatorname{diag}(2, 1, 1, 1)$ on $\mathbb{R}^4$ squeeze, or does $P^{-1}$? Use the order $(q_1, p_1, q_2, p_2)$.
2. Which maps satisfy $P^*\omega_0 = -\omega_0$ for $n = 1$? What is their determinant for $n = 2$?
3. Where does the proof use that $T$ is an isomorphism?
:::
