---
title: Lines that meet four lines
---

## Four lines in coordinates

Three lines in space that do not meet each other have many common transversals, that is, lines that meet all three. How many of these meet a fourth line, too?

We compute one example. Write the points of $\mathbb{P}^3$ as $[u_0 : u_1 : v_0 : v_1]$, or $[u : v]$ with two vectors $u, v \in k^2$ that are not both $0$. Let $A$ be a $2 \times 2$ matrix over $k$. The four lines are
$$ L_1 : u = 0 , \qquad L_2 : v = 0 , \qquad L_3 : u = v , \qquad L_4 : u = Av . $$ {#eq:grsm-model}
Each of them is given by two linear equations.

::: example ex:grsm-golden (Two transversals and the golden ratio)
Let $L$ be a line that meets $L_1$, $L_2$ and $L_3$. It has a point $[0 : b]$ on $L_1$ and a point $[a : 0]$ on $L_2$, with $a, b \ne 0$. These two points are different, so $L$ consists of the points $[sa : tb]$. One of them lies on $L_3$, so $sa = tb$ for some $(s, t) \ne (0, 0)$. Hence $a$ and $b$ are proportional, and we may take $b = a$. So
$$ L = T_a = \{ [sa : ta] : [s : t] \in \mathbb{P}^1 \} , \qquad a \in k^2 , \ a \ne 0 . $$ {#eq:grsm-transversal}
Conversely, each $T_a$ meets $L_1$, $L_2$ and $L_3$, in the points with $s = 0$, with $t = 0$ and with $s = t$.

The line $T_a$ meets $L_4$ if and only if $sa = tAa$ for some $(s, t) \ne (0, 0)$. For $t = 0$ this gives $s = 0$ as well, so $t \ne 0$. Hence the condition says that $a$ is an [[eigenvector|eigenvector]] of $A$, with the eigenvalue $s/t$. So the transversals of the four lines belong to the eigenlines of $A$.

Take
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix} . $$
Its characteristic polynomial is $x^2 - x - 1$. Over $\mathbb{R}$ it has the two roots $\varphi = (1 + \sqrt 5)/2$, the golden ratio, and $1 - \varphi = -1/\varphi$. The eigenvectors are $(\varphi, 1)$ and $(1 - \varphi, 1)$. So exactly two lines meet the four lines (@fig:grsm-opening), and their coordinates need $\sqrt 5$, although the equations of the four lines have only the coefficients $0$, $1$ and $-1$.
:::

::: figure fig:grsm-opening {fig=g7-grsm-opening width=0.72}
The four lines of @ex:grsm-golden after a projective map that moves all points of the picture to a finite place. The two thick lines meet all four. Dots mark the eight points where they meet.
:::

Other matrices give other answers. For
$$ A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} $$
the characteristic polynomial is $x^2 + 1$. Over $\mathbb{R}$ there is no transversal. Over $\mathbb{C}$ there are two, with the eigenvalues $i$ and $-i$. So a picture in real space can show no line at all where there are two. For a scalar matrix $A$ every vector is an eigenvector, and there are infinitely many transversals.

## A space of lines

Why should the number be finite, and why two? Count the parameters. A line that does not lie in the plane $x_0 = 0$ or in the plane $x_1 = 0$ meets each of them in a point. If these two points are different, they give the line back. Each of them has two free coordinates. So a line in space has four parameters. To meet a given line is one condition: of the two equations of the given line, one can be used to find the point, and the other one must hold there. Four conditions on four parameters should leave finitely many lines.

This count is only a guess. It says nothing about the number, and it can fail, as the scalar matrices show. To make it a proof we need a variety whose points are the lines of $\mathbb{P}^3$. The next two sections construct it. It is a hypersurface of degree $2$ in $\mathbb{P}^5$, and "to meet a given line" is one linear equation on it. Four linear equations in $\mathbb{P}^5$ leave a line, and a line meets a hypersurface of degree $2$ in two points, or in one, or it lies inside. This explains the number two. @sec:grsm-four-lines turns it into a theorem.

The same idea works for other questions. Do all surfaces of degree $3$ contain a line? How many lines has space over a field with five elements? In each case we first construct a variety of linear subspaces, and then we compute with it.

::: check chk:grsm-opening
1. Let $A$ be the diagonal matrix with the entries $2$ and $3$, and let $\operatorname{char} k = 0$. Find the two transversals of the lines @eq:grsm-model and the points where they meet $L_4$.
2. For which $A$ do the lines $L_3$ and $L_4$ meet? For which $A$ do $L_1$ and $L_4$ meet?
3. Let $\operatorname{char} k = 5$ and let $A$ be the matrix of @ex:grsm-golden. How many lines meet all four lines?
:::
