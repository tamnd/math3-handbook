---
title: Exercises
---

::: exercise exr:erg-periodic-average {level=1}
Let $x$ be a periodic point of period $p$, and let $J_x$ be as in @prop:erg-periodic-integral.

1. Show that $A_{mp} \varphi(x) = J_x(\varphi)$ for every $m \ge 1$.
2. Find $A_n \varphi(0)$ for every $n$, for the rotation $R_{1/3}$ and $\varphi(x) = \cos 2\pi x$.
:::

::: exercise exr:erg-identity-integrals {level=1}
1. Find all invariant integrals of the identity map of a finite set $\{1, \ldots, m\}$.
2. Show that every linear $J \colon C(X) \to \mathbb{R}$ that is positive with $J(1) = 1$ is an invariant integral of the identity of $X$. When is the identity uniquely ergodic?
:::

::: exercise exr:erg-n-sevenths {level=1}
1. Is the sequence $x_n = \frac n7 \bmod 1$ equidistributed?
2. Compute $D_{70}^*$ for $x_1, \ldots, x_{70}$ with @eq:erg-sorted, and show that $D_N^* \ge \frac1{14}$ for every $N \ge 1$.
:::

::: exercise exr:erg-benford-seven {level=2}
1. Show that the proportion of $n \le N$ for which $2^n$ has the leading digit $7$ tends to $\log_{10} \frac87 = 0.05799$. The package counts $5797$ such $n$ for $N = 10^5$. Find the least $n$.
2. Find the limit of the proportion of $n \le N$ for which $2^n$ begins with the two digits $77$.
:::

::: exercise exr:erg-tent-average {level=2}
Let $T(y) = 1 - |2y - 1|$ be the tent map and $h(y) = \sin^2(\pi y/2)$.

1. Find the averages of $\varphi(y) = y$ along the orbit of $\frac15$.
2. Let $y_k = T^k(y)$. Show that the averages of $\varphi(x) = x$ along the orbit of $h(y)$ under $L$ are the averages of $h$ along the orbit of $y$ under $T$.
3. Compute the orbit of $0.3$ under $T$ in floating point. Why does it reach $0$ after $55$ steps, and what do its averages tend to?
:::

::: exercise exr:erg-unique-not-minimal {level=2}
1. Show that $f(x) = x/2$ on $[0, 1]$ is uniquely ergodic, with the integral $\varphi \mapsto \varphi(0)$, and that $[0, 1]$ is not a minimal set.
2. Give a homeomorphism of the circle that is uniquely ergodic and has exactly one fixed point.
:::

::: exercise exr:erg-logistic-invariance {level=2}
Let $\rho$ be the density @eq:erg-logistic-density.

1. Show that $\int_0^c \rho \, dx = \frac2\pi \arcsin \sqrt c$ for $0 \le c \le 1$.
2. Show that $L^{-1}([0, c]) = [0, u] \cup [1 - u, 1]$ with $u = \frac12 (1 - \sqrt{1 - c})$, and that this set has the same mass under $\rho$ as $[0, c]$. This proves the invariance of @prop:erg-logistic-density for intervals, without the tent map.
:::

::: exercise exr:erg-doubling-many {level=2}
Let $D(x) = 2x \bmod 1$ and $\varphi(x) = \cos 2\pi x$.

1. Show that $D$ has infinitely many invariant integrals.
2. Let $x$ have the binary digits $0^{m_1} (01)^{m_2} 0^{m_3} (01)^{m_4} \cdots$, where $0^m$ is a block of $m$ zeros and $(01)^m$ is $m$ copies of $01$. Show that if $m_k$ grows fast enough, for instance $m_k = k!$, then $A_n \varphi(x)$ has the upper limit $1$ and the lower limit $-\frac12$.
:::

::: exercise exr:erg-kac-two-state {level=2}
Take the chain of @ex:mk-two-state with $0 < a, b \le 1$, so that the first state goes to the second with the probability $a$ and the second to the first with the probability $b$.

1. Started at the first state, find the probability that the first return takes exactly $k$ steps, for each $k \ge 1$.
2. Show that the mean return time is $1 + a/b = 1/q_1$, as Kac's lemma says.
:::

::: exercise exr:erg-sqrt-n {level=2}
1. Let $0 \le a < b \le 1$. Show that the number of $n$ with $m^2 \le n < (m + 1)^2$ and $\sqrt n - m \in [a, b)$ is $2m(b - a) + O(1)$, with a bound independent of $m$.
2. Deduce that $\sqrt n$ is equidistributed modulo $1$, with $D_N^* = O(1/\sqrt N)$.
3. Show that $\log n$ is not equidistributed modulo $1$.
:::

::: exercise exr:erg-compute {level=2 compute=true}
Use the functions `Average`, `Discrepancy`, `Rotation`, `LeadingDigits` and `LeadingDigitsLog` of the package `ergodic`.

