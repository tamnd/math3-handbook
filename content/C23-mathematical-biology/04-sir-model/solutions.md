---
title: Solutions
---

## Check yourself

::: answer chk:sirm-opening
1. The peak has $i' = \gamma i (R_0 s - 1) = 0$, so $s = 1/3$.
2. The speed $\beta s i$ has the factor $i$. From day 0 to day 20, $i \le 0.0017$. From day 40 to day 60, $i$ lies between $0.027$ and $0.147$, about fifty times more.
3. After the peak $s$ falls from $0.5$ to $0.20315$, by $0.29685$. The final size is $0.79685$, so about $37$ percent of the infections come after the peak.
:::

::: answer chk:sirm-final-size
1. $i_{\max} = 1 - (1 + \ln 2.5)/2.5 = 0.2335$.
2. @thm:exu-blowup needs a compact set that the solution cannot leave. Positivity gives no upper bound; $s + i \le 1$ gives it.
3. $R_0 \sigma = 0.8 \le 1$, so part 2 applies: $s_\infty^n \to 0.4$, and in the limit nobody more is infected.
:::

::: answer chk:sirm-kermack-mckendrick
1. $A = \beta$ on $[2, 5]$ and $A = 0$ elsewhere, so $R_0 = 3\beta$.
2. Boundedness gives the contraction with $\theta = 2 s_0 \lVert A \rVert_\infty + 1$, the uniqueness and the Lipschitz bound. Integrability gives the continuity of $A * g$ and the dominated convergence in the limit, with $R_0 < \infty$.
3. $\Lambda_0 \ge 0$ is continuous. If $\Lambda_0(t_0) > 0$, then $\Lambda_0 > \Lambda_0(t_0)/2$ on an interval around $t_0$, and the integral is positive.
:::

::: answer chk:sirm-growth-rate
1. $A(\tau) = \beta e^{-\gamma\tau}$, so $g(\tau) = \gamma e^{-\gamma\tau}$ and $\int e^{-r\tau} g = \gamma/(r + \gamma)$. Then $(\beta/\gamma) \gamma/(r + \gamma) = 1$ gives $r = \beta - \gamma$, the rate of the linearization.
2. $R_0 = (1 + 0.7/2)^2 = 1.8225$.
3. The function $\psi(r) = R_0 \int e^{-r\tau} g$ has $\psi(0) = R_0$, so a root $r > 0$ needs $R_0 > 1$. For $R_0 < 1$ a root is negative if it exists, and it may fail to exist.
:::

::: answer chk:sirm-endemic
1. $R_0 = 3/1.5 = 2$, $S^* = 1/2$ and $I^* = 0.5 \cdot 1/3 = 1/6$.
2. Starts in $D_+$ near $(1, 0)$ tend to $(S^*, I^*) \ne (1, 0)$. The Jacobian matrix at $(1, 0)$ is triangular with the eigenvalues $-\mu$ and $\beta - \gamma - \mu = (\gamma + \mu)(R_0 - 1) > 0$.
3. The start $\boldsymbol\xi$ may have $S = 0$, where $V$ is not defined. After the time $1$, $S > 0$ and $I > 0$.
:::

::: answer chk:sirm-next-generation
1. $F = \begin{pmatrix} 0 & \beta \\ 0 & 0 \end{pmatrix}$, $V = \begin{pmatrix} \kappa & 0 \\ -\kappa & \gamma \end{pmatrix}$, $V^{-1} = \begin{pmatrix} 1/\kappa & 0 \\ 1/\gamma & 1/\gamma \end{pmatrix}$, so $F V^{-1} = \begin{pmatrix} \beta/\gamma & \beta/\gamma \\ 0 & 0 \end{pmatrix}$ and $R_0 = \beta/\gamma$.
2. $R_{\mathrm{R}}$ is proportional to $n$ and equals $1$ at $n/N = 0.569$. So at $n/N = 1$, $\rho(K) = (1/0.569)^{1/2} = 1.326$, which is $1.325$ up to the rounding of $0.569$.
3. In $\varepsilon = \min_i u_i/w_i > 0$. With $u \ge 0$ only, $\varepsilon$ can be $0$, and $M w \ge w$ gives no $\rho(M) > 1$.
:::

