---
title: Linking
---

Two rings of a chain cannot be pulled apart. Two curves in space are closed, disjoint and of dimension $1 + 1 < 3$, so they have no intersection number. But if one curve bounds a disc, the other one can cross this disc. The number of crossings with signs does not depend on the disc. We define it by a degree, which needs no disc.

## The number

::: definition def:oint-linking-number (Linking number) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $K$ and $L$ be compact oriented manifolds without boundary of the dimensions $k$ and $l$, with $k + l \geq 1$. Let them be disjoint submanifolds of $\mathbb{R}^{k + l + 1}$. The **linking number** of $K$ and $L$ is the degree
$$ \operatorname{lk}(K, L) = \deg \lambda , \qquad \lambda \colon K \times L \to S^{k + l} , \quad \lambda(x, y) = \frac{y - x}{|y - x|} . $$ {#eq:oint-linking}
Here $K \times L$ has the product orientation. For two disjoint continuous maps $K \to \mathbb{R}^{k + l + 1}$ and $L \to \mathbb{R}^{k + l + 1}$ the number is defined by the same formula.
:::

*It is an invariant.* If both maps move continuously and stay disjoint from each other, then $\lambda$ changes by a homotopy, and the number stays the same. A curve may even cross itself on the way.

*It is almost symmetric.* The map $(y, x) \mapsto (x - y)/|x - y|$ is the exchange of the factors, followed by $\lambda$ and by the antipodal map. These have the signs $(-1)^{kl}$ and $(-1)^{k + l + 1}$ (@prop:drc-antipodal). So
$$ \operatorname{lk}(L, K) = (-1)^{(k + 1)(l + 1)} \operatorname{lk}(K, L) . $$ {#eq:oint-linking-swap}
For two curves in $\mathbb{R}^3$ the sign is $+1$.

::: proposition prop:oint-linking-bound (Linking and a bounding manifold) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $K$ and $L$ be as in @def:oint-linking-number. Let $W$ be a compact oriented manifold of dimension $k + 1$ with $\partial W = K$, and let $F \colon W \to \mathbb{R}^{k + l + 1}$ be a smooth map that is the inclusion on $K$ and is transverse to $L$. Then
$$ \operatorname{lk}(K, L) = (-1)^{k + 1} \sum_{F(w) \in L} \operatorname{sign}(w) , $$ {#eq:oint-linking-bound}
where $\operatorname{sign}(w)$ is the preimage orientation: $dF(T_wW)$ first, then $T L$. In particular, if $K$ bounds a compact oriented $W \subset \mathbb{R}^{k + l + 1} \setminus L$, then $\operatorname{lk}(K, L) = 0$.
:::

::: proof
Let $\Psi \colon W \times L \to \mathbb{R}^{k + l + 1}$, $\Psi(w, y) = y - F(w)$. Both sides have the dimension $k + l + 1$. The boundary of $W \times L$ is $K \times L$ with the product orientation, since the outward vector of $W$ comes first. There $\Psi$ has no zero, and $\Psi/|\Psi| = \lambda$. The zeros of $\Psi$ are the pairs $(w, F(w))$ with $F(w) \in L$. Let the columns of $A$ and $C$ be the images of positive bases of $T_wW$ and $T_yL$. Then $d\Psi$ has the matrix $\begin{pmatrix} -A & C \end{pmatrix}$, and
$$ \det \begin{pmatrix} -A & C \end{pmatrix} = (-1)^{k + 1} \det \begin{pmatrix} A & C \end{pmatrix} . $$
This is not $0$, since $F \pitchfork L$. The sign of $\det \begin{pmatrix} A & C \end{pmatrix}$ is $\operatorname{sign}(w)$. So the claim is @lem:oint-direction for $\Psi$.
:::

For a curve $K$ in $\mathbb{R}^3$ the factor is $+1$: *the linking number counts how often $L$ passes through a surface bounded by $K$, with signs*. @fig:oint-linking shows a disc. By the right-hand rule, a passage is positive if $L$ goes in the direction of the thumb while the fingers follow $K$.

::: figure fig:oint-linking {fig=g9-oint-linking width=0.95}
The curve $K$ bounds a disc. (a) $L$ passes once through the disc, with the sign $+1$. So $\operatorname{lk}(K, L) = 1$. (b) $L$ passes twice, with the signs $+1$ and $-1$. So $\operatorname{lk}(K, L) = 0$, and here $L$ can be pulled out.
:::

## The integral of Gauss

A degree is an integral by @lem:oint-degree-homology. For curves this gives a formula that Gauss wrote down in 1833.

Let $K$ and $L$ be closed curves in $\mathbb{R}^3$ with the parametrizations $x(s)$ and $y(t)$. The area form of $S^2$ is $\sigma_u(a, b) = \det(u, a, b)$, and its integral is $4\pi$. Let $r = y(t) - x(s)$, so $\lambda = r/|r|$. The derivatives of $\lambda$ are those of $r$ divided by $|r|$, plus multiples of $r$, which do not matter in the determinant. So
$$ \lambda^* \sigma (\partial_s, \partial_t) = \frac{\det(r, \partial_s r, \partial_t r)}{|r|^3} = \frac{\det(y - x, -x', y')}{|y - x|^3} = \frac{\det(x - y, x', y')}{|x - y|^3} . $$
Hence
$$ \operatorname{lk}(K, L) = \frac{1}{4\pi} \oint_K \oint_L \frac{\det \bigl( x(s) - y(t), \, x'(s), \, y'(t) \bigr)}{|x(s) - y(t)|^3} \, dt \, ds . $$ {#eq:oint-gauss}
This is the **Gauss linking integral**. The right side is an integer, although nothing in the formula shows this.

::: example ex:oint-hopf-link (The Hopf link)
Let $K$ be the unit circle $x(s) = (\cos s, \sin s, 0)$, and let $L$ be the circle $y(t) = (1 + \cos t, 0, \sin t)$ through its centre. They are disjoint.

*By the disc.* $K$ is the boundary of the unit disc with the basis $(\mathbf{e}_1, \mathbf{e}_2)$. $L$ meets the plane $z = 0$ at $t = 0$ in $(2, 0, 0)$, outside the disc, and at $t = \pi$ in $\mathbf{0}$. There $y'(\pi) = (0, 0, -1)$, so the sign is that of $\det(\mathbf{e}_1, \mathbf{e}_2, -\mathbf{e}_3) = -1$. By @prop:oint-linking-bound $\operatorname{lk}(K, L) = -1$. If $L$ runs in the other direction, the number is $1$.

*By the integral.* A computation of the determinant and of the distance gives
$$ \operatorname{lk}(K, L) = \frac{1}{4\pi} \int_0^{2\pi} \!\! \int_0^{2\pi} \frac{\cos t - \cos s - \cos s \cos t}{\bigl( 3 + 2\cos t - 2\cos s \, (1 + \cos t) \bigr)^{3/2}} \, dt \, ds . $$ {#eq:oint-hopf-integral}
The function is smooth and periodic, so the trapezoidal rule converges fast. With $64$ points in each direction the program of Section 4.9 finds $-1.000000000000$.
:::

::: example ex:oint-spheres-link (A point and a sphere)
The definition also covers a sphere $K = S^{k}$ in $\mathbb{R}^{k + 1}$ and $l = 0$, so $L$ is a finite set of signed points. For one point $y$ with the sign $+1$ in the open ball, @prop:oint-linking-bound for the ball $W$ gives $\operatorname{lk}(S^k, y) = (-1)^{k + 1}$, and for $y$ outside the ball it is $0$. With the other order @eq:oint-linking-swap gives $\operatorname{lk}(y, S^k) = (-1)^{k+1}(-1)^{k + 1} = 1$. This is the winding number of $S^k$ around $y$. So the winding number is a case of linking, and @def:mint-winding-number is its value modulo $2$.
:::

::: pitfall pit:oint-linking (A curve that passes through the other one)
Two curves in $\mathbb{R}^3$ must stay disjoint from each other during a motion. If a strand of $L$ passes once through $K$, then $\operatorname{lk}(K, L)$ changes by $1$ or $-1$. Indeed, $L$ gains or loses one crossing with a disc bounded by $K$. For two curves the order of $K$ and $L$ does not matter. In other dimensions it can, by the sign in @eq:oint-linking-swap, as for $S \cdot Z$ and $Z \cdot S$ in @prop:oint-symmetry.
:::

If two curves can be pulled apart, then their linking number is $0$. The converse is false, and Section 4.9 shows an example. Chapter 8 uses linking numbers of higher dimension: the Hopf invariant of G5 is the linking number of two preimages.

::: check chk:oint-linking
1. Let $K$ and $L$ be two disjoint circles in one plane. What is $\operatorname{lk}(K, L)$?
2. In which dimensions $k = l$ does the order of $K$ and $L$ matter?
3. Let $K$ be the circle $x^2 + y^2 = 1$, $z = 0$. A curve $L$ runs $3$ times upwards along the $z$-axis and closes far away. What are $\operatorname{lk}(K, L)$ and $\operatorname{lk}(-K, L)$?
:::