1. Compute $N D_N^*$ for $k\alpha$, $k < N$, with $\alpha$ the golden number and $\alpha = \sqrt2$, for $N = 10, 10^2, \ldots, 10^5$. Which grows faster, and how does $N D_N^* / \log N$ behave?
2. Count the leading digits of $2^n$ for $n \le 10^5$ in both ways and find the $n$ at which the fractional part $n \log_{10} 2$ comes closest to a $\log_{10} d$.
3. Add $10^7$ copies of $0.1$ with and without compensated summation, and compare both sums with $10^6$.
:::

::: exercise exr:erg-lean {level=2 lean=true}
Mathlib defines `Function.birkhoffSum f g n x` as the sum of `g (f^[k] x)` over `k ∈ Finset.range n`, and `birkhoffAverage` as this sum divided by `n`. Let `x` be a fixed point of `f`, that is, `Function.IsFixedPt f x`. Prove that `birkhoffSum f g n x = n • g x` by induction on `n`, with `birkhoffSum_succ_apply`. Then find the lemma `Function.IsFixedPt.birkhoffSum_eq` and check that it gives the same statement.
:::

::: exercise exr:erg-krylov-limits {level=3}
1. Prove @thm:erg-krylov-bogolyubov again for $X = [0, 1]$, with the monomials $x^m$ in place of the dense sequence of @cor:sw-separable.
2. Let $\varphi \in C(X)$ and $x \in X$. Show that every limit point of the sequence $A_n \varphi(x)$ is $J(\varphi)$ for some invariant integral $J$.
3. Deduce that if all invariant integrals agree at $\varphi$, then $A_n \varphi$ converges at every point.
:::

::: exercise exr:erg-strictly-ergodic {level=3}
Let $f$ be uniquely ergodic with the integral $J$.

1. Prove @thm:erg-unique-uniform in the form: for every $\varphi$ and $\varepsilon > 0$ there is an $N$ with $|A_n \varphi(x) - J(\varphi)| < \varepsilon$ for all $n \ge N$ and all $x$.
2. Suppose that $J(\psi) > 0$ for every $\psi \ge 0$ that is not identically $0$. Show that every orbit of $f$ is dense.
3. Prove the converse of part 2: if every orbit is dense, then $J(\psi) > 0$ for every $\psi \ge 0$ that is not identically $0$. Check that both properties fail for the map of @exr:erg-unique-not-minimal.
:::

::: exercise exr:erg-weyl-torus {level=3}
1. State and prove Weyl's criterion for sequences in the torus $[0, 1)^2$, with the functions $e^{2\pi i (k x + l y)}$, $(k, l) \ne (0, 0)$.
2. Show that $(n\alpha, n\beta)$ is equidistributed in the torus exactly when $k\alpha + l\beta$ is not an integer for any integers $(k, l) \ne (0, 0)$.
3. Deduce that the orbit of @fig:erg-recurrence, with $\alpha = \sqrt2 - 1$ and $\beta = \sqrt3 - 1$, is dense, and that $(0, 0)$ is a recurrent point.
:::

::: exercise exr:erg-recurrence-proofs {level=3}
1. Prove @prop:erg-minimal-exists without Zorn's lemma. Let $U_1, U_2, \ldots$ be a countable base of $X$. Build nested closed invariant sets $Y_0 = X \supseteq Y_1 \supseteq \cdots$, where $Y_m$ misses $U_m$ if some nonempty closed invariant subset of $Y_{m-1}$ does.
2. Let $M$ be a minimal set, $x \in M$ and $U$ an open set that meets $M$. Show that there is an $N$ with $M \subseteq U \cup f^{-1}(U) \cup \cdots \cup f^{-N}(U)$.
3. Deduce that the times $n$ with $f^n(x) \in U$ have gaps of at most $N + 1$. Such a point is uniformly recurrent.
:::

::: exercise exr:erg-weyl-paper {level=4 source=weyl1916}
Read the first part of Weyl's paper of 1916.

1. Weyl proves his criterion with the functions $e^{2\pi i k x}$ and a squeeze by continuous functions. Compare his argument with the proof of @thm:erg-weyl.
2. Weyl treats the polynomials $p(n)$ by induction on the degree, with a difference step. Carry out the step from degree $1$ to degree $2$ in detail, and so complete the sketch for $n^2\alpha$ in @sec:erg-weyl.
:::

::: exercise exr:erg-birkhoff-paper {level=4 source=birkhoff1927}
Read Chapter VII of Birkhoff's book of 1927.

1. Birkhoff calls a motion recurrent when each of its arcs of a fixed length comes within $\varepsilon$ of every point of the motion. Compare this with @def:erg-recurrent and with part 3 of @exr:erg-recurrence-proofs.
2. Follow Birkhoff's proof that a closed invariant set contains a minimal set, written before Zorn's lemma. Compare it with @prop:erg-minimal-exists and with part 1 of @exr:erg-recurrence-proofs.
:::
