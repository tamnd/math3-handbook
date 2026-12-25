---
title: Reed-Solomon codes
---

::: definition def:rsb-rs (Reed-Solomon code)
Let $1 \le k \le n \le q$, and let $\alpha_1, \dots, \alpha_n$ be distinct elements of $\mathbb{F}_q$. The **Reed-Solomon code** $\operatorname{RS}_q[n, k]$ with these points is the evaluation code of the polynomials of degree less than $k$.
:::

::: lean def:rsb-rs
:::

The notation does not show the points. They matter for the words, but not for the parameters.

::: theorem thm:rsb-rs-mds (Reed-Solomon codes are MDS)
Let $1 \le k \le n \le q$. For every choice of the points, $\operatorname{RS}_q[n, k]$ is an $[n, k, n - k + 1]_q$ code. So it is an MDS code.
:::

::: proof
Let $f \ne 0$ have degree less than $k$. By @thm:pring-roots it has at most $k - 1$ roots, so its codeword has at least $n - k + 1 \ge 1$ nonzero letters. So no $f \ne 0$ gives the zero word. The evaluation map is linear, so it is one to one, and the dimension is $k$. The minimum distance is the least weight (@thm:lcod-min-weight), so $d \ge n - k + 1$. The Singleton bound (@thm:cbd-singleton) gives $d \le n - k + 1$.
:::

::: lean thm:rsb-rs-mds
:::

In @fig:rsb-mds two codewords come as close as they can.

::: figure fig:rsb-mds {fig=d5-rsb-mds width=0.62}
Two polynomials of degree less than 4 over $\mathbb{F}_{13}$. They agree at the three marked points and nowhere else, so their codewords have distance $12 - 3 = 9$.
:::

The cost of this distance is the size of the alphabet, since $q \ge n$. A Reed-Solomon code corrects $\lfloor (n - k)/2 \rfloor$ errors by @thm:chan-correct-detect. It also corrects $n - k$ erasures, since any $k$ letters determine the message by interpolation.

::: example ex:rsb-rs256 (Bytes)
The code $\operatorname{RS}_{256}[255, 223]$ has $d = 33$. Its letters are bytes. It carries 223 bytes in 255 and corrects 16 wrong bytes, with 1 to 8 wrong bits in each. For the same $n$, $k$ and $q$ the counting argument of @thm:cbd-varshamov promises a code with $d \ge 21$ and no more.
:::

## The generator matrix

