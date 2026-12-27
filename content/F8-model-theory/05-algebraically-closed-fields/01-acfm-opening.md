---
title: One question, all fields
---

We ask when two monic quadratic polynomials have a common root. The answer is one polynomial equation in the four coefficients. This section finds it by hand and asks which other questions have answers of this kind.

## Letters

We work in the language $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$ of F2, where $-$ is unary. A field is a model of the field axioms $F$. The sentence $\alpha_n$ says that each monic polynomial of degree $n$ has a root, and $\chi_n$ says that $1 + \dots + 1 = 0$ with $n$ terms. As in F2 and Chapter 1, $\operatorname{ACF}$ is the theory of the algebraically closed fields, the set of consequences of $F \cup \{\alpha_n : n \geq 1\}$. For a prime $p$ the theory $\operatorname{ACF}_p$ adds $\chi_p$, and $\operatorname{ACF}_0$ adds $\neg \chi_n$ for all $n \geq 1$. The theory $\operatorname{ACF}$ is not complete, since it decides neither $\chi_2$ nor $\neg \chi_2$.

A substructure of a field contains $0$ and $1$ and is closed under $+$, $-$ and $\cdot$. So it is a subring, and a subring of a field is a domain. For a field $K$ we write $\overline{K}$ for an algebraic closure, as in A5, and $\mathbb{F}_p$ for the field with $p$ elements.

A *term* $t(x, y)$ with variables $x$ and $y$ takes in each field the value of a polynomial in $x$ with coefficients that are polynomials in $y$ with integer coefficients. So an atomic formula $t_1 = t_2$ is equivalent in each field to $g(x, y) = 0$, with $g = t_1 - t_2$ in $\mathbb{Z}[y][x]$. We use this without comment.

## Two quadratics

Let $f = x^2 + ax + b$ and $g = x^2 + cx + d$ with coefficients in a field $K$. Put
$$ R(a, b, c, d) = (b - d)^2 - (a - c)(bc - ad) . $$
When we multiply out, we get the polynomial of the opening,
$$ R = a^2 d - abc - acd + b^2 + bc^2 - 2bd + d^2 . $$

::: proposition prop:acfm-common-root (A common root of two quadratics)
Let $K$ be a field and $a, b, c, d \in K$.

1. If $f$ and $g$ have a common root in $K$, then $R(a, b, c, d) = 0$.
2. If $R(a, b, c, d) = 0$, then $f$ and $g$ have a common root in $K$, or $f = g$ and $f$ has no root in $K$.
3. If $K$ is algebraically closed, then $f$ and $g$ have a common root in $K$ if and only if $R(a, b, c, d) = 0$.
:::

::: proof
A common root $r$ of $f$ and $g$ is a root of
$$ f - g = (a - c) x + (b - d) . $$
*Case $a \neq c$.* Then $f - g$ has exactly one root, $r_0 = (d - b) / (a - c)$. So $f$ and $g$ have a common root if and only if $f(r_0) = 0$. We compute
$$ (a - c)^2 f(r_0) = (d - b)^2 + a (d - b)(a - c) + b (a - c)^2 . $$
The difference between $R$ and the right side is
$$ -(a - c) \bigl( bc - ad + a(d - b) + b(a - c) \bigr) = -(a - c) \cdot 0 = 0 . $$
So $(a - c)^2 f(r_0) = R$, and since $a - c \neq 0$, the common root exists if and only if $R = 0$.

*Case $a = c$ and $b \neq d$.* Then $f - g$ is the constant $b - d \neq 0$, so there is no common root. And $R = (b - d)^2 \neq 0$.

*Case $a = c$ and $b = d$.* Then $f = g$ and $R = 0$. A common root is a root of $f$.

These three cases give parts 1 and 2. In an algebraically closed field the polynomial $f$ of the last case has a root, and this gives part 3.
:::

Only the last case uses that $K$ is algebraically closed. In $\mathbb{R}$ the polynomials $f = g = x^2 + 1$ give $R = 0$, and they have no common root in $\mathbb{R}$.

::: example ex:acfm-resultant (The polynomials of the opening)
Take $a = -3$, $b = 2$, $c = -1$ and $d = -2$, so $f = x^2 - 3x + 2$ and $g = x^2 - x - 2$. Then $b - d = 4$, $a - c = -2$ and $bc - ad = -2 - 6 = -8$. So
$$ R = 16 - (-2)(-8) = 16 - 16 = 0 . $$
The case $a \neq c$ of the proof gives the root $r_0 = (d - b)/(a - c) = (-4)/(-2) = 2$. Indeed $f = (x - 1)(x - 2)$ and $g = (x - 2)(x + 1)$.
:::

The polynomial $R$ is the resultant $\operatorname{Res}(f, g)$ of A5 (@def:splf-resultant). If $\alpha_1$ and $\alpha_2$ are the roots of $f$ in $\overline{K}$, then $\operatorname{Res}(f, g) = g(\alpha_1) g(\alpha_2)$, and A5 computes it as the determinant of a $4 \times 4$ matrix. When we expand this determinant, we get $R$. Our proof did not need the roots, and part 2 says what $R = 0$ means in a field that is not algebraically closed.

## The question behind the example

The formula
$$ \exists x \, (x^2 + a x + b = 0 \wedge x^2 + c x + d = 0) $$
has a quantifier. Part 3 says that in each algebraically closed field it is equivalent to the formula $R(a, b, c, d) = 0$, which has none. The equivalence does not depend on the field or on its characteristic, because $R$ has integer coefficients.

In the field $\mathbb{R}$ the same idea fails already for one polynomial. The formula $\exists x \, (x^2 + ax + b = 0)$ says that $a^2 - 4b \geq 0$. This is a statement about the order. In the language $\mathcal{L}_{\mathrm{ring}}$ it has no form without quantifiers, as Section 4.1 shows. Chapter 6 adds the order and treats the real numbers.

So we ask two questions.

1. Is each formula about algebraically closed fields equivalent to one without quantifiers, with one answer for all characteristics?
2. What follows in algebra from such an answer?

Section 5.2 answers the first question with yes. The rest of the chapter answers the second. It finds the definable sets, the theorem of the zeros, the closures, the definable functions and the codes. Then it carries sentences between characteristics.

::: check chk:acfm-opening
1. Compute $R$ for $f = x^2 - 1$ and $g = x^2 + x$. Which common root do you find?
2. In $\mathbb{Q}$, find $f$ and $g$ with $R = 0$ and no common root in $\mathbb{Q}$.
3. Why is the formula $R(a, b, c, d) = 0$ a formula of $\mathcal{L}_{\mathrm{ring}}$, although $R$ has the coefficient $-2$?
:::
