---
title: Summary
---

- A Leslie matrix @eq:popm-leslie has the fertilities $f_i \ge 0$ in its first row and the survivals $s_i \in [0, 1]$ under the diagonal, and $\ell_i = s_1 \cdots s_{i-1}$ (@def:popm-leslie). If $\ell_i f_i > 0$ for some $i$, the Euler-Lotka equation @eq:popm-euler-lotka has exactly one root $\lambda > 0$. It is $\rho(L)$ and a simple root of the characteristic polynomial (@prop:popm-euler-lotka).
- Let all $s_i > 0$ and $f_m > 0$. Then $L$ is irreducible, and it is primitive if and only if the fertile ages have the greatest common divisor 1 (@prop:popm-primitive).
- Let $A \ge 0$ be irreducible, with Perron root $\lambda$ and Perron vectors $w, v > 0$ with $v^{\mathsf T} w = 1$. The averages of $\lambda^{-t} A^t$ over time tend to $w v^{\mathsf T}$, and so do the powers themselves, at a geometric rate, if $A$ is primitive (@thm:popm-growth). For a Leslie matrix, @eq:popm-leslie-vectors gives $w$, $v$ and $\bar T$ (@cor:popm-leslie-vectors).
- Let $A = F + S$ be irreducible, with $F \ge 0$, $F \ne 0$, $S \ge 0$ and $\rho(S) < 1$, and let $R_0 = \rho(F (I - S)^{-1})$. Then $1 < \lambda \le R_0$, or $\lambda = R_0 = 1$, or $R_0 \le \lambda < 1$. If $S \ne 0$, the inequalities are strict (@thm:popm-r0).
- Let $F \ge 0$, $F \ne 0$, and let $V$ be invertible with $V_{ij} \le 0$ for $i \ne j$ and $V^{-1} \ge 0$. If $F - V + cI$ is irreducible for some $c > 0$ that makes it $\ge 0$, then $s(F - V)$ has the sign of $\rho(F V^{-1}) - 1$ (@thm:popm-metzler).
- For a simple real eigenvalue with $v^{\mathsf T} w = 1$, $\partial \lambda / \partial a_{ij} = v_i w_j$, and the elasticities have the sum 1 if $\lambda \ne 0$ (@thm:popm-sensitivity). For a Leslie matrix with all $s_a > 0$, the elasticity $e_a$ of the survival $s_a$ is given by @eq:popm-hamilton. It does not increase with $a$, and it is 0 after the last fertile age (@thm:popm-hamilton).
- In continuous time, $k = \ell f$ is the maternity function (@def:popm-maternity). If $k \ge 0$ is not $0$ almost everywhere, then $\psi$ is strictly decreasing on its interval $I$, and the Euler-Lotka equation $\psi(r) = 1$ has at most one root. A root has the sign of $R_0 - 1$, but it may fail to exist (@lem:popm-lotka-root).
- Let $r$ be a root with $\kappa < \infty$. Let $G$ be measurable and locally bounded, with $e^{-rt} G(t)$ directly Riemann integrable. Then the renewal equation has exactly one locally bounded solution $B$, and $e^{-rt} B(t) \to c^*$ of @eq:popm-renewal-limit (@thm:popm-renewal).
- If also $W < \infty$ and $n_0 = h \, e^{-rb} \ell$ with $0 \le h \le C$, then $c^* \in [0, C]$, and $e^{-rt} n(t, \cdot) \to c^* e^{-ra} \ell$ in $L^1$. If $c^* > 0$, the age shares tend to $e^{-ra} \ell(a) / W$ (@cor:popm-stable-age).
- Let $A$ be a Metzler matrix with $A + cI$ irreducible, and let $\lambda = s(A)$, with $w, v$ as in @eq:popm-entropy-vectors. For every convex $H$, the general relative entropy $\mathcal{H}(t)$ does not increase (@thm:popm-relative-entropy). Hence $e^{-\lambda t} n(t) \to m^* w$ (@cor:popm-convergence).
- Let the factors $\lambda_t > 0$ be i.i.d. with $\mathbb{E} \lvert \ln \lambda_1 \rvert < \infty$. Then $\frac1t \ln N_t \to \mathbb{E} \ln \lambda_1$ almost surely, while $\mathbb{E} N_t = N_0 (\mathbb{E} \lambda_1)^t$. So the mean can grow while almost every path dies out (@thm:popm-geometric-mean).
- For i.i.d. random matrices with $\mathbb{E} \ln^+ \lVert A_1 \rVert < \infty$, $\frac1t \mathbb{E} \ln \lVert P_t \rVert \to \gamma$. The almost sure limit is stated, not proved (@prop:popm-random-matrices).
- In a seed bank with survival $\sigma > 0$ and yield $Y \ge 0$, $\mathbb{E} Y < \infty$, the rate $\Lambda$ is concave. All seeds should germinate if and only if $\mathbb{E}(\sigma / Y) \le 1$ (@prop:popm-seed-bank).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the Leslie matrix | @sec:popm-opening |
| $f_i$ | the fertility of age class i | @sec:popm-leslie |
| $s_i$ | the survival from class i to class i + 1 | @sec:popm-leslie |
| $\ell_i$ | the chance to reach age class i | @sec:popm-leslie |
| $\lambda$ | the growth factor, the Perron root | @sec:popm-leslie |
| $w$ | the stable distribution, the right Perron vector | @sec:popm-growth |
| $v$ | the reproductive values, the left Perron vector | @sec:popm-growth |
| $\bar T$ | the generation time | @sec:popm-growth |
| $F$ | the births part of a projection matrix | @sec:popm-r0 |
| $S$ | the survival part of a projection matrix | @sec:popm-r0 |
| $K$ | the next generation matrix $F (I - S)^{-1}$ | @sec:popm-r0 |
| $R_0$ | the net reproductive number $\rho(K)$ | @sec:popm-r0 |
| $V$ | the rates of death and of moves in a stage model | @sec:popm-r0 |
| $s(A)$ | the largest real part of an eigenvalue of $A$ | @sec:popm-r0 |
| $e_{ij}$ | the elasticity of $\lambda$ to $a_{ij}$ | @sec:popm-sensitivity |
| $\ell$ | the survival function | @sec:popm-renewal |
| $f$ | the fertility at age a in continuous time | @sec:popm-renewal |
| $k$ | the maternity function $\ell f$ | @sec:popm-renewal |
| $n(t, a)$ | the density of the females of age a at time t | @sec:popm-renewal |
| $B$ | the birth rate | @sec:popm-renewal |
| $G$ | the births to the females alive at time 0 | @sec:popm-renewal |
| $\psi$ | the Laplace transform of $k$ | @sec:popm-renewal |
| $r$ | the growth rate, the root of $\psi(r) = 1$ | @sec:popm-renewal |
| $\kappa$ | the mean age of the mothers in the stable population | @sec:popm-renewal |
| $W$ | the integral of $e^{-ra} \ell(a)$ | @sec:popm-renewal |
| $c^*$ | the limit of $e^{-rt} B(t)$ | @sec:popm-renewal |
| $\mathcal{H}$ | the general relative entropy | @sec:popm-relative-entropy |
| $u_i$ | the ratio $e^{-\lambda t} n_i(t) / w_i$ | @sec:popm-relative-entropy |
| $m^*$ | the conserved number $v^{\mathsf T} n(0)$ | @sec:popm-relative-entropy |
| $N_t$ | the size at time t in a random environment | @sec:popm-random-environment |
| $P_t$ | the product $A_t \cdots A_1$ | @sec:popm-random-environment |
| $\gamma$ | the stochastic growth rate | @sec:popm-random-environment |
| $\sigma$ | the survival of a seed in the soil | @sec:popm-random-environment |
| $g$ | the fraction of seeds that germinate | @sec:popm-random-environment |
| $Y$ | the yield of a seed that germinates | @sec:popm-random-environment |
| $\Lambda$ | the growth rate of a seed bank | @sec:popm-random-environment |
