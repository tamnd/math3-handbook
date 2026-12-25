---
title: Solutions
---

## Check yourself

::: answer chk:itm-model
1. $n = 100^{2} = 10^{4}$ unknowns. Each of the $2 \cdot 100 \cdot 99 = 19{,}800$ pairs of neighbours gives two entries $-1/h^{2}$, so there are $10^{4} + 39{,}600 = 49{,}600$ nonzero entries, a little under $5n$.
2. With $h = \frac{1}{2}$, $A_1 = (8)$ and $A_2 = (16)$, matrices of order 1. Their eigenvalues are 8 and 16, which agree with $\frac{4}{h^{2}} \sin^{2} \frac{\pi}{4} = 8$ and twice this.
3. By about $10^{2} = 100$, since $\kappa_2 \approx 4/(\pi^{2} h^{2})$.
:::

::: answer chk:itm-splitting
1. $M = \tau^{-1} I$, $N = \tau^{-1} I - A$ and $G = I - \tau A$.
2. About $6 \ln 10 / (-\ln 0.9) \approx 13.8 / 0.105 \approx 131$ steps.
3. $G = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ has $\rho(G) = 0$ and $G^{2} = 0$. So $e_2 = G^{2} e_0 = 0$: the iteration ends after two steps for every start.
:::

::: answer chk:itm-jacobi-gs
1. Jacobi: $x_1 = (\frac{3}{2}, \frac{3}{2})$. Gauss-Seidel: $(x_1)_1 = \frac{3}{2}$ and then $(x_1)_2 = (3 - \frac{3}{2})/2 = \frac{3}{4}$. The solution is $(1, 1)$.
2. Each Jacobi update reads only the old vector, so all updates are independent. In Gauss-Seidel the update of a point needs the new value of its left neighbour, which needs the new value of its own left neighbour, and so on: the updates form a chain.
3. With $1 - \cos^{2} \pi h \approx \pi^{2} h^{2}$, eight digits need about $18.4 / (\pi^{2} h^{2}) = 18.4 \cdot 101^{2} / \pi^{2} \approx 19{,}000$ steps.
:::

::: answer chk:itm-sor
1. $\det G_\omega = (1 - 1.5)^{4} = 0.0625$. The product of the four eigenvalues has size $0.5^{4}$, so at least one has size at least $0.5$, and $\rho(G_\omega) \ge 0.5$.
2. $\sin(\pi/100) \approx 0.0314$, so $\omega_{\mathrm{opt}} \approx 1.939$ and $\rho \approx 0.939$. Eight digits take about $18.4 / 0.063 \approx 293$ steps.
3. Then $h \approx 10^{-4}$ and $n = 10^{8}$. SOR needs about $18.4 / (2\pi \cdot 10^{-4}) \approx 29{,}000$ steps of $8n$ flops each, about $2 \cdot 10^{13}$ flops. This is far more than a method whose steps do not grow with $m$, such as multigrid.
:::

::: answer chk:itm-descent
1. $f(x) = x_1^{2} + 2 x_2^{2} - 2 x_1 - 4 x_2$, $x^{*} = (1, 1)$ and $f(x^{*}) = -3$.
2. $r_{k + 1}^{\mathsf T} r_k = r_k^{\mathsf T} r_k - \alpha_k r_k^{\mathsf T} A r_k = 0$ by the choice of $\alpha_k$.
3. The factor per step is about $1 - 2/\kappa = 1 - 2 \cdot 10^{-4}$, so about $6 \ln 10 / (2 \cdot 10^{-4}) \approx 69{,}000$ steps.
:::

::: answer chk:itm-cg
1. There are three distinct eigenvalues, 1, 2 and 5, so at most three steps.
2. $\frac{10}{2} \ln(2 \cdot 10^{6}) \approx 5 \cdot 14.5 \approx 73$ steps.
3. The bound needs about $\frac{1}{2} 10^{6} \ln(2/\varepsilon)$ steps, but @cor:itm-cg-distinct gives the answer in three. The bound sees only the ends of the spectrum.
:::

