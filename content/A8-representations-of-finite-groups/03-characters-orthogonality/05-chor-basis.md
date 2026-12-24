---
title: Irreducible characters are a basis
---

The irreducible characters are orthonormal in $\mathcal{C}(G)$, so they are linearly independent, and there are at most $r$ of them, where $r$ is the number of classes. For $S_3$ and $S_4$ we found exactly $3$ and $5$. This section shows that this always happens.

::: theorem thm:chor-basis (Irreducible characters are a basis) {lean="none: the proof needs that the irreducible characters form a basis of the class functions, which Mathlib does not have, and is left to a later pass"}
The irreducible characters of $G$ form an orthonormal basis of $\mathcal{C}(G)$.
:::

::: proof
By @thm:chor-orthogonality, distinct irreducible characters are orthogonal and have the norm $1$. So they are linearly independent: if $\sum_\chi c_\chi\chi = 0$, the inner product with $\psi$ gives $c_\psi = 0$. It remains to count them. By @thm:rgal-modules, the irreducible representations of $G$ are the simple $\mathbb{C}[G]$-modules, and equivalence is isomorphism of modules. By @cor:chor-determines and the remark after @def:chor-character, two irreducible representations are equivalent exactly when they have the same character. So $|\operatorname{Irr}(G)|$ is the number of simple $\mathbb{C}[G]$-modules up to isomorphism. By A6, @thm:artw-sum-of-squares, $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, where $r$ is the number of classes. By A6, @thm:artw-artin-wedderburn, this $r$ is also the number of simple modules. So $|\operatorname{Irr}(G)| = r = \dim \mathcal{C}(G)$, and $r$ independent vectors in a space of dimension $r$ form a basis.
:::

The count is the only step that needs A6. @exr:chor-basis-fourier proves the theorem with characters and Schur's lemma, with no use of the structure of $\mathbb{C}[G]$. @fig:chor-class-functions shows the theorem for $S_3$. Scale the value on each class $C$ by $\sqrt{|C|/|G|}$. Then the inner product of @def:chor-inner-product becomes the standard product of $\mathbb{C}^3$, and the three irreducible characters become three orthonormal vectors.

::: figure fig:chor-class-functions {fig=a8-chor-class-functions width=0.8}
The class functions of $S_3$ as vectors in $\mathbb{R}^3$, with the value on each class $C$ scaled by $\sqrt{|C|/6}$. The three irreducible characters become $(0.408, 0.707, 0.577)$, $(0.408, -0.707, 0.577)$ and $(0.816, 0, -0.577)$. They are three orthonormal vectors, so they are a basis.
:::

::: corollary cor:chor-sum-squares (Counting irreducible characters) {lean="none: the proof needs that the irreducible characters form a basis of the class functions, which Mathlib does not have, and is left to a later pass"}
The number of irreducible characters of $G$ is the number of conjugacy classes of $G$, and $|G| = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)^2$.
:::

::: proof
The first claim is the count in the proof of @thm:chor-basis, and the second is @cor:chor-regular.
:::

This is the form of A6, @thm:artw-sum-of-squares, that A6 promised: the $n_i$ there are the degrees $\chi(1)$. @fig:chor-sum-squares shows it for $S_4$. Here the corollary by itself fixes the degrees. There are $5$ classes, so $24$ must be a sum of five squares, one of them the $1$ of the trivial character. A short search shows that $1 + 1 + 4 + 9 + 9$ is the only such sum.

::: figure fig:chor-sum-squares {fig=a8-chor-sum-squares width=0.9}
The degrees of the irreducible characters of $S_4$ as squares of the sides $1, 1, 2, 3$ and $3$. Their areas $1 + 1 + 4 + 9 + 9$ fill a $4 \times 6$ rectangle of $24$ unit cells, one cell for each element of $S_4$.
:::

## Fourier inversion

Let $f: G \to \mathbb{C}$ be any function, not only a class function. For a representation $\rho$, put $\hat{f}(\rho) = \sum_{g}f(g)\rho(g)$, a matrix of the size of $\rho$. For each class of irreducible representations choose one, $\rho$, of degree $d_\rho$. For $G = C_n$ all $\rho$ have degree $1$, and $\hat f$ is the [[discrete-fourier-transform|discrete Fourier transform]].

