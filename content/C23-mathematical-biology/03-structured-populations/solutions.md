---
title: Solutions
---

## Check yourself

::: answer chk:popm-opening
1. $n(1) = (0, 50, 0)$, $n(2) = (0, 0, 50/3)$ and $n(3) = (100, 0, 0)$.
2. For $\tilde L$, $V(t + 1) = (n_2 + 6 n_3) + 2 \cdot n_1 / 2 + 6 \cdot n_2 / 3 = V(t) + n_2(t)$. The daughters of the second class make it grow.
3. The product of the three roots of $z^3 - z/2 - 1$ is $1$. The complex pair $\mu, \bar \mu$ has the product $\lvert \mu \rvert^2$, so $\lambda \lvert \mu \rvert^2 = 1$.
:::

::: answer chk:popm-leslie
1. Yes. The fertile ages are 3 and 4, with greatest common divisor 1, and $f_4 > 0$. By @prop:popm-primitive the matrix is primitive, so its period is 1.
2. $\det \begin{pmatrix} z - f_1 & -f_2 \\ -s_1 & z \end{pmatrix} = z^2 - f_1 z - s_1 f_2$. This is part 2 with $\ell_1 = 1$ and $\ell_2 = s_1$.
3. $\ell = (1, 1/2, 1/4)$, so $1/\lambda + 1/(2 \lambda^2) = 1$, $\lambda^2 - \lambda - 1/2 = 0$ and $\lambda = (1 + \sqrt 3)/2 = 1.3660$.
:::

::: answer chk:popm-growth
1. $\lambda^2 = \lambda + 1$, so $\lambda = (1 + \sqrt 5)/2 = 1.6180$. Then $w = (1, 1/(2 \lambda)) = (1, 0.3090)$, $v = (1, 2/\lambda) = (1, 1.2361)$ and $\bar T = 1/\lambda + 2/\lambda^2 = 1.3820 = v^{\mathsf T} w$.
2. In the second paragraph: an eigenvector of $B$ for the eigenvalue $1$ must be a multiple of $w$. Without this, $1$ could be an eigenvalue of $Q$, and $Q^t$ need not tend to $0$.
3. By @cor:popm-leslie-vectors, $\lambda^{-t} N(t) \to (v^{\mathsf T} n_0 / \bar T) \sum_i w_i$. Here $\lambda = 1.16537$, $v = (1, 2.3307, 5.1486)$, $w = (1, 0.4290, 0.1227)$ and $\bar T = 2.6318$. So the limit is $50 \cdot 8.4793 \cdot 1.5518 / 2.6318 = 250.0$.
:::

::: answer chk:popm-r0
1. $1.5/1.5^2 + 1.125/1.5^3 = 2/3 + 1/3 = 1$, so $\lambda = 1.5$. Since $S \ne 0$, the strict order $1 < 1.5 < 2.625$ holds.
2. $F - V = \begin{pmatrix} -(g + d_1) & b \\ g & -d_2 \end{pmatrix}$ has the discriminant $(g + d_1 - d_2)^2 + 4 b g \ge 0$, so its eigenvalues are real. Their sum is negative. So the larger one is positive if and only if their product $(g + d_1) d_2 - b g$ is negative.
3. Steps 1 to 3 for $C$ need the hypotheses of the theorem, and these include irreducibility. Part 3 of @lem:popm-spectral-tools also gives a strict inequality only for an irreducible larger matrix, here $R_0 C$ or $A$.
:::

::: answer chk:popm-sensitivity
1. Let $x = s_1 f_2 / \lambda^2$. Then $f_1 / \lambda = 1 - x$ by @eq:popm-euler-lotka, $w = (1, s_1/\lambda)$, $v = (1, f_2/\lambda)$ and $v^{\mathsf T} w = 1 + x$. With $e_{ij} = a_{ij} v_i w_j / (\lambda v^{\mathsf T} w)$ we get $e_{11} = (1 - x)/(1 + x)$, $e_{12} = e_{21} = x/(1 + x)$ and $e_{22} = 0$. The sum is $1$.
2. With $v^{\mathsf T} w = 1$, $\sum_i e_{ij} = w_j (v^{\mathsf T} A)_j / \lambda = v_j w_j$ and $\sum_i e_{ji} = v_j (A w)_j / \lambda = v_j w_j$. So at each stage the elasticities of the arrows in and of the arrows out have the same sum. Stages 2 to 4 have one arrow in and one arrow out besides the loop, so $e_{21} = e_{32} = e_{43} = e_{54}$. At stage 5 the flow splits: $e_{54} = e_{15} + e_{65}$. At stage 6, $e_{65} = e_{16} + e_{76}$.
3. By @eq:popm-euler-lotka, $\bar T e_1 = \sum_{i > 1} \ell_i f_i \lambda^{-i} = 1 - \ell_1 f_1 \lambda^{-1} = 1 - f_1 / \lambda$.
:::

