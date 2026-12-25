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

Other matrices give other answers. For
$$ A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} $$
the characteristic polynomial is $x^2 + 1$. Over $\mathbb{R}$ there is no transversal. Over $\mathbb{C}$ there are two, with the eigenvalues $i$ and $-i$. So a picture in real space can show no line at all where there are two. For a scalar matrix $A$ every nonzero vector is an eigenvector, and there are infinitely many transversals.

## A space of lines

Why should the number be finite, and why two? A line in space has four parameters: in general it is given by the points in which it meets two fixed planes, and each of these has two coordinates. To meet a given line is one condition. So four conditions should leave finitely many lines. This is only a guess, and it can fail, as the scalar matrices show.

To make it a proof we need a variety whose points are the lines of $\mathbb{P}^3$. This is the Grassmannian of the next two sections, a hypersurface of degree $2$ in $\mathbb{P}^5$. To meet a given line is one linear equation on it. Four linear equations in $\mathbb{P}^5$ leave a line in general, and a line usually meets a hypersurface of degree $2$ in two points. @sec:grsm-four-lines turns this into a theorem.

::: check chk:grsm-opening
1. Let $A$ be the diagonal matrix with the entries $2$ and $3$, and let $\operatorname{char} k = 0$. Find the two transversals of the lines @eq:grsm-model and the points where they meet $L_4$.
2. For which $A$ do the lines $L_3$ and $L_4$ meet? For which $A$ do $L_1$ and $L_4$ meet?
3. Let $\operatorname{char} k = 5$ and let $A$ be the matrix of @ex:grsm-golden. How many lines meet all four lines?
:::