::: answer chk:itm-preconditioning
1. Then $M^{-1} A = I$ has one eigenvalue, so one step is enough. But that step computes $z_0 = A^{-1} b$, which is the original problem.
2. $D^{-1} A = I$, so $\hat{\kappa} = 1$ and one step is enough.
3. About 51 vectors of length $10^{6}$, so $51 \cdot 8 \cdot 10^{6}$ bytes, about 400 megabytes, against 8 megabytes for one vector.
:::

## Exercises

::: solution exr:itm-jacobi-gs-steps
1. $4 - 2 = 2$, $-1 + 8 - 3 = 4$ and $-2 + 12 = 10$.
2. Jacobi: $x_1 = (0.5, 1, 2.5)$ and $x_2 = (0.75, 1.75, 2.75)$, with the error $0.25$. Gauss-Seidel: $x_1 = (0.5, 1.125, 2.78125)$ and $x_2 = (0.78125, 1.890625, 2.97265625)$, with the error $0.21875$, in the first entry.
3. $G_J = \frac{1}{4} \operatorname{tridiag}(1, 0, 1)$ has the eigenvalues $\frac{1}{2} \cos \frac{k\pi}{4}$, so $\rho(G_J) = \sqrt{2}/4 \approx 0.354$. The matrix is tridiagonal, so it is consistently ordered, and $\rho(G_{GS}) = \rho(G_J)^{2} = \frac{1}{8}$.
:::

::: solution exr:itm-laplacian-n3
1. $A_1 = 16 \operatorname{tridiag}(-1, 2, -1)$. Its eigenvalues are $64 \sin^{2}(\pi/8) \approx 9.37$, $64 \sin^{2}(\pi/4) = 32$ and $64 \sin^{2}(3\pi/8) \approx 54.6$.
2. With $v = (\frac{\sqrt{2}}{2}, 1, \frac{\sqrt{2}}{2})$: the first row gives $32 \cdot \frac{\sqrt{2}}{2} - 16 = 16\sqrt{2} - 16 \approx 6.63$, and the second gives $-16\sqrt{2} + 32 \approx 9.37$. Both are $9.37$ times the entry of $v$, and the third row is the first one again.
3. $\kappa_2 = 54.6 / 9.37 \approx 5.83$, which is $\cot^{2}(\pi/8) = (1 + \sqrt{2})^{2} \approx 5.828$. The estimate $4/(\pi^{2} h^{2}) = 64/\pi^{2} \approx 6.5$ is 11 percent too large at this coarse $h$.
:::

::: solution exr:itm-cg-step
1. $r_0 = p_0 = (1, 1)$ and $\alpha_0 = 2/7$, so $x_1 = (\frac{2}{7}, \frac{2}{7})$ and $r_1 = (1, 1) - \frac{2}{7}(4, 3) = (-\frac{1}{7}, \frac{1}{7})$. Then $\beta_0 = \frac{2/49}{2} = \frac{1}{49}$ and $p_1 = (-\frac{6}{49}, \frac{8}{49})$. Now $A p_1 = (-\frac{10}{49}, \frac{10}{49})$, $p_1^{\mathsf T} A p_1 = \frac{140}{2401}$, and $\alpha_1 = \frac{2/49}{140/2401} = \frac{7}{10}$. So $x_2 = (\frac{2}{7} - \frac{6}{70}, \frac{2}{7} + \frac{8}{70}) = (\frac{1}{5}, \frac{2}{5})$.
2. $3 \cdot \frac{1}{5} + \frac{2}{5} = 1$ and $\frac{1}{5} + 2 \cdot \frac{2}{5} = 1$. The matrix has two distinct eigenvalues, so two steps are enough.
3. $r_1^{\mathsf T} r_0 = -\frac{1}{7} + \frac{1}{7} = 0$ and $p_1^{\mathsf T} A p_0 = -\frac{24}{49} + \frac{24}{49} = 0$.
:::

::: hint exr:itm-jacobi-spd-diverges
$A = (1 - a) I + a J$, where $J$ is the matrix of ones, whose eigenvalues are 3, 0 and 0.
:::

