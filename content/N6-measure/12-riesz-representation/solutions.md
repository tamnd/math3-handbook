---
title: Solutions
---

## Check yourself

::: answer chk:rmk-radon
1. $\mu((0, 1]) = 1$, from the point $1$. The open set $U = (0, 2)$ contains $(0, 1]$ and has $\mu(U) = 1$.
2. Each set is the union of its finite subsets, which are compact, and the measures of the finite subsets of an infinite set are not bounded.
3. In the step $\mu(U \setminus E) = \mu(U) - \mu(E)$. If $\mu(E) = \infty$, this difference has no meaning.
:::

::: answer chk:rmk-cc
1. No. It is never $0$, so its support is $\mathbb{R}$, which is not compact.
2. Let $f$ be $1$ on $[0, 1]$, $0$ outside $(-\frac12, \frac32)$ and linear between. Its support is $[-\frac12, \frac32]$.
3. $K \subseteq \{f = 1\} \subseteq \operatorname{supp} f$, and $\operatorname{supp} f \subseteq U$ by the definition of $f \prec U$.
:::

::: answer chk:rmk-functionals
1. No. A function $f \ge 0$ in $C_c(\mathbb{R})$ with $f(0) = 0$ and $f(1) = 1$ gives $\Lambda f = -1$.
2. $\Lambda 1 = \int_0^1 2x \, dx + \frac12 = \frac32$ and $\Lambda g = \int_0^1 2x^2 \, dx + \frac14 = \frac{11}{12}$.
3. Let $\varphi$ be $1$ on $[0, 2]$, $0$ outside $(-\frac12, \frac52)$ and linear between. Then $\Lambda \varphi = \varphi(0) + \varphi(1) + \varphi(2) = 3$, so $|\Lambda f| \le 3 \lVert f \rVert_X$ when $\operatorname{supp} f \subseteq [0, 2]$.
:::

::: answer chk:rmk-theorem
1. $\mu((-1, 1)) = 1$: a function $f \prec (-1, 1)$ with $f(0) = 1$ exists. $\mu((0, 1)) = 0$: each $f \prec (0, 1)$ has $f(0) = 0$. So $\mu = \delta_0$ on these sets.
2. Both are at most $1$, and at each point one of them is $0$, since $\operatorname{supp} g \subseteq U \setminus \operatorname{supp} f$.
3. $K_0 = [-1, 1]$, $K_1 = [-\frac12, \frac12]$ and $K_2 = \{0\}$, of measures $2$, $1$, $0$. The bounds are $\frac12 (1 + 0) = \frac12$ and $\frac12 (2 + 1) = \frac32$, and $\Lambda f = 1$ lies between.
:::

::: answer chk:rmk-regularity
1. $U$ is the union of the sets $[\frac1k, 1 - \frac1k]$ for $k \ge 3$.
2. It gives the compact set $[0, 1]$ the measure $\infty$.
3. $\lVert \mathbf{1}_{U \setminus K} \rVert_\infty = 1$ whenever $\mu(U \setminus K) > 0$, so the bound does not become small.
:::

::: answer chk:rmk-dual
1. $\{|f| \ge \varepsilon\}$ is a closed bounded interval or empty, so $f \in C_0(\mathbb{R})$. The function $\sin x$ is not: $\{|\sin x| \ge \frac12\}$ is not bounded.
2. $\mu = 2 \delta_0$ and $\lVert \Lambda \rVert = \mu(\mathbb{R}) = 2$.
3. $\delta_0$, since $\frac12 (f(-1/n) + f(1/n)) \to f(0)$ for every continuous $f$.
:::

::: answer chk:rmk-haar
1. $\int_1^e dx/x = 1$, and $3E = [3, 3e]$ has $\int_3^{3e} dx/x = 1$ too.
2. Yes. It is a Radon measure (@ex:rmk-radon-examples), and $\#(k + E) = \#E$.
3. $\mu(E) = \int_E dx/|x|$ on $\mathbb{R} \setminus \{0\}$.
:::

## Exercises

::: solution exr:rmk-which-radon
Every open set of $\mathbb{R}$ is $\sigma$-compact, so by @thm:rmk-regular a Borel measure is a Radon measure exactly when it is finite on compact sets. (a) Yes: $\delta_0(K) + m(K) \le 1 + m(K) < \infty$. (b) Yes: a compact set holds finitely many integers. (c) No: $\mu([-1, 1]) = 2 \int_0^1 x^{-2} \, dx = \infty$.
:::

