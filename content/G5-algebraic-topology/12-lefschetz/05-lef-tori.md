---
title: Maps of tori
---

On a torus the theorem does more than find one fixed point. For the linear maps it counts all of them, and the count is $|L(f)|$ when $L(f) \neq 0$.

## Linear maps of the torus

Let $T^n = \mathbb{R}^n / \mathbb{Z}^n$, and let $A$ be an $n \times n$ integer matrix. Since $A \mathbb{Z}^n \subseteq \mathbb{Z}^n$, the map $x \mapsto A x$ of $\mathbb{R}^n$ induces a map
$$ f_A \colon T^n \to T^n , \qquad f_A(x + \mathbb{Z}^n) = A x + \mathbb{Z}^n . $$
For $n = 1$ this is $z \mapsto z^d$ with $A = (d)$. The map $f_A$ is a homeomorphism when $\det A = \pm 1$, since $A^{-1}$ is then an integer matrix.

The loop $t \mapsto t e_j$, $0 \le t \le 1$, is the $j$-th circle of $T^n$. Its image $t \mapsto t A e_j$ lifts to the path from $0$ to the column $A e_j$, so it is homotopic to the loop of $\sum_i a_{ij} e_i$. Hence $f_*$ is the matrix $A$ on $\pi_1(T^n) \cong \mathbb{Z}^n$, and on $H_1(T^n) \cong \mathbb{Z}^n$ by @thm:shom-hurewicz.

::: theorem thm:lef-torus (Fixed points of linear maps of tori) {lean="none: the proof needs the homology of the torus, which this library has not stated yet"}
Let $A$ be an $n \times n$ integer matrix.

1. $L(f_A) = \det(I - A)$.
2. If $\det(I - A) \neq 0$, then $f_A$ has exactly $|\det(I - A)|$ fixed points, the points $x + \mathbb{Z}^n$ with $(A - I) x \in \mathbb{Z}^n$.
:::

::: proof
Part 1. Let $\alpha_1, \ldots, \alpha_n$ be the basis of $H^1(T^n)$ dual to the circles, as in @prop:cup-tn. By @prop:coh-free-case, $f^*$ on $H^1$ is the transpose of $f_*$, so $f^* \alpha_i = \sum_j a_{ij} \alpha_j$. For $S = \{ i_1 < \cdots < i_k \}$, expand $f^* \alpha_S = f^* \alpha_{i_1} \cdots f^* \alpha_{i_k}$ by the rules $\alpha_j^2 = 0$ and $\alpha_j \alpha_l = - \alpha_l \alpha_j$. The coefficient of $\alpha_S$ is the alternating sum over the orders of $S$, which is the minor $\det A_{S S}$ on the rows and columns in $S$. So $\operatorname{tr} f^*|_{H^k} = \sum_{|S| = k} \det A_{S S}$. By @prop:coh-free-case again, $f_*$ on $H_k$ has the same trace, so
$$ L(f_A) = \sum_{S \subseteq \{ 1, \ldots, n \}} (-1)^{|S|} \det A_{S S} . $$
The $j$-th column of $I - A$ is $e_j - A e_j$. The determinant is linear in each column, so $\det(I - A)$ is a sum over the sets $S$ of columns where we take $- A e_j$. In that term, expansion along the columns $e_j$ with $j \notin S$ leaves $(-1)^{|S|} \det A_{S S}$. So the two sums agree.

Part 2. A point $x + \mathbb{Z}^n$ is fixed when $A x - x \in \mathbb{Z}^n$. Put $B = A - I$, with $\det B = \pm \det(I - A) \neq 0$. The map $x \mapsto B x$ is a bijection from $B^{-1} \mathbb{Z}^n / \mathbb{Z}^n$, the set of fixed points, onto $\mathbb{Z}^n / B \mathbb{Z}^n$. By @thm:fab-smith, $B = P D Q$ with unimodular $P$ and $Q$ and a diagonal $D$ with the entries $d_1, \ldots, d_n$. So $\mathbb{Z}^n / B \mathbb{Z}^n \cong \mathbb{Z}^n / D \mathbb{Z}^n$, which has $|d_1 \cdots d_n| = |\det B|$ elements.
:::

At each fixed point, $f_A$ looks like the linear map $A$ near a fixed point of $\mathbb{R}^n$. All of them count with the same sign, the sign of $\det(I - A)$, so the number of fixed points is $|L(f_A)|$. For a general map, the fixed points come with signs, the fixed point indices, and their sum is $L(f)$. We do not define the index here.

## The cat map

