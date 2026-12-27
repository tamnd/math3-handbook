---
title: Complex manifolds
---

The curve $\{zw = 1\}$ has the coordinate $z$, and the line $\mathbb{P}^1$ needs two coordinates, $z$ and $1/z$. A complex manifold is a space with such coordinates. The coordinates of two charts must have the same holomorphic functions.

::: definition def:stei-complex-manifold (Complex manifold) {lean="none: Mathlib has complex manifolds as smooth manifolds over the complex numbers, without a name of their own"}
Let $n \ge 0$. A **complex manifold** of dimension $n$ is a Hausdorff space $X$ with a countable base and with a family of homeomorphisms $\varphi_i : U_i \to \varphi_i(U_i)$, its *charts*. Here the open sets $U_i$ cover $X$, the sets $\varphi_i(U_i)$ are open in $\mathbb{C}^n$, and the *changes of charts*
$$ \varphi_i \circ \varphi_j^{-1} : \varphi_j(U_i \cap U_j) \to \varphi_i(U_i \cap U_j) $$ {#eq:stei-change}
are biholomorphic.
:::

A function $f$ on an open set $U \subseteq X$ is *holomorphic* if each $f \circ \varphi_i^{-1}$ is holomorphic. By @eq:stei-change it is enough to test this in one chart around each point. A *holomorphic map* $F : X \to Y$ of complex manifolds is a continuous map that is holomorphic in charts. A bijective one with a holomorphic inverse is *biholomorphic*. Each biholomorphic map from an open set of $X$ to an open set of $\mathbb{C}^n$ can be added to the charts, and we call it a chart too. A *closed submanifold* $Y \subseteq X$ of dimension $k$ is a closed subset whose part in each chart is a complex submanifold of dimension $k$ in the sense of @def:hsev-submanifold. It is a complex manifold with the charts that $z_1, \dots, z_k$ give in @eq:hsev-flat.

All statements about germs, analytic sets and coherent sheaves in Chapters 7 to 9 are local or were proved in charts, so they hold on $X$. In the sense of @def:ochr-space, $X$ with its sheaf $\mathcal{O}_X$ is a complex space. All components of $X$ have the same dimension $n$, and there are at most countably many of them. Without its complex structure $X$ is a [[smooth-manifold|smooth manifold]] of dimension $2n$.

::: example ex:stei-manifolds (Four manifolds)
1. *Submanifolds.* Let $f \in \mathcal{O}(\Omega)$ on an open $\Omega \subseteq \mathbb{C}^n$, with a nonzero differential at each zero. By @prop:hsev-equations the set $\{f = 0\}$ is a closed submanifold of dimension $n - 1$. The curve $\{zw = 1\}$ is one. The function $z$ maps it biholomorphically onto $\mathbb{C} \setminus \{0\}$.
2. *Projective space.* $\mathbb{P}^n$ is the set of the lines through $0$ in $\mathbb{C}^{n + 1}$. The line through $z = (z_0, \dots, z_n)$ is the point $[z_0 : \dots : z_n]$. On $U_i = \{z_i \ne 0\}$ the $n$ quotients $z_j/z_i$, $j \ne i$, are a chart onto $\mathbb{C}^n$. The changes are given by $z_j/z_i = (z_j/z_k)/(z_i/z_k)$. The unit sphere of $\mathbb{C}^{n + 1}$ is mapped onto $\mathbb{P}^n$, so $\mathbb{P}^n$ is compact. Two different points lie in a common set $\{\ell \ne 0\}$ with a linear form $\ell$. This set is again a copy of $\mathbb{C}^n$, so $\mathbb{P}^n$ is Hausdorff. It has a countable base, since $n + 1$ copies of $\mathbb{C}^n$ cover it.
3. *Tori.* Let $\Lambda \subseteq \mathbb{C}^n$ be the group of the integer combinations of $2n$ vectors that are a basis of $\mathbb{C}^n$ over $\mathbb{R}$. The quotient $\mathbb{C}^n/\Lambda$ is compact, since a closed parallelepiped is mapped onto it. With the $2n$ vectors as a real basis it is $(\mathbb{R}/\mathbb{Z})^{2n}$, so it is Hausdorff with a countable base. Local inverses of the projection are charts, and their changes are translations.
4. *Polydisc and ball.* Each open set in $\mathbb{C}^n$ is a complex manifold with one chart. By @thm:hsev-poincare the unit ball and the unit polydisc in $\mathbb{C}^2$ are not biholomorphic.
:::

::: proposition prop:stei-constant (Functions on compact manifolds) {lean="none: Mathlib has it as MDifferentiable.exists_eq_const_of_compactSpace"}
Let $X$ be a compact connected complex manifold. Then each holomorphic function on $X$ is constant.
:::

::: proof
The continuous function $|f|$ has a maximum $M$ on $X$, say at $a$. Let $E = \{x \in X : f(x) = f(a)\}$. This set is closed and not empty. Let $x \in E$, and take a chart around $x$ that maps a neighborhood of $x$ onto a ball. There $|f|$ has the maximum $M$ at $x$. By the maximum principle (@thm:hsev-maximum) $f$ is constant on this neighborhood, so $E$ is open. Since $X$ is connected, $E = X$.
:::

So a compact closed submanifold of $\mathbb{C}^N$ is a finite set, because the coordinates of $\mathbb{C}^N$ are constant on each of its components.

## Forms

On $X$ there are the smooth differential forms of G4. A form is of *type* $(p, q)$ if it is so in each chart. By part 3 of @prop:hsev-dbar the pullback by a holomorphic map keeps the type and commutes with $\bar\partial$. The changes of charts are such maps. So the type and the form $\bar\partial\omega$ do not depend on the chart, and $\bar\partial\bar\partial = 0$ holds on $X$. We write $\mathcal{E}^{p, q}$ for the sheaf of the smooth forms of type $(p, q)$ and $\Omega^p \subseteq \mathcal{E}^{p, 0}$ for the *holomorphic* ones, those with $\bar\partial\omega = 0$. In a chart these are the forms $\sum_{|I| = p} f_I \, dz_I$ with holomorphic $f_I$. So $\Omega^p$ is locally isomorphic to a power of $\mathcal{O}$, and it is a coherent sheaf.

A *Kähler form* on $X$ is a closed real form $\omega$ of degree 2 that in each chart is
$$ \omega = \frac{i}{2}\sum_{j, k} h_{jk} \, dz_j \wedge d\bar z_k $$ {#eq:stei-kahler}
with a positive definite Hermitian matrix $(h_{jk})$ at each point. On $\mathbb{C}^n$ take $h_{jk} = 1$ for $j = k$ and $0$ else. This form does not change under translations, so each torus $\mathbb{C}^n/\Lambda$ has a Kähler form. Let $C \subseteq X$ be a nonempty compact submanifold of dimension 1, with the orientation of $dx \wedge dy$ for $z = x + iy$ in each chart. In a chart of $C$ the form $\omega$ is $h \, dx \wedge dy$ with $h > 0$, so
$$ \int_C \omega > 0 . $$ {#eq:stei-area}

::: example ex:stei-hopf (Hopf's surface)
Let $X$ be the quotient of $\mathbb{C}^2 \setminus \{0\}$ in which $x$ and $2^kx$, $k \in \mathbb{Z}$, are the same point. This is *Hopf's surface*, the space of @fig:stei-hopf. The map
$$ \mathbb{C}^2 \setminus \{0\} \to S^3 \times \mathbb{R} , \qquad x \mapsto \bigl(x/|x|, \, \log_2|x|\bigr) $$ {#eq:stei-hopf}
is a diffeomorphism that takes $x \mapsto 2x$ to $(u, t) \mapsto (u, t + 1)$. So $X$ is diffeomorphic to $S^3 \times \mathbb{R}/\mathbb{Z}$, that is, to $S^3 \times S^1$. In particular $X$ is Hausdorff, compact and connected, with a countable base. For $x \ne 0$ let $B$ be the ball around $x$ of radius $|x|/4$. The norms of its points lie between $\frac{3}{4}|x|$ and $\frac{5}{4}|x|$, so $B$ and $2^kB$ are disjoint for $k \ne 0$. Hence the projection is injective on $B$, and its inverses on such balls are charts. The changes of charts are locally maps $x \mapsto 2^kx$.

*Functions.* By @prop:stei-constant all functions in $\mathcal{O}(X)$ are constant.

*No Kähler form.* Let $E \subseteq X$ be the image of $\{(z, 0) : z \ne 0\}$. It is a compact submanifold of dimension 1, a torus. Let $D$ be the closed half sphere
$$ D = \{(z, x) \in \mathbb{C} \times \mathbb{R} : |z|^2 + x^2 = 1, \ x \ge 0\} \subseteq \mathbb{C}^2 , $$
and let $F : \mathbb{R}/\mathbb{Z} \times D \to X$ take $(t, u)$ to the class of $2^tu$. This is a smooth map from a compact oriented manifold of dimension 3 with boundary. On the boundary $x = 0$ it is a diffeomorphism onto $E$. Let $\omega$ be a closed 2-form on $X$. Stokes's theorem (@thm:stk-stokes) gives
$$ \pm\int_E \omega = \int_{\mathbb{R}/\mathbb{Z} \times \partial D} F^\ast\omega = \int_{\mathbb{R}/\mathbb{Z} \times D} F^\ast d\omega = 0 . $$
By @eq:stei-area $\omega$ is not a Kähler form.
:::

The torus and Hopf's surface have the same local theory, and both are compact. A closed form tells them apart. For the problems of @sec:stei-opening neither of them is good, since they have too few functions. The next section describes the manifolds that have enough.

::: check chk:stei-manifolds
1. Give the change of charts between $U_0$ and $U_1$ for $\mathbb{P}^2$.
2. Let $X$ be compact and connected, and $f_1, f_2 \in \mathcal{O}(X \setminus \{a\})$, where $X$ has dimension $n \ge 2$. Show that $f_1$ and $f_2$ are constant.
3. Which step of the proof that Hopf's surface has no Kähler form fails for the torus $\mathbb{C}^2/\Lambda$?
:::
