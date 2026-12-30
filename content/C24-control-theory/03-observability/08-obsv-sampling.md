---
title: Sampling, and a nonlinear test
---

A digital station does not see the whole output $y(t)$. It reads the numbers $y(0), y(h), y(2h), \dots$ with a step $h > 0$. Take the oscillator $x_1' = x_2$, $x_2' = -x_1$ with $y = x_1$, so $y(t) = x^0_1 \cos t + x^0_2 \sin t$. With $h = \pi$ the start $(0, 1)$ gives $y(k\pi) = \sin k\pi = 0$ for all $k$, as the start $0$ does. The pair is observable, but its samples are not enough. @fig:obsv-sampling shows two such outputs. The second half of the section turns from samples to nonlinear systems and asks when the output on a short interval fixes the start.

::: figure fig:obsv-sampling
![The outputs $y = \cos t$ (thin curve) and $y = \cos t + 0.8 \sin t$ (thick curve) of the oscillator on $[0, 4\pi]$. Both curves pass through the same dots $(k\pi, (-1)^k)$, $k = 0, \dots, 4$, so the samples with the step $h = \pi$ cannot separate the two starts $(1, 0)$ and $(1, 0.8)$.](figs/C24/c24-obsv-sampling.svg){width=0.75}
:::

## Samples of a linear system

Let $u = 0$, so $y(kh) = C e^{Akh} x^0 = C A_d^k x^0$ with $A_d = e^{Ah}$, the matrix of the [[sampled-data-system|sampled system]]. The samples for $k = 0, \dots, n - 1$ are the blocks of $\mathcal{O}(C, A_d) x^0$, so they fix $x^0$ exactly when $(C, A_d)$ is observable. With a known control we subtract its response first, as in @eq:obsv-recover.

::: proposition prop:obsv-sampling (Sampling keeps observability) {lean="none: no Lean tie is planned"}
Let $A$ be a real $n \times n$ matrix, let $C$ be a real $p \times n$ matrix and let $h > 0$. Assume that for complex eigenvalues $\lambda$ and $\mu$ of $A$ the equation $e^{\lambda h} = e^{\mu h}$ holds only when $\lambda = \mu$. Then $N(C, e^{Ah}) = N(C, A)$. In particular, if $(C, A)$ is observable and $u = 0$, then the samples $y(kh)$ for $k = 0, \dots, n - 1$ determine the start.
:::

::: proof
Write $E = e^{Ah}$, $N = N(C, A)$ and $N' = N(C, E)$. By @thm:obsv-kalman for the pairs $(C, A)$ and $(C, E)$, $N$ and $N'$ are the largest subspaces of $\ker C$ that are invariant under $A$ and under $E$.

$N \subseteq N'$. For $z \in N$ each partial sum of $E z = \sum_k h^k A^k z / k!$ lies in $N$. A subspace of $\mathbb{R}^n$ is closed, so $E z \in N$. So $N$ is invariant under $E$ and lies in $\ker C$, hence $N \subseteq N'$.

$N' \subseteq N$. We work in $\mathbb{C}^n$. Let $\lambda_1, \dots, \lambda_s$ be the distinct eigenvalues of $A$, and let $G_j$ be the set of $v$ with $(A - \lambda_j)^n v = 0$. By @thm:jor-decomposition, $\mathbb{C}^n = G_1 \oplus \dots \oplus G_s$, and each $G_j$ is invariant under $A$. On $G_j$ we have $A = \lambda_j I + \nu_j$ with $\nu_j^n = 0$. The matrices $\lambda_j I$ and $\nu_j$ commute, so on $G_j$
$$ E = \mu_j (I + M_j) , \qquad \mu_j = e^{\lambda_j h} , \qquad M_j = e^{h \nu_j} - I = \sum_{k=1}^{n-1} \frac{h^k \nu_j^k}{k!} . $$

*Step 1: $\nu_j$ is a polynomial in $M_j$.* We show by downward induction on $k$ that each $\nu_j^k$ is a polynomial in $M_j$ on $G_j$. For $k \ge n$, $\nu_j^k = 0$. For $1 \le k < n$, expand $M_j^k$: it is $h^k \nu_j^k$ plus a combination of $\nu_j^l$ with $l > k$. These are polynomials in $M_j$ by induction, so $\nu_j^k$ is one as well.

