---
title: Quadratic forms and compact quotients
---

The lattice $SL(n, \mathbb{Z})$ is not cocompact. Arithmetic also gives cocompact lattices, and Mahler's criterion shows the compactness in a few lines. The input is an equation with no solution.

::: lemma lem:mahl-no-zero (An equation with no solution)
If $x, y, z$ are integers with $x^2 + y^2 = 3z^2$, then $x = y = z = 0$.
:::

::: proof
Let there be a solution other than $(0, 0, 0)$, and take one with $\max(|x|, |y|, |z|)$ as small as possible. A square has the remainder $0$ or $1$ on division by $3$. So $3 \mid x^2 + y^2$ is possible only if $3 \mid x$ and $3 \mid y$. Then $9 \mid 3z^2$, so $3 \mid z$. Now $(x/3, y/3, z/3)$ is a smaller solution, which is a contradiction.
:::

::: lean lem:mahl-no-zero
:::

Let $Q$ be a quadratic form in $n$ variables with integer coefficients, and let
$$ H = \{ h \in SL(n, \mathbb{R}) : Q(hx) = Q(x) \text{ for all } x \} . $$ {#eq:mahl-form-group}
This is a closed subgroup, so it is a Lie group (@thm:gsub-closed-subgroup). It acts on $X_n$, and the stabilizer of $\mathbb{Z}^n$ is $H_{\mathbb{Z}} = H \cap SL(n, \mathbb{Z})$, the *integer points* of $H$. If $Q$ is indefinite and not degenerate, then most orbits of $H$ in $X_n$ are complicated, but this one is not.

::: lemma lem:mahl-closed-orbit (A closed orbit) {lean="none: not in Mathlib"}
The orbit $H\mathbb{Z}^n = \{ h\mathbb{Z}^n : h \in H \}$ is a closed subset of $X_n$.
:::

::: proof
Let $h_k \in H$ with $h_k\mathbb{Z}^n \to g\mathbb{Z}^n$ in $X_n$. Then there are $\gamma_k \in SL(n, \mathbb{Z})$ with $h_k\gamma_k \to g$. Since $Q \circ h_k = Q$,
$$ Q \circ \gamma_k = Q \circ (h_k\gamma_k) \to Q \circ g . $$ {#eq:mahl-integral-forms}
The forms $Q \circ \gamma_k$ have integer coefficients. A sequence of integers that converges is finally constant, so $Q \circ \gamma_k = Q \circ g$ for some $k$. Let $h = g\gamma_k^{-1}$. Then $\det h = 1$ and $Q \circ h = Q$, so $h \in H$ and $g\mathbb{Z}^n = h\mathbb{Z}^n$ is in the orbit.
:::

::: theorem thm:mahl-anisotropic (Forms without zeros give cocompact lattices) {lean="none: not in Mathlib"}
Let $Q$ be a quadratic form with integer coefficients and $Q(v) \ne 0$ for each $v \in \mathbb{Z}^n$ with $v \ne 0$. Then $H/H_{\mathbb{Z}}$ is compact, and $H_{\mathbb{Z}}$ is a cocompact lattice in $H$.
:::

::: proof
There is a number $C > 0$ with $|Q(w)| \le C|w|^2$ for all $w \in \mathbb{R}^n$. Let $h \in H$ and $v \in \mathbb{Z}^n \setminus \{0\}$. The integer $Q(v)$ is not $0$, so
$$ 1 \le |Q(v)| = |Q(hv)| \le C|hv|^2 . $$ {#eq:mahl-gap}
Hence $\ell(h\mathbb{Z}^n) \ge C^{-1/2}$ on the whole orbit. By @thm:mahl-mahler the orbit has a compact closure. It is closed by @lem:mahl-closed-orbit, so it is compact. By part 2 of @prop:gsub-orbit the map $hH_{\mathbb{Z}} \mapsto h\mathbb{Z}^n$ is a homeomorphism from $H/H_{\mathbb{Z}}$ to the orbit. So $H/H_{\mathbb{Z}}$ is compact. By @exr:mahl-cocompact the discrete subgroup $H_{\mathbb{Z}}$ is a lattice in $H$.
:::

::: example ex:mahl-anisotropic (The form $x^2 + y^2 - 3z^2$)
By @lem:mahl-no-zero the theorem applies to $Q = x^2 + y^2 - 3z^2$. We can take $C = 3$, so every lattice $h\mathbb{Z}^3$ has $\ell \ge 1/\sqrt3$. The group $H = SO(Q)$ is conjugate to $SO(2, 1)$ and is not compact, but $H/H_{\mathbb{Z}}$ is compact.

We can see this quotient. The lines through $0$ on which $Q$ is negative are the points $(x, y, 1)$ with $x^2 + y^2 < 3$. This disk is a model of the hyperbolic plane, and $H$ acts on it by isometries. For a vector $e$ with $Q(e) > 0$ the reflection
$$ s_e(v) = v - \frac{2B(v, e)}{Q(e)}e , \qquad B(v, w) = v_1w_1 + v_2w_2 - 3v_3w_3 , $$ {#eq:mahl-reflection}
preserves $Q$, and $-s_e$ is in $H$. For $e = (1, -1, 0)$, $(0, 1, 0)$ and $(3, 0, 1)$ the matrix of $s_e$ has integer entries. The three mirrors are the lines $x = y$, $y = 0$ and $x = 1$ in the disk. They bound a triangle with the angles $\frac\pi4$, $\frac\pi6$ and $\frac\pi2$ (@fig:mahl-anisotropic). Its images under $H_{\mathbb{Z}}$ cover the disk without overlap, and we prove this now. The triangle stays away from the boundary of the disk, and this is the compactness of the theorem.

Let $o = (0, 0, 1)$, and let $V$ be the set of the vectors $\pm ho$ with $h \in H_{\mathbb{Z}}$ whose last coordinate is positive. For $p = (x, y, 1)$ in the disk and $v = (a, b, c)$ in $V$ we have $-B(p, v) = 3c - ax - by$. Since $a^2 + b^2 = 3c^2 - 3$ and $x^2 + y^2 < 3$, this is positive, and only finitely many $v \in V$ give a value below a given bound. So some $v \in V$ gives the smallest value.

*The images cover the disk.* An element of $H_{\mathbb{Z}}$ moves this $v$ to $\pm o$. So we can take $p$ in its orbit such that $o$ gives the smallest value, which is $3$. The symmetries of the square with the corners $(\pm1, \pm1)$ keep $o$ and $V$, so we can also take $0 \le y \le x$. The vector $s_e(o) = (3, 0, 2)$ for $e = (3, 0, 1)$ is in $V$. Hence $6 - 3x \ge 3$, so $x \le 1$, and $p$ is in the triangle.

*The images do not overlap.* Let $v = (a, b, c) \in V$ with $v \ne o$. Then $c \ge 2$ and $|a| + |b| \le 3c - 3$. For $c \ge 5$ this follows from $(|a| + |b|)^2 \le 2(a^2 + b^2) = 6(c^2 - 1) \le 9(c - 1)^2$. For $c = 2$ and $c = 4$ the sum $a^2 + b^2$ is $9 = 3^2 + 0^2$ and $45 = 6^2 + 3^2$, with no other squares, and for $c = 3$ it is $24$, which is not a sum of two squares. For $p$ inside the triangle we have $0 < y < x < 1$, so $ax + by < |a| + |b| \le 3c - 3$. Hence $o$ is the only vector of $V$ with the smallest value $3$. If $h \in H_{\mathbb{Z}}$ takes $p$ to another point inside the triangle, then $ho = \pm o$. So $h$ acts on the disk as a symmetry of the square, and only the identity takes a point with $0 < y < x$ to such a point.
:::

::: figure fig:mahl-anisotropic {fig=g12-mahl-anisotropic width=0.62}
The disk $x^2 + y^2 < 3$ as a model of the hyperbolic plane, with the images of one triangle under the integer points of $SO(Q)$, $Q = x^2 + y^2 - 3z^2$. The mirrors are straight lines in this model. The dark triangle has the corners $(0, 0)$, $(1, 0)$ and $(1, 1)$.
:::

Compare this with $\mathcal{F}$, which has a cusp. For the form $x^2 + y^2 - z^2$ the theorem says nothing, because $3^2 + 4^2 = 5^2$. In that case the integer points are a lattice which is not cocompact, and the nonzero integer triples $(x, y, z)$ with $x^2 + y^2 = z^2$ are the directions of its cusps.

The theorem is a special case of a general result. Let $G$ be a semisimple group of matrices that is defined by polynomials with rational coefficients. Then the group $G_{\mathbb{Z}}$ of its matrices with integer entries and integer inverse is a lattice in $G_{\mathbb{R}}$ [@borelharishchandra1962]. It is cocompact if and only if all rational matrices in $G$ are semisimple, which means diagonalizable over $\mathbb{C}$. Godement conjectured this *compactness criterion*, and there are two proofs, in [@borelharishchandra1962] and [@mostowtamagawa1962]. For $SO(Q)$ the condition says that $Q$ has no rational zero except $0$, if $n \ge 3$.

::: check chk:mahl-cocompact
1. Verify that $s_e$ has integer entries for $e = (3, 0, 1)$.
2. Where does the proof of @lem:mahl-closed-orbit use that the coefficients of $Q$ are integers? Is the lemma true for $Q = x^2 - \sqrt2y^2$ with the same proof?
3. What does @thm:mahl-anisotropic say for $Q = x_1^2 + \dots + x_n^2$?
:::
