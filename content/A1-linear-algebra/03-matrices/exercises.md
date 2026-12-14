---
title: Exercises
---

::: exercise exr:products-small {level=1}
Let $A = \begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix}$, $B = \begin{bmatrix} 3 & 1 \\ 2 & 0 \end{bmatrix}$ and $C = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 1 & 0 \end{bmatrix}$.

1. Compute $AB$, $BA$ and $A^2$.
2. Which of the products $AC$ and $CA$ is defined? Compute it, and give its size.
3. Compute $A\mathbf{x}$ for $\mathbf{x} = (2, -1)$ as a combination of the columns of $A$.
:::

::: exercise exr:inverses-small {level=1}
Find the inverse of each matrix, or show that it has none. Check each inverse that you find by one product.

1. $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix}$
2. $\begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix}$
4. $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$
:::

::: exercise exr:lu-three {level=1}
1. Find the LU factorization of $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{bmatrix}$.
2. Use the factors to solve $A\mathbf{x} = (4, 10, 24)$ with two triangular systems.
3. Show that $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ has no LU factorization, and find a permutation matrix $P$ such that $PA$ has one.
:::

::: exercise exr:transpose-practice {level=1}
Let $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 0 & -1 \\ 2 & 1 & 0 \end{bmatrix}$.

1. Compute $(AB)^{\mathsf T}$ and $B^{\mathsf T}A^{\mathsf T}$, and check that they are equal.
2. Compute $A^{\mathsf T}A$, and check that it is symmetric.
3. Compute the product of the symmetric matrices $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$ and $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Is it symmetric?
:::

::: exercise exr:powers {level=1}
1. Compute $A^2$ and $A^3$ for $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. Guess $A^n$, and prove your guess by induction.
2. Compute $D^n$ for $D = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$.
3. Compute $R^2$ and $R^4$ for the rotation $R = R_{90}$ of @sec:matrices-as-maps, and say what they do to the plane.
4. Find a $2 \times 2$ matrix $N \neq 0$ with $N^2 = 0$.
:::

::: exercise exr:geometric-maps {level=2}
Find the matrix of each map of the plane from the images of $\mathbf{e}_1$ and $\mathbf{e}_2$.

1. The reflection in the $y$ axis.
2. The rotation by $45^\circ$.
3. The projection onto the line $y = x$, which sends each point to the nearest point of the line.
4. The reflection in the line $y = x$, followed by the rotation by $90^\circ$. Compute the matrix as a product, and name the map that it is.
5. Let $P$ be the matrix of part 3. Show that $P^2 = P$, and explain this with a picture.
:::

::: exercise exr:commuting {level=2}
1. Find all $2 \times 2$ matrices $B$ with $AB = BA$ for $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
2. Find all $2 \times 2$ matrices $B$ with $DB = BD$ for $D = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$.
3. Show that a $2 \times 2$ matrix that commutes with every $2 \times 2$ matrix is a multiple $cI$ of the identity.
:::

::: exercise exr:block-triangular-inverse {level=2}
1. Let $A$ and $D$ be invertible square matrices. Use @prop:block-product to check @eq:block-triangular-inverse: multiply the block matrix by the proposed inverse in both orders.
2. Use the formula to find the inverse of
$$ M = \begin{bmatrix} 1 & 1 & 1 & 0 \\ 0 & 1 & 2 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} . $$
3. Find the inverse of a block lower triangular matrix $\begin{bmatrix} A & 0 \\ C & D \end{bmatrix}$ with $A$ and $D$ invertible.
:::

::: exercise exr:counting-walks {level=2}
Take the path with four vertices and the edges $1$-$2$, $2$-$3$ and $3$-$4$.

1. Write its adjacency matrix $A$, and compute $A^2$ and $A^3$.
2. List the walks of length 3 from vertex 1 to vertex 2, and compare with $A^3$.
3. Show that for every graph, $(A^2)_{ii}$ is the degree of vertex $i$.
4. Explain why $(A^k)_{ij} = 0$ for this path when $k + i + j$ is odd.
:::

