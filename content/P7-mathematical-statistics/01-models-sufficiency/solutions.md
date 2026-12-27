---
title: Solutions
---

## Check yourself

::: answer chk:smod-opening
1. By @eq:smod-given-sum with two boxes the chance is $\frac{6!}{4! \, 2!} \, 2^{-6} = \frac{15}{64}$.
2. The largest value is $1$ for the pairs $(1, 0)$, $(0, 1)$ and $(1, 1)$, with the chances $p(1 - p)$, $p(1 - p)$ and $p^2$. Given that it is $1$, the pair $(1, 1)$ has the chance $\frac{p^2}{2p(1 - p) + p^2} = \frac{p}{2 - p}$. This depends on $p$, so nobody can draw the pair without $p$.
3. The sum of the first five counts and the sum of the last five counts. Given these two sums, the particles of each half fall into its five seconds with equal chances.
:::

::: answer chk:smod-models
1. Take $\theta_j = j$. If $N$ is null for every uniform law on $(0, j)$, then $N \cap (0, \infty)$ has Lebesgue measure $0$, so $N$ is null for every law of the model. One value $\theta_1$ is not enough: the interval $(\theta_1, \theta_1 + 1)$ is null for $P_{\theta_1}$ and not null for $P_{\theta_1 + 1}$.
2. The first family is not dominated. It holds the unit mass at each real point, so a dominating measure is positive at every point, and the argument of @ex:smod-not-dominated excludes this. The second family is dominated by the counting measure.
3. In the first step, which replaces $\mu$ by a finite measure. Then $\mu(S_C) \le \mu(\mathcal{X}) < \infty$, so the supremum $s$ is finite, and $s - s = 0$ in @eq:smod-largest makes sense.
:::

::: answer chk:smod-sufficiency
1. Take $T(x) = (t_1, t_2) = \big( \sum_i x_i, \sum_i x_i^2 \big)$, $h = 1$ and $g_{m, \sigma}(t_1, t_2) = (2\pi\sigma^2)^{-n/2} \exp\big( \frac{m t_1}{\sigma^2} - \frac{t_2}{2\sigma^2} - \frac{n m^2}{2\sigma^2} \big)$.
2. Yes. The kernel $\kappa(t, \cdot)$ is the unit mass at $t$. The proposition gives $X' = X$ almost surely, so the new sample is the old one.
3. Let $T = t_0$. The kernel $\kappa(t_0, \cdot) = N(0, 1)$ satisfies @eq:smod-sufficient. The density with respect to $P^* = N(0, 1)$ is $1$, which is a function of $T$. The density with respect to Lebesgue measure is not constant. In @eq:smod-factorization it is the factor $h$.
:::

::: answer chk:smod-minimal
1. The sum is sufficient by @eq:smod-poisson-joint and @thm:smod-factorization. All laws have the same null sets, and $p_2(x)/p_1(x) = e^{-10} \, 2^s$ by @eq:smod-poisson-joint. So $s = 10/\ln 2 + \log_2 (p_2/p_1)$ is a function of one ratio, and @cor:smod-ratio-test applies.
2. $S$ is the first component of the pair, so it is a function of the pair. The pair is not a function of $S$: two samples with the sum $36$ can have different first values, and both have a positive chance.
3. The first line. There is no dominating measure, so @lem:smod-halmos-savage gives no $P^*$, and no densities $f_\theta$ exist.
:::

::: answer chk:smod-exponential
1. $A''(\eta) = n \frac{e^\eta}{(1 + e^\eta)^2} = n p (1 - p)$.
2. The exponent is $(\eta_1 + 2\eta_2) x$, with $h$ the density of $N(0, 1)$. It is not of full rank, since $\langle (2, -1), T \rangle = 2x - 2x = 0$ is constant. The map $\eta \mapsto P_\eta$ is not one-to-one: all $\eta$ with the same $\eta_1 + 2\eta_2 = \theta$ give the law $N(\theta, 1)$.
3. At a point of $\Xi$ on its boundary the mean of $T$ can be infinite. An example is $h(x) = \frac{1}{1 + x^2}$ on $(0, \infty)$ with $T(x) = x$ and Lebesgue measure. Here $\Xi = (-\infty, 0]$, and $\int_0^\infty \frac{x}{1 + x^2} dx = \infty$.
:::

