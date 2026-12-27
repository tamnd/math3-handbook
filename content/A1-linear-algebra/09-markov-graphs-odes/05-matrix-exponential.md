---
title: The matrix exponential
---

The equation $x' = ax$ has the solution $e^{at}x_0$. Can we write the solution of $\mathbf{x}' = A\mathbf{x}$ as $e^{tA}\mathbf{x}_0$, with a matrix in the exponent? The formula @eq:dyn-solution needs a basis of eigenvectors, and some matrices have none, such as the shear of @sec:multiplicities. This section defines the exponential of each square matrix by the power series of $e^x$, and shows that $e^{tA}\mathbf{x}_0$ is the only solution, for each $A$.

Besides the facts listed in @sec:linear-odes, this section uses three facts about series from calculus:

- $e^x = \sum_{k=0}^{\infty} x^k/k!$, $\cos x = \sum_{k=0}^{\infty} (-1)^kx^{2k}/(2k)!$ and $\sin x = \sum_{k=0}^{\infty} (-1)^kx^{2k+1}/(2k+1)!$ for each real $x$;
- if $|u_k| \le v_k$ for each $k$ and $\sum v_k$ converges, then $\sum u_k$ converges;
- a power series $\sum c_kt^k$ that converges for all $t$ has the derivative $\sum kc_kt^{k-1}$, term by term.

## The definition

::: definition def:matrix-exponential (Matrix exponential)
The **matrix exponential** of an $n \times n$ matrix $A$ is
$$ e^{A} = \sum_{k=0}^{\infty} \frac{A^k}{k!} = I + A + \frac{A^2}{2!} + \frac{A^3}{3!} + \cdots , $$ {#eq:dyn-exp}
where the series converges entry by entry. For a real number $t$ we write $e^{tA}$ for the exponential of $tA$.
:::

::: lean def:matrix-exponential
:::

The series converges for each $A$. Let $m$ be the largest size of an entry of $A$. By induction on $k$, each entry of $A^k$ has size at most $n^{k-1}m^k \le (nm)^k$: an entry of $A^{k+1} = A^kA$ is a sum of $n$ products, each of size at most $(nm)^k \cdot m$. So entry $(i, j)$ of the term $t^kA^k/k!$ has size at most $(|t|nm)^k/k!$, and these numbers add up to $e^{|t|nm}$. By the second fact, each entry of @eq:dyn-exp converges.

::: example ex:dyn-exp-examples (Four exponentials)
1. For a diagonal matrix $D = \operatorname{diag}(d_1, \dots, d_n)$, the powers are $D^k = \operatorname{diag}(d_1^k, \dots, d_n^k)$, and the series gives $e^{tD} = \operatorname{diag}(e^{td_1}, \dots, e^{td_n})$.
2. For $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $N^2 = 0$, so the series stops: $e^{tN} = I + tN = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$.
3. For $A = \lambda I + N$, the matrices $\lambda I$ and $N$ commute, and the binomial formula gives $A^k = \lambda^kI + k\lambda^{k-1}N$. Then $e^{tA} = \sum_k \frac{t^k\lambda^k}{k!}I + \sum_{k \ge 1} \frac{t^k\lambda^{k-1}}{(k-1)!}N = e^{\lambda t}(I + tN)$. The matrix $A$ is not diagonalizable, and the solutions of $\mathbf{x}' = A\mathbf{x}$ contain $te^{\lambda t}$.
4. For $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, the powers repeat with period 4: $J^2 = -I$, $J^3 = -J$, $J^4 = I$. The even terms of the series give $(1 - t^2/2! + t^4/4! - \cdots)I = (\cos t)I$, and the odd terms give $(\sin t)J$. So $e^{tJ} = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}$, the rotation by the angle $t$.
:::

The fourth exponential explains @prop:dyn-rotation: the rotation-scaling matrix $C = aI + bJ$ has $e^{tC} = e^{at}e^{btJ}$, because $aI$ commutes with $J$. @fig:exp-series shows how the partial sums of the series approach the rotation.