::: exercise exr:translation-trick {level=2}
Write the point $(x, y)$ of the plane as the vector $(x, y, 1)$ of $\mathbb{R}^3$. For numbers $a$ and $b$, let
$$ T(a, b) = \begin{bmatrix} 1 & 0 & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix} . $$

1. Show that $T(a, b)$ sends $(x, y, 1)$ to $(x + a, y + b, 1)$, so it moves the plane by the vector $(a, b)$.
2. Show that $T(a, b)T(c, d) = T(a + c, b + d)$, and find the inverse of $T(a, b)$.
3. For a $2 \times 2$ matrix $M$, let $\hat M$ be the $3 \times 3$ block matrix $\begin{bmatrix} M & \mathbf{0} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}$. Show that $\hat M$ acts by $M$ on $(x, y)$ and keeps the last entry 1.
4. The rotation by $90^\circ$ about the point $(1, 0)$ is "move $(1, 0)$ to the origin, rotate, move back". Write its matrix as a product of three matrices, compute it, and check that it keeps $(1, 0)$ in place.
:::

::: exercise exr:symmetric-split {level=2}
1. Let $A$ be a square matrix. Show that $S = \tfrac12 (A + A^{\mathsf T})$ is symmetric, that $K = \tfrac12 (A - A^{\mathsf T})$ is skew-symmetric, and that $A = S + K$.
2. Show that this split is unique: if $A = S' + K'$ with $S'$ symmetric and $K'$ skew-symmetric, then $S' = S$ and $K' = K$.
3. Split $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ in this way.
4. Show that $\mathbf{x}^{\mathsf T}K\mathbf{x} = 0$ for every skew-symmetric $K$ and every vector $\mathbf{x}$. Deduce that $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x}$.
:::

::: exercise exr:one-sided-inverse-proof {level=3 lean=true}
Prove @thm:one-sided-inverse from @cor:more-unknowns, without the reduced echelon form. Let $A$ and $B$ be $n \times n$ matrices with $AB = I$.

1. Show that $B\mathbf{x} = \mathbf{0}$ only for $\mathbf{x} = \mathbf{0}$.
2. Let $\mathbf{y}$ be a vector of $\mathbb{R}^n$. Apply @cor:more-unknowns to the $n \times (n + 1)$ matrix $[\,B \;\, \mathbf{y}\,]$, and show that $\mathbf{y} = B\mathbf{z}$ for some $\mathbf{z}$.
3. Deduce that $BA\mathbf{y} = \mathbf{y}$ for every $\mathbf{y}$, so $BA = I$.
:::

::: exercise exr:nilpotent {level=3}
A square matrix $N$ is nilpotent when $N^k = 0$ for some $k \geq 1$.

1. Show that $(I - N)(I + N + N^2 + \dots + N^{k-1}) = I$ when $N^k = 0$. So $I - N$ is invertible.
2. Find $(I - N)^{-1}$ for $N = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$.
3. Show that every $n \times n$ upper triangular matrix with zero diagonal satisfies $N^n = 0$.
4. Show that a nilpotent matrix is never invertible.
:::

::: exercise exr:second-difference-lu {level=3}
Let $K_n$ be the $n \times n$ second-difference matrix of @sec:lu, with 2 on the diagonal and $-1$ next to it.

