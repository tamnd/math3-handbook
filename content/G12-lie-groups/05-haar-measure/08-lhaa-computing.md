---
title: Computing
---

## A random rotation

Section 5.1 gives a short program for $SO(3)$.

::: algorithm alg:lhaa-random-rotation (Random rotation)
Output: a random element of $SO(3)$ with the law $\mu_{SO(3)}$.

1. Take four independent standard normal numbers $x = (x_0, x_1, x_2, x_3)$. If $x = 0$, repeat this step.
2. Put $q = x/|x|$, a unit quaternion.
3. Return the matrix of $\rho(q)$, the map $v \mapsto qv\bar q$.
:::

The point $q$ is uniform on $S^3$ (@ex:lhaa-moments). So its law is $\mu_{SU(2)}$, and the law of $\rho(q)$ is invariant because $\rho$ is a homomorphism onto $SO(3)$. By the uniqueness it is $\mu_{SO(3)}$.

```go file=examples/G12/haar/rotation.go region=rotation
```

## A chain of subgroups

For $O(n)$ there is a method that builds the matrix from small to large, and that uses only one random vector for each size. Let $H = O(n - 1)$ be the group of the matrices $\begin{pmatrix} 1 & 0 \\ 0 & h \end{pmatrix}$ in $O(n)$. For $v \in S^{n-1}$ let $A(v)$ be the reflection that exchanges $\mathbf{e}_1$ and $v$. With $w = \mathbf{e}_1 - v$ it is
$$ A(v) = I - \frac{2}{|w|^2} \, ww^{\mathsf{T}} , $$ {#eq:lhaa-householder}
and $A(\mathbf{e}_1) = I$.

::: algorithm alg:lhaa-subgroup (Random orthogonal matrix)
Input: $n \ge 1$. Output: a random element of $O(n)$ with the law $\mu_{O(n)}$.

1. Let $Q$ be the $1 \times 1$ matrix $(\varepsilon)$, where $\varepsilon$ is $1$ or $-1$ with probability $\frac12$ each.
2. For $k = 2, \dots, n$ take $x \in \mathbb{R}^k$ with independent standard normal entries, and let $v = x/|x|$. Replace $Q$ by $A(v)\begin{pmatrix} 1 & 0 \\ 0 & Q \end{pmatrix}$.
3. Return $Q$.
:::

*Why it works.* We use induction on $n$. For $n = 1$ the sign has the law $\mu_{O(1)}$. Let $n \ge 2$, and let $Q$ have the law $\mu_H$ and be independent of the uniform point $v$. The coset in $O(n)/H = S^{n-1}$ of the point $v$ is $A(v)H$, because $A(v)\mathbf{e}_1 = v$. The map $A$ is continuous except at $\mathbf{e}_1$. So by @eq:lhaa-weil for a Borel function $f \ge 0$ on $O(n)$
$$ \int_{O(n)} f \, d\mu_{O(n)} = \int_{S^{n-1}} \int_H f(A(v)h) \, d\mu_H(h) \, d\lambda(v) , $$ {#eq:lhaa-chain}
where $\lambda$ is $\sigma$ divided by its total mass. The right side is the mean of $f(A(v)Q)$.

The random sign is necessary. Almost surely each $A(v)$ is a reflection, so the result has the determinant $\varepsilon(-1)^{n-1}$. With $\varepsilon = 1$ the program would give only one component of $O(n)$. If we choose $\varepsilon = (-1)^{n-1}$ in place of a random sign, the result is a random element of $SO(n)$. Its law is the law of $Q$ under the condition $\det Q = 1$, and this is invariant under $SO(n)$.

```go file=examples/G12/haar/orthogonal.go region=orthogonal
```

Step 2 costs about $4k^2$ operations with numbers for the size $k$, so the method needs about $\frac43n^3$ operations.

::: example ex:lhaa-tests (Three tests)
A test with random numbers must allow for chance. The mean of $N$ independent results has the standard error $s/\sqrt N$, where $s^2$ is the variance of one result. The tests of the package use fixed seeds.

For 100,000 random rotations the mean angle was $\mathrm{MEAN}^\circ$. The standard error is $0.11^\circ$, and the exact mean is $126.48^\circ$. For $O(n)$ we compare the moments @eq:lhaa-moments with 100,000 matrices for each $n$:

| $n$ | mean of $g_{11}^2$ | exact | mean of $g_{11}^4$ | exact |
| --- | --- | --- | --- | --- |
| $3$ | $A3$ | $0.3333$ | $B3$ | $0.2000$ |
| $4$ | $A4$ | $0.2500$ | $B4$ | $0.1250$ |
| $5$ | $A5$ | $0.2000$ | $B5$ | $0.0857$ |

All six differ from the exact numbers by less than $4$ standard errors. The entries of $Q^{\mathsf{T}}Q - I$ are at most $10^{-12}$, and about half of the matrices have the determinant $1$.
:::

::: check chk:lhaa-computing
1. For which $n$ does @alg:lhaa-subgroup with $\varepsilon = 1$ always give a matrix of determinant $1$?
2. How many normal numbers does @alg:lhaa-subgroup use, and how many does @prop:lhaa-qr use?
3. Change step 1 of @alg:lhaa-random-rotation: choose $x$ uniformly in the cube $[-1, 1]^4$. Which points can we reject to get the correct law?
:::
