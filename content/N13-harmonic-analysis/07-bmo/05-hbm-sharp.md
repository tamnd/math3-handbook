---
title: The sharp function
---

The seminorm of BMO is a supremum over all cubes. If we take the supremum only over the cubes that hold a given point, we get a function.

::: definition def:hbm-sharp (Sharp maximal function) {lean="none: Mathlib has no sharp maximal function"}
For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ the **sharp maximal function** is
$$ f^\#(x) = \sup_{Q \ni x} \frac{1}{|Q|} \int_Q |f - f_Q| \, dy , $$ {#eq:hbm-sharp}
where $Q$ runs through all cubes that contain $x$.
:::

The mean oscillation is a continuous function of the cube, so open cubes give the same supremum. Hence the sets $\{f^\# > \alpha\}$ are open, and $f^\#$ is measurable. By definition $\lVert f^\# \rVert_\infty = \lVert f \rVert_{\mathrm{BMO}}$, and $(f + g)^\# \le f^\# + g^\#$. The mean of $|f - f_Q|$ is at most twice the mean of $|f|$, and a cube with the point $x$ lies in a ball with the center $x$ and the radius $\sqrt n \, \ell(Q)$. So
$$ f^\#(x) \le C_n \, Mf(x) , \qquad \lVert f^\# \rVert_p \le C_{n, p} \lVert f \rVert_p \quad (1 < p \le \infty) $$ {#eq:hbm-sharp-upper}
by @prop:ldiff-maximal-lp.

::: example ex:hbm-sharp-block (An interval)
Let $f = 1_{[0, 1]}$ on the line. If $f = 1$ on the share $\theta$ of an interval $I$, then the mean oscillation over $I$ is $2 \theta (1 - \theta) \le \frac12$. For $x \in [-1, 2]$ the interval $[0, 2]$ or $[-1, 1]$ contains $x$ and has $\theta = \frac12$, so $f^\#(x) = \frac12$. Let $x > 2$. An interval that contains $x$ and meets $[0, 1]$ has $\theta \le \frac1x < \frac12$, with equality for $[0, x]$. So $f^\#(x) = \frac2x (1 - \frac1x)$. For large $x$ this is almost $2 \widetilde{M} f(x) = \frac2x$, with the uncentred maximal function $\widetilde{M}$ of @eq:hmx-uncentred. So $f^\#$ is in $L^p$ for all $p > 1$, and not in $L^1$.
:::

We want the converse of @eq:hbm-sharp-upper: a bound of $f$ by $f^\#$. It cannot hold for all $f$. For $f = 1$ we have $f^\# = 0$ and $M_d f = 1$. So the function $f$ must be small at infinity in some weak sense, and $f \in L^{p_0}$ for one finite $p_0$ is enough.

## The good lambda inequality

::: lemma lem:hbm-good-lambda (Good lambda inequality) {lean="none: new; Mathlib has neither function"}
Let $1 \le p_0 < \infty$ and $f \in L^{p_0}(\mathbb{R}^n)$. For all $\alpha > 0$ and $\gamma > 0$
$$ |\{ M_d f > 2 \alpha , \ f^\# \le \gamma \alpha \}| \le 2^n \gamma \, |\{ M_d f > \alpha \}| . $$ {#eq:hbm-good-lambda}
:::

An inequality of this form is a **good lambda inequality**, from the letter $\lambda$ that is often used for the height. It does not say that $M_d f$ is small where $f^\#$ is small. It says that $M_d f$ rarely doubles there.

::: proof
By Hölder's inequality the mean of $|f|$ over $Q$ is at most $|Q|^{-1/p_0} \lVert f \rVert_{p_0}$, and this tends to $0$ for large cubes. So each dyadic cube over which the mean of $|f|$ is above $\alpha$ lies in a maximal one. Let $Q_1, Q_2, \dots$ be the maximal ones. They are disjoint, and their union is $\{M_d f > \alpha\}$. The parent $Q_j'$ of $Q_j$ is not chosen, so the mean of $|f|$ over it is at most $\alpha$. Hence $|f_{Q_j'}| \le \alpha$.

Let $E_j$ be the part of $Q_j$ where $M_d f > 2\alpha$ and $f^\# \le \gamma \alpha$. If $E_j$ is empty, there is nothing to prove for $Q_j$. Let $x \in E_j$. There is a dyadic cube $R$ with $x \in R$ over which the mean of $|f|$ is above $2 \alpha$. It lies in a maximal cube, so $R \subseteq Q_j$. Therefore the mean of $|f - f_{Q_j'}|$ over $R$ is above $\alpha$. So $M_d g_j > \alpha$ on $E_j$, where $g_j = (f - f_{Q_j'}) 1_{Q_j}$. With @eq:hmx-dyadic-weak
$$ |E_j| \le \frac1\alpha \int_{Q_j} |f - f_{Q_j'}| \, dy \le \frac{2^n |Q_j|}{\alpha} \cdot \frac{1}{|Q_j'|} \int_{Q_j'} |f - f_{Q_j'}| \, dy \le \frac{2^n |Q_j|}{\alpha} \, f^\#(x) \le 2^n \gamma \, |Q_j| . $$
As $\{M_d f > 2 \alpha\} \subseteq \bigcup_j Q_j$, the sum over $j$ gives the claim.
:::

::: theorem thm:hbm-fefferman-stein (Fefferman-Stein inequality) {lean="none: new; Mathlib has no sharp maximal function"}
Let $1 < p < \infty$, and let $f \in L^{p_0}(\mathbb{R}^n)$ for some $p_0$ with $1 \le p_0 \le p$. Then
$$ \lVert f \rVert_p \le \lVert M_d f \rVert_p \le 2^{p + n + 3} \, \lVert f^\# \rVert_p . $$ {#eq:hbm-fefferman-stein}
In particular $f \in L^p$ if the right side is finite.
:::

::: proof
The first inequality holds because $|f| \le M_d f$ almost everywhere (@prop:ldiff-nicely). For $N > 0$ let
$$ I_N = \int_0^N p \alpha^{p-1} \, |\{ M_d f > \alpha \}| \, d\alpha . $$
This is finite. For $p_0 = p$ it is at most $\lVert M_d f \rVert_p^p$, and @eq:hmx-dyadic-lp applies. For $p_0 < p$ the two parts of @thm:hmx-dyadic give $|\{M_d f > \alpha\}| \le C \alpha^{-p_0} \lVert f \rVert_{p_0}^{p_0}$, and $\alpha^{p - 1 - p_0}$ is integrable near $0$.

By @lem:hbm-good-lambda $|\{ M_d f > 2\alpha \}| \le 2^n \gamma \, |\{ M_d f > \alpha \}| + |\{ f^\# > \gamma \alpha \}|$. We multiply by $p \alpha^{p-1}$ and integrate over $(0, N)$. On the left we put $\beta = 2 \alpha$. So
$$ 2^{-p} I_{2N} \le 2^n \gamma \, I_N + \gamma^{-p} \lVert f^\# \rVert_p^p \le 2^n \gamma \, I_{2N} + \gamma^{-p} \lVert f^\# \rVert_p^p . $$
Take $\gamma = 2^{-p-n-1}$. Then the first term on the right is $\frac12 2^{-p} I_{2N}$. It is finite, so we can subtract it, and $I_{2N} \le 2 \cdot 2^p \gamma^{-p} \lVert f^\# \rVert_p^p$. For $N \to \infty$ we get $\lVert M_d f \rVert_p \le 2^{1/p} \cdot 2 \cdot 2^{p+n+1} \lVert f^\# \rVert_p$, and $2^{1/p} \le 2$.
:::

The subtraction is the only place that needs $I_{2N} < \infty$. For $f = 1$ all $I_N$ are infinite. Both proofs use the mean oscillation over dyadic cubes only. So @eq:hbm-fefferman-stein also holds with the smaller function in which $Q$ runs through the dyadic cubes that contain $x$.

## Interpolation between $L^2$ and BMO

An operator is often not bounded on $L^\infty$, but bounded from $L^\infty$ to BMO. This is as good for interpolation.

::: theorem thm:hbm-interpolation (Interpolation with BMO) {lean="none: new; Mathlib has no BMO"}
Let $T$ be a linear operator on $L^2(\mathbb{R}^n)$ and let $A_2$, $A_\infty > 0$ with
$$ \lVert Tf \rVert_2 \le A_2 \lVert f \rVert_2 \quad (f \in L^2) , \qquad \lVert Tf \rVert_{\mathrm{BMO}} \le A_\infty \lVert f \rVert_\infty \quad (f \in L^2 \cap L^\infty) . $$
Let $2 < p < \infty$. There is $C$ that depends only on $n$ and $p$ with
$$ \lVert Tf \rVert_p \le C A_2^{2/p} A_\infty^{1 - 2/p} \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) . $$ {#eq:hbm-interpolation}
So $T$ has exactly one continuous extension from $L^2 \cap L^p$ to $L^p(\mathbb{R}^n)$, with the same bound.
:::

The map $f \mapsto (Tf)^\#$ is not linear, but it is sublinear. It is of strong type $(2, 2)$ and bounded on $L^2 \cap L^\infty$. We repeat the proof of Marcinkiewicz's theorem for it, because $T$ is not defined on all of $L^\infty$.

::: proof
Let $f \in L^2 \cap L^p$ and $\alpha > 0$. Let $\lambda = \frac{\alpha}{2 A_\infty}$, let $g = f$ where $|f| > \lambda$ and $g = 0$ elsewhere, and let $h = f - g$. Both are in $L^2$, and $|h| \le \lambda$. So $(Th)^\# \le \lVert Th \rVert_{\mathrm{BMO}} \le A_\infty \lambda = \frac\alpha2$. As $(Tf)^\# \le (Tg)^\# + (Th)^\#$, @eq:hbm-sharp-upper for $p = 2$ gives
$$ |\{ (Tf)^\# > \alpha \}| \le |\{ (Tg)^\# > \tfrac\alpha2 \}| \le \frac{4}{\alpha^2} \, C_{n,2}^2 A_2^2 \int_{\{ 2 A_\infty |f| > \alpha \}} |f|^2 \, dx . $$
We multiply by $p \alpha^{p-1}$, integrate and use Tonelli's theorem. As $p > 2$,
$$ \lVert (Tf)^\# \rVert_p^p \le 4p \, C_{n,2}^2 A_2^2 \int |f|^2 \int_0^{2 A_\infty |f|} \alpha^{p-3} \, d\alpha \, dx = \frac{4p}{p - 2} \, C_{n,2}^2 A_2^2 (2 A_\infty)^{p-2} \lVert f \rVert_p^p . $$
The function $Tf$ is in $L^2$, and $2 \le p$. So @thm:hbm-fefferman-stein with $p_0 = 2$ applies to $Tf$ and gives @eq:hbm-interpolation. The space $L^2 \cap L^p$ is dense in $L^p$, and @thm:cmpl-extension gives the extension.
:::

For a Calderón-Zygmund operator $T$ the bound on $L^2$ is part of the definition, and @thm:hbm-singular gives the second bound. By part 2 of that theorem it speaks of the same function $Tf$. So $T$ is bounded on $L^p$ for $2 < p < \infty$, and by @eq:hcz-transpose for $1 < p < 2$ too. This proof does not use the weak type $(1, 1)$. In Chapter 4 we went from $L^2$ down to $L^1$. Here we go up to $L^\infty$, and duality joins the two ways.

::: check chk:hbm-sharp
1. Let $f = \log |x|$ on the line. Show that $f^\#(rx) = f^\#(x)$ for $r \ne 0$, and find $f^\#(x)$ for $x \ne 0$ in terms of $\lVert f \rVert_{\mathrm{BMO}}$. Why does this not contradict @eq:hbm-fefferman-stein?
2. Where does the proof of @lem:hbm-good-lambda use the parent $Q_j'$, and not $Q_j$?
3. Which bound does @thm:hbm-interpolation give for the identity $T = I$?
:::