::: solution exr:itm-jacobi-spd-diverges
1. The eigenvalues are $1 + 2a$, with the eigenvector $(1, 1, 1)$, and $1 - a$ twice. All are positive exactly when $-\frac{1}{2} < a < 1$.
2. $G_J = I - A$ has the eigenvalues $-2a$, $a$ and $a$, so $\rho(G_J) = 2\lvert a \rvert$. For $\frac{1}{2} \le a < 1$, $\rho(G_J) \ge 1$, and by @thm:itm-splitting-converges some start gives an error that does not tend to 0. For $e_0 = (1, 1, 1)$ the error is $(-2a)^{k} e_0$.
3. Gauss-Seidel converges for every $a$ in $(-\frac{1}{2}, 1)$.
:::

::: solution exr:itm-gs-1d
1. $(D - L)^{-1} = \begin{pmatrix} \frac{1}{2} & 0 & 0 \\ \frac{1}{4} & \frac{1}{2} & 0 \\ \frac{1}{8} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}$ and $G_{GS} = \begin{pmatrix} 0 & \frac{1}{2} & 0 \\ 0 & \frac{1}{4} & \frac{1}{2} \\ 0 & \frac{1}{8} & \frac{1}{4} \end{pmatrix}$.
2. Expanding along the first column, the eigenvalues are 0 and those of $\begin{pmatrix} \frac{1}{4} & \frac{1}{2} \\ \frac{1}{8} & \frac{1}{4} \end{pmatrix}$, whose trace is $\frac{1}{2}$ and determinant 0. So they are 0, 0 and $\frac{1}{2}$. The eigenvalues of $G_J$ are $\frac{\sqrt{2}}{2}$, 0 and $-\frac{\sqrt{2}}{2}$, and $(\pm\frac{\sqrt{2}}{2})^{2} = \frac{1}{2}$.
3. The relation concerns only nonzero $\lambda$, and $\mu = 0$ would give $\lambda = 0$. The eigenvalue 0 of $G_{GS}$ has algebraic multiplicity 2, by part 2. One zero comes from the first column, which is zero because the old value of $x_1$ is never used, and the other from the $2 \times 2$ block, whose determinant is 0. The rank of $G_{GS}$ is 2, so the eigenspace of 0 has only dimension 1.
:::

::: solution exr:itm-sor-two
1. $(D - 2L)^{-1} = \begin{pmatrix} \frac{1}{2} & 0 \\ \frac{1}{2} & \frac{1}{2} \end{pmatrix}$, and the product with $\begin{pmatrix} -2 & 2 \\ 0 & -2 \end{pmatrix}$ is $\begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}$.
2. The characteristic polynomial is $\lambda^{2} + \lambda + 1$, with the roots $e^{\pm 2\pi\mathrm{i}/3}$. They are distinct and satisfy $\lambda^{3} = 1$, so $G_2$ is diagonalizable with $G_2^{3} = I$.
3. The error repeats with period 3: $e_3 = e_0$. SOR neither converges nor diverges. Here $\rho(G_2) = 1 = \lvert \omega - 1 \rvert$, so Kahan's bound holds with equality.
:::

::: solution exr:itm-descent-identity
1. If $e_1 = e_0 - \alpha_0 A e_0 = 0$, then $A e_0 = \alpha_0^{-1} e_0$. Conversely, if $A e_0 = \lambda e_0$, then $r_0 = \lambda e_0$ and $\alpha_0 = \frac{\lambda^{2} e_0^{\mathsf T} e_0}{\lambda^{3} e_0^{\mathsf T} e_0} = \frac{1}{\lambda}$, so $e_1 = e_0 - e_0 = 0$.
2. For $A = cI$ every vector is an eigenvector. If $A$ is not a multiple of $I$, it has two eigenvectors $q_1, q_2$ for different eigenvalues, and $e_0 = q_1 + q_2$ is not an eigenvector.
3. Take $x_0 = (1, 1)$. If $e_k = (u, v)$ with $u, v \ne 0$, then $\alpha_k = \frac{u^{2} + 16 v^{2}}{u^{2} + 64 v^{2}}$ lies strictly between $\frac{1}{4}$ and 1, so $e_{k + 1} = ((1 - \alpha_k) u, (1 - 4\alpha_k) v)$ again has two nonzero entries. By induction $e_k \ne 0$ for all $k$.
:::