::: figure fig:exp-series {fig=a1-exp-series width=0.65}
The partial sums $S_N(t) = \sum_{k=0}^{N} t^kJ^k/k!$ of $e^{tJ}$, applied to $\mathbf{x}_0 = (1, 0)$, for $0 \le t \le 2\pi$ and $N = 2, 4, 8$ and 16. The exact solution $e^{tJ}\mathbf{x}_0$ is the unit circle (in the accent colour). Each partial sum follows the circle for small $t$ and leaves it later as $N$ grows; $S_{16}$ leaves it only near $t = 2\pi$.
:::

## Diagonalizable matrices

For a diagonalizable matrix the series is not needed. The exponential follows from the eigenvalues, as the powers do.

::: theorem thm:exp-diagonal (The exponential of a diagonalizable matrix)
If $A = PDP^{-1}$ with $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, then
$$ e^{tA} = Pe^{tD}P^{-1}, \qquad e^{tD} = \operatorname{diag}(e^{\lambda_1 t}, \dots, e^{\lambda_n t}) . $$
:::

::: proof
For each $k$, $A^k = PD^kP^{-1}$ (@sec:diagonalization). So the partial sums satisfy
$$ \sum_{k=0}^{N} \frac{t^kA^k}{k!} = P\Bigl(\sum_{k=0}^{N} \frac{t^kD^k}{k!}\Bigr)P^{-1} . $$
Each entry of the right side is a fixed combination of the entries of the middle sum, with coefficients from $P$ and $P^{-1}$, so it converges to the same combination of the entries of $e^{tD}$. As $N \to \infty$, both sides converge, and $e^{tA} = Pe^{tD}P^{-1}$. The value of $e^{tD}$ is the first case of @ex:dyn-exp-examples.
:::

::: lean thm:exp-diagonal
:::

::: example ex:dyn-exp-saddle (The exponential of the saddle)
For $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$ of @ex:dyn-saddle, $P = \begin{bmatrix} 1 & 1 \\ 2 & -2 \end{bmatrix}$ and $P^{-1} = \frac14\begin{bmatrix} 2 & 1 \\ 2 & -1 \end{bmatrix}$. Then
$$ e^{tA} = P\begin{bmatrix} e^{3t} & 0 \\ 0 & e^{-t} \end{bmatrix}P^{-1} = \begin{bmatrix} (e^{3t} + e^{-t})/2 & (e^{3t} - e^{-t})/4 \\ e^{3t} - e^{-t} & (e^{3t} + e^{-t})/2 \end{bmatrix} . $$
Its first column is the solution from $(1, 0)$ that @ex:dyn-saddle found. Its determinant is $e^{2t}$, and $2 = \operatorname{tr} A$.
:::

## The solution of $\mathbf{x}' = A\mathbf{x}$

::: theorem thm:linear-ode (The solution of a linear system)
For each real $n \times n$ matrix $A$ and each $\mathbf{x}_0 \in \mathbb{R}^n$, the only solution of $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = \mathbf{x}_0$ is $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$.
:::

::: proof
Each entry of $e^{tA}$ is a power series in $t$ that converges for all $t$. By the third fact, its derivative is the series of the derivatives:
$$ \frac{d}{dt}e^{tA} = \sum_{k \ge 1} \frac{kt^{k-1}A^k}{k!} = A\sum_{k \ge 1} \frac{t^{k-1}A^{k-1}}{(k-1)!} = Ae^{tA} . $$
The same computation with $A$ on the right gives $e^{tA}A$, so $A$ and $e^{tA}$ commute. Then $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$ has $\mathbf{x}' = Ae^{tA}\mathbf{x}_0 = A\mathbf{x}$, and $\mathbf{x}(0) = I\mathbf{x}_0 = \mathbf{x}_0$.

The product rule holds for products of matrix functions, entry by entry, as long as we keep the order of the factors. First, $W(t) = e^{tA}e^{-tA}$ has $W' = Ae^{tA}e^{-tA} - e^{tA}Ae^{-tA} = 0$, because $A$ commutes with $e^{tA}$. So $W$ is constant and $W(t) = W(0) = I$. Now let $\mathbf{x}$ be any solution, and put $\mathbf{z}(t) = e^{-tA}\mathbf{x}(t)$. Then $\mathbf{z}' = -Ae^{-tA}\mathbf{x} + e^{-tA}A\mathbf{x} = \mathbf{0}$, so $\mathbf{z}(t) = \mathbf{z}(0) = \mathbf{x}_0$. Multiply by $e^{tA}$: $\mathbf{x}(t) = e^{tA}e^{-tA}\mathbf{x}(t) = e^{tA}\mathbf{x}_0$.
:::

