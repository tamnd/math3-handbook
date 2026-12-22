---
title: Exercises
---

::: exercise exr:hhs-which {level=1}
Which of these functions on the line are $H^1$ atoms? $f_1 = 1_{[0, 1)} - 1_{[1, 2)}$, $f_2(x) = \frac x2 \, 1_{[-1, 1]}(x)$, $f_3 = \frac12 \, 1_{[0, 1)}$, $f_4 = \frac14 (1_{[0, 1)} - 1_{[3, 4)})$.
:::

::: exercise exr:hhs-scaling {level=1}
Let $f \in H^1(\mathbb{R}^n)$, $r > 0$, $h \in \mathbb{R}^n$ and $g(x) = f(rx - h)$. Prove that $\lVert g \rVert_{H^1} = r^{-n} \lVert f \rVert_{H^1}$.
:::

::: exercise exr:hhs-integral {level=1}
Prove that $\int f \, dx = 0$ for $f \in H^1(\mathbb{R}^n)$. Which $f \in H^1$ satisfy $f \ge 0$? For which $c$ is $1_{[0, 2]} - c \, 1_{[0, 1]}$ in $H^1(\mathbb{R})$?
:::

::: exercise exr:hhs-constant {level=1}
Let $f = 1_{[0, 1)} - 1_{[1, 2)}$. For which $c \in \mathbb{C}$ is $cf$ an atom? Show that $\lVert f \rVert_{H^1} = 2$.
:::

::: exercise exr:hhs-bounded {level=2}
Let $f$ be bounded and $0$ outside a cube $Q$, with $\int f = 0$. Prove that $f \in H^1$ and $\lVert f \rVert_{H^1} \le |Q| \, \lVert f \rVert_\infty$. Compare this bound with @ex:hhs-telescoping for $1_{[0, 1)} - 1_{[N, N+1)}$.
:::

::: exercise exr:hhs-tail {level=2}
Let $f(x) = \frac{1}{x \log^2 x}$ for $x > e$, $f = -1$ on $[0, 1]$, and $f = 0$ elsewhere. Prove that $f \in L^1(\mathbb{R})$, $\int f = 0$ and $f \notin H^1(\mathbb{R})$.
:::

::: exercise exr:hhs-fourier {level=2}
Let $f \in H^1(\mathbb{R}^n)$. Prove that $\hat f$ is continuous with $\hat f(0) = 0$. Let $\xi_0 \ne 0$. Find $f \in H^1(\mathbb{R}^n)$ with $\hat f(\xi_0) \ne 0$.
:::

::: exercise exr:hhs-two-blocks {level=2}
Let $N \ge 1$ be a real number. Prove that $\lVert 1_{[0, 1)} - 1_{[N, N+1)} \rVert_{H^1} \le 2 + 2 \log_2 (N + 1)$.
:::

::: exercise exr:hhs-l2-atoms {level=2}
Prove @prop:hhs-l2-atoms.
:::

::: exercise exr:hhs-hardy-inequality {level=3}
Prove Hardy's inequality: for $f \in H^1(\mathbb{R})$ we have $\int_{\mathbb{R}} \frac{|\hat f(\xi)|}{|\xi|} \, d\xi \le (\pi + \sqrt2) \, \lVert f \rVert_{H^1}$.
:::

::: exercise exr:hhs-llogl {level=3}
Let $f \in L^1(\mathbb{R}^n)$ be $0$ outside a ball, with $\int f = 0$, and let $|f| \log^+ |f|$ be integrable. Prove that $f \in H^1(\mathbb{R}^n)$.
:::

::: exercise exr:hhs-positive {level=3}
Let $f \in H^1(\mathbb{R}^n)$ and $f \ge 0$ on a ball $B_R(z)$. Prove that $f \log^+ f$ is integrable on $B_{R'}(z)$ for each $R' < R$. Bound the means of $f$ over small balls by $M_\Phi f$ with $\Phi \ge 0$.
:::

::: exercise exr:hhs-not-reflexive {level=3}
Let $a_j = \frac j2 \operatorname{sgn}(x) \, 1_{\{|x| < 1/j\}}$. Show that no subsequence of $(a_j)$ converges weakly in $H^1(\mathbb{R})$. So $H^1(\mathbb{R})$ is not reflexive, and its canonical embedding does not map it onto the dual of BMO.
:::

::: exercise exr:hhs-poincare-cubes {level=3}
Prove @lem:hhs-poincare for cubes $Q$ in place of balls, with $\ell(Q)$ in place of $t$.
:::

::: exercise exr:hhs-riesz-higher {level=4 source=feffermanstein1972}
1. Let $A$ be a real symmetric matrix with $n + 1$ rows and the trace $0$, and let $e$ be a unit vector. Prove that $|Ae|^2 \le \frac{n}{n+1} \lVert A \rVert^2$, where $\lVert A \rVert^2$ is the sum of the squares of the entries.
2. Let $h$ be real and harmonic on an open set in $\mathbb{R}^{n+1}$ and $F = \nabla h$. Prove that $\Delta |F|^q \ge 0$ where $F \ne 0$, for $q \ge \frac{n-1}{n}$.
3. Let $n \ge 2$, and let $f \in L^1 \cap L^2(\mathbb{R}^n)$ be real with $R_1 f, \dots, R_n f \in L^1$. Prove the first inequality of @eq:hhs-riesz.
:::

::: exercise exr:hhs-latter {level=4 source=latter1978}
Let $0 < p \le 1$ and $f \in L^1(\mathbb{R}^n)$ with $\mathcal{G} f \in L^p$. Prove that $f = \sum_j c_j a_j$ in the sense of distributions, where $\int a_j = 0$, $a_j = 0$ outside a cube $Q_j$, $|a_j| \le |Q_j|^{-1/p}$ and $\sum_j |c_j|^p \le C \lVert \mathcal{G} f \rVert_p^p$. For which $p$ is $\lVert \mathcal{G} a \rVert_p$ bounded by one constant for all such functions $a$?
:::

::: exercise exr:hhs-compute {level=2 compute=true}
Compute $\lVert Hf_N \rVert_1$ for $N = 1, 10, \dots, 10^6$ with @alg:hhs-hilbert-l1. Use $F$ to find the part of the norm that comes from $|x| > 2N$, and its limit for $N \to \infty$. Where is the growth?
:::

::: exercise exr:hhs-lean {level=2 lean=true}
Let $\mu$ be a measure, and let $a_1, \dots, a_m$ be integrable with $\int a_j \, d\mu = 0$ and $\int |a_j| \, d\mu \le 1$. Prove in Lean that $\sum_j c_j a_j$ has the integral $0$ and a norm in $L^1$ of at most $\sum_j |c_j|$. In Mathlib the integral of a function that is not integrable is $0$. Can one leave out the word integrable?
:::

## Talk about it

- Explain to a friend why moving a mass over a distance $N$ costs $\log N$ in $H^1$ and not $N$. What do the steps look like?
- Discuss: where in this chapter does a bound on atoms give a bound on $H^1$, and which second fact is used each time?
- Project: take a row of a gray picture, subtract its mean, and find its dyadic atoms with @alg:hhs-atoms. Which atoms sit at the edges of objects?
