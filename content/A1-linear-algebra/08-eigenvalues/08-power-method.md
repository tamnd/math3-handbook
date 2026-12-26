---
title: The power method
---

For a $2 \times 2$ or $3 \times 3$ matrix you can find the characteristic polynomial and its roots by hand. A matrix from an application can have thousands or millions of rows, and @rem:eig-no-formula explains why the polynomial is the wrong tool for it. But @sec:diagonalization showed a simpler fact: when you multiply a vector by $A$ again and again, its direction turns toward the eigenvector of the eigenvalue of largest size. A computer is fast at multiplying by $A$. So multiply, and watch the direction.

Start with $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and $\mathbf{x}_0 = (1, 0)$:
$$ A\mathbf{x}_0 = (4, 2), \quad A^2\mathbf{x}_0 = (18, 14), \quad A^3\mathbf{x}_0 = (86, 78), \quad A^4\mathbf{x}_0 = (422, 406) . $$
The ratio of the entries is $0.5$, $0.78$, $0.91$, $0.96$, and it approaches 1, the ratio of the eigenvector $(1, 1)$. Each new vector is about 5 times the one before, and 5 is the eigenvalue. This section turns the observation into a method and proves when it works.

## The method

The entries of $A^k\mathbf{x}_0$ grow like $5^k$, and for large $k$ they overflow the numbers of a computer. Only the direction matters, so we divide by a number at each step. A simple choice is the entry of largest size. To read off the eigenvalue we use a quotient that is exact for eigenvectors.