*Step 2: the generalized eigenvectors of $E$.* On $G_k$ the matrix $E - \mu_j I$ is $(\mu_k - \mu_j) I + \mu_k M_k$. For $k \ne j$ the hypothesis gives $\mu_k \ne \mu_j$, and a nonzero multiple of $I$ plus a nilpotent matrix is invertible. For $k = j$ it is $\mu_j M_j$, which is nilpotent. Write $v = v_1 + \dots + v_s$ with $v_k \in G_k$. Then $(E - \mu_j)^n v = 0$ if and only if $v_k = 0$ for all $k \ne j$. So $G_j$ is the set of $v$ with $(E - \mu_j)^n v = 0$, and the $\mu_j$ are the eigenvalues of $E$.

*Step 3.* Let $V = N' + i N'$, a complex subspace that is invariant under $E$. If $V \ne \{0\}$, @thm:jor-decomposition for the restriction of $E$ to $V$ and Step 2 give $V = (V \cap G_1) \oplus \dots \oplus (V \cap G_s)$. Each $V \cap G_j$ is invariant under $M_j = \mu_j^{-1} E - I$, so under $\nu_j$ by Step 1, so under $A = \lambda_j I + \nu_j$. Hence $AV \subseteq V$. For $z \in N'$ the real vector $Az$ lies in $V \cap \mathbb{R}^n = N'$. So $N'$ is invariant under $A$ and lies in $\ker C$, and $N' \subseteq N$.

The last sentence. The samples are the blocks of $\mathcal{O}(C, E) x^0$, and $\ker \mathcal{O}(C, E) = N' = N = \{0\}$.
:::

The hypothesis allows $\lambda = \mu$, so a double eigenvalue does no harm. For the car of @ex:obsv-car, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has the double eigenvalue $0$, and $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Then $E = \begin{bmatrix} 1 & h \\ 0 & 1 \end{bmatrix}$, and $\mathcal{O}(C, E)$ has the rows $(1, 0)$ and $(1, h)$, with the determinant $h \ne 0$. Since $|e^{\lambda h}| = e^{h \operatorname{Re} \lambda}$, two eigenvalues can meet only if they have the same real part and their imaginary parts differ by a multiple of $2\pi / h$. For a complex pair $a \pm ib$ with $b > 0$ this happens exactly when $hb$ is a multiple of $\pi$.

::: example ex:obsv-sampled-oscillator (The oscillator with three steps)
For the oscillator of the opening, $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ has the eigenvalues $\pm i$, and $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Here
$$ E = \begin{bmatrix} \cos h & \sin h \\ -\sin h & \cos h \end{bmatrix} , \qquad \mathcal{O}(C, E) = \begin{bmatrix} 1 & 0 \\ \cos h & \sin h \end{bmatrix} , $$
with the determinant $\sin h$. For $h = 3$ the determinant is $\sin 3 \approx 0.1411$, and $x^0_1 = y(0)$, $x^0_2 = (y(3) - y(0) \cos 3) / \sin 3$. For $h = 3.3$ it is $\sin 3.3 \approx -0.1577$, so two samples fix the start, although more than half a period lies between them. For $h = \pi$ the determinant is $0$, and $(0, 1)$ is a start that the samples do not see. This agrees with the proposition: $e^{i\pi} = e^{-i\pi}$. Near $h = \pi$ the factor $1 / |\sin h|$ makes the recovery sensitive to errors in the samples.
:::

## A nonlinear test

