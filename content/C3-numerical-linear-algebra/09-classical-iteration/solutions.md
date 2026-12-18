---
title: Solutions
---

## Check yourself

::: answer chk:cit-opening
1. Here $h = 1/4$, so the largest eigenvalue is $\cos(\pi/4) = 0.7071$ and the smallest is $-0.7071$.
2. $\rho_J = \cos(\pi/64)$, and $6 \ln 10 / (-\ln \cos(\pi/64)) \approx 11{,}463$ steps, about 4 times the 2,863 of $m = 31$.
3. $\rho(G_{GS}) = \rho(G_J)^{2}$, so $-\ln \rho$ is twice as large.
:::

::: answer chk:cit-m-matrices
1. Yes. It is a Z-matrix, $s = 3$, $B = \begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ and $\rho(B) = \sqrt{2} < 3$.
2. $a_{ii} = s - b_{ii}$, and $b_{ii} \le \rho(B) < s$ by @lem:cit-nonnegative, since $B \ge b_{ii} E_{ii}$, where $E_{ii}$ is the matrix with 1 at $(i, i)$ and 0 elsewhere.
3. No. The identity is an M-matrix, and its inverse has zeros. The inverse is positive when $B$ is irreducible.
:::

::: answer chk:cit-regular
1. $A^{-1} N = \frac{1}{3} \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, so $\tau = 1$ and $\tau/(1 + \tau) = 1/2 = \rho(G_J)$.
2. $G = 0$, $\tau = 0$ and $\rho(G) = 0$: one step gives the solution.
3. A positive entry off the diagonal of $A$ is a negative entry of $L$ or $U$, so $L, U \ge 0$ fails.
:::

::: answer chk:cit-young
1. $\sqrt{1 - 0.36} = 0.8$, so $\omega_{\mathrm{opt}} = 2/1.8 = 1.111$ and $\rho = 0.111$.
2. Property A depends only on the graph, so it has property A. A random order is in general not consistently ordered, and then @thm:cit-young need not hold.
3. $1.9 > \omega_{\mathrm{opt}} = 1.446$, so $\rho(G_{1.9}) = 0.9$.
:::

::: answer chk:cit-chebyshev
1. $\alpha = 2/12 = 1/6$, $\kappa = 5$ and the rate is $4/6 = 2/3$.
2. $\sigma = 3/2$ and the rate is $1/(\sigma + \sqrt{\sigma^{2} - 1}) = (\sqrt{5} - 1)/(\sqrt{5} + 1) = 0.382$.
3. The Chebyshev polynomials satisfy a three-term recurrence, and $p_k$ is not a power of one polynomial.
:::

::: answer chk:cit-ssor
1. For $\omega = 1$.
2. $M = (D - \omega L) D^{-1} (D - \omega U) / (\omega(2 - \omega))$ is symmetric when $U = L^{\mathsf T}$.
3. The smooth part, along the eigenvectors with small $k$ and $l$.
:::

## Exercises

::: solution exr:cit-omega-08
1. $\rho(G_{GS}) = 0.64$. $\sqrt{1 - 0.64} = 0.6$, so $\omega_{\mathrm{opt}} = 2/1.6 = 1.25$ and $\rho = 0.25$.
2. $6 \ln 10 / (-\ln \rho)$ gives 62, 31 and 10 steps. The Jordan block at $\omega_{\mathrm{opt}}$ adds a few steps to SOR.
:::

::: solution exr:cit-m-2x2
1. $A = 2I - B$ with $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $\rho(B) = 1 < 2$. $A^{-1} = \frac{1}{3} \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} \ge 0$. With $x = (1, 1)^{\mathsf T}$, $Ax = (1, 1)^{\mathsf T} > 0$.
2. Here $\rho(B) = a$, so it is an M-matrix exactly for $0 \le a < 2$. For $a = 2$ it is singular.
:::

::: solution exr:cit-richardson-19
1. $\alpha = 2/10 = 0.2$ and $\rho = 8/10 = 0.8$, so $6 \ln 10 / (-\ln 0.8) \approx 62$ steps.
2. $1 - 0.25 \cdot 9 = -1.25$, so $\rho = 1.25$. The component along the eigenvector of 9 grows by the factor 1.25 per step, and the iteration diverges.
:::

::: solution exr:cit-line-numbers
With $c = \cos(\pi/16)$:

| Method | $\rho$ | value | steps |
| --- | --- | --- | --- |
| Jacobi | $c$ | 0.98079 | 713 |
| Gauss-Seidel | $c^{2}$ | 0.96194 | 357 |
| line Jacobi | $c/(2 - c)$ | 0.96230 | 360 |
| line Gauss-Seidel | $(c/(2 - c))^{2}$ | 0.92601 | 180 |
:::

