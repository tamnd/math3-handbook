---
title: Infinitely many solutions, but in few planes
---

Roth's theorem (@thm:drot-roth) says that $\lvert q\alpha - p\rvert\cdot\lvert q\rvert < \lvert q\rvert^{-\delta}$ has only finitely many solutions. The left side is a product of two linear forms in $(q, p)$. This chapter is about products of $n$ forms in $n$ variables.

## Three forms

Let $L_1$, $L_2$ and $L_3$ be the forms $x + \sqrt2\,y + \sqrt3\,z$, $x + \sqrt2\,y - \sqrt3\,z$ and $x - \sqrt2\,y - \sqrt3\,z$. Their determinant is $-4\sqrt6$, so they are linearly independent. For an integer point $u = (x, y, z)$ we write $\lvert u\rvert = \max(\lvert x\rvert, \lvert y\rvert, \lvert z\rvert)$.

::: example ex:dsub-three-forms (Three planes with small products)
On the plane $z = 0$ the product is $L_1L_2L_3 = (x + \sqrt2\,y)^2(x - \sqrt2\,y) = (x^2 - 2y^2)(x + \sqrt2\,y)$. The solutions of $x^2 - 2y^2 = 1$ with $y < 0$ give $x + \sqrt2\,y = 1/(x - \sqrt2\,y) \approx 1/(2x)$.

| point $u$ | $L_1L_2L_3(u)$ | $\lvert u\rvert\,L_1L_2L_3(u)$ |
| --- | --- | --- |
| $(3, -2, 0)$ | $0.17157\ldots$ | $0.51471\ldots$ |
| $(17, -12, 0)$ | $0.029437\ldots$ | $0.50043\ldots$ |
| $(2, 0, 1)$ | $0.26794\ldots$ | $0.53589\ldots$ |
| $(0, 11, -9)$ | $-0.032108\ldots$ | $-0.35318\ldots$ |

On $y = 0$ the product is $(x^2 - 3z^2)(x - \sqrt3\,z)$, and on $x = 0$ it is $-(2y^2 - 3z^2)(\sqrt2\,y + \sqrt3\,z)$. The solutions of $x^2 - 3z^2 = 1$ and of $2y^2 - 3z^2 = -1$ give small values in the same way.
:::

So each coordinate plane holds infinitely many points with $\lvert L_1L_2L_3(u)\rvert < c/\lvert u\rvert$. @fig:dsub-planes shows them.

::: figure fig:dsub-planes {fig=t8-dsub-planes width=0.85}
The $24$ integer points $u$ with $\lvert u\rvert \leq 60$ and $\lvert u\rvert\,\lvert L_1L_2L_3(u)\rvert < 1$ for the three forms of @ex:dsub-three-forms. Twenty of them lie in the planes $x = 0$, $y = 0$ and $z = 0$, drawn in grey. The other four lie on two lines, drawn dashed.
:::

The four points off the planes are $\pm(1, -35, 28)$ and $\pm(1, 35, -28)$. The theorem of this chapter says that finitely many proper subspaces always hold all the solutions.

## The theorem

A *proper subspace* of $\mathbb{Q}^n$ is a subspace $V \neq \mathbb{Q}^n$, and an integer point lies in $V$ if it is a vector of $V$. For a vector $x \in \mathbb{R}^n$ we write $\lvert x\rvert = \lvert x\rvert_\infty$ for the largest absolute value of a coordinate, and $\lvert x\rvert_2$ for its Euclidean length.