::: answer chk:popm-renewal
1. $\int_0^\infty c \, a e^{-(1 + s) a} \, da$ is finite only for $s > -1$, so $I = (-1, \infty)$ and $\psi(s) = c/(1 + s)^2$ there. The number $-1 - \sqrt c$ is not in $I$. The root is $r = \sqrt c - 1$.
2. $R_0 = 3 \int_1^2 e^{-a} \, da = 3(e^{-1} - e^{-2}) = 0.698 < 1$. By part 4 of @lem:popm-lotka-root the root exists, and by part 3 it is negative. So no.
3. The bound $h \le C$ gives $z \le C \tilde K$, so $z$ is directly Riemann integrable. It also gives $c^* \le C$ and bounds the part $a > t$ of the distance. With $\tilde\ell(a) = e^{-ra} \ell(a)$, $W < \infty$ gives $\int_t^\infty \tilde\ell \to 0$ and the integrable bound $(M_Z + C) \tilde\ell$.
4. Only in part 2: under a density the set $\{d, 2d, \ldots\}$ has probability $0$, so the law is not arithmetic, and part 1 of @thm:renw-key applies.
:::

::: answer chk:popm-relative-entropy
1. The weights $v_i w_i > 0$ have the sum 1, and $\sum_i v_i w_i u_i(t) = m^*$. Jensen's inequality gives $\mathcal{H}(t) \ge H(m^*)$.
2. Both functions are convex, so $\mathcal{H}$ and $-\mathcal{H}$ are nonincreasing. So $\mathcal{H} = e^{-\lambda t} v^{\mathsf T} n(t) = m^*$ is constant.
3. The weights are $v_i w_i = (2/3, 1/3)$ and $u(0) = (0, 3)$. So $\mathcal{H}(0) = \frac13 \cdot 3 \ln 3 = \ln 3 = 1.0986$. Since $m^* = 1$, the limit is $H(1) = 0$.
:::

::: answer chk:popm-random-environment
1. $N_{20} = 2^k \, 0.45^{20 - k}$ increases with $k$, and for $k = 13$ it is $30.6 < 57.9$.
2. $\Lambda(g) = \ln(1 + g(y - 1))$ increases, so $g = 1$ is best. This agrees with part 3, since $\mathbb{E}(\sigma/Y) = 1/y < 1$.
3. The proof uses $\lVert n(t) \rVert_1 \ge c_1 \lVert P_t \rVert$ with $c_1 = \min_j n_j(0)$. For $A_t = \operatorname{diag}(2, 1/2)$ and $n(0) = (0, 1)$ we get $\lVert n(t) \rVert_1 = 2^{-t}$, but $\lVert P_t \rVert = 2^t$.
:::

## Exercises

::: solution exr:popm-graph-matrix
1. The arrows are $1 \to 2$, $2 \to 2$, $2 \to 3$, $3 \to 3$ and $3 \to 1$.
2. The cycle $1 \to 2 \to 3 \to 1$ passes through all classes, so $A$ is irreducible. From each class a path of at most 2 steps leads to class 2, and from class 2 a path of at most 2 steps leads to each class. Add loops at class 2 to get a path of length exactly 4 between any two classes. So $A^4 > 0$, and $A$ is primitive.
3. No. Then no arrow enters class 1, so no path leads from class 2 to class 1.
:::

