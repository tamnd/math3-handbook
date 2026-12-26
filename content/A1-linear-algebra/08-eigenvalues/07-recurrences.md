---
title: Linear recurrences
---

The Fibonacci numbers start with $F_0 = 0$ and $F_1 = 1$, and each next number is the sum of the two before it:
$$ F_{k+2} = F_{k+1} + F_k , \qquad 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots $$ {#eq:eig-fibonacci}
To find $F_{100}$ from the rule you must compute all the numbers before it. Eigenvalues give a formula for $F_k$ with no loop, and they explain why the ratio $F_{k+1}/F_k$ approaches the number $1.618\ldots$.

## From a recurrence to a matrix

The rule uses two numbers at each step, so put two numbers into one vector. Let $\mathbf{u}_k = (F_{k+1}, F_k)$. Then
$$ \mathbf{u}_{k+1} = \begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} F_{k+1} + F_k \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = F\mathbf{u}_k , $$
with the matrix $F = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ and the start $\mathbf{u}_0 = (1, 0)$. So $\mathbf{u}_k = F^k\mathbf{u}_0$, and the question is about the powers of $F$. A rule of the form $\mathbf{u}_{k+1} = A\mathbf{u}_k$ is a [linear recurrence]{.idx}, or a [difference equation]{.idx}. @sec:diagonalization solved it for diagonalizable $A$. We state the result once more in the form we use.