::: answer chk:sirm-groups
1. The eigenvalues are $\pm k$, so $\rho(K) = k$. With $z_1 = z_2 = z$, both equations read $z = 1 - e^{-k z}$. For $k > 1$ this is $z^*$ by uniqueness.
2. $1 - e^{-2.5704} = 0.92349$ and $1 - e^{-1.2852} = 0.72340$, and $0.92349 + 0.72340/2 = 1.2852 = \theta$.
3. In the last step of $G(t z^*)_i > t \varphi((K z^*)_i) = t z_i^*$.
:::

::: answer chk:sirm-heterogeneity
1. $p = (1 - 1/3)/0.9 = 0.741$.
2. $S = (1 + e^{-2\Lambda})/2$ and $R = 2.5 e^{-2\Lambda}$. So $R = 1$ at $e^{-2\Lambda} = 0.4$, where $S = 0.7$: the growth stops when $0.3$ is infected, not $0.6$.
3. The step $\mathbb{E}[X e^{-Y\Lambda}] = \mathbb{E} X \, \mathbb{E} e^{-Y\Lambda}$ needs independence. With $Y = X$ the product is $0$ and gives nothing.
:::

## Exercises

::: solution exr:sirm-r0-time
$\gamma = 1/5 = 0.2$ per day and $R_0 = 0.4/0.2 = 2$. With $2.5$ days, $\gamma = 0.4$, and $\beta = 0.8$ per day keeps $R_0 = 2$.
:::

::: solution exr:sirm-iterate
Let $\varphi(u) = 1 - e^{-R_0 u}$, an increasing map of $[0, 1]$ into itself. As $z_1 = 0.69881 < z_0$, induction gives $z_{k + 1} \le z_k$, and $z_0 \ge z$ gives $z_k \ge z$. The limit is a fixed point $\ge z > 0$, so it is $z$.

| $k$ | 1 | 2 | 3 | 5 | 10 | 20 | 40 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z_k$ | 0.69881 | 0.56767 | 0.49399 | 0.4153 | 0.34531 | 0.31785 | 0.31378 | 0.3137 |

So $z = 0.314$. At $z$, $\varphi'(z) = R_0 e^{-R_0 z} = R_0 (1 - z) = 0.82$, so each step shrinks the error by about $0.82$, and one digit takes about $12$ steps.
:::

::: solution exr:sirm-efficacy
$e = 0.8$ and $p = 0.6/0.8 = 0.75$. Since $p \le 1$, no coverage suffices when $1 - 1/R_0 > 0.8$, that is $R_0 > 5$.
:::

::: solution exr:sirm-two-groups-ngm
$K = \begin{pmatrix} 2 & 0.5 \\ 0.5 & 1 \end{pmatrix}$. The entry $K_{12} = 0.5$ is the mean number of people of group 1 whom one infected person of group 2 infects. The trace is $3$ and the determinant $1.75$, so $\rho(K) = (3 + \sqrt 2)/2 = 2.207$.
:::

::: solution exr:sirm-large-r0
Let $R_0 \ge 2$. By @thm:sirm-final-size, $R_0 s_\infty < 1$, so $z > 1/2$ and $s_\infty = e^{-R_0 z} < e^{-R_0/2}$. Then $R_0 s_\infty < R_0 e^{-R_0/2} \to 0$, and $s_\infty e^{R_0} = e^{R_0 (1 - z)} = e^{R_0 s_\infty} \to 1$. For $R_0 = 3, 5, 8, 12$ the ratio is $1.195$, $1.036$, $1.0027$ and $1.00007$.
:::

::: solution exr:sirm-near-one
Let $R = 1 + \varepsilon$ and $h(u) = e^{-R u} - 1 + u$. By the proof of @prop:sirm-final-equation, $h < 0$ on $(0, z)$ and $h > 0$ after $z$. For a fixed $\delta \in (0, 1)$, $h(\delta) \to e^{-\delta} - 1 + \delta > 0$, so $z < \delta$ for small $\varepsilon$, and $z \to 0$. The upper bound for $e^{-Rz}$ gives $1 - z \le 1 - Rz + R^2 z^2/2$, so $z \ge 2\varepsilon/R^2$. The lower bound gives $\varepsilon z \ge R^2 z^2 (1 - Rz/3)/2$, so $z \le 2\varepsilon / (R^2 (1 - Rz/3))$. Both bounds divided by $2\varepsilon$ tend to $1$. Numerically $z/(2\varepsilon) = 0.881$, $0.987$, $0.9987$ for $\varepsilon = 0.1$, $0.01$, $0.001$.
:::

