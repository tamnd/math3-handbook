---
title: Hörmander's theorem
---

Now the domain enters, by its exhaustion function. We begin with the right side of the estimate.

## The size of f

Let $\varphi \in C^\infty(\Omega)$ be real with a positive definite Levi form at each point. In one variable the right side of the estimate was the integral of $\lvert f \rvert^2 / \varphi_{z \bar z}$. In several variables we divide by a matrix. Let $\varphi^{j \bar k}$ be the numbers with $\sum_k \varphi^{j \bar k} \varphi_{l \bar k} = \delta_{jl}$, that is, 1 for $j = l$ and 0 if not. For a $(0, 1)$-form $f$ we put
$$ \lvert f \rvert_\varphi^2 = \sum_{j,k=1}^n \varphi^{j \bar k} \, \bar f_j f_k . $$ {#eq:dbar-levi-norm}
For $\varphi = t \lvert z \rvert^2$ this is $\lvert f \rvert^2 / t$.

::: lemma lem:dbar-levi-norm (The norm for a Levi form) {lean="none: not in Mathlib"}
At each point and for all $g = (g_1, \ldots, g_n) \in \mathbb{C}^n$
$$ \Big\lvert \sum_{j=1}^n \bar f_j \, g_j \Big\rvert^2 \le \lvert f \rvert_\varphi^2 \; \sum_{j,k=1}^n \varphi_{j \bar k} \, g_j \bar g_k , $$ {#eq:dbar-levi-cauchy}
and $\lvert f \rvert_\varphi^2$ is the least number with this property. If $\Lambda$ is the largest eigenvalue of the matrix $(\varphi_{j \bar k})$, then $\lvert f \rvert^2 \le \Lambda \, \lvert f \rvert_\varphi^2$.
:::

::: proof
The Levi form belongs to the inner product $[v, g] = \sum_{j,k} \varphi_{j \bar k} \, g_j \bar v_k$ on $\mathbb{C}^n$. Let $v$ be the vector with $\bar v_k = \sum_l \varphi^{l \bar k} \bar f_l$. Then $\sum_k \varphi_{j \bar k} \, \bar v_k = \bar f_j$, so $[v, g] = \sum_j \bar f_j \, g_j$ for all $g$. The inverse matrix is Hermitian too, so $v_j = \sum_k \varphi^{j \bar k} f_k$ and
$$ [v, v] = \sum_{j=1}^n \bar f_j \, v_j = \lvert f \rvert_\varphi^2 . $$
Now @eq:dbar-levi-cauchy is the Cauchy-Schwarz inequality $\lvert [v, g] \rvert^2 \le [v, v] \, [g, g]$. For $g = v$ both sides are equal. For $g = f$ we get $\lvert f \rvert^4 \le \lvert f \rvert_\varphi^2 \, \Lambda \, \lvert f \rvert^2$.
:::

So $\lvert f \rvert_\varphi^2$ is also the maximum of $\lvert \sum \bar f_j g_j \rvert^2 / L_\varphi(z; g)$ over $g \ne 0$. Hence $\lvert f \rvert_\varphi$ gets smaller if the Levi form gets larger.

## The theorem

::: theorem thm:dbar-hormander (Hörmander's $L^2$ theorem) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, and let $\varphi \in C^\infty(\Omega)$ be a real function whose Levi form is positive definite at each point. Let $f$ be a $(0, 1)$-form with measurable coefficients and, with $\lvert f \rvert_\varphi$ of @lem:dbar-levi-norm,
$$ \int_\Omega \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, d\lambda < \infty , \qquad \bar\partial f = 0 \ \text{ in the sense of distributions.} $$
Then there is $u \in L^2(\Omega, \varphi)$ with $\bar\partial u = f$ in the sense of distributions and
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_\Omega \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-hormander}
:::

This is **Hörmander's $L^2$ theorem** [@hormander1965; @hormander1990]. The set $\Omega$ need not be connected or bounded, and $\Omega = \mathbb{C}^n$ is allowed. By @lem:dbar-levi-norm the coefficients of $f$ are in $L^2_{\mathrm{loc}}(\Omega)$, since $\Lambda$ and $e^\varphi$ are bounded on compact sets. So $\bar\partial f$ has a sense. The proof has four steps.

1. Take a smooth exhaustion function $p$, the sets $\Omega_a = \{ z \in \Omega : p(z) < a \}$, and cut-off functions with $\psi = 0$ on $\Omega_{a+1}$.
2. Replace $\varphi$ by $\varphi + \chi(p)$, with a convex function $\chi$ that is 0 up to $a$ and grows fast after that, as in @fig:dbar-layers.
3. Use the basic estimate and @lem:dbar-functional. This gives a solution $u_a$ on $\Omega$ with a bound on $\Omega_a$.
4. Let $a \to \infty$ and take a weak limit.

::: figure fig:dbar-layers {fig=n15-dbar-layers width=0.8}
The sets $\Omega_a$ and $\Omega_{a+1}$ in $\Omega$. On $\Omega_a$ the weight is $\varphi$. Outside $\Omega_a$ the function $\chi(p)$ grows, and outside $\Omega_{a+1}$ also $\psi$ can be positive.
:::

::: proof
Let $N^2$ be the right side of @eq:dbar-hormander, and let $a > 0$ and $\varepsilon > 0$ be fixed at first.

**Step 1.** By @thm:plsh-exhaustion there is $p \in C^\infty(\Omega)$ with a positive definite Levi form such that $\{ p \le c \}$ is compact for each $c$. Take $\eta_\nu$ and $\psi$ from @lem:dbar-cutoffs for $K = \{ p \le a + 1 \}$. So $\psi = 0$ on $\Omega_{a+1}$, as in @fig:dbar-layers.

**Step 2.** Let $\Lambda(z)$ be the largest eigenvalue of $(\varphi_{j \bar k}(z))$, and let $\mu(z) > 0$ be the least eigenvalue of the matrix of $p$. Both are continuous. We look for $\chi \in C^\infty(\mathbb{R})$ with $\chi = 0$ on $(-\infty, a]$, $\chi' \ge 0$, $\chi'' \ge 0$ and, at all points with $p \ge a + 1$,
$$ \chi(p) \ge 2 \psi + \log(1 + \Lambda) , \qquad \chi'(p) \, \mu \ge \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 . $$ {#eq:dbar-chi}
For $t \in \mathbb{R}$ let $m(t)$ be the sum of the maxima of $2\psi + \log(1 + \Lambda)$ and of $(1 + \frac1\varepsilon) \lvert \partial \psi \rvert^2 / \mu$ on the compact set $\{ p \le t \}$, and 0 if this set is empty. This is a finite increasing function of $t$. There is $h \in C^\infty(\mathbb{R})$, increasing, with $h = 0$ on $(-\infty, a]$ and $h(t) \ge 2 m(t + 1)$ for $t \ge a + \frac12$: we add smooth steps, one on each interval of length $\frac12$. Let $\chi(t) = \int_a^t h(s) \, ds$ for $t \ge a$ and 0 for $t < a$. For $t \ge a + 1$ we have $\chi'(t) = h(t) \ge m(t)$, and $\chi(t) \ge \int_{t - 1/2}^t h \ge m(t)$. This gives @eq:dbar-chi.

Let $\Phi = \varphi + \chi(p)$. We take the weights
$$ \varphi_1 = \Phi - 2 \psi , \qquad \varphi_2 = \Phi - \psi , \qquad \varphi_3 = \Phi $$
and the operators $T$ and $S$ for them, with $q = 1$. By @eq:plsh-levi-chi the Levi form of $\chi(p)$ is at least $\chi'(p) \, \mu \, \lvert w \rvert^2$. Where $p < a + 1$, we have $\psi = 0$ and $\partial \psi = 0$. So on all of $\Omega$
$$ L_\Phi(z; w) - \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 \lvert w \rvert^2 \ge L_\varphi(z; w) \ge 0 . $$ {#eq:dbar-absorbed}

**Step 3.** *The form $f$ is in $\ker S$.* On $\{ p \ge a + 1 \}$ we have $\lvert f \rvert^2 e^{-\varphi_2} \le \Lambda \, \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, e^{\psi - \chi(p)} \le \lvert f \rvert_\varphi^2 \, e^{-\varphi}$ by @eq:dbar-chi. On the compact set $\{ p \le a + 1 \}$ the function $\Lambda$ is bounded. So $f \in L^2_{(0,1)}(\Omega, \varphi_2)$, and $\bar\partial f = 0$ means $f \in \operatorname{dom} S$ and $S f = 0$.

*The dual inequality.* Let $g \in \operatorname{dom} T^* \cap \ker S$. By part 2 of @cor:dbar-estimate, for the weight $\Phi$, and by @eq:dbar-absorbed
$$ \int_\Omega L_\varphi(z; g(z)) \, e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* g \rVert_{\varphi_1}^2 . $$
Since $2\psi \le \chi(p)$ on $\Omega$, we have $e^{-\varphi_2} = e^{-\varphi - \chi(p) + \psi} \le e^{-\varphi/2} \, e^{-\Phi/2}$. With @eq:dbar-levi-cauchy and the Cauchy-Schwarz inequality for integrals
$$ \lvert (f, g)_{\varphi_2} \rvert^2 \le \left( \int_\Omega \lvert f \rvert_\varphi \, L_\varphi(z; g)^{1/2} \, e^{-\varphi/2} e^{-\Phi/2} \, d\lambda \right)^2 \le N^2 \int_\Omega L_\varphi(z; g) \, e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, N^2 \, \lVert T^* g \rVert_{\varphi_1}^2 . $$ {#eq:dbar-dual-hormander}
By @lem:dbar-functional there is $u_a$ on $\Omega$ with $\bar\partial u_a = f$ and $\lVert u_a \rVert_{\varphi_1}^2 \le (1 + \varepsilon) N^2$. On $\Omega_a$ we have $\varphi_1 = \varphi$, so
$$ \int_{\Omega_a} \lvert u_a \rvert^2 e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, N^2 . $$ {#eq:dbar-local-bound}

**Step 4.** For $m = 1, 2, \ldots$ take $a = m$ and $\varepsilon = \frac1m$, and write $u_m$ for the solution. Fix $b \in \mathbb{N}$. For $m \ge b$ the functions $u_m$ are bounded in the separable Hilbert space $L^2(\Omega_b, \varphi)$. By @prop:wtop-sequential a subsequence converges weakly there. A diagonal sequence $(u_{m_i})$ does this for all $b$. The limits for $b$ and $b + 1$ agree on $\Omega_b$, so they are one function $u$ on $\Omega$. By @cor:wtop-lower-semicontinuous
$$ \int_{\Omega_b} \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \liminf_{i \to \infty} \int_{\Omega_b} \lvert u_{m_i} \rvert^2 e^{-\varphi} \, d\lambda \le N^2 . $$
Let $b \to \infty$ and use @thm:mct-monotone: this is @eq:dbar-hormander.

*The equation.* Let $\beta \in C^\infty_c(\Omega)$. Its support lies in some $\Omega_b$, and $\bar\partial_j \beta$ is the product of $e^{-\varphi}$ and a function in $L^2(\Omega_b, \varphi)$. So $- \int u_{m_i} \, \bar\partial_j \beta \, d\lambda = \int f_j \, \beta \, d\lambda$ stays true for the weak limit.
:::

In @fig:dbar-limit the solutions are bounded on larger and larger sets. The minimal solution of @def:dbar-minimal satisfies the bound too.

::: figure fig:dbar-limit {fig=n15-dbar-limit width=0.75}
A sketch: three solutions $u_1, u_2, u_3$ on an interval that stands for $\Omega$. The solution $u_m$ can be large outside $\Omega_m$.
:::

## A degenerate Levi form

If the weight is only plurisubharmonic, its Levi form can be 0 in some directions, and there is no inverse matrix. We use the second description of $\lvert f \rvert_\varphi^2$.

::: corollary cor:dbar-degenerate (A weight with a semidefinite Levi form) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex and $\varphi \in C^\infty(\Omega)$ plurisubharmonic. Let $f$ be a $(0, 1)$-form with measurable coefficients, and let $H \ge 0$ be a measurable function on $\Omega$ such that for almost all $z$
$$ \Big\lvert \sum_{j=1}^n \bar f_j(z) \, w_j \Big\rvert^2 \le H(z) \sum_{j,k=1}^n \varphi_{j \bar k}(z) \, w_j \bar w_k \qquad \text{for all } w \in \mathbb{C}^n . $$ {#eq:dbar-h-condition}
If $\int_\Omega H e^{-\varphi} d\lambda < \infty$ and $\bar\partial f = 0$ in the sense of distributions, then there is $u \in L^2(\Omega, \varphi)$ with
$$ \bar\partial u = f \qquad \text{and} \qquad \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_\Omega H \, e^{-\varphi} \, d\lambda . $$
:::

::: proof
With $w = f(z)$ we get $\lvert f \rvert^2 \le \Lambda H$. So the coefficients are in $L^2_{\mathrm{loc}}(\Omega)$. For $s > 0$ let $\varphi_s = \varphi + s \lvert z \rvert^2$. Its Levi form is that of $\varphi$, which is $\ge 0$ by @prop:plsh-levi-form, plus $s \lvert w \rvert^2$. So it is positive definite, and $\lvert f \rvert_{\varphi_s}^2 \le H$ by @lem:dbar-levi-norm. @thm:dbar-hormander gives $u_s$ with $\bar\partial u_s = f$ and
$$ \int_\Omega \lvert u_s \rvert^2 e^{-\varphi - s \lvert z \rvert^2} \, d\lambda \le \int_\Omega H \, e^{-\varphi - s \lvert z \rvert^2} \, d\lambda \le \int_\Omega H \, e^{-\varphi} \, d\lambda . $$
So the functions $v_s = u_s \, e^{-s \lvert z \rvert^2 / 2}$ are bounded in $L^2(\Omega, \varphi)$. For a sequence $s \to 0$ they converge weakly to some $u$, whose norm has the same bound. For $\beta \in C^\infty_c(\Omega)$ we have $\int u_s \, \bar\partial_j \beta \, d\lambda = \int v_s \, e^{s \lvert z \rvert^2 / 2} \, \bar\partial_j \beta \, d\lambda \to \int u \, \bar\partial_j \beta \, d\lambda$, since $e^{s \lvert z \rvert^2/2} \to 1$ uniformly on the support of $\beta$. So $\bar\partial u = f$.
:::

In the language of $(1, 1)$-forms the condition @eq:dbar-h-condition says $i \bar f \wedge f \le H \, i \partial \bar\partial \varphi$. For $n = 1$ it is $\lvert f \rvert^2 \le H \varphi_{z \bar z}$.

::: check chk:dbar-theorem
1. Where does the proof of @thm:dbar-hormander use that $\Omega$ is pseudoconvex?
2. Why do we need the term $\log(1 + \Lambda)$ in @eq:dbar-chi?
3. Let $n = 2$ and $\varphi = \lvert z_1 \rvert^2 + 2 \lvert z_2 \rvert^2$. Compute $\lvert f \rvert_\varphi^2$ for $f = 3 \, d\bar z_1 + 4 \, d\bar z_2$.
4. Let $n = 2$ and $\varphi = \lvert z_1 \rvert^2$. For which constant forms $f$ is there a function $H$ as in @cor:dbar-degenerate?
:::
