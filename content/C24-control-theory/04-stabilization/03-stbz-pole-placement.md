---
title: Several inputs
---

With one input the gain that places the roots is unique. With two inputs there are more gains than coefficients, and the formula of Ackermann does not apply directly. A small case shows the way out. Let $A = 0$ and $B = I$ in $\mathbb{R}^{2 \times 2}$, so that $x_1' = u_1$ and $x_2' = u_2$. If we use only the first input, the pair $(A, e_1)$ is not controllable. But if we first feed $x_1$ into the second input, $u_2 = x_1 + \dots$, then the first input reaches $x_2$ through $x_1$, and one input is enough.

## The lemma of Heymann

::: lemma lem:stbz-heymann (Heymann's lemma) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be a controllable pair with $A \in \mathbb{R}^{n \times n}$ and $B \in \mathbb{R}^{n \times m}$, and let $b = Bv$ with $v \in \mathbb{R}^m$ and $b \ne 0$. Then there is a matrix $F \in \mathbb{R}^{m \times n}$ such that the pair $(A + BF, b)$ with one input is controllable.
:::

The statement is **Heymann's lemma**. It reduces the case of several inputs to the case of one input.

::: proof
We build vectors $x_1, x_2, \dots$ step by step. Put $x_1 = b$. When $x_1, \dots, x_k$ are linearly independent, let $X_k$ be their span. If there is a $u_k \in \mathbb{R}^m$ with $A x_k + B u_k \notin X_k$, choose one such $u_k$ and put $x_{k+1} = A x_k + B u_k$. Then $x_1, \dots, x_{k+1}$ are again independent. Since there are at most $n$ independent vectors, the construction stops at some $k \le n$, where $A x_k + B u \in X_k$ for every $u \in \mathbb{R}^m$.

We show that $X_k = \mathbb{R}^n$. With $u = 0$ we get $A x_k \in X_k$. Then $Bu = (A x_k + Bu) - A x_k \in X_k$ for every $u$, so $\operatorname{im} B \subseteq X_k$. For $j < k$ we have $A x_j = x_{j+1} - B u_j \in X_k$. So $A X_k \subseteq X_k$. An $A$-invariant subspace that contains $\operatorname{im} B$ contains each column of $A^i B$, and so it contains the image of $\mathcal{C}(A, B)$. By @thm:ctrb-kalman this image is $\mathbb{R}^n$. So $X_k = \mathbb{R}^n$, $k = n$, and $x_1, \dots, x_n$ is a basis.

A linear map is fixed by its values on a basis. Let $F$ be the matrix with $F x_j = u_j$ for $j = 1, \dots, n - 1$ and $F x_n = 0$; any value of $F x_n$ would do. Then $(A + BF) x_j = A x_j + B u_j = x_{j+1}$ for $j < n$. So $(A + BF)^{j-1} b = x_j$ for $j = 1, \dots, n$, and $\mathcal{C}(A + BF, b) = [x_1, \dots, x_n]$ has rank $n$. By @thm:ctrb-kalman the pair $(A + BF, b)$ is controllable.
:::

::: example ex:stbz-heymann (Two integrators)
Let $A = 0$ and $B = I$ in $\mathbb{R}^{2 \times 2}$, and $b = e_1$. Then $x_1 = e_1$ and $A x_1 + B u = u$, so $u_1 = e_2$ gives $x_2 = e_2$. The map $F$ has $F e_1 = e_2$ and $F e_2 = 0$:
$$ F = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} , \qquad A + BF = F , \qquad \mathcal{C}(F, e_1) = I . $$
Now place the roots $-1$ and $-2$ for the pair $(F, e_1)$, so $p(s) = s^2 + 3s + 2$. Here $p(F) = F^2 + 3F + 2I$ has the rows $(2, 0)$ and $(3, 2)$, and @eq:stbz-ackermann gives $k = -(0, 1) \, p(F) = (-3, -2)$. With $K = F + e_1 k$,
$$ K = \begin{bmatrix} -3 & -2 \\ 1 & 0 \end{bmatrix} , \qquad \det(sI - A - BK) = s^2 + 3s + 2 . $$
The law is $u_1 = -3 x_1 - 2 x_2$ and $u_2 = x_1$. The diagonal gain $\operatorname{diag}(-1, -2)$ gives the same polynomial, so with two inputs the gain is not unique.
:::

## Pole placement

::: theorem thm:stbz-pole-placement (Pole placement) {lean="none: no Lean tie is planned"}
Let $A \in \mathbb{R}^{n \times n}$ with $n \ge 1$ and $B \in \mathbb{R}^{n \times m}$. The following are equivalent.

1. For every real monic polynomial $p$ of degree $n$ there is a $K \in \mathbb{R}^{m \times n}$ with $\det(sI - A - BK) = p(s)$.
2. The pair $(A, B)$ is controllable.
:::

The plan of the proof has four steps.

