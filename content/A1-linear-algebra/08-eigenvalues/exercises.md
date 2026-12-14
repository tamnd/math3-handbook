---
title: Exercises
---

::: exercise exr:eig-find-two {level=1}
Find the eigenvalues and an eigenvector for each eigenvalue.

1. $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$
2. $\begin{bmatrix} 5 & -2 \\ 6 & -2 \end{bmatrix}$
3. $\begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}$

Check each answer with $A\mathbf{v} = \lambda\mathbf{v}$, and check the sum and the product of the eigenvalues with the trace and the determinant.
:::

::: exercise exr:eig-test-vectors {level=1}
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Which of the vectors $(1, 1, 0)$, $(1, -1, 0)$, $(0, 0, 1)$ and $(1, 0, 0)$ are eigenvectors of $A$, and for which eigenvalues? Find a basis of the eigenspace $E_3$ and its dimension.
:::

::: exercise exr:eig-charpoly-three {level=1}
Find the characteristic polynomial and the eigenvalues of each matrix. Use @eq:eig-charpoly-small for the second one.

1. $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 0 & 6 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 0 & 6 \\ 1 & 0 & -11 \\ 0 & 1 & 6 \end{bmatrix}$
:::

::: exercise exr:eig-from-trace-det {level=1}
1. A $2 \times 2$ matrix has the trace 5 and the determinant 6. Find its eigenvalues.
2. Find a $2 \times 2$ matrix with the eigenvalues 3 and $-1$ that is not triangular.
3. A $3 \times 3$ matrix has the eigenvalues 2, 2 and $-1$. Find $\operatorname{tr} A$ and $\det A$. Is $A$ invertible?
:::

::: exercise exr:eig-diagonalize-two {level=1}
Diagonalize $A = \begin{bmatrix} 1 & 4 \\ 1 & 1 \end{bmatrix}$. Use the factorization to find a formula for $A^k$, and check it with $A^3$ computed by two products.
:::

::: exercise exr:eig-complex-two {level=1}
Find the complex eigenvalues of $A = \begin{bmatrix} 1 & -2 \\ 1 & 3 \end{bmatrix}$ and their modulus. Find an eigenvector for the eigenvalue $2 - i$, and write $A = PCP^{-1}$ as in @prop:eig-real-form. Check $AP = PC$.
:::

::: exercise exr:eig-polynomial {level=2}
Let $A\mathbf{v} = \lambda\mathbf{v}$, and let $q(t) = c_0 + c_1 t + \dots + c_m t^m$ be a polynomial. Write $q(A) = c_0 I + c_1 A + \dots + c_m A^m$.

1. Prove that $q(A)\mathbf{v} = q(\lambda)\mathbf{v}$.
2. Find the eigenvalues of $A^3 - 2A + I$ for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
3. Prove that if $A^2 = A$, then each eigenvalue of $A$ is 0 or 1.
:::

::: exercise exr:eig-transpose {level=2}
1. Prove that $A$ and $A^{\mathsf T}$ have the same characteristic polynomial.
2. Find the eigenvectors of $A^{\mathsf T}$ for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, and compare them with those of $A$.
3. Show that each eigenvector of $A^{\mathsf T}$ for 5 is perpendicular to each eigenvector of $A$ for 2.
:::

::: exercise exr:eig-nilpotent {level=2}
A square matrix $N$ is nilpotent if $N^k = 0$ for some $k \ge 1$.

1. Prove that 0 is the only eigenvalue of a nilpotent matrix.
2. Prove that a nilpotent matrix that is not zero is not diagonalizable.
3. Find $p_N$ for $N = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$, and check that $N^3 = 0$.
:::

::: exercise exr:eig-projection {level=2}
Let $P$ be an $n \times n$ matrix with $P^2 = P$.

1. Prove that each vector $\mathbf{x}$ is the sum of $P\mathbf{x}$ and $\mathbf{x} - P\mathbf{x}$, that $P\mathbf{x}$ is in $E_1$ when it is not zero, and that $\mathbf{x} - P\mathbf{x}$ is in $E_0$ when it is not zero.
2. Conclude that $P$ is diagonalizable, and that $\operatorname{tr} P = \operatorname{rank} P$.
3. Check part 2 for the projection $\frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ of @ex:eig-gallery.
:::

::: exercise exr:eig-double-root {level=2}
Let the equation $\lambda^2 - p\lambda - q = 0$ have the double root $r \neq 0$, so that $p = 2r$ and $q = -r^2$.

1. Prove that $a_k = r^k$ and $a_k = k\,r^k$ both solve $a_{k+2} = p\,a_{k+1} + q\,a_k$.
2. Prove that each solution has the form $a_k = (c_1 + c_2 k)\,r^k$.
3. Solve $a_{k+2} = 4a_{k+1} - 4a_k$ with $a_0 = 0$ and $a_1 = 1$, and compare with @ex:eig-repeated-root.
:::

::: exercise exr:eig-two-state {level=2}
Let $0 < a, b < 1$ and $M = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$. The columns of $M$ add up to 1.

1. Show that the eigenvalues of $M$ are 1 and $1 - a - b$, and find an eigenvector for each.
2. Show that $|1 - a - b| < 1$, and find the limit of $M^k\mathbf{x}$ as $k \to \infty$ for $\mathbf{x} = (1, 0)$.
3. For $a = 0.1$ and $b = 0.3$, compute the limit. Chapter 9 calls such a matrix a Markov matrix.
:::