::: solution exr:rmk-urysohn-explicit
The function is $0$ for $x \le -\frac12$ and for $x \ge 2$, and $1$ on $[0, 1]$. For $-\frac12 \le x \le 0$, $d(x, \mathbb{R} \setminus V) = x + \frac12$ and $d(x, K) = -x$, so $f(x) = 2x + 1$. For $1 \le x \le 2$, $d(x, \mathbb{R} \setminus V) = 2 - x$ and $d(x, K) = x - 1$, so $f(x) = 2 - x$. So $0 \le f \le 1$, $f = 1$ on $K$, and $\operatorname{supp} f = [-\frac12, 2]$ is compact and lies in $(-1, 3)$.
:::

::: solution exr:rmk-not-positive
(a) Positive. (b) Not positive: a function $f \ge 0$ with support in $(-1, 0)$ and $f \ne 0$ gives a negative value. (c) Not positive: $f(x) = \max(0, 1 - |x|/r)$ gives $r - 1 < 0$ for $r < 1$.
:::

::: solution exr:rmk-sum-measure
Let $\nu = \mu_1 + c \mu_2$. It is finite on compact sets, and $\int f \, d\nu = \int f \, d\mu_1 + c \int f \, d\mu_2$, first for simple functions, then by monotone convergence for $f \ge 0$, then for $f \in C_c(X)$ by linearity. So $\nu$ represents $\Lambda_1 + c \Lambda_2$. It is outer regular on $E$: if $\nu(E) < \infty$ and $c > 0$, take open $U_i \supseteq E$ with $\mu_i(U_i) < \mu_i(E) + \varepsilon$, and $U = U_1 \cap U_2$. Then $\nu(U) < \nu(E) + (1 + c) \varepsilon$. It is inner regular on an open $U$: compact sets $K_i \subseteq U$ with $\mu_i(K_i)$ near $\mu_i(U)$, or large if $\mu_i(U) = \infty$, give the compact set $K_1 \cup K_2$. So $\nu$ is a Radon measure, and it is the measure of $\Lambda_1 + c \Lambda_2$ by the uniqueness in @thm:rmk-riesz.
:::

::: solution exr:rmk-compact-space
Every closed subset of $X$ is compact, so $C_c(X)$ holds every continuous function, among them $1$. From $-\lVert f \rVert_X \le f \le \lVert f \rVert_X$ we get $|\Lambda f| \le \lVert f \rVert_X \Lambda 1$, with equality for $f = 1$. So $\lVert \Lambda \rVert = \Lambda 1$. Finally $\mu(X) = \int 1 \, d\mu = \Lambda 1$.
:::

::: solution exr:rmk-haar-positive-reals
Let $f = 0$ outside $[a, b] \subseteq (0, \infty)$. The substitution $x = e^t$, $dx/x = dt$, of the Riemann integral gives
$$ \int_0^\infty f(cx) \, \frac{dx}{x} = \int_{\mathbb{R}} f(c e^t) \, dt = \int_{\mathbb{R}} f(e^{t + \log c}) \, dt = \int_{\mathbb{R}} f(e^u) \, du = \int_0^\infty f(x) \, \frac{dx}{x} , $$
with $u = t + \log c$. Lebesgue measure is not invariant: $m([1, 2]) = 1$, but $m(2 \cdot [1, 2]) = m([2, 4]) = 2$.
:::

::: solution exr:rmk-weak-riemann
Let $f$ be Lipschitz with constant $L$. For $\nu_n$, each cell gives at most $\int_{(k-1)/n}^{k/n} L (x - \frac{k-1}{n}) \, dx = \frac{L}{2n^2}$, so the error is at most $\frac{L}{2n}$. For $\rho_n$, the distance to the midpoint gives $\frac{L}{4n^2}$ per cell and $\frac{L}{4n}$ in all. The weak limits follow as in the proof of @prop:rmk-riemann-sums. For $f(x) = x^2$,
$$ \int f \, d\nu_n = \frac{(n - 1)(2n - 1)}{6 n^2} = \frac13 - \frac1{2n} + \frac1{6n^2} , \qquad \int f \, d\rho_n = \frac1{n^3} \sum_{k=1}^{n} \Big( k - \frac12 \Big)^2 = \frac13 - \frac1{12 n^2} . $$
The errors are $\frac1{2n} - \frac1{6n^2}$ and $\frac1{12 n^2}$.
:::

::: solution exr:rmk-dirac-limit
For a bounded continuous $f$, $\int f \, d\delta_{1/n} = f(1/n) \to f(0)$. If $f \in C_c(\mathbb{R})$, then $f(n) = 0$ for large $n$. Suppose that $\delta_n$ converges weakly to a finite Radon measure $\mu$. Then $\int f \, d\mu = 0$ for every $f \in C_c(\mathbb{R})$, so $\mu = 0$ by the uniqueness in @thm:rmk-riesz. But $f = 1$ gives $\mu(\mathbb{R}) = \lim_n 1 = 1$.
:::