The messages $1, x, \dots, x^{k-1}$ give a generator matrix of $\operatorname{RS}_q[n, k]$,
$$ G = \begin{bmatrix} 1 & 1 & \cdots & 1 \\ \alpha_1 & \alpha_2 & \cdots & \alpha_n \\ \vdots & \vdots & & \vdots \\ \alpha_1^{k-1} & \alpha_2^{k-1} & \cdots & \alpha_n^{k-1} \end{bmatrix} . $$ {#eq:rsb-generator}
A matrix of this form is a Vandermonde matrix (@fig:rsb-vandermonde).

::: proposition prop:rsb-vandermonde (Vandermonde determinant)
Let $F$ be a field, $k \ge 1$ and $\alpha_1, \dots, \alpha_k \in F$. The matrix $V$ with the entry $\alpha_i^j$ in column $i$ and row $j = 0, \dots, k - 1$ has the determinant
$$ \det V = \prod_{1 \le i < j \le k} (\alpha_j - \alpha_i) . $$ {#eq:rsb-vandermonde}
So $V$ is invertible exactly when the $\alpha_i$ are distinct.
:::

::: proof
Let $w_j(x) = (x - \alpha_1) \cdots (x - \alpha_j)$ for $j = 0, \dots, k - 1$, with $w_0 = 1$. This polynomial is $x^j$ plus a combination of $1, \dots, x^{j-1}$. So we can add multiples of the rows above to row $j$ and get the row $w_j(\alpha_1), \dots, w_j(\alpha_k)$. Do this from the last row upward. The determinant does not change. In the new matrix $w_j(\alpha_i) = 0$ for $i \le j$, so it is upper triangular. Its diagonal entries are $w_{i-1}(\alpha_i) = \prod_{l < i} (\alpha_i - \alpha_l)$, and their product is the claim. The product is nonzero exactly when no factor is zero.
:::

::: lean prop:rsb-vandermonde
:::

So any $k$ columns of $G$ are independent. By @prop:cbd-mds-columns this proves @thm:rsb-rs-mds a second time. For $\operatorname{RS}_{16}[15, 5]$ the program also draws 1000 random choices of five columns and finds rank 5 each time.

::: figure fig:rsb-vandermonde {fig=d5-rsb-vandermonde width=0.95}
The generator matrix of $\operatorname{RS}_{16}[15, 5]$ for the points $\alpha^0, \dots, \alpha^{14}$, where $\alpha^4 = \alpha + 1$. A cell with the number $e$ is the element $\alpha^e$. The entry in row $j$ and column $i$ is $\alpha^{ij}$.
:::

## Multipliers and the dual code

The dual of a Reed-Solomon code needs one more freedom, a factor for each position.

::: definition def:rsb-grs (Generalized Reed-Solomon code)
Let $1 \le k \le n \le q$, let $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q$ be distinct, and let $v_1, \dots, v_n \in \mathbb{F}_q$ be nonzero. The **generalized Reed-Solomon code** of dimension $k$ with these points and multipliers, or GRS code, is
$$ \{ (v_1 f(\alpha_1), \dots, v_n f(\alpha_n)) : f \in \mathbb{F}_q[x], \ \deg f < k \} . $$
:::

::: lean def:rsb-grs
:::

This code is equivalent to $\operatorname{RS}_q[n, k]$ in the sense of @def:lcod-equivalent. So it is an $[n, k, n - k + 1]_q$ code too.

::: theorem thm:rsb-grs-dual (The dual of a GRS code) {lean="none: needs the sum of the values of a polynomial over the nodes with the Lagrange weights and a count of dimensions; the proof is long"}
Let $1 \le k < n$. The dual of the GRS code of dimension $k$ with the points $\alpha_i$ and the multipliers $v_i$ is the GRS code of dimension $n - k$ with the same points and the multipliers
$$ u_i = \Bigl( v_i \prod_{j \ne i} (\alpha_i - \alpha_j) \Bigr)^{-1} \qquad (1 \le i \le n) . $$ {#eq:rsb-dual-multipliers}
:::

::: proof
Let $\deg f < k$ and $\deg g < n - k$. The product $p = fg$ has degree at most $n - 2$. By @prop:dual-lagrange, applied to the $n$ points,
$$ p(x) = \sum_{i=1}^{n} p(\alpha_i) \prod_{j \ne i} \frac{x - \alpha_j}{\alpha_i - \alpha_j} . $$
Compare the coefficients of $x^{n-1}$. On the left it is 0. On the right it is $\sum_i p(\alpha_i) \prod_{j \ne i} (\alpha_i - \alpha_j)^{-1}$, which is $\sum_i v_i f(\alpha_i) \cdot u_i g(\alpha_i)$. So every word of the second code is orthogonal to every word of the first. Both the second code and the dual have dimension $n - k$ (@thm:lcod-dual-dimension), so they are equal.
:::

So the matrix with the entries $u_i \alpha_i^j$ for $0 \le j < n - k$ is a parity check matrix of the GRS code. Chapter 8 computes the syndromes from it.

::: example ex:rsb-dual (Four points over the field with five elements)
Take the points $0, 1, 2, 4$ in $\mathbb{F}_5$ and $v_i = 1$. For the point 0 the product is $(-1)(-2)(-4) = -8 = 2$, so $u_1 = 3$. The other multipliers are $2, 1, 4$. For $k = 2$ the generator matrix and the parity check matrix are
$$ G = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 4 \end{bmatrix}, \qquad H = \begin{bmatrix} 3 & 2 & 1 & 4 \\ 0 & 2 & 2 & 1 \end{bmatrix} . $$
The products of the first row of $G$ with the rows of $H$ are $10 = 0$ and $5 = 0$. Those of the second row are $20 = 0$ and $10 = 0$.
:::

::: check chk:rsb-rs
1. How many errors and how many erasures does $\operatorname{RS}_{16}[15, 7]$ correct?
2. Which code is $\operatorname{RS}_q[n, n]$, and what are its minimum distance and its dual?
3. Let $n = q$, so all elements of $\mathbb{F}_q$ are points, and let $v_i = 1$. Use $\prod_{a \ne 0} a = -1$ to find all $u_i$. Which code is the dual of $\operatorname{RS}_q[q, k]$ for $1 \le k < q$?
:::
