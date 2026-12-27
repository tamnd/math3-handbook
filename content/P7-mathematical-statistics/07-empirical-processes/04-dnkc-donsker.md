---
title: Donsker's theorem for classes
---

We now give the limit of $G_n f = \sqrt n \, (P_n f - P f)$ over a class $\mathcal{F}$, and a condition on covering numbers under which the convergence holds.

## The bridge of a law

Let $\mathcal{F}$ have an envelope $F$ with $P F^2 < \infty$. By the central limit theorem for vectors (@thm:lind-multivariate) the limits at $f_1, \ldots, f_k$ are jointly normal with the covariances $P f_i f_j - P f_i \, P f_j$. A **P-bridge** is a [[gaussian-process|Gaussian process]] $(G_P f)_{f \in \mathcal{F}}$ with the mean $0$ and the covariance function
$$ \operatorname{Cov}(G_P f, G_P g) = P f g - P f \, P g . $$ {#eq:dnkc-bridge}

::: definition def:dnkc-donsker (Donsker class) {lean="none: Mathlib has no weak convergence in spaces of bounded functions"}
Let $\mathcal{F}$ follow the rule for suprema, with an envelope $F$ such that $P F^2 < \infty$. It is a **Donsker class** for $P$ if $G_n \Rightarrow G_P$ in $\ell^\infty(\mathcal{F})$ for a $P$-bridge $G_P$ with all paths in $UC_\rho(\mathcal{F})$, where $\rho$ is a distance for which $\mathcal{F}$ is totally bounded.
:::

If $P$ is uniform on $[0, 1]$ and $\mathcal{F}$ holds the half-lines $\mathbf{1}_{(-\infty, t]}$, then the $P$-bridge is the [[brownian-bridge|Brownian bridge]] $B$ on $[0, 1]$ (@exr:dnkc-bridge-covariance).

Let $H(\varepsilon) = \sup_Q \ln N(\mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2})$, where $Q$ goes through the laws with finite support and $\lVert F \rVert_{Q,2} > 0$, and let $J(a) = \int_0^a \sqrt{H(\varepsilon)} \, d\varepsilon$. The class satisfies the **uniform entropy condition** if
$$ J(1) = \int_0^1 \sqrt{H(\varepsilon)} \, d\varepsilon < \infty . $$ {#eq:dnkc-entropy}
Since $H$ does not increase, it is then finite for every $\varepsilon > 0$. Two members differ by at most $2F$, so $H(\varepsilon) = 0$ for $\varepsilon > 2$. Hence $J(a) \le J(1) + \sqrt{H(1)} \le 2 J(1)$ for all $a$: the integral to infinity is finite too.

## The size of the changes

::: lemma lem:dnkc-maximal (Changes over a set of pairs) {lean="none: it rests on chaining, which Mathlib does not have"}
Let $P F^2 < \infty$ and let @eq:dnkc-entropy hold. Let $\mathcal{A} \subseteq \mathcal{F} \times \mathcal{F}$ be a nonempty set of pairs whose differences $f - g$ follow the rule for suprema, and let $\theta_n = \sup_{\mathcal{A}} \lVert f - g \rVert_{P_n, 2}$. Then
$$ E \sup_{(f, g) \in \mathcal{A}} \lvert G_n (f - g) \rvert \le 52 \, E \Big[ \lVert F \rVert_{P_n, 2} \, J \Big( \frac{\theta_n}{\lVert F \rVert_{P_n, 2}} \Big) \Big] , $$ {#eq:dnkc-maximal}
where the bracket is $0$ if $\lVert F \rVert_{P_n, 2} = 0$. If $\lvert f - g \rvert \le a F$ for all pairs in $\mathcal{A}$, then the right side is at most $52 \, J(a) \lVert F \rVert_{P,2}$.
:::

::: proof
By @thm:vcu-symmetrization the left side is at most $2 \, E \sup_{\mathcal{A}} \lvert Z_f - Z_g \rvert$ with $Z_f = n^{-1/2} \sum_i \varepsilon_i f(X_i)$ and random signs $\varepsilon_i$. Hold the sample fixed. By @ex:chn-processes the process $Z$ satisfies @eq:chn-exponential for the distance $\lVert f - g \rVert_{P_n, 2}$, and its paths are continuous for it. All pairs of $\mathcal{A}$ have a distance below $\delta$ for each $\delta > \theta_n$. The law $P_n$ has finite support, so @thm:chn-continuity gives for the mean over the signs
$$ E_\varepsilon \sup_{\mathcal{A}} \lvert Z_f - Z_g \rvert \le 26 \int_0^\delta \sqrt{\ln N(\mathcal{F}, L_2(P_n), \varepsilon)} \, d\varepsilon \le 26 \, \lVert F \rVert_{P_n, 2} \, J \Big( \frac{\delta}{\lVert F \rVert_{P_n, 2}} \Big) . $$
The last step puts $\varepsilon = u \lVert F \rVert_{P_n, 2}$. Let $\delta \to \theta_n$, and take the mean over the sample. If $\lvert f - g \rvert \le a F$, then $\theta_n \le a \lVert F \rVert_{P_n, 2}$, and $E \lVert F \rVert_{P_n, 2} \le \lVert F \rVert_{P, 2}$ by the Cauchy-Schwarz inequality.
:::

If we add the function $0$ to $\mathcal{F}$, then $H$ grows by at most $\ln 2$. The pairs $(f, 0)$ have $\lvert f - 0 \rvert \le F$, so for every $n$
$$ E \lVert G_n \rVert_{\mathcal{F}} \le 52 \, \big( J(1) + 1 \big) \lVert F \rVert_{P, 2} . $$ {#eq:dnkc-size}

## The theorem

::: theorem thm:dnkc-donsker (Donsker's theorem for classes) {lean="none: it rests on chaining and on weak convergence in spaces of bounded functions"}
Let $\mathcal{F}$ follow the rule for suprema, with an envelope $F$ such that $P F^2 < \infty$, and let it satisfy the uniform entropy condition @eq:dnkc-entropy. Then $\mathcal{F}$ is a Donsker class for $P$, and the paths of $G_P$ are uniformly continuous for the distance $\rho(f, g) = \lVert f - g \rVert_{P, 2}$.
:::

The plan of the proof has four steps:

1. The class is totally bounded for $\rho$. For otherwise many functions would be far apart in some sample too, and a sample is a law with finite support.
2. By the lemma the changes of $G_n$ are small if the distances in the sample are small.
3. The squares $(f - g)^2$ form a Glivenko-Cantelli class, so distances in the sample are close to the true ones.
4. So $G_n$ is asymptotically equicontinuous, and the criterion of Section 7.3 gives the limit.

::: proof
If $P F^2 = 0$, then $G_n = 0$ almost surely. So let $P F^2 > 0$.

*Step 1.* Let $f_1, \ldots, f_m \in \mathcal{F}$ have distances $\rho(f_i, f_j) \ge 3 \varepsilon \lVert F \rVert_{P,2}$ for $i \ne j$. By the strong law for the finitely many functions $(f_i - f_j)^2$ and $F^2$ there are an $n$ and a sample with $\lVert f_i - f_j \rVert_{P_n, 2} \ge 2 \varepsilon \lVert F \rVert_{P_n, 2} > 0$ for all $i \ne j$. By @prop:rmn-packing $m \le N(\mathcal{F}, L_2(P_n), \varepsilon \lVert F \rVert_{P_n, 2}) \le e^{H(\varepsilon)}$. By the same proposition for $\rho$
$$ N \big( \mathcal{F}, L_2(P), 3 \varepsilon \lVert F \rVert_{P,2} \big) \le e^{H(\varepsilon)} < \infty . $$ {#eq:dnkc-total}

*Step 2.* For $\delta > 0$ let $\mathcal{A}_\delta$ hold the pairs with $\rho(f, g) < \delta$. Their differences follow the rule for suprema, as Section 7.2 showed. Let $a_n = \theta_n / \lVert F \rVert_{P_n, 2}$. By @lem:dnkc-maximal and the Cauchy-Schwarz inequality
$$ E \sup_{\mathcal{A}_\delta} \lvert G_n (f - g) \rvert \le 52 \, \lVert F \rVert_{P, 2} \, \big( E J(a_n)^2 \big)^{1/2} . $$

*Step 3.* Let $\mathcal{H}$ be the class of all $(f - g)^2$ with $f, g \in \mathcal{F}$. Its envelope $4 F^2$ has a finite mean. For $f, g, f', g' \in \mathcal{F}$
$$ \lvert (f - g)^2 - (f' - g')^2 \rvert \le 4 F \, \big( \lvert f - f' \rvert + \lvert g - g' \rvert \big) . $$
Let $Q$ have finite support and $Q F^2 > 0$, and let $R$ be the law with the density $F^2 / Q F^2$ for $Q$. Then $\lVert F h \rVert_{Q,2} = (Q F^2)^{1/2} \lVert h \rVert_{R,2}$ for every $h$. Let $f'$ and $g'$ be the centers nearest to $f$ and $g$ in a net of $\mathcal{F}$ with the radius $\varepsilon \lVert F \rVert_{R,2}$ in $L_2(R)$. Then
$$ \lVert (f - g)^2 - (f' - g')^2 \rVert_{Q,2} \le 4 \cdot 2 \varepsilon \, (Q F^2)^{1/2} \lVert F \rVert_{R,2} = 2 \varepsilon \, \lVert 4 F^2 \rVert_{Q,2} . $$
So $N(\mathcal{H}, L_2(Q), 2 \varepsilon \lVert 4F^2 \rVert_{Q,2}) \le e^{2 H(\varepsilon)}$ for every $Q$. By @thm:dnkc-gc-vc $\mathcal{H}$ is a Glivenko-Cantelli class. This is where we use $P F^2 < \infty$. So $\limsup_n \theta_n^2 \le \delta^2$ almost surely. Also $\lVert F \rVert_{P_n, 2} \to \lVert F \rVert_{P, 2}$. The function $J$ is continuous, bounded and does not decrease, so by dominated convergence
$$ \limsup_n E \sup_{\mathcal{A}_\delta} \lvert G_n (f - g) \rvert \le 52 \, \lVert F \rVert_{P, 2} \, J \Big( \frac{\delta}{\lVert F \rVert_{P,2}} \Big) . $$ {#eq:dnkc-modulus}

*Step 4.* The right side goes to $0$ with $\delta$. So by Markov's inequality $G_n$ is asymptotically equicontinuous for $\rho$. By @thm:lind-multivariate all vectors converge to those of a $P$-bridge. With Step 1 the class satisfies both hypotheses of @thm:dnkc-criterion.
:::

The bridge also has a version that is continuous for the smaller distance $\sigma(f, g) = (\operatorname{Var} (G_P f - G_P g))^{1/2} \le \rho(f, g)$. For by @eq:dnkc-total the entropy integral of $\mathcal{F}$ for $\sigma$ is at most $6 \lVert F \rVert_{P,2} J(1)$, and @thm:chn-continuity applies.

::: corollary cor:dnkc-vc-donsker (Classes of a finite dimension) {lean="none: it rests on thm:dnkc-donsker"}
Let $\mathcal{F}$ follow the rule for suprema, let its subgraphs have a finite VC dimension, and let $P F^2 < \infty$. Then $\mathcal{F}$ is a Donsker class for $P$.
:::

::: proof
For the dimension $d \ge 1$ @prop:dnkc-vc-subgraph gives $H(\varepsilon) \le 7 d \ln(4/\varepsilon)$ for $\varepsilon < 1$. The root of this is integrable on $(0, 1)$. The dimension $0$ means one function, and then the central limit theorem is enough.
:::

::: example ex:dnkc-empirical-df (The empirical distribution function)
Half-lines have the VC dimension $1$ and the envelope $1$. For uniform data on $[0, 1]$ with the empirical distribution function $U_n$ the corollary gives $\sqrt n \, (U_n(t) - t) \Rightarrow B$ in $\ell^\infty([0, 1])$. The paths of $B$ are continuous, since $\rho(s, t) = \sqrt{\lvert s - t \rvert}$ here. Now let $F$ be any distribution function. The data $X_i = F^{-1}(U_i)$ have the law of $F$, and $X_i \le t$ holds exactly if $U_i \le F(t)$. So $F_n(t) = U_n(F(t))$. The map $z \mapsto z \circ F$ does not increase the norm, and by @prop:dnkc-mapping
$$ \sqrt n \, (F_n - F) \Rightarrow B \circ F \quad \text{in } \ell^\infty(\mathbb{R}) \text{ for every } F . $$ {#eq:dnkc-donsker-line}
@fig:dnkc-process shows the convergence.
:::

::: figure fig:dnkc-process {fig=p7-dnkc-process width=1.0 panels=4}
Paths of $\sqrt n \, (U_n(t) - t)$ for uniform data, all with the same vertical scale. (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. (d) A path of the Brownian bridge $B$, computed at $1000$ points.
:::

Brackets give a second theorem of this kind, with a condition for one law $P$ only.

::: theorem thm:dnkc-ossiander (Donsker's theorem with brackets, stated) {lean="none: Mathlib has no weak convergence in spaces of bounded functions"}
Let $\mathcal{F}$ follow the rule for suprema with an envelope $F$ such that $P F^2 < \infty$. If
$$ \int_0^1 \sqrt{\ln N_{[\,]}(\mathcal{F}, L_2(P), \varepsilon)} \, d\varepsilon < \infty , $$ {#eq:dnkc-ossiander}
then $\mathcal{F}$ is a Donsker class for $P$.
:::

This is a theorem of Ossiander [@ossiander1987]. We do not prove it, and no proof in this chapter uses it.

::: check chk:dnkc-donsker
1. Show that $G_P$ and $G_P$ on the class $\{f + c : f \in \mathcal{F}\}$ have the same covariance for a constant $c$.
2. In which step does the proof use covering numbers for a law other than $P$ and $P_n$?
3. Is the class of all rectangles in the plane with sides parallel to the axes a Donsker class for every $P$?
:::