::: exercise exr:eig-defective-family {level=3}
For which numbers $a$, $b$, $c$ is $A = \begin{bmatrix} 1 & a & b \\ 0 & 1 & c \\ 0 & 0 & 2 \end{bmatrix}$ diagonalizable? Give both multiplicities of each eigenvalue in each case.
:::

::: exercise exr:eig-commuting {level=3 lean=true}
Let $A$ and $B$ be $n \times n$ matrices with $AB = BA$, and let $A$ have $n$ distinct real eigenvalues.

1. Prove that $B$ maps each eigenspace of $A$ into itself.
2. Prove that each eigenvector of $A$ is an eigenvector of $B$.
3. Conclude that one matrix $P$ diagonalizes both $A$ and $B$.
:::

::: exercise exr:eig-shifted-power {level=3 compute=true}
Let $G = \begin{bmatrix} 0.95 & 0.05 \\ 0.05 & 0.95 \end{bmatrix}$, with the eigenvalues 1 and 0.9.

1. Write a program for the power method, or use the one of @sec:power-method. Count the steps from $\mathbf{x}_0 = (1, 0)$ until the second entry of $\mathbf{x}_k$ is within $10^{-8}$ of 1.
2. Run the method on $G - 0.85I$ instead. Explain why it needs fewer steps, and predict the number from the ratio of the eigenvalues.
3. What happens for $G - 0.95I$? Explain with the eigenvalues.
:::

::: exercise exr:eig-cayley-hamilton {level=3 lean=true}
1. Prove that each $2 \times 2$ matrix satisfies $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.
2. Use part 1 to write $A^{-1}$ as a combination of $A$ and $I$ when $\det A \neq 0$, and check it for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
3. Let $A$ be a diagonalizable $n \times n$ matrix. Prove that $p_A(A) = 0$, with the notation of @exr:eig-polynomial.
:::

::: exercise exr:eig-gershgorin {level=4 source=gershgorin1931}
In 1931 Semyon Gershgorin gave a region where the eigenvalues of a matrix must lie. For an $n \times n$ matrix $A$, let $R_i = \sum_{j \neq i} |a_{ij}|$ be the sum of the sizes of the entries of row $i$ off the diagonal. Let $D_i$ be the disc in $\mathbb{C}$ with the centre $a_{ii}$ and the radius $R_i$.

1. Let $A\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$, and let $v_i$ be an entry of $\mathbf{v}$ of largest size. Use row $i$ of $A\mathbf{v} = \lambda\mathbf{v}$ to prove $|\lambda - a_{ii}| \le R_i$. So each eigenvalue lies in one of the discs $D_1, \dots, D_n$.
2. Draw the discs for $\begin{bmatrix} 10 & 1 & 0 \\ 1 & 5 & 1 \\ 0 & 1 & 1 \end{bmatrix}$. What do they say about the eigenvalues? Compare with a computation by the power method and by inverse iteration.
3. A matrix is strictly diagonally dominant if $|a_{ii}| > R_i$ for each $i$. Prove that such a matrix is invertible.
:::

::: exercise exr:eig-ab-ba {level=4 source=hornjohnson2013}
Let $A$ be an $m \times n$ matrix and $B$ an $n \times m$ matrix, with $m \le n$.

1. Check the identity of block matrices
$$ \begin{bmatrix} AB & 0 \\ B & 0 \end{bmatrix}\begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix} = \begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix}\begin{bmatrix} 0 & 0 \\ B & BA \end{bmatrix} . $$
2. Conclude with @prop:similar-charpoly and @exr:block-triangular that $p_{BA}(t) = t^{n-m}\,p_{AB}(t)$. So $AB$ and $BA$ have the same nonzero eigenvalues, with the same algebraic multiplicities.
3. Let $\mathbf{u}$ and $\mathbf{w}$ be vectors in $\mathbb{R}^n$. Find the eigenvalues of the $n \times n$ matrix $\mathbf{u}\mathbf{w}^{\mathsf T}$, and prove that $\det(I + \mathbf{u}\mathbf{w}^{\mathsf T}) = 1 + \mathbf{w} \cdot \mathbf{u}$.

The identity is in [@hornjohnson2013, Section 1.3], where it is used for the eigenvalues of products.
:::

## Talk about it

- Explain to a friend what an eigenvector is, with a picture and no formula. Use a rubber band stretched in one direction, or a photo stretched on a screen, and find the directions that do not turn.
- Discuss with a partner: is a "typical" $2 \times 2$ matrix diagonalizable? Use @fig:trace-det-plane and @ex:eig-family, and say what "typical" should mean.
- The matrices $I$ and $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ have the same eigenvalues, the same trace and the same determinant. Discuss which numbers or properties you could compute to tell them apart.
- A small project: take a population of young and adult animals. Each adult has on average $f$ young per year, a fraction $s$ of the young survive to become adults, and a fraction $a$ of the adults survive the year. Write the model as $\mathbf{u}_{k+1} = A\mathbf{u}_k$, find the growth rate as the largest eigenvalue, and find the values of $f$ for which the population grows.