1. If $(A, B)$ is not controllable, the decomposition of @thm:ctrb-decomposition keeps a block $A_{22}$ that no gain changes.
2. So $\chi_{A_{22}}$ divides every $\chi_{A + BK}$, and a polynomial with roots away from those of $A_{22}$ is out of reach.
3. If $(A, B)$ is controllable, @lem:stbz-heymann gives one input $b$ and a gain $F$ with $(A + BF, b)$ controllable.
4. @thm:stbz-ackermann places the roots for $(A + BF, b)$, and the two gains add up.

::: proof
From 1 to 2. Suppose that $(A, B)$ is not controllable. By @thm:ctrb-decomposition there are an $r < n$ and an invertible $S$ with
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix} , \qquad S^{-1} B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix} , $$
where $A_{11}$ is $r \times r$ and $A_{22}$ has the size $n - r \ge 1$. This includes $B = 0$, where $r = 0$ and $A_{22} = A$. For a gain $K$ write $KS = [K_1, K_2]$, with $K_1$ of $r$ columns. Then
$$ S^{-1} (A + BK) S = \begin{bmatrix} A_{11} + B_1 K_1 & A_{12} + B_1 K_2 \\ 0 & A_{22} \end{bmatrix} . $$
The determinant of a block triangular matrix is the product of the determinants of its diagonal blocks, so $\chi_{A + BK} = \chi_{A_{11} + B_1 K_1} \, \chi_{A_{22}}$. So $\chi_{A_{22}}$ divides $\chi_{A + BK}$ for every $K$. Let $\mu \in \mathbb{C}$ be a root of $\chi_{A_{22}}$, and let $c = |\mu| + 1$. Then $c$ is real and $c \ne \mu$, so the real monic polynomial $p(s) = (s - c)^n$ has $p(\mu) \ne 0$. So $\chi_{A_{22}}$ does not divide $p$, and no $K$ gives $\chi_{A + BK} = p$. This contradicts 1.

From 2 to 1. Let $(A, B)$ be controllable. Then $B \ne 0$, because $\mathcal{C}(A, 0) = 0$ has rank $0 < n$. Choose a column $b = B e_i \ne 0$ of $B$. By @lem:stbz-heymann there is an $F$ with $(A + BF, b)$ controllable. Let $p$ be a real monic polynomial of degree $n$. By @thm:stbz-ackermann there is a row $k$ with $\det(sI - (A + BF) - bk) = p(s)$. Put $K = F + e_i k$. Then $A + BK = (A + BF) + B e_i k = (A + BF) + bk$, so $\det(sI - A - BK) = p(s)$.
:::

The first part of the proof says more. The roots of $\chi_{A_{22}}$ are the same for every gain: a law $u = Kx$ moves only the roots of the controllable part. The first sentence of @thm:ctrb-hautus says that these fixed roots are the $\lambda$ with $\operatorname{rank} [\lambda I - A, B] < n$.

## When a hypothesis is missing

The choice of $F$ in @lem:stbz-heymann is needed. Let $A = I$ and $B = I$ in $\mathbb{R}^{2 \times 2}$. The pair $(A, B)$ is controllable, but for each $b \ne 0$ the pair $(A, b)$ is not: $\mathcal{C}(I, b) = [b, b]$ has rank $1$. So $F = 0$ never works here, and a gain $F$ that mixes the two states is necessary.

Controllability is needed in the theorem. Let $A = I$ in $\mathbb{R}^{2 \times 2}$ and $b = e_1$. For $K = (k_1, k_2)$ the matrix $A + bK$ has the second row $(0, 1)$, so
$$ \det(sI - A - bK) = (s - 1 - k_1)(s - 1) . $$
Every closed loop keeps the root $1$, and no gain makes the system stable.

## The price of fast roots

The theorem lets us put the roots as far to the left as we like. The gains pay for this. For the broom on the cart with the root $-a$ four times, @eq:stbz-cart-poly gives $k_1 = a^4 / \lambda^2$, and the other gains grow too:

| $a$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $1$ | $0.102$ | $0.408$ | $15.912$ | $4.408$ |
| $2$ | $1.631$ | $3.262$ | $35.441$ | $11.262$ |
| $3$ | $8.257$ | $11.009$ | $72.067$ | $23.009$ |
| $4$ | $26.096$ | $26.096$ | $131.906$ | $42.096$ |
| $5$ | $63.710$ | $50.968$ | $223.520$ | $70.968$ |

From $\theta(0) = 0.1$ rad at rest the first control is $u(0) = 0.1 \, k_3$, so the cart must accelerate at $22.35$ m/s² at once for $a = 5$. A real motor has a limit, and a large gain also feeds more noise of the sensors into the motor. Section 6.5 returns to this price, where a cost and not a list of roots chooses the gain.

::: check chk:stbz-pole-placement
1. Let $A = I$ and $B = I$ in $\mathbb{R}^{2 \times 2}$ and $b = e_1$. Find an $F$ with $(A + BF, e_1)$ controllable.
2. Let $A = \operatorname{diag}(1, -1)$ and $b = e_1$. Which real monic polynomials of degree $2$ are of the form $\det(sI - A - bK)$?
3. Why must $p$ in @thm:stbz-pole-placement have real coefficients?
:::