::: theorem thm:dsub-subspace (Schmidt's subspace theorem) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Let $n \geq 2$, let $L_1, \dots, L_n$ be linearly independent linear forms in $n$ variables with algebraic coefficients, and let $\delta > 0$. Then the points $x \in \mathbb{Z}^n$, $x \neq 0$, with
$$ \lvert L_1(x)\cdots L_n(x)\rvert < \lvert x\rvert^{-\delta} $$ {#eq:dsub-subspace}
lie in the union of finitely many proper subspaces of $\mathbb{Q}^n$.
:::

This is **[[schmidt-subspace-theorem|Schmidt's subspace theorem]]**. Schmidt proved it in 1972 [@schmidt1972]. We prove it for $n = 2$ (@prop:dsub-two) and for $n = 3$ (@thm:dsub-three). For $n \geq 4$ we state it, with the proof in Schmidt's book [@schmidt1980, Chapter VI] and in the book of Bombieri and Gubler [@bombierigubler2006, Chapter 7]. Each later result of this chapter says on which of these cases it rests.

Three remarks follow.

1. The subspaces cannot be replaced by finitely many points, by @ex:dsub-three-forms. The proof of this chapter gives no way to find them. Later versions bound their number, but do not find them (see the notes).
2. For $n = 1$ the only proper subspace is $0$, and the right statement is that the solutions are finitely many (@exr:dsub-one).
3. Both hypotheses are necessary: dependent forms (@exr:dsub-independent) and some forms with transcendental coefficients (@exr:dsub-algebraic) give solutions in no finite set of subspaces.

The next remark reduces complex coefficients to real ones. From now on all forms have real algebraic coefficients.

::: remark rem:dsub-complex (Complex coefficients)
Let $\bar L$ be the form with the conjugate coefficients of $L$. For real $x$, $\lvert\bar L(x)\rvert = \lvert L(x)\rvert$, and $\operatorname{Re}L$ and $\operatorname{Im}L$ have real algebraic coefficients. If $L$ and $\bar L \neq L$ are both among the forms, replace them by $\operatorname{Re}L$ and $\operatorname{Im}L$: the span stays the same, and $\lvert\operatorname{Re}L(x)\operatorname{Im}L(x)\rvert \leq \lvert L(x)\bar L(x)\rvert$. Otherwise replace $L$ by $\operatorname{Re}L$ or $\operatorname{Im}L$, whichever is independent of the other forms. Every solution of @eq:dsub-subspace is a solution for the new forms.
:::

## Two variables

For $n = 2$ the theorem is Roth's theorem in another form. @fig:dsub-region shows a region of this type.

::: figure fig:dsub-region {fig=t8-dsub-region width=0.8}
The region $\lvert xy(x + y)\rvert < 6$ in the plane, with the integer points in it. Far from $0$ the region lies near the three lines $x = 0$, $y = 0$ and $x + y = 0$. For two forms with an irrational slope the region near the line holds only finitely many points.
:::

::: proposition prop:dsub-two (The case of two variables) {lean="none: rests on Roth's theorem, which is not in Mathlib"}
@thm:dsub-subspace holds for $n = 2$.
:::

::: proof
Let $L_1, L_2$ be independent real forms, and let $z = (z_1, z_2) \in \mathbb{Z}^2$, $z \neq 0$, satisfy @eq:dsub-subspace. Since the forms are independent, there is $c > 0$ with $\max(\lvert L_1(z)\rvert, \lvert L_2(z)\rvert) \geq c\lvert z\rvert$ for all real $z$. So one of the forms, say $L = az_1 + bz_2$, satisfies $\lvert L(z)\rvert < c^{-1}\lvert z\rvert^{-1-\delta}$. We treat each form in turn.

If $b = 0$, then $z_1 = 0$ for large $\lvert z\rvert$. If $b \neq 0$, let $\alpha = -a/b$, so that $\lvert z_2 - \alpha z_1\rvert < C\lvert z\rvert^{-1-\delta}$ with $C = 1/(c\lvert b\rvert)$.

If $\alpha = u/v$ is rational, the integer $vz_2 - uz_1$ is $0$ for large $\lvert z\rvert$, and these points lie on one line.

If $\alpha$ is irrational, then $z_1 \neq 0$ for large $\lvert z\rvert$, since $z_1 = 0$ gives $\lvert z_2\rvert < 1$. Also $\lvert z\rvert \geq \lvert z_1\rvert$. Write $z = tz'$ with an integer $t \neq 0$ and a primitive point $z' = (q, p)$, $q > 0$. Then
$$ \left\lvert\alpha - \frac pq\right\rvert = \frac{\lvert z_2 - \alpha z_1\rvert}{\lvert z_1\rvert} < \frac C{\lvert z_1\rvert^{2+\delta}} \leq \frac C{q^{2+\delta}} . $$
For $q^{\delta/2} > C$ the right side is less than $q^{-2-\delta/2}$, and Roth's theorem with $\varepsilon = \frac\delta2$ leaves finitely many fractions $p/q$. Each of them gives one line $\mathbb{Q}z'$.

The points with small $\lvert z\rvert$ are finitely many, and each lies on a line. So all solutions lie on finitely many lines.
:::

Conversely, the case $n = 2$ gives Roth's theorem back (@exr:dsub-roth-back).

## The plan of the chapter

Section 9.2 draws the consequences for approximation. The proof for $n = 3$ follows Schmidt [@schmidt1980, Chapter VI]. An auxiliary polynomial in $m$ blocks of variables has a high order along the forms, and it vanishes on the planes of the first $n - 1$ minima (Section 9.4). Roth's lemma for planes of large heights bounds the order of vanishing (Sections 9.5 and 9.6). The two bounds contradict each other unless the planes are finitely many (Section 9.7).

@fig:dsub-plan shows the order of the steps.

::: figure fig:dsub-plan {fig=t8-dsub-plan width=0.95}
The proof as a diagram. Solid boxes are proved in this chapter, and the dashed boxes are stated. The arrows go from a result to the results that use it.
:::

::: check chk:dsub-opening
1. Compute $L_1L_2L_3$ at $(577, -408, 0)$ to three digits, and compare it with $1/(2\lvert u\rvert)$.
2. Why does @thm:dsub-subspace fail for $n = 1$ in the form with subspaces, for the form $L(x) = x/10$?
3. In the proof of @prop:dsub-two, which step uses that $\alpha$ is algebraic?
:::