Take
$$ A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad \det A = 1 , \qquad \operatorname{tr} A = 3 . $$ {#eq:lef-cat-matrix}
The map $f_A$ is a homeomorphism of $T^2$. It stretches the unit square along the eigenvector of the eigenvalue $\lambda = \frac{3 + \sqrt{5}}{2}$ and shrinks it along the other one, and then cuts and puts the pieces back into the square (@fig:lef-cat-map).

::: figure fig:lef-cat-map {fig=g5-lef-cat-map width=0.95}
(a) The image of the unit square under $A$, the parallelogram with the corners $0$, $(2, 1)$, $(3, 2)$, $(1, 1)$. (b) The parallelogram cut along the lines of $\mathbb{Z}^2$, and its pieces moved back into the unit square by integer vectors. They fill the square once, since $\det A = 1$.
:::

::: proposition prop:lef-cat-map (The cat map) {lean="none: the proof needs the homology of the torus, which this library has not stated yet"}
For the matrix $A$ of @eq:lef-cat-matrix, $L(f_A) = -1$, and $0$ is the only fixed point of $f_A$. The map $f_{A^2}$ has the $5$ fixed points $\frac{k}{5}(1, 2)$ for $k = 0, \ldots, 4$, modulo $\mathbb{Z}^2$.
:::

::: proof
$\det(I - A) = (1 - 2)(1 - 1) - (-1)(-1) = -1$. So @thm:lef-torus gives $L(f_A) = -1$ and one fixed point, which is $0$. Next, $A^2 = \begin{pmatrix} 5 & 3 \\ 3 & 2 \end{pmatrix}$ and $\det(I - A^2) = (-4)(-1) - 9 = -5$. So $f_{A^2}$ has $5$ fixed points. For $x = \frac{1}{5}(1, 2)$, $(A^2 - I) x = \frac{1}{5}(4 + 6, 3 + 2) = (2, 1) \in \mathbb{Z}^2$. So the $5$ multiples of $x$ are fixed, and they are distinct modulo $\mathbb{Z}^2$.
:::

The four points with $k \neq 0$ are not fixed by $f_A$. Since $A x = \frac{1}{5}(4, 3) \equiv 4 x$, the map $f_A$ multiplies $k$ by $4 \equiv -1$ modulo $5$. So it swaps $k = 1$ with $k = 4$ and $k = 2$ with $k = 3$: two orbits of period $2$ (@fig:lef-periodic). The function `TorusFixed` of `examples/G5/lefschetz/lefschetz.go` lists the fixed points of $f_A$ for any $A$, and `TorusCount` returns $|\det(I - A)|$.

::: figure fig:lef-periodic {fig=g5-lef-periodic width=0.5}
The $5$ fixed points of $f_{A^2}$ on the unit square, the points $\frac{k}{5}(1, 2)$ modulo $\mathbb{Z}^2$, each labelled by $k$. The point $0$ is fixed by $f_A$, and the arrows show the two orbits $\{ \frac{1}{5}(1, 2), \frac{1}{5}(4, 3) \}$ and $\{ \frac{1}{5}(2, 4), \frac{1}{5}(3, 1) \}$ of period $2$.
:::

::: algorithm alg:lef-torus (Fixed points of a linear map of the torus)
1. input: an $n \times n$ integer matrix $A$ with $D = \det(I - A) \neq 0$
2. return the count $|D|$ of @thm:lef-torus
3. to list the points, note that $D (A - I)^{-1}$ is an integer matrix by the adjugate formula, so each fixed point $x$ has $|D| x \in \mathbb{Z}^n$
4. for $n = 2$: for each $i \in \{ 0, \ldots, |D| - 1 \}$, solve the two congruences $(A - I) (i, j) \equiv 0$ modulo $|D|$ in $j$, and list the points $\frac{1}{|D|}(i, j)$
:::

Step 4 solves, for each $i$, a congruence $b j \equiv c$ modulo $|D|$, where $b$ is the upper right entry of $A - I$. It has at most $\gcd(b, D)$ solutions. So the step takes about $|D| \gcd(b, D)$ steps: $|D|$ when $b$ is prime to $D$, and up to $|D|^2$ when $|D|$ divides $b$. For the maps $f_{A^n}$ of the cat map, the counts $|\det(I - A^n)|$ for $n = 1, \ldots, 5$ are $1$, $5$, $16$, $45$, $121$, and the Go tests check them against the lists.

## The Nielsen number

The theorem gives a lower bound only when $L(f) \neq 0$, and then only the bound $1$. Nielsen defined a sharper number $N(f)$, the **Nielsen number** of $f$. He split the fixed points of $f$ into classes: two fixed points are in one class when a path between them is homotopic to its image under $f$, with the ends fixed. Each class has an index, and $N(f)$ counts the classes with a nonzero index. The Nielsen number is a homotopy invariant, and each map homotopic to $f$ has at least $N(f)$ fixed points. For the linear maps of tori with $\det(I - A) \neq 0$, each fixed point is its own class, and $N(f_A) = |\det(I - A)|$. So no map homotopic to $f_A$ has fewer fixed points than $f_A$. We do not prove these facts.

::: check chk:lef-tori
1. Compute $L(f_A)$ for $A = -I$ on $T^2$, and list the fixed points.
2. Show that $f_A$ for $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has $L(f_A) = 0$, and find its fixed points.
3. Check the formula $\det(I - A) = 1 - \operatorname{tr} A + \det A$ for $2 \times 2$ matrices, and use it for $A^2$ of @eq:lef-cat-matrix.
:::