::: solution exr:popm-leslie-r0
1. $\ell = (1, 0.5, 0.2)$ and $R_0 = 0 + 1 + 0.6 = 1.6$. Since $f_3 > 0$, $L$ is irreducible, and $\lambda > 1$ by @thm:popm-r0.
2. $\lambda^{-2} + 0.6 \lambda^{-3} = 1$ gives $\lambda^3 - \lambda - 0.6 = 0$, and $\lambda = 1.2212$. Since $S \ne 0$, $1 < 1.2212 < 1.6$.
3. By uniqueness of the root, $\lambda = 1$ if and only if $\lambda = 1$ solves @eq:popm-euler-lotka, that is $0.5 f_2 + 0.6 = 1$. So $f_2 = 0.8$.
:::

::: solution exr:popm-primitive-test
By @prop:popm-primitive:

1. The fertile ages 2 and 4 have $d = 2$. Not primitive.
2. The ages 3 and 5 have $d = 1$. Primitive.
3. The ages 4 and 6 have $d = 2$. Not primitive.
4. $p(z) = z^4 - \ell_2 f_2 z^2 - \ell_4 f_4$ has only even powers, so $p(-\lambda) = p(\lambda) = 0$.
:::

::: solution exr:popm-single-age
1. $L e_j = s_j e_{j+1}$ for $j < m$, and $L e_m = f_m e_1$. So $m$ steps from $e_j$ return to $e_j$ with the factor $s_j \cdots s_{m-1} f_m s_1 \cdots s_{j-1} = R_0$.
2. By part 2 of @prop:popm-euler-lotka, $p(z) = z^m - R_0$. Its roots are the numbers $\lambda \zeta$.
3. For $0 \le t < m$, $\lambda^{-t} n(t) = \lambda^{-t} \ell_{t+1} e_{t+1} = w_{t+1} e_{t+1}$, and by part 1 this repeats with period $m$. The vectors $w_1 e_1$ and $w_2 e_2$ differ, so there is no limit. The mean over one period is $w/m$, so the averages tend to $w/m$. In @cor:popm-leslie-vectors, $v_1 = 1$ and $\bar T = m \ell_m f_m \lambda^{-m} = m$, so $(v^{\mathsf T} e_1 / \bar T) w = w/m$ too.
:::

::: solution exr:popm-stage-elasticities
1. The second row gives $a_{21} w_1 = (\lambda - a_{22}) w_2$, and the second column gives $a_{12} v_1 = (\lambda - a_{22}) v_2$. So $a_{12} v_1 w_2 = (\lambda - a_{22}) v_2 w_2 = a_{21} v_2 w_1$. Divide by $\lambda v^{\mathsf T} w$.
2. Use question 1 of @chk:popm-sensitivity with $\lambda = (1 + \sqrt 5)/2$ and $x = 1/\lambda^2$. Then $e_{11} = 1/\sqrt 5 = 0.4472$, $e_{12} = e_{21} = 0.2764$ and $e_{22} = 0$.
:::

::: solution exr:popm-constant-rates
1. $k(a) = \beta e^{-\mu a}$, so $\psi(s) = \beta/(s + \mu)$ on $I = (-\mu, \infty)$, and $r = \beta - \mu$. Then $e^{-ra} k(a) = \beta e^{-\beta a}$ and $\kappa = \int_0^\infty a \beta e^{-\beta a} \, da = 1/\beta$.
2. $G(t) = \int_0^\infty n_0(b) \, \beta e^{-\mu(b + t)} / e^{-\mu b} \, db = \beta N_0 e^{-\mu t}$.
3. Since $r + \mu = \beta$, $\int_0^t \beta e^{-\mu a} \beta N_0 e^{r(t - a)} \, da = \beta N_0 (e^{rt} - e^{-\mu t})$. Adding $G(t)$ gives $\beta N_0 e^{rt}$. The function $e^{-rt} G = \beta N_0 e^{-\beta t}$ is continuous, nonincreasing and integrable, so it is directly Riemann integrable by @lem:popm-dri-bound. So @thm:popm-renewal applies: $B$ is the only solution, and $c^* = \beta N_0$.
:::

