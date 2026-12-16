---
title: Computing the exponential
---

The series defines $e^{tA}$, but it is a poor way to find a formula for it. This section gives three ways that end after finitely many steps: by eigenvectors, by the Jordan form, and by the Cayley-Hamilton theorem. The third needs only the eigenvalues.

## Eigenvectors and complex eigenvalues

If $A$ has a basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ with the eigenvalues $\lambda_1, \dots, \lambda_n$, then @thm:exp-diagonal gives $e^{tA} = Pe^{tD}P^{-1}$, where $P$ has the columns $\mathbf{v}_j$ and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. In terms of solutions, the solution with $\mathbf{x}(0) = c_1 \mathbf{v}_1 + \dots + c_n \mathbf{v}_n$ is
$$ \mathbf{x}(t) = c_1 e^{\lambda_1 t} \mathbf{v}_1 + \dots + c_n e^{\lambda_n t} \mathbf{v}_n . $$ {#eq:lsys-eigen-solution}
Each eigenvector spans a line that the solutions do not leave, and on it the solution grows or decays like $e^{\lambda_j t}$.

A real matrix can have complex eigenvalues. They come in pairs $a \pm ib$, and the formula above then holds with complex vectors. To get real solutions we take real and imaginary parts.

::: proposition prop:lsys-real-pair (A pair of complex eigenvalues)
Let $A$ be real, and let $A\mathbf{v} = \lambda\mathbf{v}$ with $\lambda = a + ib$, $b \ne 0$ and $\mathbf{v} = \mathbf{u} + i\mathbf{w}$ with real vectors $\mathbf{u}$ and $\mathbf{w}$. Then $\mathbf{u}$ and $\mathbf{w}$ are independent, the plane they span is invariant under $A$, and in the basis $(\mathbf{u}, \mathbf{w})$ of this plane
$$ A \text{ acts as } M = \begin{bmatrix} a & b \\ -b & a \end{bmatrix}, \qquad e^{tM} = e^{at} \begin{bmatrix} \cos bt & \sin bt \\ -\sin bt & \cos bt \end{bmatrix} . $$ {#eq:lsys-real-pair}
The real solutions in this plane are $e^{at}(\cos(bt)\mathbf{u} - \sin(bt)\mathbf{w})$ and $e^{at}(\sin(bt)\mathbf{u} + \cos(bt)\mathbf{w})$, and their combinations.
:::

::: proof
The real and imaginary parts of $A(\mathbf{u} + i\mathbf{w}) = (a + ib)(\mathbf{u} + i\mathbf{w})$ give $A\mathbf{u} = a\mathbf{u} - b\mathbf{w}$ and $A\mathbf{w} = b\mathbf{u} + a\mathbf{w}$, so the plane is invariant and $A[\mathbf{u} \ \mathbf{w}] = [\mathbf{u} \ \mathbf{w}]M$. If $\mathbf{w} = c\mathbf{u}$ with a real $c$, then $\mathbf{v} = (1 + ic)\mathbf{u}$ and $\mathbf{u}$ would be a real eigenvector with the eigenvalue $\lambda$, which is not real; and $\mathbf{u} = \mathbf{0}$ is excluded in the same way. So $\mathbf{u}$ and $\mathbf{w}$ are independent. Write $M = aI - bK$ with $K = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. The matrices $aI$ and $K$ commute, and $e^{-btK}$ is the rotation by the angle $-bt$ by @ex:dyn-exp-examples, so @lem:lsys-exp-commute gives @eq:lsys-real-pair. The solutions are the columns of $[\mathbf{u} \ \mathbf{w}]e^{tM}$.
:::

This is the real Jordan form of A2 (@thm:jor-real) for a pair of simple eigenvalues. In the coordinates of $(\mathbf{u}, \mathbf{w})$ each solution turns at the angular speed $b$ and its length changes by the factor $e^{at}$.

::: example ex:lsys-spiral-exp (A spiral)
Let $A = \begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$, with the eigenvalues $-1 \pm 2i$. For $\lambda = -1 + 2i$, $A - \lambda I = \begin{bmatrix} -2i & -4 \\ 1 & -2i \end{bmatrix}$ has the kernel spanned by $\mathbf{v} = (2i, 1)$, so $\mathbf{u} = (0, 1)$ and $\mathbf{w} = (2, 0)$. With $P = [\mathbf{u} \ \mathbf{w}]$, $c = \cos 2t$ and $s = \sin 2t$,
$$ e^{tA} = P e^{tM} P^{-1} = e^{-t} \begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} c & s \\ -s & c \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1/2 & 0 \end{bmatrix} = e^{-t} \begin{bmatrix} c & -2s \\ s/2 & c \end{bmatrix} . $$
At $t = 0$ this is $I$, and its derivative at $t = 0$ is $-I + \begin{bmatrix} 0 & -4 \\ 1 & 0 \end{bmatrix} = A$, as it must be.
:::

## The Jordan form

If $A$ has too few eigenvectors, A2 gives the Jordan form $A = PJP^{-1}$, with $J$ made of blocks $\lambda I + N$ in which $N$ has ones above the diagonal. Then $e^{tA} = Pe^{tJ}P^{-1}$, and $e^{tJ}$ is made of the exponentials of the blocks. For a block of size $m$, @thm:jor-exp-block gives
$$ e^{t(\lambda I + N)} = e^{\lambda t} \Big( I + tN + \frac{t^2}{2!} N^2 + \dots + \frac{t^{m - 1}}{(m - 1)!} N^{m - 1} \Big) , $$ {#eq:lsys-jordan-exp}
because $\lambda I$ commutes with $N$ and $N^m = 0$. So the entries of $e^{tA}$ are combinations of the functions $t^k e^{\lambda t}$, with $k$ less than the size of the largest block for $\lambda$.

When $A$ has a single eigenvalue $\lambda$, we do not need $P$ at all. The matrix $N = A - \lambda I$ is nilpotent by the Cayley-Hamilton theorem, since the characteristic polynomial is $(\lambda - x)^n$, and it commutes with $\lambda I$. So @eq:lsys-jordan-exp holds with $N = A - \lambda I$ and $m = n$.

::: example ex:lsys-double (A double eigenvalue)
Let $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$. The trace is $4$ and the determinant is $4$, so the characteristic polynomial is $(x - 2)^2$. Here $N = A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ has $N^2 = 0$, and
$$ e^{tA} = e^{2t}(I + tN) = e^{2t} \begin{bmatrix} 1 + t & t \\ -t & 1 - t \end{bmatrix} . $$
The only eigenvectors are the multiples of $(1, -1)$. The solutions off this line contain the term $te^{2t}$.
:::

The simplest case is $\lambda = 0$ and $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, with $e^{tN} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. The solutions are $x_1 = x_1(0) + t x_2(0)$, $x_2 = x_2(0)$: each point moves along a horizontal line at the speed $x_2(0)$. This is a shear of the plane, shown in @fig:lsys-jordan-shear together with the flow of a block with $\lambda < 0$.

::: figure fig:lsys-jordan-shear {fig=n4-lsys-jordan-shear width=0.9}
(a) The flow of $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: the square $[0, 1]^2$ and its images under $e^{tN}$ at $t = 1$ and $t = 2$. The orbits are horizontal lines, and the points on the axis $x_2 = 0$ are equilibria. (b) Solutions of $\mathbf{x}' = (-I + N)\mathbf{x}$. They all tend to $\mathbf{0}$, and all of them except those on the eigenline (accent) turn so as to approach $\mathbf{0}$ along it.
:::

## Putzer's method

The Jordan form needs the generalized eigenvectors. The next method avoids them, and uses only the eigenvalues and the Cayley-Hamilton theorem.

::: proposition prop:lsys-putzer (Putzer's method)
Let $\lambda_1, \dots, \lambda_n$ be the eigenvalues of the $n \times n$ matrix $A$, each listed as often as its multiplicity, in any order. Put
$$ P_0 = I, \qquad P_k = (A - \lambda_k I) P_{k - 1} \quad (k = 1, \dots, n) , $$
and let $r_1, \dots, r_n$ be the solutions of the triangular system
$$ r_1' = \lambda_1 r_1, \quad r_1(0) = 1; \qquad r_k' = \lambda_k r_k + r_{k - 1}, \quad r_k(0) = 0 \quad (k = 2, \dots, n) . $$ {#eq:lsys-putzer-system}
Then
$$ e^{tA} = \sum_{k = 0}^{n - 1} r_{k + 1}(t) P_k . $$ {#eq:lsys-putzer}
:::

::: proof
The equations @eq:lsys-putzer-system are linear of first order and can be solved one after the other, with Chapter 1's formula. Let $\Phi(t)$ be the right side of @eq:lsys-putzer. Then $\Phi(0) = r_1(0)P_0 = I$. From the definition of $P_{k + 1}$, $AP_k = P_{k + 1} + \lambda_{k + 1}P_k$. Put $r_0 = 0$. Then
$$ \Phi' - A\Phi = \sum_{k = 0}^{n - 1} (\lambda_{k + 1} r_{k + 1} + r_k) P_k - \sum_{k = 0}^{n - 1} r_{k + 1} (P_{k + 1} + \lambda_{k + 1} P_k) = \sum_{k = 0}^{n - 1} r_k P_k - \sum_{k = 1}^{n} r_k P_k = -r_n P_n . $$
Now $P_n = (A - \lambda_n I) \cdots (A - \lambda_1 I)$ is the characteristic polynomial of $A$ evaluated at $A$, up to sign, so $P_n = 0$ by the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton). So $\Phi' = A\Phi$ and $\Phi(0) = I$. Each column of $\Phi$ solves $\mathbf{x}' = A\mathbf{x}$ with the same initial value as the column of $e^{tA}$, and by @thm:lsys-exp-solution $\Phi = e^{tA}$.
:::

The eigenvalues may be complex, and then the $r_k$ and $P_k$ are complex, but their sum is real. For $n = 2$ the method gives a closed formula. Here $r_1 = e^{\lambda_1 t}$, and $r_2$ solves $r_2' = \lambda_2 r_2 + e^{\lambda_1 t}$ with $r_2(0) = 0$:
$$ r_2(t) = \frac{e^{\lambda_1 t} - e^{\lambda_2 t}}{\lambda_1 - \lambda_2} \ (\lambda_1 \ne \lambda_2), \qquad r_2(t) = t e^{\lambda_1 t} \ (\lambda_1 = \lambda_2) , $$
and $e^{tA} = e^{\lambda_1 t} I + r_2(t)(A - \lambda_1 I)$. For $n = 3$ the three functions $r_k$ for the eigenvalues $-\frac12$, $-1$ and $-2$ are plotted in @fig:lsys-putzer.

::: figure fig:lsys-putzer {fig=n4-lsys-putzer width=0.75}
The functions $r_1$, $r_2$ and $r_3$ of Putzer's method for the eigenvalues $\lambda_1 = -\frac12$, $\lambda_2 = -1$ and $\lambda_3 = -2$. Each $r_k$ starts at $r_k(0) = 0$ for $k \ge 2$, grows while $r_{k - 1}$ feeds it, and then decays. The program solves @eq:lsys-putzer-system by the Runge-Kutta method and checks it against the closed formulas.
:::

## A closed form for $2 \times 2$ matrices

For a real $2 \times 2$ matrix, a symmetric form of Putzer's formula avoids complex numbers. Let $\tau = \frac12 \operatorname{tr} A$ and $q = \tau^2 - \det A$, and put $B = A - \tau I$. The eigenvalues of $A$ are $\tau \pm \sqrt{q}$, and by the Cayley-Hamilton theorem $B^2 = qI$, since $B$ has the trace $0$ and the determinant $-q$. The series of $e^{tB}$ then splits into its even and odd terms, and with $e^{tA} = e^{\tau t} e^{tB}$:

::: algorithm alg:lsys-expm2 (The exponential of a $2 \times 2$ matrix)
1. $\tau \gets \frac12 \operatorname{tr} A$, $q \gets \tau^2 - \det A$, $w \gets \sqrt{|q|}$
2. if $q > 0$: $c \gets \cosh wt$, $s \gets (\sinh wt)/w$
3. if $q < 0$: $c \gets \cos wt$, $s \gets (\sin wt)/w$
4. if $q = 0$: $c \gets 1$, $s \gets t$
5. return $e^{\tau t}(cI + s(A - \tau I))$
:::

```go file=examples/N4/linear/linear.go region=expm2
tau := (a[0][0] + a[1][1]) / 2
q := tau*tau - (a[0][0]*a[1][1] - a[0][1]*a[1][0])
var c, s float64
switch w := math.Sqrt(math.Abs(q)); {
case w*math.Abs(t) < 1e-8:
    c, s = 1+q*t*t/2, t*(1+q*t*t/6) // the series, for small |q t^2|
case q > 0:
    c, s = math.Cosh(w*t), math.Sinh(w*t)/w
default:
    c, s = math.Cos(w*t), math.Sin(w*t)/w
}
e := math.Exp(tau * t)
return M2{
    {e * (c + s*(a[0][0]-tau)), e * s * a[0][1]},
    {e * s * a[1][0], e * (c + s*(a[1][1]-tau))},
}
```

The program replaces the case $q = 0$ by the first terms of the series when $w|t|$ is tiny, where $\sinh(wt)/w$ would lose digits. Its tests compare it with the series and with the scaling and squaring of A1 (@alg:expm) on saddles, nodes, spirals and Jordan blocks. The formula is exact, but it is not always the best way to compute: for $q > 0$ large, $c$ and $s\,w$ are both close to $\frac12 e^{wt}$, and the two terms of an entry can cancel. The survey of Moler and Van Loan [@molervanloan2003] compares many methods for $e^{tA}$ and their failures.

::: check chk:lsys-computing
1. Use the $2 \times 2$ formula to find $e^{tA}$ for $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
2. For which matrices $A$ is $P_1 = 0$ in Putzer's method, and what does the formula give then?
3. What functions of $t$ appear in $e^{tA}$ if $A$ is $3 \times 3$ with the single eigenvalue $-1$ and only one independent eigenvector?
:::