::: solution exr:itm-jacobi-digits
1. Jacobi: $13.8 / (1 - \cos(\pi/100)) \approx 28{,}000$ steps. Gauss-Seidel: about $14{,}000$. Optimal SOR: about $220$.
2. $\kappa \approx 4{,}052$, so $\frac{1}{2} \sqrt{4{,}052} \ln(2 \cdot 10^{6}) \approx 462$ steps. The observed count is about three times smaller.
3. With $n = 9{,}801$: Jacobi about $1.6 \cdot 10^{9}$ flops, Gauss-Seidel $8 \cdot 10^{8}$, SOR $1.7 \cdot 10^{7}$, and conjugate gradients $7 \cdot 10^{7}$ by the bound, or about $2.5 \cdot 10^{7}$ with the observed count. SOR is about 50 times cheaper than Gauss-Seidel, and conjugate gradients are about 30 times cheaper with the observed count.
:::

::: solution exr:itm-cg-monotone
1. $x_{k + 1}$ minimizes the A-norm error over $\mathcal{K}_{k + 1}$, which contains $x_k$. So $\lVert e_{k + 1} \rVert_A \le \lVert e_k \rVert_A$.
2. $r_0 = p_0 = (1, 0.1)$, $r_0^{\mathsf T} r_0 = 1.01$ and $p_0^{\mathsf T} A p_0 = 2$, so $\alpha_0 = 0.505$ and $r_1 = (0.495, -4.95)$. Then $\lVert r_1 \rVert_2 / \lVert r_0 \rVert_2 \approx 4.975 / 1.005 \approx 4.95$. With $e_0 = x^{*} = (1, 0.001)$ and $e_1 = (0.495, -0.0495)$, $\lVert e_0 \rVert_A^{2} = 1.0001$ and $\lVert e_1 \rVert_A^{2} = 0.49$, so the A-norm error falls by the factor $0.70$.
3. The residual can grow while the error falls. A test on the residual can make the method run longer than needed, and a residual that rises for a few steps is no sign of failure.
:::

::: hint exr:itm-gs-dominant
Let $\ell_i = \sum_{j < i} \lvert a_{ij} \rvert / \lvert a_{ii} \rvert$ and $u_i = \sum_{j > i} \lvert a_{ij} \rvert / \lvert a_{ii} \rvert$. Then $\ell_i + u_i \le \gamma$.
:::

::: solution exr:itm-gs-dominant
1. $(D - L) y = U x$ gives $y_i = -\frac{1}{a_{ii}} \bigl( \sum_{j < i} a_{ij} y_j + \sum_{j > i} a_{ij} x_j \bigr)$.
2. Suppose $\lvert y_j \rvert \le \gamma$ for $j < i$. Then $\lvert y_i \rvert \le \ell_i \gamma + u_i \le \ell_i + u_i \le \gamma$, since $\gamma < 1$. The case $i = 1$ has $\ell_1 = 0$ and is included.
3. So $\lVert G_{GS} x \rVert_\infty \le \gamma$ for every $x$ with $\lVert x \rVert_\infty = 1$, that is, $\lVert G_{GS} \rVert_\infty \le \gamma < 1$, and Gauss-Seidel converges by the argument of @thm:itm-jacobi-dominant.
:::

::: hint exr:itm-sor-2x2
$\det\bigl( \lambda (I - \omega L) - (1 - \omega) I - \omega U \bigr) = 0$ with $L = \begin{pmatrix} 0 & 0 \\ a & 0 \end{pmatrix}$ and $U = \begin{pmatrix} 0 & a \\ 0 & 0 \end{pmatrix}$.
:::

::: solution exr:itm-sor-2x2
1. The determinant is $\det \begin{pmatrix} \lambda + \omega - 1 & -\omega a \\ -\lambda\omega a & \lambda + \omega - 1 \end{pmatrix} = (\lambda + \omega - 1)^{2} - \lambda\omega^{2} a^{2}$.
2. This is Young's relation with $\mu = a$, the only nonnegative eigenvalue of $G_J$. As in @prop:itm-optimal-omega, $\omega_{\mathrm{opt}} = 2/(1 + \sqrt{1 - a^{2}})$ and $\rho = \omega_{\mathrm{opt}} - 1 = (1 - \sqrt{1 - a^{2}})/(1 + \sqrt{1 - a^{2}})$.
3. For $a = 0.99$: $\rho(G_J) = 0.99$, $\rho(G_{GS}) = 0.9801$, $\omega_{\mathrm{opt}} \approx 1.753$ and $\rho \approx 0.753$. Eight digits take about 1,833, 916 and 65 steps.
:::