::: definition def:eig-rayleigh (Rayleigh quotient)
The [Rayleigh quotient]{.idx} of an $n \times n$ matrix $A$ at a nonzero vector $\mathbf{x}$ is
$$ R(\mathbf{x}) = \frac{\mathbf{x} \cdot A\mathbf{x}}{\mathbf{x} \cdot \mathbf{x}} . $$ {#eq:eig-rayleigh}
If $A\mathbf{x} = \lambda\mathbf{x}$, then $R(\mathbf{x}) = \lambda(\mathbf{x} \cdot \mathbf{x})/(\mathbf{x} \cdot \mathbf{x}) = \lambda$. Also $R(c\mathbf{x}) = R(\mathbf{x})$ for each number $c \neq 0$.
:::

::: lean def:eig-rayleigh
:::

Chapter 12 studies the quotient $R$ for symmetric matrices (@def:rayleigh-quotient), where it has more structure.

::: algorithm alg:power-method (Power method)
1. choose a start $\mathbf{x}_0 \neq \mathbf{0}$
2. for $k = 0, 1, 2, \dots$ until the estimates stop changing:
3. $\quad \mathbf{y} \gets A\mathbf{x}_k$
4. $\quad \mathbf{x}_{k+1} \gets \mathbf{y} / m$, where $m$ is the largest size of an entry of $\mathbf{y}$
5. return $\mathbf{x}_k$ as the eigenvector and $R(\mathbf{x}_k)$ as the eigenvalue
:::

The scaling does not change the direction, so $\mathbf{x}_k$ is a positive multiple of $A^k\mathbf{x}_0$. In Go:

```go file=examples/A1/eigen/power.go region=iterate
x = append([]float64(nil), x...)
for range k {
    x = scale(mulVec(a, x)) // x <- Ax, divided by its largest entry
}
return x, Rayleigh(a, x)
```

```go file=examples/A1/eigen/power.go region=rayleigh
ax := mulVec(a, x)
return dot(x, ax) / dot(x, x)
```

::: example ex:eig-power-table (The power method on $A$)
For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and $\mathbf{x}_0 = (1, 0)$, the vectors $\mathbf{x}_k$ have the first entry 1, and their second entries and Rayleigh quotients are:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| second entry of $\mathbf{x}_k$ | 0 | 0.5 | 0.7778 | 0.9070 | 0.9621 | 0.9847 | 0.9939 |
| $R(\mathbf{x}_k)$ | 4 | 5 | 5.0769 | 5.0415 | 5.0182 | 5.0075 | 5.0030 |

The error $1 - (\text{second entry})$ is $0.5, 0.222, 0.093, 0.038, 0.015, 0.006$. Each error is about $0.4$ times the one before, and $0.4 = 2/5$ is the ratio of the two eigenvalues. @fig:power-method shows the directions.
:::

::: figure fig:power-method {fig=a1-power-method width=0.7}
The first iterates of the power method for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ from $\mathbf{x}_0 = (1, 0)$, drawn as unit vectors. They turn toward the eigenline of the eigenvalue 5 (in the accent colour), and the angle to it shrinks by about $2/5$ at each step. The eigenline of the eigenvalue 2 is dashed.
:::

## Why it works

::: proposition prop:power-method (Convergence of the power method)
Let $A$ be an $n \times n$ matrix with a basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ and real eigenvalues $\lambda_1, \dots, \lambda_n$, ordered so that
$$ |\lambda_1| > |\lambda_2| \ge |\lambda_3| \ge \dots \ge |\lambda_n| . $$
Let $\mathbf{x}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ with $c_1 \neq 0$. Then
$$ \frac{A^k\mathbf{x}_0}{c_1\lambda_1^k} = \mathbf{v}_1 + \mathbf{e}_k , \qquad \|\mathbf{e}_k\| \le K \left|\frac{\lambda_2}{\lambda_1}\right|^k , $$ {#eq:eig-power-error}
where $K = \sum_{i \ge 2} |c_i/c_1|\,\|\mathbf{v}_i\|$ does not depend on $k$. So the direction of $A^k\mathbf{x}_0$ approaches the direction of $\mathbf{v}_1$, and $R(A^k\mathbf{x}_0) \to \lambda_1$ as $k \to \infty$.
:::

::: proof
The condition $|\lambda_1| > |\lambda_2|$ gives $\lambda_1 \neq 0$. By @prop:eig-recurrence,
$$ A^k\mathbf{x}_0 = c_1\lambda_1^k\mathbf{v}_1 + \sum_{i \ge 2} c_i\lambda_i^k\mathbf{v}_i = c_1\lambda_1^k\Big(\mathbf{v}_1 + \sum_{i \ge 2} \frac{c_i}{c_1}\Big(\frac{\lambda_i}{\lambda_1}\Big)^k\mathbf{v}_i\Big) . $$
This is @eq:eig-power-error with $\mathbf{e}_k$ equal to the last sum. By the triangle inequality and $|\lambda_i| \le |\lambda_2|$ for $i \ge 2$,
$$ \|\mathbf{e}_k\| \le \sum_{i \ge 2} \Big|\frac{c_i}{c_1}\Big|\,\Big|\frac{\lambda_i}{\lambda_1}\Big|^k\|\mathbf{v}_i\| \le K\Big|\frac{\lambda_2}{\lambda_1}\Big|^k . $$
Since $|\lambda_2/\lambda_1| < 1$, the bound goes to 0, so $\mathbf{e}_k \to \mathbf{0}$.

For the quotient, $R$ does not change when its argument is multiplied by a nonzero number, so $R(A^k\mathbf{x}_0) = R(\mathbf{v}_1 + \mathbf{e}_k)$. The numerator and the denominator of $R(\mathbf{v}_1 + \mathbf{e}_k)$ are sums of products of the entries of $\mathbf{v}_1 + \mathbf{e}_k$, so they approach $\mathbf{v}_1 \cdot A\mathbf{v}_1$ and $\mathbf{v}_1 \cdot \mathbf{v}_1 \neq 0$. Their quotient approaches $R(\mathbf{v}_1) = \lambda_1$.
:::

::: lean prop:power-method
:::

The proof gives the speed as well. The error shrinks by the factor $|\lambda_2/\lambda_1|$ at each step. When the two largest eigenvalues are close in size, the method is slow. @fig:power-convergence compares three matrices.

::: figure fig:power-convergence {fig=a1-power-convergence width=0.8}
The distance from $\mathbf{x}_k/\|\mathbf{x}_k\|$ to the nearest unit eigenvector for the largest eigenvalue, on a scale of powers of 10, for three matrices. For $A$ of this chapter the ratio is $|\lambda_2/\lambda_1| = 0.4$, for the matrix $B$ of @ex:eig-three-by-three it is $0.5$, and for $G = \begin{bmatrix} 0.95 & 0.05 \\ 0.05 & 0.95 \end{bmatrix}$, with the eigenvalues 1 and 0.9, it is $0.9$. Each line falls with the slope $\log_{10}|\lambda_2/\lambda_1|$.
:::

::: example ex:eig-power-fail (A non-example)
The matrix $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ has the eigenvalues 1 and $-1$, of the same size. From $\mathbf{x}_0 = (1, 0)$ the method gives $(0, 1), (1, 0), (0, 1), \dots$ and never settles. The hypothesis $|\lambda_1| > |\lambda_2|$ fails. For the rotation-scaling matrix of @ex:eig-real-form, the two largest eigenvalues are a conjugate pair of the same modulus, and the iterates turn forever.
:::

## Inverse iteration

The power method finds only the eigenvalue of largest size. To find another one, change the matrix. If $A\mathbf{v} = \lambda\mathbf{v}$ and $\sigma$ is not an eigenvalue, then $(A - \sigma I)\mathbf{v} = (\lambda - \sigma)\mathbf{v}$, and by @prop:eig-powers
$$ (A - \sigma I)^{-1}\mathbf{v} = \frac{1}{\lambda - \sigma}\mathbf{v} . $$
The eigenvalue of $(A - \sigma I)^{-1}$ of largest size belongs to the eigenvalue $\lambda$ of $A$ nearest to the [shift]{.idx} $\sigma$. So the power method on $(A - \sigma I)^{-1}$ finds that $\lambda$. We never compute the inverse. Each step solves one system by elimination.

::: algorithm alg:inverse-iteration (Inverse iteration)
1. choose a shift $\sigma$ near the wanted eigenvalue, and a start $\mathbf{x}_0 \neq \mathbf{0}$
2. for $k = 0, 1, 2, \dots$ until the estimates stop changing:
3. $\quad$ solve $(A - \sigma I)\mathbf{y} = \mathbf{x}_k$
4. $\quad \mathbf{x}_{k+1} \gets \mathbf{y}/m$, where $m$ is the largest size of an entry of $\mathbf{y}$
5. return $\mathbf{x}_k$ and $R(\mathbf{x}_k)$
:::

```go file=examples/A1/eigen/power.go region=inverse
n := len(a)
m := make(Matrix, n) // the matrix A - sI
for i := range a {
    m[i] = append([]float64(nil), a[i]...)
    m[i][i] -= s
}
for range k {
    y, err := det.Solve(m, x) // solve (A - sI) y = x
    if err != nil {
        return nil, 0, err
    }
    x = scale(y)
}
return x, Rayleigh(a, x), nil
```

::: example ex:eig-inverse-iteration (Finding the smaller eigenvalue)
For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ take $\sigma = 1.5$. The eigenvalues of $(A - 1.5I)^{-1}$ are $1/(5 - 1.5) \approx 0.29$ and $1/(2 - 1.5) = 2$, so the method finds the eigenvalue 2 of $A$, with the speed $0.29/2 \approx 0.14$. From $\mathbf{x}_0 = (1, 0)$ the second entry of $\mathbf{x}_k$ is $-1$ for $k \ge 1$, and:

| $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| first entry of $\mathbf{x}_k$ | 0.75 | 0.53125 | 0.50439 | 0.50063 | 0.50009 |
| $R(\mathbf{x}_k)$ | 1.92 | 1.9772 | 1.9965 | 1.9995 | 1.9999 |

The vectors approach $(0.5, -1)$, a multiple of the eigenvector $(1, -2)$.
:::

A shift closer to $\lambda$ gives a smaller ratio and a faster method. The best shift at each step is the current estimate $R(\mathbf{x}_k)$ itself. This choice is the [Rayleigh quotient iteration]{.idx}, and for symmetric matrices it gains about three times as many correct digits at each step [@trefethenbau1997, Lecture 27].

::: remark rem:eig-power-practice (Where the power method is used)
Chapter 9 uses the power method to rank web pages: the matrix there has millions of rows but few nonzero entries, so each product $A\mathbf{x}$ is cheap. For dense matrices of moderate size, programs use the QR algorithm, which runs a form of the power method on all eigenvectors at once [@trefethenbau1997, Lecture 28].
:::

::: pitfall pit:eig-power-start
If $c_1 = 0$, the exact iterates never reach $\mathbf{v}_1$. For $A$ and $\mathbf{x}_0 = (1, -2)$ the method stays at the eigenvector for 2. In floating point, rounding errors usually create a small $c_1$ that then grows, but you should not count on this. A random start makes $c_1 = 0$ unlikely.
:::

::: pitfall pit:eig-power-stop
"The estimates stop changing" is not a proof that they are correct. When $|\lambda_2/\lambda_1|$ is close to 1, the estimates change slowly long before they are near $\lambda_1$. Check the result by computing $\|A\mathbf{x} - R(\mathbf{x})\mathbf{x}\|$, which is 0 for an exact eigenpair.
:::

::: check chk:eig-power
1. Run two steps of the power method by hand for $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$ from $\mathbf{x}_0 = (1, 1)$. Which eigenvalue does it find, and how fast?
2. For a matrix with the eigenvalues 10, 9 and 1, about how many steps reduce the error by a factor of 1000?
3. Which shift would you use to find the eigenvalue 2 of $B = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$ by inverse iteration?
:::