Let $U \subseteq \mathbb{R}^n$ be open, and let $f \colon U \to \mathbb{R}^n$ and $g \colon U \to \mathbb{R}^p$ be of class $C^\infty$. We study $x' = f(x)$ with the output $y = g(x)$, and no control. We write $g$ for the output map, because $h$ is the step of the samples. For a $C^\infty$ function $\varphi \colon U \to \mathbb{R}$ put
$$ L_f \varphi = D\varphi \cdot f , $$ {#eq:obsv-lie-derivative}
and $L_f^0 \varphi = \varphi$, $L_f^{k+1} \varphi = L_f (L_f^k \varphi)$. For the linear case $f(x) = Ax$ and $g(x) = Cx$ the rows of the derivatives $D(L_f^k g)$ are the rows of $CA^k$.

::: theorem thm:obsv-nonlinear (A rank test for nonlinear systems) {lean="none: no Lean tie is planned"}
Let $x^0 \in U$. Assume that among the derivatives $D(L_f^k g_j)(x^0)$ for $k \ge 0$ and $j = 1, \dots, p$ there are $n$ linearly independent ones. Then $x^0$ has an open neighbourhood $U_0 \subseteq U$ with this property: let $a, b \in U_0$, let $\varepsilon > 0$, and let $x_a$, $x_b$ be solutions on $[0, \varepsilon]$ with $x_a(0) = a$ and $x_b(0) = b$. If $g(x_a(t)) = g(x_b(t))$ for all $t \in [0, \varepsilon]$, then $a = b$. The set $U_0$ does not depend on $\varepsilon$.
:::

::: proof
*Derivatives of the output.* Let $x$ be a solution on $[0, \varepsilon]$ and let $\varphi$ be of class $C^\infty$ on $U$. By the chain rule $t \mapsto \varphi(x(t))$ has the derivative $D\varphi(x(t)) \, x'(t) = (L_f \varphi)(x(t))$, one-sided at $t = 0$. This derivative is again continuous. By induction, the output $y_j = g_j(x)$ has the derivatives $y_j^{(k)}(t) = (L_f^k g_j)(x(t))$ for all $k$, so the right derivatives at $0$ are $y_j^{(k)}(0) = (L_f^k g_j)(a)$ for $x(0) = a$.

*The map.* Choose $n$ pairs $(k_i, j_i)$ for which the derivatives $D(L_f^{k_i} g_{j_i})(x^0)$ are linearly independent, and let $\Phi \colon U \to \mathbb{R}^n$ have the components $L_f^{k_i} g_{j_i}$. Then $\Phi$ is of class $C^\infty$, and $D\Phi(x^0)$ is invertible. By @thm:inverse-function there is an open set $U_0$ with $x^0 \in U_0 \subseteq U$ on which $\Phi$ is one to one.

*The conclusion.* Let the outputs agree on $[0, \varepsilon]$. Their difference is $0$ on $[0, \varepsilon]$, so all its right derivatives at $0$ are $0$. By the first step, $\Phi(a) = \Phi(b)$. Since $\Phi$ is one to one on $U_0$, $a = b$. The set $U_0$ came from $\Phi$ alone, so it does not depend on $\varepsilon$.
:::

For the linear case the hypothesis says that $\mathcal{O}(C, A)$ has the rank $n$, and then the conclusion holds with $U_0 = \mathbb{R}^n$ by @thm:obsv-kalman. The test is sufficient and not necessary: for $x' = 0$ and $y = x^3$ all derivatives vanish at $0$, and still different starts give different outputs (@exr:obsv-cube).

::: example ex:obsv-pendulum (The pendulum seen through its angle)
The pendulum $\theta'' = -\sin \theta$ has the state $x = (\theta, \theta')$, with $f(x) = (x_2, -\sin x_1)$ and the output $g(x) = x_1$. Then $L_f g = x_2$. The derivatives $Dg = (1, 0)$ and $D(L_f g) = (0, 1)$ are independent at every point, so every start has a neighbourhood $U_0$ as in the theorem. Here $\Phi(x) = x$, so $U_0 = \mathbb{R}^2$ works: the angle and its derivative at $t = 0$ are the state.
:::

::: example ex:obsv-pendulum-cosine (A symmetric output)
Take the same pendulum with the output $g(x) = \cos x_1$, and $x^0 = 0$. Here $f(-x) = -f(x)$, so if $x(t)$ is a solution, then so is $-x(t)$. The output $\cos$ is even, so the starts $a$ and $-a$ give the same output for all $t$. Each neighbourhood of $0$ contains such a pair with $a \ne -a$, so no $U_0$ exists. The hypothesis fails as it must: $g$ is even, $f$ is odd, so each $L_f^k g$ is even, and the derivative of an even function at $0$ is $0$.
:::

::: check chk:obsv-sampling
1. Sample the oscillator with $h = \pi / 2$. Do $y(0)$ and $y(\pi/2)$ fix the start? Give $x^0$.
2. For which $h > 0$ is the pair $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$, $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$ observable after sampling?
3. Does the test of @thm:obsv-nonlinear hold at $x^0 = 0$ for $x' = -x$ and $y = x + x^2$?
:::