::: solution exr:rmk-cc-dense-l1
Since $m(\mathbb{Q}) = 0$, we have $f = 0$ almost everywhere for $m$, but $f(0) = 1$ counts for $\delta_0$. Let $g(x) = \max(0, 1 - |x|/r)$. Then $\int |f - g| \, d\mu = |1 - g(0)| + \int |f - g| \, dm = 0 + \int g \, dm = r$. Take $r < \varepsilon$.
:::

::: solution exr:rmk-cc-not-dense-linf
Suppose that $d = \lVert \mathbf{1}_{[0, \infty)} - g \rVert_\infty < \frac12$. The set $A$ of the $x > 0$ with $|1 - g(x)| \le d$ is closed in $(0, \infty)$, since $g$ is continuous, and its complement in $(0, \infty)$ is a null set, so $A$ is dense. So $A = (0, \infty)$, and $|1 - g(0)| \le d$ by continuity. In the same way $|g(0)| \le d$. Then $1 \le |1 - g(0)| + |g(0)| \le 2d < 1$, which is false. In particular this holds for each $g \in C_c(\mathbb{R})$.
:::

::: solution exr:rmk-dual-signed
$\nu = \delta_0 - \delta_1$, with $\nu^+ = \delta_0$ and $\nu^- = \delta_1$, so $|\nu| = \delta_0 + \delta_1$ and $|\nu|(\mathbb{R}) = 2$. This $|\nu|$ is a Radon measure by @thm:rmk-regular. Since $|\Lambda f| \le 2 \lVert f \rVert_X$, $\lVert \Lambda \rVert \le 2$. The function $f(x) = \max(0, 1 - 2|x|) - \max(0, 1 - 2|x - 1|)$ has $\lVert f \rVert_X = 1$ and $\Lambda f = 2$. So $\lVert \Lambda \rVert = 2 = |\nu|(\mathbb{R})$.
:::

::: solution exr:rmk-support
A point $x$ is not in $S$ exactly when some open set $U \ni x$ has $\mu(U) = 0$. So $X \setminus S$ is the union $W$ of the open sets of measure $0$, and it is open. A compact set $K \subseteq W$ is covered by finitely many open sets of measure $0$, so $\mu(K) = 0$. Inner regularity on $W$ gives $\mu(W) = 0$. For $m$ on $\mathbb{R}$, every nonempty open set has positive measure, so $S = \mathbb{R}$. For $\delta_x$, $S = \{x\}$. For $\mu_n$ on $[0, 1]$, $S = \{\frac1n, \frac2n, \dots, 1\}$.
:::

::: solution exr:rmk-lusin
Step 1. Let $0 \le f < 1$, with $f = 0$ outside a compact set $C$. Let $s_0 = 0$ and $s_k = \lfloor 2^k f \rfloor / 2^k$. Then $s_k - s_{k-1}$ takes only the values $0$ and $2^{-k}$, so it is $2^{-k} \mathbf{1}_{T_k}$ for a Borel set $T_k \subseteq C$, and $f = \sum_k 2^{-k} \mathbf{1}_{T_k}$, since $0 \le f - s_k < 2^{-k}$. By @thm:rmk-urysohn-lch there is an open $V \supseteq C$ with compact closure. @prop:rmk-inner-finite and outer regularity give compact sets $C_k$ and open sets $V_k$ with $C_k \subseteq T_k \subseteq V_k \subseteq V$ and $\mu(V_k \setminus C_k) < 2^{-k} \varepsilon$. Take $h_k$ with $C_k \prec h_k \prec V_k$, and let $g = \sum_k 2^{-k} h_k$. The series converges uniformly, so $g$ is continuous, and $g = 0$ outside $V$, so $g \in C_c(X)$. Outside $V_k \setminus C_k$ we have $h_k = \mathbf{1}_{T_k}$. So $g = f$ outside $\bigcup_k (V_k \setminus C_k)$, a set of measure less than $\varepsilon$.