::: lean thm:linear-ode
:::

The proof shows that $e^{-tA}$ is the inverse of $e^{tA}$, so $e^{tA}$ is invertible for each $A$ and $t$. The same idea gives $e^{(s+t)A} = e^{sA}e^{tA}$: for a fixed $s$, both sides are matrix functions of $t$ whose columns solve $\mathbf{x}' = A\mathbf{x}$, with the same columns at $t = 0$. So the solution at time $s + t$ is the solution at time $t$ started from the solution at time $s$. The matrix $e^{hA}$ moves each state forward by the time $h$, and the samples $\mathbf{x}(0), \mathbf{x}(h), \mathbf{x}(2h), \dots$ are the iteration $\mathbf{u}_{k+1} = e^{hA}\mathbf{u}_k$. By @thm:exp-diagonal the eigenvalues of $e^{hA}$ are the numbers $e^{h\lambda_i}$.

::: pitfall pit:dyn-exp-sum ($e^{A+B}$ is not always $e^Ae^B$)
For numbers, $e^{a+b} = e^ae^b$. For matrices this holds when $AB = BA$, but not in general: @exr:dyn-exp-sum gives two $2 \times 2$ matrices with $e^{A+B} \ne e^Ae^B$. Also, $e^{tA}$ is not the matrix of the numbers $e^{ta_{ij}}$. For example, the zero matrix has the exponential $I$, not the matrix of 1s.
:::

## Computing the exponential

For a small $tA$ a few terms of the series give $e^{tA}$ to full precision. For a large $tA$ the terms first grow and then cancel. For the number $-20$, the largest term of $\sum (-20)^k/k!$ is about $4 \cdot 10^7$, while $e^{-20} \approx 2 \cdot 10^{-9}$. A rounding error of $10^{-16}$ relative to the largest term is already larger than the answer. [Scaling and squaring]{.idx} avoids the large terms with the rule $e^{tA} = (e^{tA/2^s})^{2^s}$ [@molervanloan2003].

::: algorithm alg:expm (Scaling and squaring)
1. choose the least $s \ge 0$ for which $B = tA/2^s$ has the norm $\max_i \sum_j |b_{ij}| \le \tfrac12$
2. $E \gets I + B + B^2/2! + \dots + B^{12}/12!$
3. repeat $s$ times: $E \gets E^2$
4. return $E$
:::

```go file=examples/A1/ode/expm.go region=expm
s := 0
for x := math.Abs(t) * norm(a); x > 0.5; x /= 2 {
    s++ // halve until the norm of tA / 2^s is at most 1/2
}
b := scaled(a, t/math.Ldexp(1, s))
e, term := identity(n), identity(n)
for k := 1; k <= Terms; k++ {
    term = scaled(mul(term, b), 1/float64(k)) // B^k / k!
    addTo(e, term)
}
for range s {
    e = mul(e, e) // e^{2B} = e^B e^B
}
return e
```

With the norm of $B$ at most $\tfrac12$, the norm of $B^k$ is at most $2^{-k}$, and the terms after $B^{12}/12!$ change each entry by less than $2^{-12}/13! \approx 4 \cdot 10^{-14}$. Each squaring doubles the time step and needs one matrix product, so the cost is about $12 + s$ products. The tests of the program check it against @thm:exp-diagonal, against the rotations $e^{tJ}$ and against $e^{tN} = I + tN$. Programs in practice replace the Taylor polynomial by a better rational function, and choose its degree and $s$ from the norm [@molervanloan2003].

::: check chk:dyn-exp
1. Compute $e^{tA}$ for $A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}$ and for $A = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$.
2. What is $e^{0}$ for the zero matrix, and what is $e^{tI}$?
3. Show that $\det e^{tA} = e^{t\operatorname{tr} A}$ for a diagonalizable $A$.
:::