::: solution exr:popm-variance-loss
1. For $x \in [a, b]$, Taylor's theorem gives $\ln x = \ln m + (x - m)/m - (x - m)^2/(2 \xi^2)$ with $\xi$ between $x$ and $m$, so $\xi \in [a, b]$. Hence $\varphi(x) = \ln m + (x - m)/m - \ln x$ lies between $(x - m)^2/(2b^2)$ and $(x - m)^2/(2a^2)$. The function $\varphi$ is continuous and bounded, and $\mathbb{E}(\lambda - m) = 0$, so $\mathbb{E} \varphi(\lambda) = \ln m - \mathbb{E} \ln \lambda$. Take the means of the bounds.
2. $a = 0.45$, $b = 2$ and $\operatorname{Var} \lambda = 0.775^2 = 0.6006$. The bounds are $0.0751$ and $1.4830$, and $\ln 1.225 + 0.0527 = 0.2556$ lies between them.
:::

::: solution exr:popm-entropy-discrete
1. $u_i(t + 1) = \lambda^{-t-1} \sum_j a_{ij} n_j(t) / w_i = \sum_j \pi_{ij} u_j(t)$. The row sums are $(A w)_i / (\lambda w_i) = 1$, and $\sum_i v_i w_i \pi_{ij} = w_j (v^{\mathsf T} A)_j / \lambda = v_j w_j$.
2. Each $u_i(t + 1)$ is a convex combination of the $u_j(t)$, so it lies in $J$, by induction on $t$. Jensen's inequality gives $H(u_i(t + 1)) \le \sum_j \pi_{ij} H(u_j(t))$. Multiply by $v_i w_i$ and add over $i$. By part 1 the right side becomes $\sum_j v_j w_j H(u_j(t)) = \mathcal{H}(t)$.
3. The beetle has $\lambda = 1$ and $L^3 = I$, so $u(t + 3) = u(t)$. By part 2, $\mathcal{H}(t) \ge \mathcal{H}(t + 1) \ge \mathcal{H}(t + 2) \ge \mathcal{H}(t + 3) = \mathcal{H}(t)$, so all are equal.
:::

::: solution exr:popm-seed-bad-year
1. $\Lambda(1) = \mathbb{E} \ln Y = -\infty$, since $Y = 0$ with probability $p > 0$. Also $\mathbb{E}(\sigma/Y) = \infty > 1$, and part 3 says that $g = 1$ is not best.
2. On $[0, 1)$, $\Lambda(g) = (1 - p) \ln(\sigma + g(y - \sigma)) + p \ln((1 - g) \sigma)$, and $\Lambda'(g) = (1 - p)(y - \sigma)/(\sigma + g(y - \sigma)) - p/(1 - g)$. Since $y > \sigma$, both terms decrease in $g$. Now $\Lambda'(g) = 0$ if and only if $(1 - p)(y - \sigma)(1 - g) = p(\sigma + g(y - \sigma))$, that is $g = g^*$. Also $g^* > 0$ if and only if $(1 - p)(y - \sigma) > p \sigma$, that is $(1 - p) y > \sigma$, and $g^* < 1 - p$. So $\Lambda$ increases before $g^*$ and decreases after it.
3. $\Lambda'(0) = ((1 - p) y - \sigma)/\sigma \le 0$. By part 1 of @prop:popm-seed-bank, $\Lambda$ is concave, so it does not increase on $[0, 1)$.
4. $g^* = 2/3 - (1/3)/2 = 1/2$ and $\Lambda(1/2) = \frac23 \ln 2 + \frac13 \ln \frac12 = \frac13 \ln 2 = 0.2310$. As $\sigma \to 0$, $g^* \to 1 - p$, the chance of a good year.
:::

::: solution exr:popm-lean
Each step moves the females of one class to the next class, and the third step brings them back to the first class with the factor $\frac12 \cdot \frac13 \cdot 6 = 1$. So $L^3 = I$, and $n(t + 3) = L^3 n(t) = n(t)$. In Lean, write out $L \cdot L \cdot L$ with `Matrix.mul_fin_three` and compare it with `Matrix.one_fin_three`; `norm_num` checks the nine rational entries.

```lean
import Mathlib

/-- The Leslie matrix of the beetle: a female lives three years and has six
daughters in her third year. -/
def beetle : Matrix (Fin 3) (Fin 3) ℚ := !![0, 0, 6; 1/2, 0, 0; 0, 1/3, 0]

theorem beetle_cube : beetle ^ 3 = 1 := by
  rw [pow_succ, pow_succ, pow_one, Matrix.one_fin_three]
  simp only [beetle, Matrix.mul_fin_three]
  norm_num
```
:::