::: solution exr:sirm-seir
$(s + e + i)' = -\gamma i$ and $(\ln s)' = -\beta i$. So $\ln s - R_0 (s + e + i)$ has the derivative $-\beta i + R_0 \gamma i = 0$. Its values at $t = 0$ and $t \to \infty$ give the claim.
:::

::: solution exr:sirm-latent
1. An infection at the time $0$ is latent up to $U$, with the density $\kappa e^{-\kappa u}$, and still infectious at $\tau > U$ with the probability $e^{-\gamma(\tau - U)}$. This gives $A$. It is a convolution, so $\int e^{-r\tau} A = \beta \frac{\kappa}{r + \kappa} \frac{1}{r + \gamma}$. With $R_0 = \int A = \beta/\gamma$, @eq:sirm-wallinga gives $R_0 = (1 + r/\kappa)(1 + r/\gamma)$.
2. The matrix $\begin{pmatrix} -\kappa & \beta \\ \kappa & -\gamma \end{pmatrix}$ has the eigenvalues with $(\mu + \kappa)(\mu + \gamma) = \beta\kappa$. By part 1, $r$ solves this.
3. $R_0 = 1.3 \cdot 1.4 = 1.82$. The SIR model gives $1 + 0.7 = 1.7$.
:::

::: solution exr:sirm-mosquito
1. With $c = b p n/N$, $V_2^{-1} = \frac{1}{a m} \begin{pmatrix} m & 0 \\ c & a \end{pmatrix} \ge 0$, and $K_2 = \begin{pmatrix} b p' c/(a m) & b p'/m \\ 0 & 0 \end{pmatrix}$.
2. $\rho(K_2) = b p' c/(a m) = R_{\mathrm{R}}$, and $K^2 = R_{\mathrm{R}} I$ gives $\rho(K)^2 = R_{\mathrm{R}}$.
3. $R_{\mathrm{R}} = 1.756$ is proportional to $n$, so $1 - 1/1.756 = 43$ percent must go.
:::

::: solution exr:sirm-lockdown
A program with the method of Runge and Kutta and the step $0.05$ days gives these numbers.

1. Without the measure $z = 0.7968$. From day $0$, $z = 0.7967$: the measure only delays the epidemic. From day $40$, $z = 0.758$.
2. The best start is about day $58.5$, with $z = 0.625$, a few days before the peak on day $63.5$.
3. With $\beta = 0$ the best start is day $63.5$, with $z = 0.544$. During the measure the ill people recover, and it ends with $s$ near $1/R_0 = 0.5$ and few ill people, so the overshoot is small. By @thm:sirm-final-size, $R_0 s_\infty < 1$ for every start with $i > 0$, so no such measure brings $z$ below $1 - 1/R_0 = 0.5$.
:::

::: solution exr:sirm-sis
With $\rho = \beta - \gamma$ the equation is $i' = \rho i - \beta i^2$, and its solution is
$$ i(t) = \frac{\rho \, i_0 e^{\rho t}}{\rho + \beta i_0 (e^{\rho t} - 1)} \quad (\rho \ne 0) , \qquad i(t) = \frac{i_0}{1 + \beta i_0 t} \quad (\rho = 0) . $$
For $\rho > 0$ the limit is $\rho/\beta = 1 - 1/R_0$. For $\rho \le 0$ it is $0$.
:::