::: answer chk:smod-completeness
1. $X$ is not complete, since $E_\theta X = 0$ for all $\theta$ and $X$ is not $0$. The statistic $\lvert X \rvert$ is complete: let $\varphi(0)(1 - 2\theta) + 2\theta \varphi(1) = 0$ for all $\theta$ in $(0, \frac12)$. The left side is a polynomial in $\theta$, so $\varphi(0) = 0$, and then $\varphi(1) = 0$.
2. $U$ is sufficient, so $a$ does not depend on $\theta$ and $a(U)$ is a statistic. $T$ is sufficient, so $b$ does not depend on $\theta$. Only then is $b - J$ one function, to which completeness applies.
3. $c_1 = -W_1 = -3$, and $2 c_2 = -(W_1 c_1 + W_2) = 9 - 5 = 4$, so $P(z) = 1 - 3z + 2z^2 = (1 - z)(1 - 2z)$. The zeros are $1$ and $\frac12$, so $x_1 = 1$ and $x_2 = 2$.
:::

::: answer chk:smod-basu
1. The maximum is sufficient, since the density $\theta^{-n} \mathbf{1}\{x_{(n)} < \theta\}$ on $(0, \infty)^n$ is a function of it. It is complete. The quotient $X_{(1)}/X_{(n)}$ does not change if all values are multiplied by $\theta$, so its law is the same for all $\theta$. Basu's theorem gives the independence.
2. Under one law, no, up to null sets. Such a statistic $V$ is independent of itself, so $P_\theta(V \in D) = P_\theta(V \in D)^2$ for every Borel set $D$. All these chances are $0$ or $1$. So the distribution function of $V$ takes only the values $0$ and $1$, and $V$ is almost surely constant under $P_\theta$. The constant can depend on $\theta$: for the uniform laws on $(j, j + 1)$ with a whole number $j$, take $V = \lfloor X \rfloor$.
3. Given $R = 0.5$ the difference $M - \theta$ has the uniform law on $(-0.25, 0.25)$. The share is $0.225/0.25$, that is, $90$ percent.
:::

::: answer chk:smod-conditional
1. The conditional law is binomial with $6$ trials and the chance $\frac{e^\theta}{1 + e^\theta} = \frac23$. So the chance of $6$ is $\big( \frac23 \big)^6 = \frac{64}{729} = 0.088$.
2. The chances $p$ and $p'$ become $1 - p$ and $1 - p'$. Both odds change to their inverses, so $\psi$ becomes $1/\psi$.
3. The measure $\mu$ can be infinite, as Lebesgue measure is, and even the sets $\{T \in C\}$ can have infinite measure. Then there is no conditional law under $\mu$. A law of the model is a probability, so @thm:cexp-regular-exists applies.
:::

::: answer chk:smod-computing
1. Here $T(x) = x$ and $K = [0, \infty)$. The estimate exists if and only if the mean $\bar x$ is positive. This holds almost surely.
2. $\ell(\eta) = 2\eta - e^\eta$, so $\ell'(0) = 1$, $A''(0) = 1$ and $d = 1$. The new value is $\ell(1) = 2 - e = -0.718$, larger than $\ell(0) = -1$ and also larger than the bound $-1 + \frac14 = -0.75$ of the program. So the step is not halved. It goes past the solution: $\lambda = e$ is larger than $\bar t = 2$.
3. The observed set is one of the $B + 1$ sets, and its $D$ is at least as large as itself. With the value $0$ the chance of a $p$-value of at most $\alpha$ would be positive for every $\alpha > 0$, and for $\alpha < \frac{1}{B + 1}$ it could be larger than $\alpha$.
:::

## Exercises

