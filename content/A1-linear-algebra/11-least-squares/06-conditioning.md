---
title: Conditioning
---

Measured data carry errors, so the vector $\mathbf{b}$ that you use is not the true one. If $\mathbf{b}$ changes a little, how much can the least squares solution $\hat{\mathbf{x}}$ change? Take the columns $(1, 0, 0)$ and $(0, \varepsilon, 0)$ with a small $\varepsilon > 0$. The least squares solution for $\mathbf{b} = (b_1, b_2, b_3)$ is $\hat{\mathbf{x}} = (b_1, b_2/\varepsilon)$. A change of $b_2$ by $10^{-6}$ changes $\hat x_2$ by $10^{-6}/\varepsilon$, which is $1$ when $\varepsilon = 10^{-6}$. The second column is short, and the solution must be large to reach $\mathbf{b}$ with it. This section measures the effect for any $A$.

## How far $A$ stretches

For an $m \times n$ matrix $A$ and a nonzero $\mathbf{x}$ of $\mathbb{R}^n$, the ratio $\lVert A\mathbf{x} \rVert / \lVert \mathbf{x} \rVert$ says how much $A$ stretches $\mathbf{x}$. Write $\sigma_{\max}$ and $\sigma_{\min}$ for its largest and its least value over all nonzero $\mathbf{x}$. These values exist, and Chapter 13 computes them as the largest and the least singular values of $A$. If the columns are independent, $A\mathbf{x} \neq \mathbf{0}$ for $\mathbf{x} \neq \mathbf{0}$, and $\sigma_{\min} > 0$. The ratio
$$ \kappa(A) = \frac{\sigma_{\max}}{\sigma_{\min}} \ge 1 $$
is the [condition number]{.idx} of $A$. Chapter 13 defines it with the singular values, and the two definitions agree. For the example above, $\lVert A\mathbf{x} \rVert^2 = x_1^2 + \varepsilon^2 x_2^2$, so $\sigma_{\max} = 1$, $\sigma_{\min} = \varepsilon$ and $\kappa(A) = 1/\varepsilon$ when $\varepsilon < 1$.