::: solution exr:cit-gs-square-2x2
1. $G_J = \begin{pmatrix} 0 & -a \\ -b & 0 \end{pmatrix}$ has the eigenvalues $\pm \sqrt{ab}$, so $\rho(G_J) = \sqrt{\lvert ab \rvert}$. $(D - L)^{-1} = \begin{pmatrix} 1 & 0 \\ -b & 1 \end{pmatrix}$ and $G_{GS} = \begin{pmatrix} 0 & -a \\ 0 & ab \end{pmatrix}$, so $\rho(G_{GS}) = \lvert ab \rvert$.
2. Let $u$ and $l$ be the entries off the diagonal of $D^{-1} U$ and $D^{-1} L$. Then $J(\alpha) = \begin{pmatrix} 0 & \alpha^{-1} u \\ \alpha l & 0 \end{pmatrix}$ has the characteristic polynomial $\lambda^{2} - ul$, which does not depend on $\alpha$.
:::

::: solution exr:cit-tridiagonal
$(S G_J S^{-1})_{ij} = \alpha^{i - j} (G_J)_{ij}$. The only entries off the diagonal are at $j = i - 1$, multiplied by $\alpha$, and at $j = i + 1$, multiplied by $\alpha^{-1}$. That is $J(\alpha)$. In the block case take $S = \operatorname{diag}(I, \alpha I, \alpha^{2} I, \dots)$.
:::

::: solution exr:cit-property-a
1. Put $(i, j, k)$ in $S_1$ when $i + j + k$ is even. A neighbour changes one coordinate by 1, so it changes the parity.
2. The points $(i, j)$, $(i + 1, j)$ and $(i + 1, j + 1)$ are neighbours in pairs. Two of them lie in the same set, which is not allowed.
:::

::: solution exr:cit-dominant-m
With $x = e$, $(Ae)_i = a_{ii} - \sum_{j \ne i} \lvert a_{ij} \rvert > 0$, so condition 3 of @thm:cit-m-matrix holds, and $A^{-1} \ge 0$. Jacobi and Gauss-Seidel are regular splittings, so they converge by @thm:cit-regular-splitting.
:::

::: solution exr:cit-chebyshev-omegas
1. $4\sigma^{2} = 25/4$. $\omega_2 = 1/(1 - 8/25) = 25/17$, $\omega_3 = 1/(1 - 4/17) = 17/13$ and $\omega_4 = 1/(1 - 68/325) = 325/257 \approx 1.265$. The limit is $1.25$.
2. Let $f(\omega) = 1/(1 - \omega/(4\sigma^{2}))$, which increases on $[0, 4\sigma^{2})$. Its fixed points are the roots of $\omega^{2} - 4\sigma^{2} \omega + 4\sigma^{2} = 0$, which are $\omega_\pm = 2/(1 \mp \sqrt{1 - \sigma^{-2}})$, with $\omega_- < 2 < \omega_+$. Between them $f(\omega) < \omega$. Now $\omega_2 = f(2)$ lies in $(\omega_-, 2)$. By induction $\omega_- < \omega_{k+1} = f(\omega_k) < \omega_k$, and the limit is a fixed point, so it is $\omega_-$.
:::

::: solution exr:cit-ssor-2x2
1. $M = (D - L) D^{-1} (D - L^{\mathsf T}) = \begin{pmatrix} 2 & -1 \\ -1 & 5/2 \end{pmatrix}$ and $N = L D^{-1} L^{\mathsf T} = \begin{pmatrix} 0 & 0 \\ 0 & 1/2 \end{pmatrix}$.
2. $M^{-1} N = \begin{pmatrix} 0 & 1/8 \\ 0 & 1/4 \end{pmatrix}$ has the eigenvalues 0 and $1/4$, so $M^{-1} A$ has 1 and $3/4$. The radius $1/4$ equals $\rho(G_{GS}) = \rho(G_J)^{2}$.
:::

::: solution exr:cit-block-young
1. The proof of @thm:cit-young works with blocks. $L_B = D^{-1} L$ is strictly lower block triangular, so $\det(I - \omega L_B) = 1$, and $J(\alpha)$ is similar to $G_J$ by @exr:cit-tridiagonal.
2. $\rho_J = c/(2 - c) = 0.96230$ with $c = \cos(\pi/16)$, so $\omega_{\mathrm{opt}} = 1.5723$ and $\rho = 0.5723$. Point SOR has $\omega_{\mathrm{opt}} = 1.6735$ and $\rho = 0.6735$. The ratio of the values of $-\ln \rho$ is 1.41, about $\sqrt{2}$.
:::

