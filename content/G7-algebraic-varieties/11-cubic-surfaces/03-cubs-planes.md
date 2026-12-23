---
title: Five planes
---

## The planes through a line

Let $S = V(F)$ be a smooth cubic surface. By @thm:grsm-lines-surfaces it contains a line $l$. A plane $H$ through $l$ cuts $S$ in $l$ and in a conic, by @prop:cubs-plane-sections. When we turn $H$ about $l$, the conic changes. For which planes is it a pair of lines?

We choose coordinates $x, y, z, w$ such that $l$ is $z = w = 0$. Since $F = 0$ on $l$, each term of $F$ contains $z$ or $w$. We sort by the powers of $x$ and $y$:
$$ F = ax^2 + bxy + cy^2 + dx + ey + f . $$ {#eq:cubs-sorted}
Here $a, \dots, f \in k[z, w]$ are $0$ or forms, $a, b, c$ of degree $1$, $d, e$ of degree $2$ and $f$ of degree $3$. The planes through $l$ are the sets
$$ H_{[\lambda : \mu]} = \{ [x : y : \lambda s : \mu s] \} , \qquad [\lambda : \mu] \in \mathbb{P}^1 , $$ {#eq:cubs-pencil}
and $[x : y : s]$ are coordinates in $H_{[\lambda : \mu]}$, with $l$ as the line $s = 0$. The section is
$$ F(x, y, \lambda s, \mu s) = s \, (ax^2 + bxy + cy^2 + dxs + eys + fs^2) , $$ {#eq:cubs-section}
where $a, \dots, f$ now stand for the values at $(\lambda, \mu)$. The factor in the brackets is the *residual conic* of $H_{[\lambda : \mu]}$.

::: lemma lem:cubs-conic (When a conic is a pair of lines) {lean="none: Mathlib does not have the criterion that a ternary quadratic form is a product of two linear forms exactly when this determinant vanishes, in every characteristic"}
Let $q = ax^2 + bxy + cy^2 + dxs + eys + fs^2$ be a form with coefficients in $k$, and let
$$ \Delta(q) = 4acf + bde - ae^2 - cd^2 - fb^2 . $$ {#eq:cubs-delta}
Then $\Delta(q) = 0$ if and only if $q$ is a product of two linear forms. This holds in every characteristic.
:::

::: proof
*Change of coordinates.* Let $q'$ come from $q$ by a linear substitution with the matrix $M$. Then $\Delta(q') = (\det M)^2\Delta(q)$. This is an identity between polynomials with integer coefficients in $a, \dots, f$ and the entries of $M$. Over $\mathbb{Q}$ it holds, because $2\Delta(q)$ is the determinant of the symmetric matrix
$$ \begin{pmatrix} 2a & b & d \\ b & 2c & e \\ d & e & 2f \end{pmatrix} . $$ {#eq:cubs-hessian}
So it holds over every field.

*A product.* If $q$ is a product of two linear forms, then in suitable coordinates $q = xy$ or $q = ax^2$. In both cases $\Delta(q) = 0$.

*The converse.* Let $\Delta(q) = 0$. It is enough to find a point $p$ where $q$ and its three derivatives are $0$. Then we move $p$ to $[0 : 0 : 1]$. There $d = e = f = 0$, so $q$ is a form in $x$ and $y$ only, and it is $0$ or a product of two linear forms (@prop:pvar-line-hypersurface).

The matrix @eq:cubs-hessian sends $(x, y, s)$ to the three derivatives of $q$. If $\operatorname{char} k \ne 2$, its determinant is $0$, so there is a point $p$ where the derivatives are $0$. Euler's formula $2q = xq_x + yq_y + sq_s$ gives $q(p) = 0$.

Let $\operatorname{char} k = 2$. If $b = d = e = 0$, then $q = ax^2 + cy^2 + fs^2$ is the square of a linear form, because $k$ contains square roots. Otherwise let $p = [e : d : b]$. The three derivatives $by + ds$, $bx + es$, $dx + ey$ are $0$ at $p$. And $q(e, d, b) = ae^2 + cd^2 + fb^2 + 3bde = \Delta(q) = 0$.
:::

For the residual conics, $\Delta$ is a function of the plane. By the degrees of $a, \dots, f$, each of its five terms is $0$ or a form of degree $5$ in $\lambda$ and $\mu$. For example the degree of $acf$ is $1 + 1 + 3$, and the degree of $bde$ is $1 + 2 + 2$. So if $\Delta \ne 0$, then there are at most five planes with $\Delta = 0$. Other coordinates with the same line $l$ change $\Delta$ only by a linear substitution of $\lambda, \mu$ and a constant factor, by the proof of @lem:cubs-conic.

@fig:cubs-five-planes shows what we are going to prove.

::: definition def:cubs-tritangent (Tritangent plane)
A **tritangent plane** of a smooth cubic surface $S$ is a plane that cuts $S$ in three lines.
:::

::: lean def:cubs-tritangent
:::

If the three lines do not pass through one point, then the plane is the tangent plane at the three points where two of them meet. This is the reason for the name.

::: theorem thm:cubs-five-planes (Five planes through a line) {lean="none: Mathlib has no tritangent planes of a smooth cubic surface with their parameters as zeros of a quintic, so this theorem has no statement there"}
Let $l$ be a line on a smooth cubic surface $S$.

1. Exactly five tritangent planes $H_1, \dots, H_5$ contain $l$. Their parameters are the zeros of $\Delta$, and each zero is simple.
2. Let $l_i$ and $l_i'$ be the other two lines of $S$ in $H_i$. The ten lines $l_1, l_1', \dots, l_5, l_5'$ are different, they meet $l$, and every line of $S$ that meets $l$ and is not equal to $l$ is one of them.
3. If $i \ne j$, then $l_i$ and $l_i'$ do not meet $l_j$ or $l_j'$.
:::

::: proof
*Part 1.* By @lem:cubs-conic and @prop:cubs-plane-sections the tritangent planes through $l$ are the planes with $\Delta = 0$. The form $\Delta$ is $0$, or it has a zero in $\mathbb{P}^1$. So there is a plane $H$ with $\Delta = 0$. We choose the coordinates such that $H$ is $w = 0$, that is $[\lambda : \mu] = [1 : 0]$. We claim that the coefficient of $\lambda^4\mu$ in $\Delta$ is not $0$. Then $\Delta \ne 0$ and the zero is simple. Since this holds for each zero, there are five.

The plane $H$ contains $l$ and two more lines $m$ and $n$ of $S$. In $H$ the line $l$ is $z = 0$. We write $F = F_H(x, y, z) + wQ$. We count modulo $\mu^2$ for $\lambda = 1$, that is, with $z = 1$ and modulo $w^2$.

*First case: $l$, $m$, $n$ do not pass through one point.* Then we can choose $x$ and $y$ such that $m$ is $x = 0$ and $n$ is $y = 0$ in $H$. After division by a constant, $F = xyz + wQ$. So $b = z + b_1w$ with a constant $b_1$, and $w$ divides $a$, $c$, $d$, $e$ and $f$. Each term of $\Delta$ other than $fb^2$ has two factors that $w$ divides. So
$$ \Delta \equiv -f_1\lambda^4\mu \pmod{\mu^2} , $$
where $f_1$ is the coefficient of $z^2w$ in $F$. The point $[0 : 0 : 1 : 0]$ lies on $S$. The derivatives of $F$ by $x$, $y$, $z$ are $0$ there, and the derivative by $w$ is $f_1$. Since $F$ is smooth, $f_1 \ne 0$.

*Second case: $l$, $m$, $n$ pass through one point $p$.* We choose $x$ and $y$ such that $p = [0 : 1 : 0 : 0]$, and such that $m$ is $x = 0$ and $n$ is $x = z$ in $H$. Then $F = xz(x - z) + wQ$. So $a = z + a_1w$ and $d = -z^2 + w(\cdots)$, and $w$ divides $b$, $c$, $e$ and $f$. The only term of $\Delta$ without the factor $w^2$ is $cd^2$. So
$$ \Delta \equiv -c_1\lambda^4\mu \pmod{\mu^2} , $$
where $c_1$ is the coefficient of $y^2w$ in $F$. At $p$ the derivatives of $F$ by $x$, $y$, $z$ are $0$, and the derivative by $w$ is $c_1$. So $c_1 \ne 0$.

*Part 2.* Two planes $H_i$ and $H_j$ have only $l$ in common. So the ten lines are different, and each of them meets $l$, because it lies in a plane with $l$. Let $m \ne l$ be a line of $S$ that meets $l$. The plane $H$ of $l$ and $m$ cuts $S$ in $l$, in $m$ and in a third line. So $H$ is one of the $H_i$, and $m$ is $l_i$ or $l_i'$.

*Part 3.* A common point of $l_i$ and $l_j$ lies in $H_i \cap H_j = l$. Then $l$, $l_i$ and $l_j$ are three lines of $S$ through one point. By @prop:cubs-three-lines they lie in one plane, but $H_i \ne H_j$. The other pairs are the same.
:::

::: figure fig:cubs-five-planes {fig=g7-cubs-five-planes width=0.85}
A line $l$ of a smooth cubic surface, drawn in the middle, and its five tritangent planes. Each plane contains two more lines of the surface. The surface itself is not drawn. Lines in different planes do not meet.
:::

So each line of $S$ meets exactly ten others.

::: example ex:cubs-fermat-planes (A line of the Fermat surface)
Let $\operatorname{char} k \ne 3$, and let $l$ be the line $x + y = z + w = 0$ of the Fermat surface. We use $u = x + y$ and $v = z + w$ in place of $y$ and $w$. Since $x^3 + y^3 = u(3x^2 - 3ux + u^2)$, the plane $u = \lambda s$, $v = \mu s$ has the residual conic
$$ \lambda(3x^2 - 3\lambda xs + \lambda^2s^2) + \mu(3z^2 - 3\mu zs + \mu^2s^2) = 0 $$ {#eq:cubs-fermat-conic}
with the coordinates $x$, $z$, $s$. With $a = 3\lambda$, $b = 0$, $c = 3\mu$, $d = -3\lambda^2$, $e = -3\mu^2$ and $f = \lambda^3 + \mu^3$ we get
$$ \Delta = 36\lambda\mu(\lambda^3 + \mu^3) - 27\lambda\mu^4 - 27\lambda^4\mu = 9\lambda\mu(\lambda^3 + \mu^3) . $$
This form has five simple zeros: $\lambda = 0$, $\mu = 0$ and $\lambda = -\omega\mu$ with $\omega^3 = 1$. The plane $\mu = 0$ is $z + w = 0$. It contains $l$ and the lines $x + \omega y = z + w = 0$ for the two other cube roots $\omega \ne 1$.
:::

Once we know that $H$ cuts $S$ in three different lines, the proof uses the smoothness of $S$ only through one derivative at one point. If $S$ has a singular point outside $l$, then $\Delta$ is $0$ or has a multiple zero (@exr:cubs-multiple-root).

::: check chk:cubs-planes
1. Let $l$ be the line of @ex:cubs-fermat-planes. For which of its five planes do the three lines pass through one point, if $\operatorname{char} k \ne 2$?
2. The surface $xyz = w^3$ contains the line $x = w = 0$. Compute the form $\Delta$ for this line. What does the result say?
3. In a tritangent plane, can two of the three lines be equal?
:::