::: solution exr:sirm-ngm-general
1. $P + \varepsilon E > 0$ is irreducible, so it has $x_\varepsilon > 0$ with the sum $1$ and $(P + \varepsilon E) x_\varepsilon = \rho(P + \varepsilon E) x_\varepsilon$. A sequence $\varepsilon_k \to 0$ gives $x_{\varepsilon_k} \to x \ge 0$ with the sum $1$. The spectral radius is continuous, so $P x = \rho(P) x$.
2. With $B + cI \ge 0$, $e^{tB} = e^{-ct} e^{t(B + cI)} \ge 0$. As $s(B) < 0$, $\lvert e^{tB} x \rvert \le C e^{-\nu t} \lvert x \rvert$, as in step 3 of the proof of @thm:sirm-next-generation. So the integral converges, and $T \to \infty$ in $B \int_0^T e^{tB} \, dt = e^{TB} - I$ gives $B \int_0^\infty e^{tB} \, dt = -I$.
3. $M = V^{-1} F \ge 0$ has $\rho(M) = \rho(K) < 1$, so $(I - M)^{-1} = \sum_k M^k \ge 0$ and $(V - F)^{-1} \ge 0$. Take $x \ge 0$, $x \ne 0$, from part 1 with $(A + cI) x = \rho(A + cI) x$. As in step 1 of the proof of @thm:sirm-next-generation, $\lambda = s(A) = \rho(A + cI) - c$ and $A x = \lambda x$. Then $x = -\lambda (V - F)^{-1} x$, where $(V - F)^{-1} x \ge 0$ is not $0$. So $\lambda < 0$.
4. Part 2 gives $(V - F)^{-1} \ge 0$. Take $x \ge 0$, $x \ne 0$, with $K x = \rho x$, and $u = V^{-1} x \ge 0$, $u \ne 0$. Then $F u = \rho V u$, so $(V - F) u = (1 - \rho) x$ and $u = (1 - \rho)(V - F)^{-1} x$. If $\rho \ge 1$, the right side is $\le 0$, so $u = 0$, which is false. So $\rho < 1$.
5. Part 3 with $F = 0$ gives $s(-V) < 0$. So $s(-V - \delta I) < 0$, and part 2 gives $(V + \delta I)^{-1} \ge 0$ for $\delta > 0$. As $\delta \to 0$, $\rho(F (V + \delta I)^{-1}) \to \rho(K) > 1$. For small $\delta$, part 4 for $V + \delta I$ gives $s(A) - \delta = s(A - \delta I) \ge 0$, so $s(A) > 0$.
:::

::: solution exr:sirm-activity
1. A susceptible person of group $i$ meets infected people of group $j$ at the rate $c a_i \pi_j a_j i_j$, and each meeting transmits with the probability $q$. So $\beta_{ij} = \beta a_i a_j \pi_j$ and $K = (\beta/\gamma) a b^{\mathsf T}$ with $b_j = \pi_j a_j$. This matrix has rank $1$ and positive entries, so $\rho(K) = (\beta/\gamma) b^{\mathsf T} a = (\beta/\gamma) \sum_j \pi_j a_j^2 = (\beta/\gamma) \, \mathbb{E} X^2$.
2. $(K z)_i = a_i \theta$, so $z = G(z)$ is $z_i = 1 - e^{-a_i \theta}$, and the definition of $\theta$ becomes one equation for $\theta$.
3. $\mathbb{E} X^2 = (1/4 + 9/4)/2 = 1.25$, so $R_0 = 1.25 \, \beta/\gamma$.
:::

::: solution exr:sirm-two-group-bounds
Let $c = z(r_{\max})$. As $r_{\max} \ge \rho(K) > 1$, $c > 0$, and $G(c \mathbf 1)_i = 1 - e^{-(K \mathbf 1)_i c} \le 1 - e^{-r_{\max} c} = c$. So $c \mathbf 1$ is a supersolution $\ne 0$, and part 3 of @thm:sirm-final-groups gives $z^* \le c \mathbf 1$. If $r_{\min} \le 1$, then $z(r_{\min}) = 0$. Otherwise $c' = z(r_{\min}) > 0$ has $G(c' \mathbf 1) \ge c' \mathbf 1$. The iterates of $G$ from $c' \mathbf 1$ increase to a solution $\ge c' \mathbf 1$, which is $z^*$. In @ex:sirm-two-groups the row sums are $3$ and $1.5$, and $0.5828 \le 0.7234 < 0.9235 \le 0.9405$.
:::

::: solution exr:sirm-measles-period
1. At $(S^*, I^*)$ a susceptible person is infected at the rate $\beta I^* = \mu(R_0 - 1) = 1/L$.
2. $\mu(\gamma + \mu)(R_0 - 1) = 1/(L D)$, so $T_0 = 2\pi\sqrt{L D}$.
3. $\mu = 1/75$ per year and $R_0 - 1 = 15$ give $L = 5$ years. With $D = 1/(\gamma + \mu) = 6.998$ days, $L D = 0.09587$ in years squared, and $T_0 = 2\pi \sqrt{0.09587} = 1.945$ years.
:::

