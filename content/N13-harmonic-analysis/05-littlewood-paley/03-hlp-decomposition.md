---
title: The smooth decomposition
---

We now divide a function on $\mathbb{R}^n$ into pieces, one for each octave of frequencies. A sharp cut $1_{\{2^j \le |\xi| < 2^{j+1}\}}$ has a kernel that decays slowly, and in higher dimensions it is not even bounded on $L^p$ (Chapter 10). So we cut with smooth functions that overlap.

Let $\eta(s) = e^{-1/s}$ for $s > 0$ and $\eta(s) = 0$ for $s \le 0$. We fix the Schwartz function $\Phi$ on $\mathbb{R}^n$ with the transform
$$ \hat\Phi(\xi) = \frac{\eta(2 - |\xi|)}{\eta(2 - |\xi|) + \eta(|\xi| - 1)} , \qquad \text{and} \quad \hat\psi(\xi) = \hat\Phi(\xi) - \hat\Phi(2\xi) . $$ {#eq:hlp-cutoff}
So $\hat\Phi$ is smooth and radial with values in $[0, 1]$. It is $1$ for $|\xi| \le 1$ and $0$ for $|\xi| \ge 2$, and $\hat\psi \ge 0$ is $0$ outside $\frac12 \le |\xi| \le 2$. Both $\Phi$ and $\psi$ are real and even. We use only these properties, so any other choice with them gives the same theorems with other constants.

::: definition def:hlp-pieces (Pieces) {lean="none: Mathlib has no Littlewood-Paley decomposition"}
For $f \in L^p(\mathbb{R}^n)$ with $1 \le p \le \infty$ and $j \in \mathbb{Z}$ let
$$ \Delta_j f = f * \psi_{2^{-j}} , \qquad \Delta_{<j} f = f * \Phi_{2^{1-j}} . $$ {#eq:hlp-pieces}
The family $(\Delta_j f)_{j \in \mathbb{Z}}$ is the **Littlewood-Paley decomposition** of $f$.
:::

The symbol of $\Delta_j$ is $\hat\psi(2^{-j} \xi)$, which lives in $2^{j-1} \le |\xi| \le 2^{j+1}$. The symbol of $\Delta_{<j}$ is $\hat\Phi(2^{1-j} \xi)$. It is $1$ for $|\xi| \le 2^{j-1}$ and $0$ for $|\xi| \ge 2^j$. The sum over $i \le k < j$ of the first symbols telescopes:
$$ \sum_{k=i}^{j-1} \hat\psi(2^{-k} \xi) = \hat\Phi(2^{1-j} \xi) - \hat\Phi(2^{1-i} \xi) . $$ {#eq:hlp-telescope}
For $\xi \ne 0$ the right side tends to $1 - 0$ when $j \to \infty$ and $i \to -\infty$ (@fig:hlp-partition).

::: figure fig:hlp-partition {fig=n13-hlp-partition width=0.95}
The symbols $\hat\psi(2^{-j} \xi)$ for $j = 0, \dots, 4$ on a logarithmic scale, and the symbol of $\Delta_{<0}$ (dashed). At each point $\xi \ne 0$ at most two of the symbols are not $0$, and the sum of all symbols is $1$.
:::

The convolutions with $\psi_t$ and $\Phi_t$ are defined at every $x$ and are smooth. The kernels are Schwartz functions, so @thm:hmx-majorant gives a constant $C$ that depends only on $n$ with
$$ |\Delta_j f(x)| + |\Delta_{<j} f(x)| \le C \, Mf(x) \qquad \text{for all } j \text{ and } x . $$ {#eq:hlp-pieces-maximal}

::: proposition prop:hlp-decomposition (The pieces add up) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Let $f \in L^p(\mathbb{R}^n)$ with $1 \le p \le \infty$.

1. $\Delta_{<j} f - \Delta_{<i} f = \sum_{k=i}^{j-1} \Delta_k f$ everywhere, for $i < j$.
2. $\Delta_{<j} f \to f$ almost everywhere for $j \to \infty$, and in $L^p$ if $p < \infty$. So $f = \Delta_{<0} f + \sum_{j \ge 0} \Delta_j f$ almost everywhere.
3. If $p < \infty$, then $\Delta_{<j} f \to 0$ everywhere for $j \to -\infty$, and in $L^p$ if $1 < p < \infty$. So $f = \sum_{j \in \mathbb{Z}} \Delta_j f$ almost everywhere for $p < \infty$, and in $L^p$ for $1 < p < \infty$.
:::

::: proof
*Part 1.* By @eq:hlp-telescope and @thm:ftr-inversion, $\Phi_{2^{1-j}} - \Phi_{2^{1-i}} = \sum_k \psi_{2^{-k}}$. Take the convolution with $f$.

*Part 2.* As $\int \Phi \, dx = \hat\Phi(0) = 1$ and $|\Phi| \le C P_1$ with the Poisson kernel, we have
$$ |f * \Phi_t(x) - f(x)| \le \int |\Phi_t(x - z)| \, |f(z) - f(x)| \, dz \le C \int P_t(x - z) \, |f(z) - f(x)| \, dz . $$
The proof of part 2 of @thm:hmx-fatou shows that the last integral tends to $0$ for $t \to 0$ at each Lebesgue point of $f$. For $p < \infty$ Minkowski's inequality for integrals gives $\lVert f * \Phi_t - f \rVert_p \le \int |\Phi(y)| \, \lVert f(\cdot - ty) - f \rVert_p \, dy$. This tends to $0$ by @prop:lsp-translation and dominated convergence.

*Part 3.* Here $t = 2^{1-j} \to \infty$. By Hölder's inequality $|f * \Phi_t(x)| \le \lVert f \rVert_p \lVert \Phi_t \rVert_{p'} = t^{-n/p} \lVert f \rVert_p \lVert \Phi \rVert_{p'} \to 0$. Let $1 < p < \infty$. For $g \in C_c(\mathbb{R}^n)$ @cor:hip-young gives $\lVert g * \Phi_t \rVert_p \le \lVert g \rVert_1 \lVert \Phi_t \rVert_p = t^{-n/p'} \lVert g \rVert_1 \lVert \Phi \rVert_p \to 0$. As $C_c(\mathbb{R}^n)$ is dense in $L^p$ and $\lVert f * \Phi_t \rVert_p \le \lVert \Phi \rVert_1 \lVert f \rVert_p$ for all $t$, the same limit holds for every $f \in L^p$.
:::

Each limit in the proposition can fail at the end points. For $f = 1$ all $\Delta_j f$ are $0$, because $\int \psi \, dx = \hat\psi(0) = 0$. So for bounded functions we need the low part $\Delta_{<0} f$. For $f \in L^1$ the integral of each $\Delta_j f$ is $0$, so the sum over $\mathbb{Z}$ cannot converge to $f$ in $L^1$ if $\int f \, dx \ne 0$.

::: example ex:hlp-sign (The pieces of a jump)
Let $n = 1$ and $f = \operatorname{sgn}$. As $\int \psi \, dx = 0$,
$$ \Delta_j \operatorname{sgn}(x) = G(2^j x) , \qquad G(x) = \int \operatorname{sgn}(x - y) \psi(y) \, dy = 2 \int_{-\infty}^x \psi(y) \, dy . $$ {#eq:hlp-sign}
All pieces have the same shape and the same sup, which is $0.4149$ for our $\psi$. The function $G$ is odd, and it is a Schwartz function. So $\Delta_j \operatorname{sgn}$ lives near $0$ on the scale $2^{-j}$, and at a fixed $x \ne 0$ the pieces decay faster than each power of $2^{-j}$.
:::

So the pieces show where $f$ is not smooth: the sup of the pieces of high frequency stays near the jump and decays elsewhere. @fig:hlp-pieces shows a function that has a corner too. There the pieces have the size $2^{-j}$.

::: figure fig:hlp-pieces {fig=n13-hlp-pieces width=0.95}
A function of period $1$ with a corner at $x = \frac14$ and a jump at $x = \frac34$ (left), and its pieces for $j = 2, \dots, 6$ (right), each on its own line with the same scale. From one line to the next the piece at the jump becomes thinner but not lower.
:::

## The square function

The pieces are not orthogonal, but for $p = 2$ this makes little difference. At each $\xi \ne 0$ at most two symbols are not $0$, and they are $s$ and $1 - s$ with $s \in [0, 1]$. So
$$ \frac12 \le \sum_{j \in \mathbb{Z}} \hat\psi(2^{-j} \xi)^2 \le 1 \qquad (\xi \ne 0) . $$ {#eq:hlp-sum-of-squares}

::: definition def:hlp-square-function (Square function) {lean="none: Mathlib has no Littlewood-Paley decomposition"}
The **square function** of $f \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$, is $Sf(x) = \big( \sum_{j \in \mathbb{Z}} |\Delta_j f(x)|^2 \big)^{1/2} \in [0, \infty]$.
:::

It is defined at every $x$, and it is a Borel function, because the pieces are continuous. By Plancherel's theorem and @eq:hlp-sum-of-squares
$$ \frac12 \lVert f \rVert_2^2 \le \lVert Sf \rVert_2^2 \le \lVert f \rVert_2^2 . $$ {#eq:hlp-l2}

::: theorem thm:hlp-littlewood-paley (Littlewood-Paley theorem) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Let $1 < p < \infty$. The constant $C$ depends only on $n$.

1. $\lVert Sf \rVert_p \le C \max(p, p') \lVert f \rVert_p$ for $f \in L^p(\mathbb{R}^n)$, and $|\{Sf > \alpha\}| \le \frac C\alpha \lVert f \rVert_1$ for $f \in L^1(\mathbb{R}^n)$ and $\alpha > 0$.
2. If $f_j \in L^p(\mathbb{R}^n)$ and only finitely many $f_j$ are not $0$, then
$$ \Big\lVert \sum_j \Delta_j f_j \Big\rVert_p \le C \max(p, p') \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-dual}
3. $\lVert f \rVert_p \le C \max(p, p') \lVert Sf \rVert_p$ for $f \in L^p(\mathbb{R}^n)$.
:::

This is the **Littlewood-Paley theorem**. By parts 1 and 3 the norms of $f$ and $Sf$ are equivalent. The map from $f$ to the list $(\Delta_j f)_j$ is one singular integral with values in a Hilbert space. Part 1 is its bound, part 2 is the bound of the adjoint, and part 3 follows because the pieces add up to $f$. We state the first step for general kernels, since we need it again.

::: lemma lem:hlp-vector (A list of kernels) {lean="none: new; Mathlib has no singular integrals"}
Let $K_1, \dots, K_N \in C^1(\mathbb{R}^n)$ be bounded and integrable, and suppose for $\xi \in \mathbb{R}^n$ and $x \ne 0$
$$ \sum_{i=1}^N |\hat{K_i}(\xi)|^2 \le A^2 , \qquad \Big( \sum_{i=1}^N |\nabla K_i(x)|^2 \Big)^{1/2} \le A \, |x|^{-n-1} . $$ {#eq:hlp-vector-hypothesis}
Then $T f = (f * K_1, \dots, f * K_N)$ satisfies $\lVert \, |Tf| \, \rVert_p \le C A \max(p, p') \lVert f \rVert_p$ for $f \in L^p(\mathbb{R}^n)$, $1 < p < \infty$, and $|\{|Tf| > \alpha\}| \le \frac{CA}{\alpha} \lVert f \rVert_1$ for $f \in L^1(\mathbb{R}^n)$. Here $C$ depends only on $n$, and not on $N$.
:::

::: proof
Let $\mathcal{H}_1 = \mathbb{C}$, $\mathcal{H}_2 = \mathbb{C}^N$ and $K = (K_1, \dots, K_N)$. By Plancherel's theorem $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$. If $|x| > 2|y|$, then $|x - sy| \ge \frac12 |x|$ for $0 \le s \le 1$, and
$$ |K(x - y) - K(x)| \le |y| \sup_{0 \le s \le 1} \Big( \sum_i |\nabla K_i(x - sy)|^2 \Big)^{1/2} \le 2^{n+1} A \, |y| \, |x|^{-n-1} . $$
The integral over $|x| > 2|y|$ is at most $2^n n \omega_n A$ by @prop:cvar-power-integrable. The kernel $K(-x)$ satisfies the same bounds. So Hörmander's condition holds for $K(x - y)$ and $K(y - x)$, and @thm:hcz-vector gives both claims for $f \in L^2 \cap L^p$, or $f \in L^1 \cap L^2$.

Let $f \in L^p$ with $1 \le p < \infty$, and let $f_i = f$ where $|x| \le i$ and $|f(x)| \le i$, and $f_i = 0$ elsewhere. Then $f_i \in L^1 \cap L^\infty$ and $f_i \to f$ in $L^p$. By Hölder's inequality $Tf_i(x) \to Tf(x)$ for each $x$, because $K_i \in L^{p'}$. For $p > 1$ Fatou's lemma gives the bound for $f$. For $p = 1$ note that $1_{\{|Tf| > \alpha\}} \le \liminf_i 1_{\{|Tf_i| > \alpha\}}$, and use Fatou's lemma again.
:::

::: proof (Proof of @thm:hlp-littlewood-paley)
*Part 1.* We apply the lemma to the kernels $\psi_{2^{-j}}$ with $|j| \le J$. The first condition is @eq:hlp-sum-of-squares with $A = 1$. For the second, $\nabla \psi_{2^{-j}}(x) = 2^{j(n+1)} (\nabla \psi)(2^j x)$ and $|\nabla \psi(y)| \le c \min(1, |y|^{-n-2})$. A square root of a sum of squares is at most the sum, so the root in @eq:hlp-vector-hypothesis is at most
$$ c \sum_{2^j \le 1/|x|} 2^{j(n+1)} + c \sum_{2^j > 1/|x|} 2^{-j} |x|^{-n-2} \le 4c \, |x|^{-n-1} . $$ {#eq:hlp-gradient-sum}
So the claims hold for the finite sums $|j| \le J$ with a constant that does not depend on $J$. For $J \to \infty$ the sums grow to $(Sf)^2$, and monotone convergence proves part 1.

*Part 2.* The left side is in $L^p$. Let $h$ be a simple function that is $0$ outside a set of finite measure, with $\lVert h \rVert_{p'} \le 1$. As $\psi$ is even, Fubini's theorem gives $\int (\Delta_j f_j) h \, dx = \int f_j \, \Delta_j h \, dx$. By the Cauchy-Schwarz inequality for the sum over $j$, Hölder's inequality and part 1 for $p'$
$$ \Big| \int \sum_j (\Delta_j f_j) \, h \, dx \Big| \le \int \Big( \sum_j |f_j|^2 \Big)^{1/2} Sh \, dx \le C \max(p, p') \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$
Now @lem:hip-converse proves @eq:hlp-dual.

*Part 3.* Let $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$. The symbol of $\tilde\Delta_j$ is $1$ on the support of $\hat\psi(2^{-j} \xi)$, because only these three symbols are not $0$ there. So $\Delta_j f = \tilde\Delta_j \Delta_j f$. By @prop:hlp-decomposition the functions
$$ f_J = \sum_{|j| \le J} \Delta_j f = \sum_{i=-1}^{1} \, \sum_{|j| \le J} \Delta_{j+i} \Delta_j f $$ {#eq:hlp-reproduce}
converge to $f$ in $L^p$ for $J \to \infty$. For each $i$ part 2 bounds the inner sum by $C \max(p, p') \lVert Sf \rVert_p$. So $\lVert f_J \rVert_p \le 3C \max(p, p') \lVert Sf \rVert_p$, and the same holds for $f$.
:::

@fig:hlp-square compares $|f|$ and $Sf$. The two functions are not close to each other at single points: where the three terms of $f$ add up or cancel, $Sf$ sees only their sizes. The theorem compares only the norms.

::: figure fig:hlp-square {fig=n13-hlp-square width=0.95}
The functions $|f|$ (left) and $Sf$ (right) for $f(x) = \cos 2\pi x + \cos 8\pi x + \cos 32\pi x$ on $[-1, 1]$ and $f = 0$ elsewhere. The three frequencies lie in different octaves, and $Sf$ has no peak of the height $3$ at $0$. The ratio $\lVert Sf \rVert_2 / \lVert f \rVert_2$ is $0.978$. By @eq:hlp-l2 it lies between $0.707$ and $1$.
:::

The theorem says that the phases of the pieces do not matter. Let $|\varepsilon_j| \le 1$. Part 2 for $\varepsilon_j \tilde\Delta_j f$ in place of $f_j$, and then part 1, give for all $J$
$$ \Big\lVert \sum_{|j| \le J} \varepsilon_j \Delta_j f \Big\rVert_p \le C \max(p, p')^2 \lVert f \rVert_p . $$ {#eq:hlp-signs}
So an operator that multiplies each piece by a bounded number is bounded on $L^p$ for $1 < p < \infty$. This is false for the numbers in front of single exponentials, as the opening of the chapter said.

::: pitfall
Part 3 needs $f \in L^p$. The function $f = 1$ has $Sf = 0$, but its norm in $L^p$ is infinite. The pieces of a bounded function do not see a constant that we add to it.
:::

::: check chk:hlp-decomposition
1. In which pieces does $e^{2\pi i \xi \cdot x}$ appear for $|\xi| = 2^j$, and in which for $|\xi| = 3$?
2. Show that $\Delta_i \Delta_j = 0$ for $|i - j| \ge 2$.
3. Part 3 of the theorem fails for $p = \infty$, by $f = 1$. Let $n = 1$ and $f(x) = |x|^{ib}$ with a real number $b$. Show that $|\Delta_j f(0)|$ does not depend on $j$. What follows for part 1 and $p = \infty$?
:::