1. Prove by induction on $k$ that elimination on $K_n$ needs no row exchange, that the $k$-th pivot is $\tfrac{k+1}{k}$, and that the multiplier in row $k + 1$ is $-\tfrac{k}{k+1}$.
2. Deduce that $L$ and $U$ have the pattern of @fig:lu-pattern, and that the product of the pivots is $n + 1$.
3. Check that the inverse of $K_3$ is $\tfrac14 \begin{bmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{bmatrix}$, and that it has no zero entry.
:::

::: exercise exr:triangular-products {level=3}
1. Show that the product of two lower triangular $n \times n$ matrices is lower triangular, and that the product of two unit lower triangular matrices is unit lower triangular.
2. Show that a unit lower triangular matrix is invertible, and that its inverse is unit lower triangular.
3. Show the same facts for upper triangular matrices with nonzero diagonal entries.
4. Show that a matrix that is unit lower triangular and also upper triangular is $I$. With parts 1 to 3, this completes the proof of uniqueness in @thm:lu.
:::

::: exercise exr:trace-ab {level=3}
The trace $\operatorname{tr} A$ of a square matrix $A$ is the sum of its diagonal entries.

1. Show that $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for an $m \times n$ matrix $A$ and an $n \times m$ matrix $B$, also when $AB$ and $BA$ have different sizes.
2. Show that no two $n \times n$ matrices satisfy $AB - BA = I$.
3. Find $2 \times 2$ matrices $A$, $B$, $C$ with $\operatorname{tr}(ABC) \neq \operatorname{tr}(ACB)$. So the trace does not allow every change of order.
:::

::: exercise exr:strassen {level=4 compute=true source=strassen1969}
In 1969 Volker Strassen found that two $2 \times 2$ matrices can be multiplied with 7 multiplications instead of 8 [@strassen1969]. Let $A$ and $B$ be $2 \times 2$, and let
$$ \begin{aligned} M_1 &= (a_{11} + a_{22})(b_{11} + b_{22}), & M_2 &= (a_{21} + a_{22})\,b_{11}, & M_3 &= a_{11}(b_{12} - b_{22}), \\ M_4 &= a_{22}(b_{21} - b_{11}), & M_5 &= (a_{11} + a_{12})\,b_{22}, & M_6 &= (a_{21} - a_{11})(b_{11} + b_{12}), \\ M_7 &= (a_{12} - a_{22})(b_{21} + b_{22}) . \end{aligned} $$

1. Show that $AB = \begin{bmatrix} M_1 + M_4 - M_5 + M_7 & M_3 + M_5 \\ M_2 + M_4 & M_1 - M_2 + M_3 + M_6 \end{bmatrix}$. Check that the proof never uses $xy = yx$, so the formulas hold when the entries are square blocks of the same size.
2. For $n = 2^k$, apply the formulas to blocks of size $n/2$, and again inside each block product. Show that the product of two $n \times n$ matrices then takes $7^k = n^{\log_2 7}$ multiplications of numbers, where $\log_2 7 \approx 2.807$.
3. Each step also does 18 additions of blocks. Show that the total number of operations is at most a constant times $n^{\log_2 7}$.
4. Write a program that uses the formulas for large blocks and @alg:matrix-product below a size $s$. Find by experiment the best $s$ on your computer, and the $n$ from which the program is faster than @alg:matrix-product. Measure also the largest error against the plain product for random entries.
:::

::: exercise exr:band-lu-count {level=4 source=golubvanloan2013}
An $n \times n$ matrix $A$ has bandwidth $w$ when $a_{ij} = 0$ for $|i - j| > w$. Suppose that elimination on $A$ needs no row exchange.

1. Show that $L$ and $U$ keep the band: $l_{ij} = 0$ for $i - j > w$ and $u_{ij} = 0$ for $j - i > w$.
2. Count the operations of elimination in @alg:lu when it skips the entries outside the band. Show that the count is about $2nw^2$ when $w$ is small against $n$. For the tridiagonal case $w = 1$, show that the factorization and the two triangular solves together take about $8n$ operations.
3. Now allow row exchanges for partial pivoting. Show by an example with $w = 1$ that $U$ can have two nonzero diagonals above its main diagonal. Explain why it never has more than $2w$.

Golub and Van Loan treat band matrices and these counts in [@golubvanloan2013, Section 4.3].
:::

## Talk about it

- Explain to a friend why $AB$ and $BA$ are often different, with two maps of the plane: a rotation and a shear. Act out both orders on a drawing of a house on squared paper.
- Discuss with a partner why the inverse of a product reverses the order, $(AB)^{-1} = B^{-1}A^{-1}$. You put on socks and then shoes; in which order do you take them off?
- Teach someone the idea that a matrix moves every point of the plane. Draw a grid and a small picture, let them choose a $2 \times 2$ matrix, and draw the picture after the map together.
- A small project: take a group of friends and write down who knows whom as an adjacency matrix. Compute $A^2$ and $A^3$ with a program, and find the two people with the most common friends. Show the results to the group, without names if they prefer.