::: solution exr:smod-uniform-likelihood
On $(0, \infty)^n$ the density is $p_\theta(x) = \theta^{-n} \mathbf{1}\{x_{(n)} < \theta\}$. It is a function of $\theta$ and of $T(x) = x_{(n)}$, so the maximum is sufficient by @thm:smod-factorization, with $h(x) = \mathbf{1}\{x_{(1)} > 0\}$. For the sample $0.5$, $2$, $1.2$ the likelihood function is $0$ for $\theta \le 2$ and $\theta^{-3}$ for $\theta > 2$. The graph jumps from $0$ to $\frac18$ at $\theta = 2$ and then falls.
:::

::: solution exr:smod-beta
The density is $\frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} x^{a - 1} (1 - x)^{b - 1}$ on $(0, 1)$. Take $\eta = (a, b)$, $T(x) = (\ln x, \ln(1 - x))$ and $h(x) = \frac{1}{x(1 - x)}$ with respect to Lebesgue measure on $(0, 1)$. Then
$$ A(\eta) = \ln \Gamma(\eta_1) + \ln \Gamma(\eta_2) - \ln \Gamma(\eta_1 + \eta_2) . $$
The integral of $x^{\eta_1 - 1} (1 - x)^{\eta_2 - 1}$ is finite exactly when both numbers are positive, so $\Xi = (0, \infty)^2$. By @eq:smod-cumulants
$$ E \ln X = \partial_1 A(a, b) = \frac{\Gamma'(a)}{\Gamma(a)} - \frac{\Gamma'(a + b)}{\Gamma(a + b)} . $$
:::

::: solution exr:smod-exponential-split
The map $(x_1, x_2) \mapsto (x_1, x_1 + x_2)$ has the determinant $1$. So $(X_1, S)$ has the density $b^2 e^{-bs}$ for $0 < x_1 < s$ and $0$ elsewhere. The density of $S$ is the integral over $x_1$, that is, $b^2 s e^{-bs}$. The quotient is $\frac1s$ on $(0, s)$, the uniform density. It does not contain $b$. For a new pair draw $U$ from the uniform law on $(0, 1)$ and take $(sU, s(1 - U))$.
:::

::: solution exr:smod-geometric
We have $p (1 - p)^x = e^{x \ln(1 - p) + \ln p}$. So $\eta = \ln(1 - p)$, $\Xi = (-\infty, 0)$, $h = 1$ with respect to the counting measure, and $A(\eta) = -\ln p = -\ln(1 - e^\eta)$. Then
$$ E X = A'(\eta) = \frac{e^\eta}{1 - e^\eta} = \frac{1 - p}{p} , \qquad \operatorname{Var} X = A''(\eta) = \frac{e^\eta}{(1 - e^\eta)^2} = \frac{1 - p}{p^2} . $$
:::

::: solution exr:smod-one-to-one
1. Let $\kappa$ be the kernel of $T$, let $V = f(T)$, let $D$ be the image of $f$, and fix one value $t_0$. Put $\kappa'(v, B) = \kappa(f^{-1}(v), B)$ for $v \in D$ and $\kappa'(v, B) = \kappa(t_0, B)$ for $v \notin D$. This is a probability kernel, since $D$ and $f^{-1}$ are measurable. The event $V \in C$ is the event $T \in f^{-1}(C)$. So
$$ \begin{aligned} P_\theta(X \in B, \, V \in C) &= \int_{f^{-1}(C)} \kappa(t, B) \, P_\theta^T(dt) = \int_{f^{-1}(C)} \kappa'(f(t), B) \, P_\theta^T(dt) \\ &= \int_C \kappa'(v, B) \, P_\theta^V(dv) . \end{aligned} $$
The kernel $\kappa'$ does not depend on $\theta$, so $V$ is sufficient.
2. Let $T = t_0$ be constant. If $T$ is sufficient, then @eq:smod-sufficient with the whole space as $C$ gives $P_\theta(X \in B) = \kappa(t_0, B)$ for all $\theta$, so all laws are equal. If all laws are equal to $P$, then $\kappa(t_0, \cdot) = P$ is a kernel that serves all $\theta$.
:::

::: solution exr:smod-three-normals
The sum $s = \sum_i x_i$ is sufficient, since $p_\theta(x) = e^{\theta s - n\theta^2/2} \, p_0(x)$. The three laws have the same null sets, and $p_1(x)/p_0(x) = e^{s - n/2}$. So $s$ is a function of this ratio, and it is minimal sufficient by @cor:smod-ratio-test.