::: proposition prop:lsq-sensitivity (Sensitivity to the data)
Let $A$ be an $m \times n$ matrix with independent columns, and let $\mathbf{b}$ have a nonzero projection $\mathbf{p}$ on $C(A)$. If $\mathbf{b}$ changes to $\mathbf{b} + \delta\mathbf{b}$, the least squares solution changes from $\hat{\mathbf{x}}$ to $\hat{\mathbf{x}} + \delta\hat{\mathbf{x}}$ with
$$ \frac{\lVert \delta\hat{\mathbf{x}} \rVert}{\lVert \hat{\mathbf{x}} \rVert} \le \kappa(A)\,\frac{\lVert \delta\mathbf{b} \rVert}{\lVert \mathbf{p} \rVert} . $$ {#eq:lsq-sensitivity}
:::

::: proof
By @thm:least-squares-unique the solution is $(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$, a linear function of $\mathbf{b}$, so $\delta\hat{\mathbf{x}}$ is the least squares solution for $\delta\mathbf{b}$, and $A\,\delta\hat{\mathbf{x}}$ is the projection of $\delta\mathbf{b}$ on $C(A)$. A projection is not longer than the vector, since $\lVert \delta\mathbf{b} \rVert^2$ is the sum of the squared lengths of the projection and of the orthogonal rest. So
$$ \sigma_{\min}\lVert \delta\hat{\mathbf{x}} \rVert \le \lVert A\,\delta\hat{\mathbf{x}} \rVert \le \lVert \delta\mathbf{b} \rVert, \qquad \lVert \mathbf{p} \rVert = \lVert A\hat{\mathbf{x}} \rVert \le \sigma_{\max}\lVert \hat{\mathbf{x}} \rVert . $$
The second inequality shows $\hat{\mathbf{x}} \neq \mathbf{0}$. Divide the first by $\sigma_{\min}$ and the second by $\sigma_{\max}$, and divide the results.
:::

::: lean prop:lsq-sensitivity
:::

The bound has two parts. The factor $\kappa(A)$ belongs to the matrix: it is large when the columns are close to dependent, so that a long $\mathbf{x}$ gives a short $A\mathbf{x}$. The ratio $\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$ belongs to the data. If $\mathbf{b}$ makes the angle $\theta$ with $C(A)$, then $\lVert \mathbf{p} \rVert = \lVert \mathbf{b} \rVert \cos\theta$, so a bad fit with a large residual makes the bound worse. In the example above the bound is attained: $\hat{\mathbf{x}} = (1, 0)$ for $\mathbf{b} = (1, 0, 0)$, and $\delta\mathbf{b} = (0, \delta, 0)$ gives $\lVert \delta\hat{\mathbf{x}} \rVert = \delta/\varepsilon = \kappa(A)\,\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$.

Errors in $A$ matter too. The bound for a change of $A$ has a term $\kappa(A)$ and a term of the size $\kappa(A)^2\tan\theta$ [@trefethenbau1997, Lecture 18]. When the residual is small, $\tan\theta$ is small, and the first term rules.

## Why the normal equations lose digits

A computer works with about 16 decimal digits. A good method, such as Householder QR, computes the exact solution of a problem whose data differ from yours in the last digits [@higham2002, Chapter 20]. By @eq:lsq-sensitivity, a relative change of about $10^{-16}$ in the data can move the solution by $\kappa(A) \cdot 10^{-16}$, when the residual is small. So QR loses about $\log_{10}\kappa(A)$ digits.

The normal equations solve a system with the matrix $A^{\mathsf T}A$, and the round-off in forming and solving it acts like a change in $A^{\mathsf T}A$. Its condition number is the square:
$$ \kappa(A^{\mathsf T}A) = \kappa(A)^2 . $$
Chapter 13 proves this with the singular value decomposition. So the normal equations lose about $2\log_{10}\kappa(A)$ digits, twice as many as QR.

::: example ex:lsq-condition-lauchli (The matrix of Läuchli)
For the matrix $A$ of @sec:least-squares-qr with the columns $(1, \varepsilon, 0)$ and $(1, 0, \varepsilon)$,
$$ \lVert A\mathbf{x} \rVert^2 = (x_1 + x_2)^2 + \varepsilon^2(x_1^2 + x_2^2) . $$
For a unit vector $\mathbf{x}$, the first term runs from $0$ at $\mathbf{x} = (1, -1)/\sqrt2$ to $2$ at $\mathbf{x} = (1, 1)/\sqrt2$, since $(x_1 + x_2)^2 \le 2(x_1^2 + x_2^2)$. So $\sigma_{\min} = \varepsilon$, $\sigma_{\max} = \sqrt{2 + \varepsilon^2}$ and $\kappa(A) \approx 1.4/\varepsilon$, which is $1.4 \cdot 10^8$ for $\varepsilon = 10^{-8}$. The matrix $A^{\mathsf T}A$ maps $(1, 1)$ to $(2 + \varepsilon^2)(1, 1)$ and $(1, -1)$ to $\varepsilon^2(1, -1)$, so it stretches these orthogonal directions by $2 + \varepsilon^2$ and by $\varepsilon^2$. Its condition number is about $2/\varepsilon^2 = 2 \cdot 10^{16}$, more than the $10^{16}$ that 16 digits can hold, and that is why the computed $A^{\mathsf T}A$ was singular.
:::

@fig:normal-vs-qr shows the rule at work. It fits polynomials of degrees 1 to 13 to 21 points on $[0, 1]$ with exact data, so that the residual is 0. As the degree grows, the columns $1, t, \dots, t^d$ come closer to dependent, and $\kappa(A)$ grows from about 4 to about $10^{10}$. The error of QR grows like $\kappa(A) \cdot 10^{-16}$ and stays below $10^{-7}$. The error of the normal equations grows about twice as fast on the log scale, and near $\kappa(A) = 10^9$ the computed solution has no correct digit.

::: figure fig:normal-vs-qr {fig=a1-normal-vs-qr width=0.75}
The relative error of the least squares solution against the condition number $\kappa(A)$, for polynomial fits of degree 1 to 13 to 21 points with exact data. QR stays below $10^{-7}$. The normal equations lose about twice as many digits and fail near $\kappa(A) = 10^9$.
:::

::: pitfall pit:lsq-small-residual
A small residual does not mean an accurate $\hat{\mathbf{x}}$. When $\kappa(A)$ is large, there is a long vector $\mathbf{y}$ with a short $A\mathbf{y}$, and $\hat{\mathbf{x}} + \mathbf{y}$ has almost the same residual as $\hat{\mathbf{x}}$. So many vectors far apart from one another fit the data almost equally well, and the data cannot choose among them. A better method does not help. Change the model, for example with orthogonal columns as in @sec:approximation, or collect data that separate the columns.
:::

::: pitfall pit:lsq-units
The condition number depends on the units. If one column of $A$ holds lengths in kilometers and another in millimeters, $\kappa(A)$ can be large only because of the scales. Dividing each column by its length changes $\hat{\mathbf{x}}$ only by the same factors and often reduces $\kappa(A)$ much.
:::

::: check chk:conditioning
1. Find $\kappa(A)$ for $A$ with the columns $(2, 0, 0)$ and $(0, 0.01, 0)$.
2. For which $\mathbf{b}$ is $\mathbf{p} = \mathbf{0}$, and what is $\hat{\mathbf{x}}$ then?
3. If $\kappa(A) = 10^6$, about how many correct digits can you expect from QR and from the normal equations in double precision, with a small residual?
:::