Step 2. Let $f = 0$ outside $A$ with $\mu(A) < \infty$. The sets $A \cap \{|f| > M\}$ decrease to $\varnothing$ as $M \to \infty$, so one of them has measure less than $\varepsilon/3$. By @prop:rmk-inner-finite there is a compact $C \subseteq A$ with $\mu(A \setminus C) < \varepsilon/3$. Let $f_1 = f \mathbf{1}_{C \cap \{|f| \le M\}}$, which equals $f$ outside a set of measure less than $2 \varepsilon/3$. Apply step 1 with $\varepsilon/6$ to $f_1^+/(2M)$ and $f_1^-/(2M)$, which take values in $[0, \frac12]$. This gives $g^+$ and $g^-$, and $g = 2M (g^+ - g^-)$ equals $f_1$ outside a set of measure less than $\varepsilon/3$.
:::

::: solution exr:rmk-weak-cdf
Fix $x$ and $h > 0$. Let $g$ be $1$ on $(-\infty, x]$, $0$ on $[x + h, \infty)$ and linear between, and let $G(y) = g(y + h)$. Both are bounded and continuous, and $G \le \mathbf{1}_{(-\infty, x]} \le g$. So
$$ \begin{aligned} F(x - h) &\le \int G \, d\mu = \lim_n \int G \, d\mu_n \le \liminf_n F_n(x) \\ &\le \limsup_n F_n(x) \le \lim_n \int g \, d\mu_n = \int g \, d\mu \le F(x + h) . \end{aligned} $$
Let $h \to 0$. If $F$ is continuous at $x$, both ends tend to $F(x)$.
:::

::: solution exr:rmk-riesz1909
For $a < t < b$ the ramps $h_{t, n}$ of @eq:bv-riesz-ramp decrease to $\mathbf{1}_{[a, t]}$ as $n \to \infty$, and $0 \le h_{t, n} \le 1$, which is integrable since $\mu([a, b]) < \infty$. By the dominated convergence theorem, $\alpha(t) = \lim_n \Lambda h_{t, n} = \lim_n \int h_{t, n} \, d\mu = \mu([a, t])$. Also $\alpha(b) = \Lambda 1 = \mu([a, b])$. Since $\alpha(a) = 0$, a point mass at $a$ shows as a jump of $\alpha$ at $a$ from the right: $\lim_{t \downarrow a} \alpha(t) = \mu(\{a\})$, by @thm:salg-continuity.
:::

::: solution exr:rmk-haar1933
Let $k$ translates of $V_N$ cover $[0, a]$. Their union is an open set that contains $[0, a]$, so it contains $[-\eta, a + \eta]$ for some $\eta > 0$, and $k/N \ge a + 2\eta > a$. So $k \ge \lfloor aN \rfloor + 1$. Conversely, let $k = \lfloor aN \rfloor + 1$, so $k/N > a$. For small $\eta > 0$ the translates by $-\eta + j (\frac1N - \eta)$, $j = 0, \dots, k - 1$, overlap and cover $(-\eta, k/N - k \eta)$, which contains $[0, a]$. Let $K$ be the union of disjoint closed intervals $[a_i, b_i]$, $i = 1, \dots, q$. When $1/N$ is less than every gap between them, a translate of $V_N$ meets at most one of them. So $(K : V_N) = \sum_i (\lfloor (b_i - a_i) N \rfloor + 1)$, and
$$ \frac{(K : V_N)}{([0, 1] : V_N)} = \frac{\sum_i (\lfloor (b_i - a_i) N \rfloor + 1)}{N + 1} \to \sum_i (b_i - a_i) = m(K) . $$
:::

::: solution exr:rmk-compute
The Go program gives the bounds $0.375$ and $2.875$ for $k = 2$, and $1.49890137$ and $2.50036621$ for $k = 12$. They are $\frac32 (1 - 3h)$ and $\frac32 (1 + h) + 1$. The tents are symmetric about $\frac32$, so $\int x \, t_h(x) \, dx = \frac32 \int t_h \, dx$, and $t_h(1) = 0$ while $T_h(1) = 1$. The limits are $\mu((1, 2)) = \int_1^2 x \, dx = \frac32$ and $\mu([1, 2]) = \frac32 + 1 = \frac52$. The point mass at $1$ lies in $[1, 2]$ but not in $(1, 2)$. For $\Lambda f = f(1)$ the bounds are $0$ and $1$ for every $h$: the measure is $\delta_1$.
:::

::: solution exr:rmk-lean
A Dirac measure is finite, so it is finite on compact sets.

```lean
import Mathlib.MeasureTheory.Integral.RieszMarkovKakutani.Real

open MeasureTheory

#check @RealRMK.rieszMeasure
#check @RealRMK.integral_rieszMeasure

example {X : Type*} [TopologicalSpace X] [MeasurableSpace X] (x : X) :
    IsFiniteMeasureOnCompacts (Measure.dirac x) :=
  ⟨fun K _ => measure_lt_top (Measure.dirac x) K⟩
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