::: solution exr:sirm-bbt
1. After the first epidemic, group $i$ has the susceptible fraction $1 - z_i$. So the linear system for a new seed is $i_i' = (1 - z_i) \sum_j \beta_{ij} i_j - \gamma i_i$, with the matrix $\operatorname{diag}(1 - z) K = (\beta/\gamma) ((1 - z) \circ a) \, b^{\mathsf T}$, where $\circ$ multiplies entry by entry. It has rank $1$, and its spectral radius is $(\beta/\gamma) \sum_i \pi_i a_i^2 (1 - z_i)$. By @thm:sirm-next-generation a second epidemic can grow if and only if this is $> 1$.
2. By @exr:sirm-activity, $z_i = 1 - e^{-a_i \theta}$. For $\alpha' > \alpha$, the map $G$ of $\alpha' K$ sends $z^*(\alpha)$ to a vector $\ge z^*(\alpha)$, and its iterates increase to $z^*(\alpha')$. So $z^*$ grows with $\alpha$, the spectral radius falls, and by continuity the smallest $\alpha$ without a second epidemic gives the radius $1$. With $\beta/\gamma = R_0/\mathbb{E} X^2 = 2$ this is $\frac14 y + \frac94 y^3 = 1$, that is $y + 9y^3 = 4$, and $h_D = \frac12 (z_1 + z_2) = 1 - \frac12 (y + y^3)$.
3. $y = 0.71468$, $\theta = 0.6718$, $z = (0.2853, 0.6350)$ and $h_D = 0.460$. Then $\alpha = \theta / (2 \sum_j \pi_j a_j z_j) = 0.613$. So $h_D$ is $46$ percent, against $60$ percent for equal people, and close to the $46.3$ of the three activity levels of Britton, Ball and Trapman.
:::

::: solution exr:sirm-lean
Let $0 < a < b$ be two roots. Then $-R a$ is the point between $0$ and $-R b$ with the weights $1 - a/b$ and $a/b$. Strict convexity of $\exp$ gives $e^{-R a} < (1 - a/b) + (a/b) e^{-R b} = (1 - a/b) + (a/b)(1 - b) = 1 - a$, against $e^{-R a} = 1 - a$. Only $R > 0$ is used. The file was checked against Mathlib; it uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.

```lean
import Mathlib

open Real

theorem final_size_lt_false {R a b : ℝ} (hR : 0 < R) (ha : 0 < a) (hab : a < b)
    (hfa : 1 - a = exp (-R * a)) (hfb : 1 - b = exp (-R * b)) : False := by
  have hb : 0 < b := ha.trans hab
  have hb0 : b ≠ 0 := hb.ne'
  have hne : (0 : ℝ) ≠ -R * b := by
    have : 0 < R * b := mul_pos hR hb
    linarith
  have hβ : 0 < a / b := div_pos ha hb
  have hβ1 : a / b < 1 := (div_lt_one hb).mpr hab
  have hα : 0 < 1 - a / b := by linarith
  have hab' : a / b * b = a := div_mul_cancel₀ a hb0
  have h1 : a / b * (-R * b) = -R * a := by
    calc a / b * (-R * b) = -R * (a / b * b) := by ring
      _ = -R * a := by rw [hab']
  have key := strictConvexOn_exp.2 (Set.mem_univ (0 : ℝ)) (Set.mem_univ (-R * b))
    hne hα hβ (by ring)
  simp only [smul_eq_mul] at key
  rw [mul_zero, zero_add, h1, exp_zero, ← hfa, ← hfb] at key
  have h2 : (1 - a / b) * 1 + a / b * (1 - b) = 1 - a := by
    calc (1 - a / b) * 1 + a / b * (1 - b) = 1 - a / b * b := by ring
      _ = 1 - a := by rw [hab']
  linarith

theorem final_size_unique {R a b : ℝ} (hR : 1 < R) (ha : 0 < a) (hb : 0 < b)
    (hfa : 1 - a = exp (-R * a)) (hfb : 1 - b = exp (-R * b)) : a = b := by
  have hR0 : 0 < R := by linarith
  rcases lt_trichotomy a b with h | h | h
  · exact (final_size_lt_false hR0 ha h hfa hfb).elim
  · exact h
  · exact (final_size_lt_false hR0 hb h hfb hfa).elim
```
:::