It is not complete. Let $\varphi = c_1 \mathbf{1}_{[0, 1)} + c_2 \mathbf{1}_{[1, 2)} + c_3 \mathbf{1}_{[2, 3)} + c_4 \mathbf{1}_{[3, 4)}$. The conditions $E_\theta \varphi(S) = 0$ for $\theta = 0, 1, 2$ are three linear equations for four numbers. So there is a solution that is not $0$. This $\varphi$ is bounded, and $\varphi(S)$ is not $0$ almost surely. So the sum is not even boundedly complete.
:::

::: solution exr:smod-uniform-max
For $0 < t < \theta$ we have $P_\theta(X_{(n)} \le t) = (t/\theta)^n$, so the maximum has the density $n t^{n - 1} \theta^{-n}$ on $(0, \theta)$. Let $E_\theta \varphi(X_{(n)}) = 0$ for all $\theta > 0$. Then
$$ \int_0^\theta \varphi^+(t) \, t^{n - 1} dt = \int_0^\theta \varphi^-(t) \, t^{n - 1} dt < \infty \qquad \text{for all } \theta > 0 . $$
So the measures $\nu_\pm(dt) = \varphi^\pm(t) \, t^{n - 1} dt$ on $(0, \infty)$ agree on each interval $(0, \theta]$, with finite values. These intervals are closed under intersection and generate the Borel sets, so $\nu_+ = \nu_-$. One of the two measures is $0$ on $\{\varphi > 0\}$, the other is $0$ on the complement, so both are $0$. Hence $\varphi = 0$ almost everywhere on $(0, \infty)$, and $\varphi(X_{(n)}) = 0$ almost surely for every $\theta$.
:::

::: solution exr:smod-shifted
Fix $b$ and let only $a$ vary. The density of the sample is
$$ e^{nba} \, \mathbf{1}\{x_{(1)} > a\} \cdot b^n e^{-b \sum_i x_i} , $$
so $X_{(1)}$ is sufficient for this model by @thm:smod-factorization. For $t > a$ we have $P(X_{(1)} > t) = e^{-nb(t - a)}$, so $X_{(1)}$ has the density $nb \, e^{-nb(t - a)}$ on $(a, \infty)$.