::: solution exr:cit-stein-rosenberg-pf
Let $L_B = D^{-1} L$ and $U_B = D^{-1} U$, both $\ge 0$. As in the proof of @thm:cit-young, a number $s > 0$ is an eigenvalue of $G_{GS}$ when it is an eigenvalue of $s L_B + U_B$. Let $\psi(s) = \rho(L_B + s^{-1} U_B)$ for $s > 0$. It is continuous and decreasing by @lem:cit-nonnegative, $\psi(1) = \rho_J \ge 1$, and $\psi(s) \to \rho(L_B) = 0$. So there is $s^{*} \ge 1$ with $\psi(s^{*}) = 1$. Then $\rho(s^{*} L_B + U_B) = s^{*}$, and by @lem:cit-nonnegative $s^{*}$ is an eigenvalue of $s^{*} L_B + U_B$, so of $G_{GS}$. Since $s^{*} L_B + U_B \ge L_B + U_B$, we get $s^{*} \ge \rho_J$. So $\rho(G_{GS}) \ge s^{*} \ge \rho_J$.
:::

::: solution exr:cit-m-real-eigenvalues
If $A = sI - B$ with $\rho(B) < s$, a real eigenvalue of $A$ is $s - \beta$ with $\beta$ a real eigenvalue of $B$, and $\beta \le \rho(B) < s$. Conversely, let $s$ be the largest diagonal entry and $B = sI - A \ge 0$. By @lem:cit-nonnegative, $\rho(B)$ is an eigenvalue of $B$, so $s - \rho(B)$ is a real eigenvalue of $A$. It is positive, so $\rho(B) < s$.
:::

::: solution exr:cit-chebyshev-optimal
Let $E = 1/T_k(\sigma)$. At the $k + 1$ points $\lambda_j$ with $y(\lambda_j) = \cos(j\pi/k)$, $p_k$ takes the values $\pm E$ with alternating signs. Let $q$ have degree at most $k$, $q(0) = 1$ and $\lvert q \rvert \le E$ on $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$. Then $d = p_k - q$ has $d(\lambda_j) \ge 0$ where $p_k(\lambda_j) = E$ and $d(\lambda_j) \le 0$ where $p_k(\lambda_j) = -E$. As in the proof of @thm:bap-chebyshev-minimal, $d$ has $k$ zeros in $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$, counted with multiplicity. With $d(0) = 0$ that gives $k + 1$ zeros, so $d = 0$.
:::

::: solution exr:cit-compute-omega
The search gives the fewest steps, 92, at $\omega = 1.83$. The formula gives $\omega_{\mathrm{opt}} = 1.8215$ and 94 steps. The formula minimizes the asymptotic rate. At $\omega_{\mathrm{opt}}$ the matrix $G_\omega$ has a Jordan block and the error decays like $k \rho^{k}$. A slightly larger $\omega$ has a slightly larger radius but no Jordan block, and for six digits that wins. The curve of @fig:cit-omega rises only with slope 1 to the right of $\omega_{\mathrm{opt}}$, so the loss is small.
:::

::: solution exr:cit-lean-omega
Bound $\sqrt{1 - \rho^{2}}$ between 0 and 1, and clear the denominator:

```lean
example (ρ : ℝ) (h0 : 0 ≤ ρ) (h1 : ρ < 1) :
    1 ≤ 2 / (1 + Real.sqrt (1 - ρ ^ 2)) ∧ 2 / (1 + Real.sqrt (1 - ρ ^ 2)) < 2 := by
  have hpos : 0 < 1 - ρ ^ 2 := by nlinarith
  have hs : 0 < Real.sqrt (1 - ρ ^ 2) := Real.sqrt_pos.mpr hpos
  have hle : Real.sqrt (1 - ρ ^ 2) ≤ 1 := by
    calc Real.sqrt (1 - ρ ^ 2) ≤ Real.sqrt 1 := Real.sqrt_le_sqrt (by nlinarith)
      _ = 1 := Real.sqrt_one
  constructor
  · rw [le_div_iff₀ (by linarith)]
    linarith
  · rw [div_lt_iff₀ (by linarith)]
    linarith
```

The lower bound uses $\sqrt{1 - \rho^{2}} \le 1$, and the strict upper bound uses $\sqrt{1 - \rho^{2}} > 0$, which needs $\rho < 1$.
:::

::: hint exr:cit-chebyshev-omegas
Draw the graph of $f$ and the line $y = \omega$.
:::

::: hint exr:cit-block-young
Only two facts about $L_B$ and $J(\alpha)$ are used in the proof.
:::

::: hint exr:cit-stein-rosenberg-pf
Study $s \mapsto \rho(L_B + s^{-1} U_B)$.
:::

::: hint exr:cit-m-real-eigenvalues
For the converse, use the eigenvalue $\rho(B)$ of $B$.
:::

::: hint exr:cit-chebyshev-optimal
Count the zeros of $p_k - q$, and do not forget the point 0.
:::

::: hint exr:cit-ordering-vector
Use the diagonal matrix of the numbers $\alpha^{\gamma_i}$.
:::

::: hint exr:cit-strict-comparison
Compare $A^{-1} N_1 \le A^{-1} N_2$ and use the Perron-Frobenius theorem for a positive matrix.
:::
