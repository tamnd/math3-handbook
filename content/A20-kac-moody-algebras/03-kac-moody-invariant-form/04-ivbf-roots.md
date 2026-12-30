---
title: One root at a time
---

The form tells what the bracket of $\mathfrak{g}_\alpha$ with $\mathfrak{g}_{-\alpha}$ is. The sign of $(\alpha \mid \alpha)$ then decides between a copy of $\mathfrak{sl}_2$ and a Heisenberg algebra.

In this section $A$ is symmetrizable, and $(\cdot \mid \cdot)$ is a standard invariant form on $\mathfrak{g} = \mathfrak{g}(A)$ (@def:ivbf-standard).

::: proposition prop:ivbf-root-bracket (The bracket of opposite root spaces) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Let $\alpha \in Q$, $x \in \mathfrak{g}_\alpha$ and $y \in \mathfrak{g}_{-\alpha}$. Then
$$ [x, y] = (x \mid y)\, \nu^{-1}(\alpha) . $$ {#eq:ivbf-root-bracket}
:::

::: proof
The bracket $[x, y]$ has weight $0$, so it lies in $\mathfrak{g}_0 = \mathfrak{h}$. For $h \in \mathfrak{h}$ we have $[y, h] = -[h, y] = \langle \alpha, h \rangle y$, so invariance gives
$$ ([x, y] \mid h) = (x \mid [y, h]) = \langle \alpha, h \rangle (x \mid y) = \big( (x \mid y)\, \nu^{-1}(\alpha) \bigm| h \big) . $$
The form is nondegenerate on $\mathfrak{h}$ (@prop:ivbf-cartan), so the two elements of $\mathfrak{h}$ are equal.
:::

For $\alpha = \alpha_i$, $x = e_i$ and $y = f_i$, the proposition gives back $[e_i, f_i] = \varepsilon_i \nu^{-1}(\alpha_i) = \alpha_i^\vee$. Now let $\alpha$ be a root. By part 2 of @thm:ivbf-form, for each nonzero $x \in \mathfrak{g}_\alpha$ and each number $c$ there is $y \in \mathfrak{g}_{-\alpha}$ with $(x \mid y) = c$.

*The case $(\alpha \mid \alpha) \neq 0$.* Put $t = 2\nu^{-1}(\alpha) / (\alpha \mid \alpha)$, and choose $x \ne 0$ and $y$ with $(x \mid y) = 2/(\alpha \mid \alpha)$. Then $[x, y] = t$ by @eq:ivbf-root-bracket, and $\langle \alpha, t \rangle = 2$, so
$$ [t, x] = 2x, \qquad [t, y] = -2y, \qquad [x, y] = t . $$
So $(x, t, y)$ is an sl2-triple (@def:sltw-triple). For $\alpha = \alpha_i$ it is $(e_i, \alpha_i^\vee, f_i)$, by @eq:ivbf-coroot. This holds also when $(\alpha \mid \alpha) < 0$. For $A = (2, -3; -3, 2)$ with $\varepsilon = (1, 1)$, the root $\alpha_1 + \alpha_2$ has $(\alpha \mid \alpha) = 2 - 6 + 2 = -2$, and it still gives an sl2-triple.

*The case $(\alpha \mid \alpha) = 0$.* Choose $x$ and $y$ with $(x \mid y) = 1$, and put $z = [x, y] = \nu^{-1}(\alpha)$. Then $z \ne 0$, and $[z, x] = \langle \alpha, \nu^{-1}(\alpha) \rangle x = (\alpha \mid \alpha) x = 0$. In the same way $[z, y] = 0$. The elements $x$, $y$, $z$ have the different weights $\alpha$, $-\alpha$, $0$, so they are independent. They span a Heisenberg Lie algebra (@def:lalg-heisenberg).

::: example ex:ivbf-heisenberg (The Heisenberg algebra of $\delta$ in rank $2$)
Take $A = (2, -2; -2, 2)$ with $\varepsilon = (1, 1)$, as in @ex:ivbf-cartan-affine, and $\delta = \alpha_1 + \alpha_2$. Then $(\delta \mid \delta) = 2 - 2 - 2 + 2 = 0$. Put $x = [e_1, e_2]$ and $y = [f_2, f_1]$. Invariance and $[e_2, [f_2, f_1]] = [\alpha_2^\vee, f_1]$ give
$$ (x \mid y) = (e_1 \mid [\alpha_2^\vee, f_1]) = -a_{21} (e_1 \mid f_1) = 2 . $$
Also $\nu^{-1}(\delta) = \alpha_1^\vee + \alpha_2^\vee = K$, so $[x, y] = 2K$, and $x$, $y$, $2K$ span a Heisenberg algebra. The test `TestAffineExample` computes this bracket directly.
:::

@fig:ivbf-pairing shows the duality for a matrix that has roots with $(\beta \mid \beta) > 0$ and roots with $(\beta \mid \beta) < 0$.

::: figure fig:ivbf-pairing {fig=a20-ivbf-pairing width=0.9}
The roots $\beta = x\alpha_1 + y\alpha_2$ of height at most $6$ for $(2, -3; -3, 2)$ with $\varepsilon = (1, 1)$, and their negatives. Each $\beta$ is joined to $-\beta$, and the number at $\beta$ is $\dim \mathfrak{g}_{\pm\beta}$. Filled points have $(\beta \mid \beta) > 0$; hollow points have $(\beta \mid \beta) < 0$. No root of this matrix has $(\beta \mid \beta) = 0$, since $x^2 - 3xy + y^2 = 0$ has no solution in integers other than $0$.
:::

The proof of @thm:ivbf-form used the matrix $D$ at the start, in @prop:ivbf-cartan. The converse says that this was needed.

::: proposition prop:ivbf-converse (Only symmetrizable matrices have the form) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix, and let $\varphi$ be an invariant bilinear form on $\mathfrak{g}(A)$ with $\varphi(e_i, f_i) \ne 0$ for all $i$. For example, $\varphi$ can be any nondegenerate invariant form. Then $A$ is symmetrizable.
:::

::: proof
Put $c_i = \varphi(e_i, f_i)$. If $\varphi$ is nondegenerate, then $c_i \ne 0$: by the part *Weights* of the proof of @thm:ivbf-form, $\varphi(e_i, \mathfrak{g}_\beta) = 0$ for $\beta \ne -\alpha_i$, and $\mathfrak{g}_{-\alpha_i} = \mathbb{C}f_i$. That part used invariance only. For $h \in \mathfrak{h}$,
$$ \varphi(\alpha_i^\vee, h) = \varphi(e_i, [f_i, h]) = c_i \langle \alpha_i, h \rangle, \qquad \varphi(h, \alpha_j^\vee) = \varphi([h, e_j], f_j) = c_j \langle \alpha_j, h \rangle . $$
Take $h = \alpha_j^\vee$ in the first and $h = \alpha_i^\vee$ in the second. Both compute $\varphi(\alpha_i^\vee, \alpha_j^\vee)$, so $c_i a_{ji} = c_j a_{ij}$ for all $i, j$. We did not use that $\varphi$ is symmetric.

The $c_i$ are complex. If $a_{ij} \ne 0$, then $a_{ji} \ne 0$, both are negative, and $c_j / c_i = a_{ji} / a_{ij}$ is a positive rational number. Fix one index $k$ in each indecomposable block $J$, and put $d_j = c_j / c_k$ for $j \in J$. Any two indices of $J$ are joined by a path of nonzero entries, so each $d_j$ is a positive rational number. Then $a_{ij} d_j = a_{ji} d_i$ for $i, j$ in one block, and for $i, j$ in different blocks both sides are $0$. This is @eq:gcmx-sym.
:::

The proposition is about $\mathfrak{g}(A)$. On $\mathfrak{g}'(A)$ every invariant form $\psi$ is degenerate when $\det A = 0$. Indeed, $\mathfrak{g}'(A)$ contains $e_i = \tfrac12 [\alpha_i^\vee, e_i]$, $f_i = -\tfrac12 [\alpha_i^\vee, f_i]$ and $\alpha_i^\vee$, so it equals its derived algebra (@prop:kmal-derived). For $c$ in the centre $\mathfrak{c} \subseteq \mathfrak{h}'$, $\psi(c, [a, b]) = \psi([c, a], b) = 0$ and $\psi([a, b], c) = \psi(a, [b, c]) = 0$. So $\mathfrak{c} \ne 0$ (@prop:kmal-centre) lies in the radical of $\psi$.

::: example ex:ivbf-converse-affine (Two affine matrices)
For $A = (2, -2; -2, 2)$ the relation $c_1 a_{21} = c_2 a_{12}$ gives $c_1 = c_2$. On $\mathfrak{g}(A)$ the element $d$ pairs with $K$ (@ex:ivbf-cartan-affine); on $\mathfrak{g}'(A)$, $K$ lies in the radical. For $A = (2, -4; -1, 2)$ the relation $c_1 a_{21} = c_2 a_{12}$ reads $-c_1 = -4c_2$. So $c$ is a multiple of $(1, \tfrac14)$, the $\varepsilon$ of @ex:ivbf-cartan-twisted, and the radical of the standard form restricted to $\mathfrak{g}'(A)$ is $\mathbb{C}(\alpha_1^\vee + 2\alpha_2^\vee)$.
:::

::: check chk:ivbf-roots

1. In @ex:ivbf-heisenberg, find $y' \in \mathfrak{g}_{-\delta}$ with $[x, y'] = K$, and compute $(x \mid y')$.
2. For $A = (2, -3; -3, 2)$ and $\varepsilon = (1, 1)$, find $t$ for the root $\alpha_1 + \alpha_2$ as a combination of $\alpha_1^\vee$ and $\alpha_2^\vee$.
:::