*It is complete.* Let $E_a \varphi(X_{(1)}) = 0$ for all $a$. Then the measures $\varphi^\pm(t) \, e^{-nbt} dt$ agree on each half-line $(a, \infty)$, with finite values. So they agree on all intervals $(a, a']$, hence on all Borel sets, and as in the last solution $\varphi = 0$ almost everywhere.

*The second statistic is ancillary.* The sum $\sum_i (X_i - X_{(1)})$ does not change if $a$ is subtracted from all values. So it has the law that belongs to $a = 0$, for every $a$. By @thm:smod-basu the two statistics are independent for every $a$ and the fixed $b$. Since $b$ was arbitrary, they are independent under every law of the model.
:::

::: solution exr:smod-bounded-only
Let $E_\theta \varphi(X) = 0$ for all $\theta$ in $(0, 1)$. This says
$$ \sum_{x = 0}^\infty \varphi(x) \, \theta^x = -\varphi(-1) \, \frac{\theta}{(1 - \theta)^2} = -\varphi(-1) \sum_{x = 0}^\infty x \, \theta^x . $$
Two power series that agree on $(0, 1)$ have the same coefficients, so $\varphi(x) = -x \, \varphi(-1)$ for $x \ge 0$. If $\varphi$ is bounded, then $\varphi(-1) = 0$ and $\varphi = 0$. So $X$ is boundedly complete. For $\varphi(-1) = -1$ we get $\varphi(x) = x$ for all values. So $E_\theta X = 0$ for all $\theta$, the mean of $\lvert X \rvert$ is finite, and $X$ is not $0$. Hence $X$ is not complete.
:::

::: solution exr:smod-space-shapes
We look at $\int e^{\eta x} h(x) \, dx$ near $\infty$ and near $-\infty$.

- For $h(x) = \frac{e^{-\lvert x \rvert}}{1 + x^2}$ the integrand is $\frac{e^{(\eta - 1) x}}{1 + x^2}$ for $x > 0$, which is integrable exactly for $\eta \le 1$. In the same way the part $x < 0$ needs $\eta \ge -1$. So $\Xi = [-1, 1]$.
- Let $h(x) = \frac{e^{-x}}{1 + x^2}$ for $x \ge 0$ and $h(x) = e^x$ for $x < 0$. The first part needs $\eta \le 1$. The second part is $\int_{-\infty}^0 e^{(\eta + 1) x} dx$, which is finite exactly for $\eta > -1$. So $\Xi = (-1, 1]$.
- For $h(x) = \frac{1}{1 + x^2}$ the integral is $\pi$ for $\eta = 0$. For $\eta > 0$ the integrand tends to $\infty$ for $x \to \infty$, and for $\eta < 0$ it does so for $x \to -\infty$. So $\Xi = \{0\}$.
:::

::: solution exr:smod-double-exponential
The ordered sample is sufficient by @ex:smod-ordered. All laws have positive densities, so they have the same null sets. Let $\theta_1, \theta_2, \ldots$ be a list of the rational numbers. The ratio $p_\theta(x)/p_0(x)$ for a rational $\theta$ is a quotient of two members of the sequence in @cor:smod-ratio-test, and it is equal to $e^{-D(\theta)}$ with
$$ D(\theta) = \sum_i \lvert x_i - \theta \rvert - \sum_i \lvert x_i \rvert . $$
So outside a null set the sequence fixes $D(\theta)$ for each rational $\theta$. The function $D$ is piecewise linear, and to the right of $\theta$ its slope is the number of the $x_i \le \theta$ minus the number of the $x_i > \theta$. Let $r(\theta)$ be the number of the $x_i \le \theta$. For a rational $\theta$
$$ 2 r(\theta) - n = \lim_{m \to \infty} m \Big( D\big( \theta + \tfrac1m \big) - D(\theta) \Big) , $$
which is a measurable function of the sequence. For $1 \le j \le n$ the value $x_{(j)}$ is the infimum of all rational $\theta$ with $r(\theta) \ge j$. An infimum over a countable set is measurable: $x_{(j)} < c$ holds if and only if $r(\theta) \ge j$ for some rational $\theta < c$. So the ordered sample is a measurable function of the sequence, and @cor:smod-ratio-test shows that it is minimal sufficient.
:::

::: solution exr:smod-subfamily
The identity $T(x) = x$ is sufficient for every model, with the unit mass at $t$ as the kernel. For $\{P_1, P_2\}$ both laws have the same null sets, and the ratio $P_1(x)/P_2(x)$ is $\frac32$ at $0$ and $\frac34$ at $1$. The set $\{2, 3\}$ is null for this model. So outside a null set $x$ is a function of the ratio, and $T$ is minimal sufficient for $\{P_1, P_2\}$ by @cor:smod-ratio-test.

Now take all three laws and $S(x) = \min(x, 2)$. It is sufficient: the kernel is the unit mass at $0$ and at $1$, and for $t = 2$ it gives $2$ and $3$ the chance $\frac12$ each. But $T$ is not a function of $S$ outside a null set, since $2$ and $3$ have positive chances under $P_3$ and $S(2) = S(3)$. So $T$ is not minimal. In part 2 of @thm:smod-minimal-ratio the subfamily must have the null sets of the whole model. Here $\{2, 3\}$ is null for $P_1$ and $P_2$ and not for $P_3$.

The statistic $S$ is minimal sufficient. The sequence $P_1, P_2, P_3, P_3, \ldots$ gives $P^* = \frac12 P_1 + \frac14 P_2 + \frac14 P_3$. The density $\frac{dP_1}{dP^*}$ is $\frac32$ at $0$, $\frac65$ at $1$, and $0$ at $2$ and $3$. These are three different numbers, so $S$ is a function of this density, and @cor:smod-ratio-test applies.
:::

::: solution exr:smod-koopman
1. Let $g$ be a continuous real function on an open disc with the centre $c$, and take a circle about $c$ with a radius $r > 0$ inside the disc. Let $f(t) = g(c + r(\cos t, \sin t))$ and $k(t) = f(t) - f(t + \pi)$. Then $k(\pi) = f(\pi) - f(2\pi) = -k(0)$. So the continuous function $k$ has a zero $t$ in $[0, \pi]$. The function $g$ has the same value at two opposite points of the circle, and it is not one-to-one.
2. The hypothesis says that $\sum_i q_P(x_i)$ is a function of $T(x)$ for each $P$, since it is the logarithm of the ratio. Suppose that $q_P'(x) \, q_R'(y) \ne q_P'(y) \, q_R'(x)$ for some $P$, $R$, $x$ and $y$. Fix $c \in I$ and put $x_3 = \cdots = x_n = c$. Consider the map
$$ \Phi(u, v) = \big( q_P(u) + q_P(v), \ q_R(u) + q_R(v) \big) \qquad (u, v \in I) . $$
It has continuous partial derivatives. The determinant of its derivative at $(x, y)$ is $q_P'(x) \, q_R'(y) - q_P'(y) \, q_R'(x) \ne 0$. By @thm:inverse-function $\Phi$ is one-to-one on an open disc about $(x, y)$. But $\Phi(u, v)$ is a function of $T(u, v, c, \ldots, c)$, because the other terms of the sums are constant. So the continuous real function $(u, v) \mapsto T(u, v, c, \ldots, c)$ is one-to-one on this disc. This contradicts part 1.
3. If $q_P' = 0$ on $I$ for all $P$, then each ratio $p_P/p_{P_0}$ is constant. The constant is $1$, since both densities have the integral $1$, so $\mathcal{P}$ has one law and the claim holds. Otherwise choose $R \in \mathcal{P}$ and $y \in I$ with $q_R'(y) \ne 0$. By part 2 $q_P'(x) = a(P) \, q_R'(x)$ for all $x \in I$, with $a(P) = q_P'(y)/q_R'(y)$. Integrate over $x$: there is a constant $c(P)$ with $q_P = a(P) \, q_R + c(P)$. So
$$ p_P(x) = \exp\big( a(P) \, q_R(x) + c(P) \big) \, p_{P_0}(x) . $$
This is an exponential family with the statistic $q_R$, the function $h = p_{P_0}$ and the natural parameter $a(P)$.
:::

::: solution exr:smod-fit-compute
The ten counts have the mean $3.6$ and the sum of squares $150$, so the variance is $\frac{150 - 10 \cdot 3.6^2}{9} = 2.27$. For the Poisson law the variance is equal to the mean, so a value near $3.6$ would be usual, and $2.27$ is not large. All sets have the same sum. So a large variance is the same as a large sum of squares, and the program can compare whole numbers. With $100{,}000$ new sets the $p$-value is about $0.81$: about four of five new sets have a variance of at least $2.27$. The data give no evidence against one constant rate. The standard error of the simulation is about $\sqrt{0.81 \cdot 0.19 / 100{,}000} = 0.0012$, so another seed changes the result by a few units of the third decimal. The exact value is $0.8072$.
:::

::: solution exr:smod-lean
The condition $f(T(y)) = f(T(x))$ is the same as $T(y) = T(x)$. So the kernel $\kappa'(v, x) = \kappa(T(x), x)$ works, and it does not need the value $v$.

```lean
example {Θ X 𝒯 𝒱 : Type*} [Fintype X] [DecidableEq 𝒯] [DecidableEq 𝒱]
    (P : Θ → X → ℝ) (T : X → 𝒯) (f : 𝒯 → 𝒱) (hf : Function.Injective f)
    (h : ∃ κ : 𝒯 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with T y = T x, P θ y) * κ (T x) x) :
    ∃ κ : 𝒱 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with f (T y) = f (T x), P θ y) * κ (f (T x)) x := by
  obtain ⟨κ, hκ⟩ := h
  refine ⟨fun _ x => κ (T x) x, fun θ x => ?_⟩
  simp only [hf.eq_iff]
  exact hκ θ x
```
:::