::: proposition prop:eig-recurrence (Solving $\mathbf{u}_{k+1} = A\mathbf{u}_k$)
Let $A$ be an $n \times n$ matrix with a basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ and the eigenvalues $\lambda_1, \dots, \lambda_n$. Write the start as $\mathbf{u}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Then the solution of $\mathbf{u}_{k+1} = A\mathbf{u}_k$ is
$$ \mathbf{u}_k = A^k\mathbf{u}_0 = c_1\lambda_1^k\mathbf{v}_1 + c_2\lambda_2^k\mathbf{v}_2 + \dots + c_n\lambda_n^k\mathbf{v}_n . $$ {#eq:eig-recurrence}
:::

::: proof
By @prop:eig-powers, $A^k\mathbf{v}_i = \lambda_i^k\mathbf{v}_i$. Apply $A^k$ to the sum for $\mathbf{u}_0$ and use linearity. By induction, the sequence $A^k\mathbf{u}_0$ is the only sequence with the start $\mathbf{u}_0$ that obeys the rule.
:::

::: lean prop:eig-recurrence
:::

The coefficients $c_i$ are the coordinates of $\mathbf{u}_0$ in the eigenvector basis, $\mathbf{c} = P^{-1}\mathbf{u}_0$, where $P = [\mathbf{v}_1 \cdots \mathbf{v}_n]$. In practice you find them by solving $P\mathbf{c} = \mathbf{u}_0$.

## The Fibonacci numbers

::: example ex:eig-fibonacci (A formula for $F_k$)
The matrix $F$ has the trace 1 and the determinant $-1$, so $p_F(\lambda) = \lambda^2 - \lambda - 1$. The roots are
$$ \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618 \qquad\text{and}\qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0.618 . $$
For a root $r$ of $p_F$, the vector $(r, 1)$ is an eigenvector, since $F(r, 1) = (r + 1, r)$ and $r + 1 = r^2$. So $\mathbf{v}_1 = (\varphi, 1)$ and $\mathbf{v}_2 = (\psi, 1)$. Since $\varphi - \psi = \sqrt{5}$,
$$ \mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac{1}{\sqrt{5}}\left( \begin{bmatrix} \varphi \\ 1 \end{bmatrix} - \begin{bmatrix} \psi \\ 1 \end{bmatrix} \right) . $$
By @prop:eig-recurrence, $\mathbf{u}_k = \frac{1}{\sqrt{5}}(\varphi^k\mathbf{v}_1 - \psi^k\mathbf{v}_2)$. The second entry of $\mathbf{u}_k$ is $F_k$:
$$ F_k = \frac{\varphi^k - \psi^k}{\sqrt{5}} . $$ {#eq:eig-binet}
For $k = 10$: $\varphi^{10} \approx 122.992$ and $\psi^{10} \approx 0.008$, so $F_{10} = (122.992 - 0.008)/2.236 \approx 55.000$.
:::

The formula @eq:eig-binet is [Binet's formula]{.idx}. All the numbers $F_k$ are whole numbers, but the formula writes them with $\sqrt{5}$. Since $|\psi| < 1$, the term $\psi^k/\sqrt{5}$ is smaller than $1/2$ in size for all $k \ge 0$, and so $F_k$ is the whole number nearest to $\varphi^k/\sqrt{5}$.

The formula also explains the growth. The eigenvalue $\varphi$ is larger than $|\psi|$, so the term with $\varphi^k$ wins. The vectors $\mathbf{u}_k$ turn toward the line through $\mathbf{v}_1 = (\varphi, 1)$, and the ratio
$$ \frac{F_{k+1}}{F_k} = \frac{\varphi^{k+1} - \psi^{k+1}}{\varphi^k - \psi^k} \longrightarrow \varphi $$
as $k \to \infty$. The sign of $\psi$ is negative, so the ratio is alternately above and below $\varphi$. @fig:fibonacci-growth shows both facts.

::: figure fig:fibonacci-growth {fig=a1-fibonacci-growth}
(a) The vectors $\mathbf{u}_k = (F_{k+1}, F_k)$ for $k = 0, \dots, 7$, with the eigenline of $\varphi$ in the accent colour. The points approach the eigenline from alternate sides. (b) The ratios $F_{k+1}/F_k$ for $k = 1, \dots, 12$. They alternate around $\varphi \approx 1.618$, and the distance shrinks by the factor $|\psi/\varphi| \approx 0.38$ at each step.
:::

## Recurrences of order two

The same method solves each recurrence $a_{k+2} = p\,a_{k+1} + q\,a_k$ with constant numbers $p$ and $q$. The vector $\mathbf{u}_k = (a_{k+1}, a_k)$ obeys $\mathbf{u}_{k+1} = A\mathbf{u}_k$ with the [companion matrix]{.idx}
$$ A = \begin{bmatrix} p & q \\ 1 & 0 \end{bmatrix} , \qquad p_A(\lambda) = \lambda^2 - p\lambda - q . $$ {#eq:eig-companion}
The characteristic equation $\lambda^2 = p\lambda + q$ is the recurrence with $a_k$ replaced by $\lambda^k$ and divided by $\lambda^k$. For a root $r$, the vector $(r, 1)$ is an eigenvector, because $A(r, 1) = (pr + q, r) = (r^2, r)$.

::: corollary cor:eig-two-term (Two distinct roots)
If $\lambda^2 - p\lambda - q$ has two distinct roots $r_1$ and $r_2$, then each solution of $a_{k+2} = p\,a_{k+1} + q\,a_k$ has the form
$$ a_k = c_1 r_1^k + c_2 r_2^k , $$
where the numbers $c_1, c_2$ are fixed by $a_0$ and $a_1$.
:::

::: proof
The eigenvalues $r_1 \neq r_2$ are distinct, so $(r_1, 1)$ and $(r_2, 1)$ form a basis of eigenvectors by @cor:distinct-eigenvalues. By @prop:eig-recurrence, $\mathbf{u}_k = c_1 r_1^k(r_1, 1) + c_2 r_2^k(r_2, 1)$ for some $c_1, c_2$. The second entry is $a_k$. For $k = 0$ and $k = 1$ the formula gives $c_1 + c_2 = a_0$ and $c_1 r_1 + c_2 r_2 = a_1$, a system with a unique solution since $r_1 \neq r_2$.
:::

::: lean cor:eig-two-term
:::

If the roots are complex, the formula holds with complex $c_1, c_2$, and @sec:complex-eigenvalues turns it into a real formula with sines and cosines.

::: example ex:eig-two-term (Another recurrence)
Solve $a_{k+2} = a_{k+1} + 2a_k$ with $a_0 = 0$ and $a_1 = 1$. The equation $\lambda^2 - \lambda - 2 = (\lambda - 2)(\lambda + 1) = 0$ has the roots 2 and $-1$. So $a_k = c_1 2^k + c_2(-1)^k$. The start gives $c_1 + c_2 = 0$ and $2c_1 - c_2 = 1$, so $c_1 = 1/3$ and $c_2 = -1/3$:
$$ a_k = \frac{2^k - (-1)^k}{3} : \quad 0, 1, 1, 3, 5, 11, 21, 43, \dots $$
Check with the rule: $a_4 = a_3 + 2a_2 = 3 + 2 = 5$, and the formula gives $(16 - 1)/3 = 5$.
:::

::: example ex:eig-repeated-root (A non-example)
The recurrence $a_{k+2} = 4a_{k+1} - 4a_k$ has $\lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$, with the repeated root 2. Its companion matrix $\begin{bmatrix} 4 & -4 \\ 1 & 0 \end{bmatrix}$ is not diagonalizable: $A - 2I = \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}$ has rank 1. The corollary does not apply, and the form $c_1 2^k + c_2 2^k$ is too narrow, since it cannot give both $a_0 = 0$ and $a_1 = 1$. You can check that $a_k = k\,2^{k-1}$ is the solution with this start. In general a double root $r$ gives the solutions $(c_1 + c_2 k)r^k$, as @exr:eig-double-root shows.
:::

::: pitfall pit:eig-recurrence-index
The vector is $\mathbf{u}_k = (a_{k+1}, a_k)$, so $a_k$ is its second entry, not the first. Many errors in Binet's formula come from reading the wrong entry or from starting at $\mathbf{u}_1$ instead of $\mathbf{u}_0$.
:::

::: pitfall pit:eig-floating-binet
On a computer, @eq:eig-binet gives wrong digits for large $k$. A double has about 16 significant digits, and the rounding error of $\varphi^k$ grows with $k$. In double precision the rounded formula agrees with the exact loop up to $k = 70$. After that the first wrong value depends on how the library computes $\varphi^k$: with the power function of Python it comes at $k = 71$, with that of Go at $k = 76$. For exact values use the recurrence or the powers of $F$ with whole numbers.
:::

::: check chk:eig-recurrences
1. Write $a_{k+2} = 3a_{k+1} - 2a_k$ as $\mathbf{u}_{k+1} = A\mathbf{u}_k$, and find the eigenvalues of $A$.
2. Solve the recurrence of question 1 with $a_0 = 1$ and $a_1 = 3$.
3. Which eigenvalue decides the growth of the Lucas numbers $L_{k+2} = L_{k+1} + L_k$, $L_0 = 2$, $L_1 = 1$?
:::
