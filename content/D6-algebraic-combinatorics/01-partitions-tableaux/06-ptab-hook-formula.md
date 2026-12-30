---
title: The hook length formula again
---

The theorem of Hillman and Grassl counts fillings with many equal entries. Standard tableaux have different entries. This section shows that for large sums the equal entries do not matter, and so gets the hook length formula. The same argument measures a body in $\mathbb{R}^n$.

## From weak to strict

Let $\lambda \vdash n$. A reverse plane partition with $n$ different entries is a standard tableau together with a set of $n$ numbers. The tableau says where the smallest entry stands, where the second smallest stands, and so on. If almost all large fillings had different entries, the series of @thm:ptab-hillman-grassl would nearly be $f^\lambda$ times the series for sets of numbers. We make this exact with a limit $q \to 1$.

::: theorem thm:ptab-hook-volume (Hook lengths, tableaux and volume) {lean="none: Mathlib does not have the hook length formula"}
Let $n \geq 0$ and $\lambda \vdash n$.

1. The number of standard tableaux of shape $\lambda$ is $f^\lambda = \dfrac{n!}{\prod_{c \in \lambda} h(c)}$.
2. For $n \geq 1$, let $V_\lambda \subseteq [0, 1]^n$ be the set of all fillings of the cells of $\lambda$ with real numbers from $0$ to $1$ that increase weakly along rows and down columns. The volume of $V_\lambda$ is $\prod_{c \in \lambda} \dfrac{1}{h(c)}$.
:::

The plan of the proof has four steps:

1. Split the series of all reverse plane partitions into the part $S(q)$ with $n$ different entries and the rest $R(q)$.
2. Compute $S(q)$: it is $f^\lambda$ times a product that depends only on $n$.
3. Bound $R(q)$ by the fillings with two equal entries in fixed cells.
4. Multiply by $(1 - q)^n$ and let $q$ go to 1 from below. The rest goes to 0.

::: proof
*Part 1.* For $n = 0$ and $n = 1$ both sides are 1. Let $n \geq 2$. We write