::: theorem thm:chor-fourier-inversion (Fourier inversion and Plancherel) {lean="none: the proof needs that the irreducible characters form a basis of the class functions, which Mathlib does not have, and is left to a later pass"}
Let $f, h: G \to \mathbb{C}$, and put $h^{*}(g) = \overline{h(g^{-1})}$. Then
$$ f(g) = \frac{1}{|G|}\sum_{\rho}d_\rho\operatorname{tr}\bigl(\rho(g^{-1})\hat{f}(\rho)\bigr), $$
$$ \sum_{g \in G}f(g)\overline{h(g)} = \frac{1}{|G|}\sum_{\rho}d_\rho\operatorname{tr}\bigl(\hat{f}(\rho)\widehat{h^{*}}(\rho)\bigr), $$
with one $\rho$ from each class of irreducible representations.
:::

::: proof
Both sides of the first formula are linear in $f$, so it suffices to take $f = \delta_x$, with the value $1$ at $x$ and $0$ elsewhere. Then $\hat{f}(\rho) = \rho(x)$, and the right side is $\frac{1}{|G|}\sum_\rho d_\rho\chi_\rho(g^{-1}x)$. By @cor:chor-regular this is $\frac{1}{|G|}\chi_{\mathrm{reg}}(g^{-1}x)$, which is $1$ when $g = x$ and $0$ otherwise, that is, $\delta_x(g)$.

For the second formula, let $(f * k)(x) = \sum_y f(y)k(y^{-1}x)$. Put $x = yz$; then $\widehat{f * k}(\rho) = \sum_{y, z}f(y)k(z)\rho(y)\rho(z) = \hat{f}(\rho)\hat{k}(\rho)$. Apply the first formula to $f * h^{*}$ at $g = 1$. The left side is $(f * h^{*})(1) = \sum_y f(y)h^{*}(y^{-1}) = \sum_y f(y)\overline{h(y)}$.
:::

When $\rho$ is unitary (@exr:chor-basic-proof), $\widehat{h^{*}}(\rho)$ is the conjugate transpose of $\hat{h}(\rho)$. The class functions are the $f$ with $\hat{f}(\rho)$ scalar for each $\rho$, and for them the formulas are the expansion in the basis $\operatorname{Irr}(G)$ (@exr:chor-fourier-proof).

For an example, let $f$ on $S_3$ be $1$ on $1$ and the rotation $r$, and $0$ elsewhere, and use the integer matrices of @sec:rgal-opening for the plane. Then $\hat{f}(1) = 2$, $\hat{f}(\operatorname{sgn}) = 2$, and
$$ \hat{f}(\chi) = I + r = \begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}. $$
At $g = r$, $\operatorname{tr}(r^{-1}(I + r)) = \operatorname{tr}(r^2 + I) = -1 + 2 = 1$, and the formula gives $\frac{1}{6}(2 + 2 + 2 \cdot 1) = 1 = f(r)$. At $g = r^2$ it gives $\frac{1}{6}(2 + 2 + 2\operatorname{tr}(r + r^2)) = \frac{1}{6}(4 - 4) = 0$. @fig:chor-fourier shows the function and its coefficients. For Plancherel with $h = f$, $\widehat{f^{*}}(\chi) = I + r^2$ and $\operatorname{tr}((I + r)(I + r^2)) = \operatorname{tr}(2I + r + r^2) = 2$, so the right side is $\frac{1}{6}(4 + 4 + 2 \cdot 2) = 2$, the number of elements where $f = 1$.

::: figure fig:chor-fourier {fig=a8-chor-fourier width=0.95}
Left: the function $f$ on $S_3$ with the value $1$ on $1$ and $r$, drawn as the six elements with two of them filled. Right: its Fourier coefficients, the numbers $\hat{f}(1) = 2$ and $\hat{f}(\operatorname{sgn}) = 2$ and the $2 \times 2$ matrix $\hat{f}(\chi) = I + r$. The weights $d_\rho = 1, 1, 2$ of the inversion formula stand below.
:::

::: check chk:chor-basis
1. How many irreducible characters does $D_4$ have, and of which degrees?
2. A class function $\varphi$ has $\langle \varphi, \chi \rangle = 0$ for all $\chi \in \operatorname{Irr}(G)$. What is $\varphi$?
3. For $f = \delta_1$, what is $\hat{f}(\rho)$, and what does the inversion formula say at $g = 1$?
:::
