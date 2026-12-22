---
title: A ladder of monomials
---

## Three operators on polynomials

In this chapter $\mathfrak{sl}_2$ is the Lie algebra $\mathfrak{sl}_2(\mathbb{C})$ with the basis $e, h, f$ of @eq:lalg-efh and the brackets @eq:lalg-sl2-table, unless a section names another field. On the polynomials in $x$ and $y$ with complex coefficients, let
$$ e = x \frac{\partial}{\partial y}, \qquad h = x \frac{\partial}{\partial x} - y \frac{\partial}{\partial y}, \qquad f = y \frac{\partial}{\partial x} . $$ {#eq:sltw-operators}

Each of them is a derivation: it obeys the product rule $D(pq) = D(p)q + pD(q)$. The commutator of two derivations is a derivation, since the mixed terms cancel in $D_1(D_2(pq)) - D_2(D_1(pq))$. So the commutators are fixed by their values on $x$ and $y$. We have
$$ e x = 0, \quad e y = x, \qquad h x = x, \quad h y = -y, \qquad f x = y, \quad f y = 0 . $$ {#eq:sltw-on-xy}
Then $(ef - fe)x = ey = x$ and $(ef - fe)y = -fx = -y$, so $[e, f] = h$. In the same way $(he - eh)x = 0$ and $(he - eh)y = x + x = 2x$, so $[h, e] = 2e$. Last, $(hf - fh)x = -y - y = -2y$ and $(hf - fh)y = 0$, so $[h, f] = -2f$. These are the brackets of $\mathfrak{sl}_2$, so the polynomials form a [[lie-module|module]] of $\mathfrak{sl}_2$.

The three operators keep the degree. So for each $m \ge 0$ the homogeneous polynomials of degree $m$, with the zero polynomial, form a submodule. It has the basis $x^m, x^{m-1}y, \dots, y^m$ and dimension $m + 1$. For $m = 1$ it is the natural module $\mathbb{C}^2$, with $x = \mathbf{e}_1$ and $y = \mathbf{e}_2$.

## Up and down the ladder

On a monomial,
$$ \begin{aligned} h(x^{m-i}y^i) &= (m - 2i)\, x^{m-i}y^i, \\ e(x^{m-i}y^i) &= i\, x^{m-i+1}y^{i-1}, \\ f(x^{m-i}y^i) &= (m - i)\, x^{m-i-1}y^{i+1} . \end{aligned} $$ {#eq:sltw-on-monomials}
So the monomials are [[eigenvector|eigenvectors]] of $h$, with the eigenvalues $m, m - 2, \dots, -m$. The operator $e$ moves one step up, toward $x^m$, and $f$ moves one step down, toward $y^m$.

::: example ex:sltw-cubics (The polynomials of degree 3)
For $m = 3$ the ladder is $x^3$, $x^2y$, $xy^2$, $y^3$, with the eigenvalues $3, 1, -1, -3$, as in @fig:sltw-opening.

This module is irreducible. Take a nonzero polynomial in a submodule, for example $p = x^2y + 5xy^2$. Then $e(p) = x^3 + 10x^2y$ and $e^2(p) = 10x^3$. So $x^3$ is in the submodule, and applying $f$ three times gives $3x^2y$, $6xy^2$ and $6y^3$. So the submodule holds the whole basis.
:::

The same steps work for every $p \ne 0$ and every degree, because the coefficients of @eq:sltw-on-monomials inside the ladder are not $0$. Section 2.8 shows what happens when one of them is.

So $\mathfrak{sl}_2$ has an irreducible module in every dimension $m + 1 \ge 1$. Are these all the irreducible modules of finite dimension over $\mathbb{C}$? Section 2.3 answers yes. The proof finds, in an unknown module, the vector that plays the part of $x^m$, and then rebuilds the ladder from it.

::: check chk:sltw-opening
1. Compute $e$, $h$ and $f$ of $x^4y$.
2. Which polynomials of degree $3$ does $e$ send to $0$?
3. Is the span of all polynomials of degree at most $3$ an irreducible module?
:::