$$
\prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} = \sum_\pi q^{\lvert \pi \rvert} = S(q) + R(q) ,
$$ {#eq:ptab-split}

where $S(q)$ is the sum over the $\pi$ with $n$ different entries and $R(q)$ is the sum over the others. All coefficients are $\geq 0$. For a real number $q$ with $0 < q < 1$ the product on the left is a product of convergent geometric series. So all three series converge for such $q$, and we may treat them as functions.

*The strict part.* Let $\pi$ have the different entries $a_1 < a_2 < \cdots < a_n$. Write $k$ in the cell with the entry $a_k$. This gives a standard tableau, since the entries of $\pi$ increase strictly along rows and columns. Conversely, a standard tableau and numbers $0 \leq a_1 < \cdots < a_n$ give one such $\pi$. The numbers $b_k = a_k - (k - 1)$ satisfy $0 \leq b_1 \leq \cdots \leq b_n$, and every such sequence occurs. The sum of the $a_k$ is the sum of the $b_k$ plus $0 + 1 + \cdots + (n - 1)$. The sequences $b$ are the reverse plane partitions of shape $(n)$, with the generating function $\prod_{i=1}^n \frac{1}{1 - q^i}$. So

$$
S(q) = f^\lambda \, q^{n(n-1)/2} \prod_{i=1}^n \frac{1}{1 - q^i} .
$$ {#eq:ptab-strict}

*The rest.* A filling $\pi$ in $R(q)$ has equal entries in two different cells. Fix two cells and count all fillings of $\lambda$ with integers $\geq 0$, without any order, that have equal entries in these two cells. Their generating function is $\frac{1}{(1 - q)^{n-2}(1 - q^2)}$, since the common value counts twice. There are $\binom{n}{2}$ pairs of cells. So for $0 < q < 1$

$$
0 \leq R(q) \leq \binom{n}{2} \frac{1}{(1 - q)^{n-2} (1 - q^2)} .
$$ {#eq:ptab-rest}

*The limit.* Multiply by $(1 - q)^n$. For each $h \geq 1$

$$ \frac{1 - q}{1 - q^h} = \frac{1}{1 + q + \cdots + q^{h-1}} \longrightarrow \frac{1}{h} \qquad (q \to 1) . $$

So the left side of @eq:ptab-split goes to $\prod_c \frac{1}{h(c)}$. By @eq:ptab-strict, $(1 - q)^n S(q)$ goes to $f^\lambda \cdot \frac{1}{1 \cdot 2 \cdots n} = \frac{f^\lambda}{n!}$. By @eq:ptab-rest

$$ 0 \leq (1 - q)^n R(q) \leq \binom{n}{2} \frac{(1 - q)^2}{1 - q^2} = \binom{n}{2} \frac{1 - q}{1 + q} \longrightarrow 0 . $$

Hence $\prod_c \frac{1}{h(c)} = \frac{f^\lambda}{n!}$.

*Part 2.* We use volume as in A1: a real matrix $A$ multiplies volumes by $\lvert \det A \rvert$ (@thm:det-volume). Let $i \neq j$, and consider the linear map of $\mathbb{R}^n$ that replaces the coordinate $x_j$ by $x_i$. Its determinant is 0, and it fixes the points of the cube with $x_i = x_j$. So these points have the volume 0, and so have all points of the cube with two equal coordinates. The other points of the cube fall into $n!$ classes, one for each order of the coordinates by size. A permutation of the coordinates carries one class to another, and its determinant is $\pm 1$. So each class has the volume $\frac{1}{n!}$. A point with different coordinates lies in $V_\lambda$ exactly when its order gives a standard tableau of shape $\lambda$. So $V_\lambda$ has the volume $\frac{f^\lambda}{n!}$, and part 1 gives the product.
:::

This is a second proof of @thm:ytab-hook-length, and it uses nothing from the first. It also answers the question of @sec:ptab-opening. The number $\frac{1}{h(c)}$ is not the chance of an event at the cell $c$. It comes from a coordinate of its own. In the table $m_\pi$ of a filling, the integers $m_\pi(c)$ are free, and the integer at $c$ costs $h(c)$ units of size for each step. In the limit each cell gives the factor $\frac{1}{h(c)}$, and free coordinates multiply.

::: example ex:ptab-staircase (The staircase of size 10) {lean="none: a worked example"}
The hook lengths of $(4, 3, 2, 1)$ are $7, 5, 3, 1$ and $5, 3, 1$ and $3, 1$ and $1$. Their product is $105 \cdot 15 \cdot 3 = 4725$. So

$$ f^{(4, 3, 2, 1)} = \frac{10!}{4725} = \frac{3628800}{4725} = 768 . $$

A filling of this shape with random numbers from $[0, 1]$ is in order with the chance $\frac{1}{4725}$.
:::

@fig:ptab-simplex shows the smallest shape with two standard tableaux.

::: figure fig:ptab-simplex {fig=d6-ptab-simplex width=0.8}
The body $V_{(2, 1)}$ in the unit cube. The coordinates are $x$ in the cell $(1, 1)$, $y$ in $(1, 2)$ and $z$ in $(2, 1)$, with $x \leq y$ and $x \leq z$. It is a pyramid with the square $x = 0$ as its base and the apex $(1, 1, 1)$. The plane $y = z$ cuts it into two simplices, one for each standard tableau.
:::

For this shape the hook lengths are $3, 1, 1$, and the volume is $\frac{1}{3}$. This is the volume of a pyramid with a base of area 1 and the height 1. The two simplices $x < y < z$ and $x < z < y$ have the volume $\frac{1}{6}$ each.

::: check chk:ptab-hook-formula
1. Compute $f^{(4, 2)}$ and $f^{(3, 3)}$ with the formula.
2. For $\lambda = (1, 1)$, write down $S(q)$ and $R(q)$, and check that $S(q) + R(q) = \frac{1}{(1 - q)(1 - q^2)}$.
3. Three numbers $x, y, z$ are chosen at random from $[0, 1]$. What is the chance that $x$ is the smallest? Which body of this section has this volume?
:::