::: hint exr:itm-cg-cluster
Use the polynomial of the text, and bound each of its two factors on $[a, b]$ and at the outliers.
:::

::: solution exr:itm-cg-cluster
1. The polynomial $p$ of the text lies in $\mathcal{P}_k$ and vanishes at every $\mu_j$. On $[a, b]$ the product has size at most 1, and by the proof of @thm:itm-cg-chebyshev with $b/a$ in place of $\kappa$ the Chebyshev factor has size at most $2 q^{k - r}$, $q = (\sqrt{b/a} - 1)/(\sqrt{b/a} + 1)$. Then use @eq:itm-cg-minmax.
2. $b/a = 1.2$ and $r = 10$ give $q \approx 0.0455$. The bound reaches $10^{-8}$ when $k - 10 \ge \ln(2 \cdot 10^{8}) / \ln(1/q) \approx 6.2$, so at $k = 17$. The computed error in @fig:itm-clusters reaches $10^{-8}$ at about the same step.
3. For $\mu < a$, the factor $\lvert 1 - t/\mu \rvert$ is as large as $b/\mu - 1$ on $[a, b]$, which is huge for $\mu$ near 0. Small outliers cost much more than large ones.
:::

::: hint exr:itm-laplacian-kronecker
In the row by row order, $I \otimes A_1$ acts inside each grid row, and $A_1 \otimes I$ couples equal positions in neighbouring rows.
:::

::: solution exr:itm-laplacian-kronecker
1. $I \otimes A_1$ is block diagonal with the blocks $A_1$: it gives the differences along each grid row. $A_1 \otimes I$ has the blocks $(A_1)_{ii'} I$: it gives $h^{-2}(2u_{ij} - u_{i - 1, j} - u_{i + 1, j})$. The sum is @eq:itm-five-point.
2. Block $i$ of $(B \otimes C)(v \otimes w)$ is $\sum_j b_{ij} C (v_j w) = (Bv)_i \, Cw$. So $A_2 (v_l \otimes v_k) = v_l \otimes \lambda_k v_k + \lambda_l v_l \otimes v_k = (\lambda_k + \lambda_l)(v_l \otimes v_k)$, and $v_l \otimes v_k$ has the entry $\sin(il\pi h) \sin(jk\pi h)$ at the point $(i, j)$.
3. $A_3 = I \otimes I \otimes A_1 + I \otimes A_1 \otimes I + A_1 \otimes I \otimes I$, of order $m^{3}$. Its eigenvalues are $\lambda_k + \lambda_l + \lambda_p$, and $\kappa_2 = 3\lambda_m / 3\lambda_1 = \cot^{2}(\pi h/2)$, the same as in one and two dimensions.
:::

::: solution exr:itm-counts
1. One run gave these steps for $m = 16, 32, 64$, with the prediction in brackets. Jacobi: 1,064, 4,020 and 15,599 (1,073, 4,059 and 15,765). Gauss-Seidel: 533, 2,011 and 7,801 (536, 2,029 and 7,882). SOR: 64, 124 and 248 (50, 97 and 190). Conjugate gradients: 28, 59 and 119 (bound 103, 200 and 395). SOR is slower than predicted because of its Jordan block (@pit:itm-sor-count), and conjugate gradients beat the bound by a factor of three or four.
2. For $m = 32$: 219 steps with $\omega_{\mathrm{opt}} - 0.05$ and 160 with $\omega_{\mathrm{opt}} + 0.05$, against 124. For $m = 64$: 545 and 500 against 248. A value that is too small costs more, because the curve of @fig:itm-sor-omega is steeper on the left.
3. Between $m = 32$ and $m = 64$: Jacobi and Gauss-Seidel $\alpha \approx 1.96$, SOR $\alpha \approx 1.0$, and conjugate gradients $\alpha \approx 1.01$.
:::
