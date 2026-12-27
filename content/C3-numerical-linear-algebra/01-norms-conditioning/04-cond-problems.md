---
title: The condition of a problem
---

C1 defined the [[relative-condition-number|relative condition number]] $\kappa_f(x)$ of a problem $f$ at the data $x$ (@def:flp-condition-number). It is the largest factor by which a small relative change of the data can grow in the result, in the limit of small changes. For data and results that are vectors or matrices we measure the changes with norms. This section finds the condition numbers of the three basic problems of linear algebra: the product $Ax$, the solution of $Ax = b$, and the inverse.

Throughout, $A$ is a square invertible matrix of order $n$, the norm on $F^n$ is fixed, and the norm on matrices is its operator norm. The condition number of $A$ is
$$ \kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert , $$ {#eq:cond-kappa}
as in A1 (@def:condition-number) and A2. We write $\kappa_p(A)$ for the $p$-norm. Always $\kappa(A) \ge \lVert A A^{-1} \rVert = 1$, and $\kappa(cA) = \kappa(A)$ for $c \ne 0$. Example: for $A$ with the rows $(1, 2)$ and $(3, 4)$, $A^{-1}$ has the rows $(-2, 1)$ and $(1.5, -0.5)$. So $\lVert A \rVert_\infty = 7$, $\lVert A^{-1} \rVert_\infty = 3$ and $\kappa_\infty(A) = 21$. The test `TestInverse` of the package `mat` checks this with `mat.Inverse`, which solves with the LU factors of partial pivoting.

## Products and solutions

::: proposition prop:cond-matvec (The condition of a product and of a solution)
Let $A$ be invertible.

1. The condition number of $x \mapsto Ax$ at $x \ne 0$ is $\lVert A \rVert \, \lVert x \rVert / \lVert Ax \rVert$, and it is at most $\kappa(A)$.
2. The condition number of $b \mapsto A^{-1} b$ at $b \ne 0$ is $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert A^{-1} b \rVert$, and it is at most $\kappa(A)$.

In both cases the bound $\kappa(A)$ is reached for some data.
:::

::: proof
The map $f(x) = Ax$ is linear, so $f(x + \Delta x) - f(x) = A \Delta x$, and the quotient in @eq:flp-kappa is
$$ \frac{\lVert A \Delta x \rVert / \lVert Ax \rVert}{\lVert \Delta x \rVert / \lVert x \rVert} . $$
Its supremum over $\Delta x \ne 0$ is $\lVert A \rVert \, \lVert x \rVert / \lVert Ax \rVert$, for changes of every size, so the limit in @eq:flp-kappa is this value. Since $\lVert x \rVert = \lVert A^{-1} A x \rVert \le \lVert A^{-1} \rVert \, \lVert Ax \rVert$, it is at most $\kappa(A)$. Equality holds when $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert \, \lVert w \rVert$ for $w = Ax$, and such a $w \ne 0$ exists because the maximum in @eq:cond-operator-norm is attained. Part 2 is part 1 for the matrix $A^{-1}$, since $\kappa(A^{-1}) = \kappa(A)$.
:::

::: lean prop:cond-matvec
:::

So the same number $\kappa(A)$ bounds the condition of the product and of the solution, but for a given $x$ or $b$ the problem can be much better conditioned. For the matrix of @fig:cond-opening and $b = (1, 1)$ the solution is $x = (1, 0)$, and the condition number of part 2 is $\lVert A^{-1} \rVert_\infty = (2 + \delta)/\delta$, half of $\kappa_\infty(A)$, as we found there.

## The inverse

The map $A \mapsto A^{-1}$ is not linear, but it has the same condition number.

::: proposition prop:cond-inverse-condition (The condition of the inverse) {lean="none: Mathlib has no relative condition number of a map, and the norm of the derivative of inversion needs the rank one maps of the text in every operator norm"}
The relative condition number of $A \mapsto A^{-1}$, with the changes of $A$ and of $A^{-1}$ measured in the operator norm, is $\kappa(A)$.
:::

::: proof
Let $E$ be a matrix with $\lVert A^{-1} \rVert \, \lVert E \rVert < 1$. By @lem:man-near-invertible $A + E$ is invertible, and from $(A + E)^{-1} - A^{-1} = -(A + E)^{-1} E A^{-1}$,
$$ \lVert (A + E)^{-1} - A^{-1} \rVert \le \frac{\lVert A^{-1} \rVert^2 \, \lVert E \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} . $$
Divide by $\lVert A^{-1} \rVert$ and by $\lVert E \rVert / \lVert A \rVert$. The quotient of the relative changes is at most $\kappa(A) / (1 - \lVert A^{-1} \rVert \, \lVert E \rVert)$, which tends to $\kappa(A)$ as $E \to 0$.

For the lower bound choose unit vectors $v$ and $w$ with $\lVert A^{-1} v \rVert = \lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, and let $z$ be a dual vector of $A^{-1} v$ (@prop:cond-dual-dual), so that $z^* A^{-1} v = \lVert A^{-1} \rVert$ and $\lVert z \rVert_D = 1$. Put $E = t \, w z^*$ with $t > 0$. By @lem:cond-rank-one, $\lVert E \rVert = t$. Now
$$ A^{-1} E A^{-1} v = t \, A^{-1} w \, (z^* A^{-1} v) = t \lVert A^{-1} \rVert \, A^{-1} w , $$
which has the norm $t \lVert A^{-1} \rVert^2$. Since $(A + E)^{-1} E A^{-1} = A^{-1} E A^{-1} - (A + E)^{-1} E A^{-1} E A^{-1}$, and the last term has a norm of order $t^2$, $\lVert (A + E)^{-1} - A^{-1} \rVert \ge t \lVert A^{-1} \rVert^2 - O(t^2)$. So the quotient of the relative changes tends to at least $\kappa(A)$ as $t \to 0$.
:::

## The perturbation theorem

A computed solution of $Ax = b$ is at best the exact solution of a system with changed $A$ and $b$. The perturbation theorem of A2 (@thm:man-perturbation) bounds its error. We prove it again in a form with one parameter $\varepsilon$ for the size of both changes, and show that it cannot be improved.

::: theorem thm:cond-perturbation (Perturbation of a linear system)
Let $A$ be invertible, $Ax = b$ with $b \ne 0$, and
$$ (A + \Delta A)(x + \Delta x) = b + \Delta b , \qquad \lVert \Delta A \rVert \le \varepsilon \lVert A \rVert , \qquad \lVert \Delta b \rVert \le \varepsilon \lVert b \rVert , $$
with $\varepsilon \kappa(A) < 1$. Then
$$ \frac{\lVert \Delta x \rVert}{\lVert x \rVert} \le \frac{\varepsilon}{1 - \varepsilon \kappa(A)} \Big( \kappa(A) + \frac{\lVert A^{-1} \rVert \, \lVert b \rVert}{\lVert x \rVert} \Big) \le \frac{2 \varepsilon \kappa(A)}{1 - \varepsilon \kappa(A)} . $$ {#eq:cond-perturbation}
For every $A$ and $\varepsilon$ with $\varepsilon \kappa(A) < 1$ there are $b$, $\Delta A$ and $\Delta b$ for which the first inequality is an equality.
:::

::: proof
Since $\lVert A^{-1} \rVert \, \lVert \Delta A \rVert \le \varepsilon \kappa(A) < 1$, the matrix $A + \Delta A$ is invertible by @lem:man-near-invertible, and $\Delta x$ is well defined. Subtract $Ax = b$ from the changed system: $A \Delta x = \Delta b - \Delta A \, x - \Delta A \, \Delta x$. Multiply by $A^{-1}$ and take norms:
$$ \lVert \Delta x \rVert \le \lVert A^{-1} \rVert \big( \varepsilon \lVert b \rVert + \varepsilon \lVert A \rVert \, \lVert x \rVert + \varepsilon \lVert A \rVert \, \lVert \Delta x \rVert \big) . $$
Move the last term to the left: $(1 - \varepsilon \kappa(A)) \lVert \Delta x \rVert \le \varepsilon ( \lVert A^{-1} \rVert \, \lVert b \rVert + \kappa(A) \lVert x \rVert )$. Divide by $\lVert x \rVert$ and by $1 - \varepsilon \kappa(A)$. The second inequality holds because $\lVert b \rVert = \lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$.

For the equality, choose $w$ with $\lVert w \rVert = 1$ and $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, and put $b = w$ and $x = A^{-1} w$. Let $y$ be a dual vector of $x$, so that $y^* x = \lVert x \rVert = \lVert A^{-1} \rVert$ and $\lVert y \rVert_D = 1$. Put
$$ \Delta A = -\varepsilon \lVert A \rVert \, w y^* , \qquad \Delta b = \varepsilon w . $$
By @lem:cond-rank-one, $\lVert \Delta A \rVert = \varepsilon \lVert A \rVert$, and $\lVert \Delta b \rVert = \varepsilon \lVert b \rVert$. For a number $c$,
$$ (A + \Delta A)(cx) = c \big( w - \varepsilon \lVert A \rVert \, w \, y^* x \big) = c \big( 1 - \varepsilon \kappa(A) \big) w . $$
This equals $b + \Delta b = (1 + \varepsilon) w$ for $c = (1 + \varepsilon)/(1 - \varepsilon \kappa(A))$. So $\Delta x = (c - 1) x$, and
$$ \frac{\lVert \Delta x \rVert}{\lVert x \rVert} = c - 1 = \frac{\varepsilon (\kappa(A) + 1)}{1 - \varepsilon \kappa(A)} . $$
Here $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert x \rVert = 1$, so this is the first bound of @eq:cond-perturbation.
:::

::: lean thm:cond-perturbation
:::

The second bound is A2's bound with $\lVert E \rVert / \lVert A \rVert$ and $\lVert e \rVert / \lVert b \rVert$ both at most $\varepsilon$. The first bound is sharper. Its two terms separate the two sources of error: $\kappa(A)$ comes from the change of $A$, and $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert x \rVert$, the condition number of part 2 of @prop:cond-matvec, comes from the change of $b$. When only $b$ changes, the first term is absent.

The function `WorstPerturbation` of the package `norms` builds the changes of the proof for the $\infty$-norm. There $w$ is the vector of the signs of the row of $A^{-1}$ with the largest 1-norm, and $y$ is the dual vector of $x$ for the $\infty$-norm. For $A$ with the rows $(1, 2)$ and $(3, 4)$, the first row of $A^{-1}$ has the largest 1-norm, so $w = (-1, 1)$, $x = A^{-1} w = (3, -2)$ and $y = (1, 0)$. With $\varepsilon = 10^{-3}$ the relative change of $x$ is $0.022/0.979 \approx 0.02247$. The test `TestWorstPerturbation` checks the equality to six digits for ten random matrices of order 4.

@fig:cond-perturbation compares the bound with random changes, whose errors usually lie well below it. But the bound is the only safe guess, and its size is set by $\kappa(A)$.

::: figure fig:cond-perturbation {fig=c3-cond-perturbation width=0.8}
Matrices of order 8 with $\kappa_2(A) = 1, 10, \dots, 10^7$ and random right sides, changed by $\varepsilon = 10^{-8}$ in the $\infty$-norm. The plot shows $\lVert \Delta x \rVert_\infty / (\varepsilon \lVert x \rVert_\infty)$ against $\kappa_\infty(A)$. The changes of the proof of @thm:cond-perturbation (dots) lie on the solid line $\kappa$, because their bound is $\kappa + 1$. The 20 random changes for each matrix (circles) lie below it, most by a factor between 3 and 100. The dashed line is $2\kappa$, the second bound of @eq:cond-perturbation.
:::

::: check chk:cond-problems
1. Find $\kappa_1(A)$ for $A$ with the rows $(1, 2)$ and $(3, 4)$.
2. Let $A = \operatorname{diag}(1, 10^{-6})$. Find the condition number of $b \mapsto A^{-1} b$ at $b = (1, 0)$ and at $b = (0, 1)$ in the $\infty$-norm.
3. With $\kappa(A) = 10^4$ and $\varepsilon = 10^{-8}$, what does @eq:cond-perturbation give for $\lVert \Delta x \rVert / \lVert x \rVert$?
:::
