---
title: The integral on $\mathbb{H}^2$
---

Fix $M \in \mathbb{H}^2$. The isometry @eq:itoi-elementary-isometry says that $H \mapsto H \cdot M$ keeps a norm, so it extends to the closure of the elementary processes. This section identifies the closure and characterizes the extension by covariations.

Let $\mathcal{P}$ be the progressive σ-algebra on $[0, \infty) \times \Omega$, and let $\mu_M(A) = \mathbb{E} \int_0^\infty \mathbf{1}_A(s, \cdot) \, d\langle M \rangle_s$ for $A \in \mathcal{P}$. The inner integral is a random variable, as the limit for $t \to \infty$ of the adapted process $\int_0^t \mathbf{1}_A \, d\langle M \rangle$ of @prop:qvs-continuous-progressive, part 2. $L^2(M)$ is the space of progressive processes $H$ with
$$ \lVert H \rVert_{L^2(M)}^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s < \infty , $$ {#eq:itoi-l2-norm}
where two processes are identified when they agree $\mu_M$-almost everywhere. So $L^2(M) = L^2([0, \infty) \times \Omega, \mathcal{P}, \mu_M)$, a Hilbert space by @thm:lsp-riesz-fischer. Each elementary process is in $L^2(M)$, since $|H| \le C$ gives $\lVert H \rVert_{L^2(M)}^2 \le C^2 \mathbb{E} \langle M \rangle_\infty$. For $M = B$ stopped at a time $T$, the measure $\mu_M$ is $ds \otimes \mathbb{P}$ on $[0, T] \times \Omega$.

::: lemma lem:itoi-dense (Elementary processes are dense)
The elementary processes are dense in $L^2(M)$.
:::

::: proof
The elementary processes form a subspace, so by @thm:hilb-decomposition it is enough to show that its orthogonal complement is $\{0\}$. Let $K \in L^2(M)$ with $\mathbb{E} \int_0^\infty K_s H_s \, d\langle M \rangle_s = 0$ for every elementary $H$. By the Cauchy-Schwarz inequality for the measure $d\langle M \rangle$ and then in $\omega$,
$$ \mathbb{E} \int_0^\infty |K_s| \, d\langle M \rangle_s \le \lVert K \rVert_{L^2(M)} \, (\mathbb{E} \langle M \rangle_\infty)^{1/2} < \infty . $$
So $X_t = \int_0^t K_s \, d\langle M \rangle_s$ is a continuous adapted process of finite variation (@prop:qvs-continuous-progressive, part 2), with $X_0 = 0$ and $\mathbb{E} \sup_t |X_t| < \infty$. For $s < t$ and $A \in \mathcal{F}_s$, the process $H = \mathbf{1}_A \mathbf{1}_{(s, t]}$ is elementary, and the hypothesis gives $\mathbb{E}[\mathbf{1}_A (X_t - X_s)] = 0$. So $X$ is a martingale, and @thm:qvs-fv-constant gives $X = 0$. Then, for almost every $\omega$, the signed measure $K \, d\langle M \rangle$ vanishes on all intervals $(s, t]$ with rational ends, hence on all Borel sets by @thm:salg-pi-lambda. Applied to $\{K > 0\}$ and to $\{K < 0\}$, this gives $\int_0^\infty |K_s| \, d\langle M \rangle_s = 0$, so $K = 0$ in $L^2(M)$.
:::

The extension could now be defined as the limit of $H^n \cdot M$ for elementary $H^n \to H$. A characterization by covariations is more useful, because it identifies the integral without a choice of $H^n$, and it proves the rules of Section 2.4 in two lines each.

::: theorem thm:itoi-integral (The Itô integral)
Let $M \in \mathbb{H}^2$ and $H \in L^2(M)$. There is a unique $H \cdot M \in \mathbb{H}^2$ such that for every $N \in \mathbb{H}^2$
$$ \langle H \cdot M, N \rangle_t = \int_0^t H_s \, d\langle M, N \rangle_s \quad (t \ge 0). $$ {#eq:itoi-characterization}
:::

The right side exists: by @thm:qvs-kunita-watanabe, $\int_0^\infty |H_s| \, d|\langle M, N \rangle|_s \le (\int_0^\infty H_s^2 \, d\langle M \rangle_s)^{1/2} \langle N \rangle_\infty^{1/2}$, and the right side is integrable by the Cauchy-Schwarz inequality.

::: proof
*Existence.* On $\mathbb{H}^2$ let $\Phi(N) = \mathbb{E} \int_0^\infty H_s \, d\langle M, N \rangle_s$. It is linear, because the covariation is bilinear, and the bound above with the Cauchy-Schwarz inequality gives
$$ |\Phi(N)| \le \lVert H \rVert_{L^2(M)} \, (\mathbb{E} \langle N \rangle_\infty)^{1/2} \le \lVert H \rVert_{L^2(M)} \, \lVert N \rVert . $$
$\mathbb{H}^2$ is a Hilbert space with the inner product $\mathbb{E}[X_\infty N_\infty]$ (@thm:qvs-h2-complete), so @thm:hilb-riesz-frechet gives $X \in \mathbb{H}^2$ with
$$ \mathbb{E}[X_\infty N_\infty] = \mathbb{E} \int_0^\infty H_s \, d\langle M, N \rangle_s \quad (N \in \mathbb{H}^2). $$ {#eq:itoi-riesz}
Since $X \in \mathbb{H}^2$, $X_0 = 0$.

For $N \in \mathbb{H}^2$ and a stopping time $T$, the stopped process $N^T$ is in $\mathbb{H}^2$, and $\langle M, N^T \rangle = \langle M, N \rangle^T$. Indeed, the sums of products for $M$ and $N^T$ over a partition of $[0, t]$ agree with those for $M$ and $N$ over $[0, t \wedge T]$, except in the term of the interval that contains $T$. That term tends to $0$ by the continuity of the paths, and the sums tend to the covariations (@prop:qvs-covariation-properties, part 2).

Now fix $N \in \mathbb{H}^2$ and a bounded stopping time $T \le n$. By @thm:ctm-optional-stopping, $X_T = \mathbb{E}[X_n \mid \mathcal{F}_T]$, and $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$ since $X \in \mathbb{H}^2$, so $X_T = \mathbb{E}[X_\infty \mid \mathcal{F}_T]$. As $N_T \in L^2(\mathcal{F}_T)$, this and @eq:itoi-riesz for $N^T$ give
$$ \mathbb{E}[X_T N_T] = \mathbb{E}[X_\infty N_T] = \mathbb{E} \int_0^T H_s \, d\langle M, N \rangle_s . $$
Let $Z = X N - \int_0^{\cdot} H \, d\langle M, N \rangle$. It is continuous and adapted, $Z_0 = 0$, $\sup_t |Z_t|$ is integrable by Doob's inequality (@prop:ctm-doob), and $\mathbb{E} Z_T = 0$ for every bounded stopping time $T$. For $s < t$ and $A \in \mathcal{F}_s$, the time $T = s$ on $A$ and $T = t$ off $A$ is a stopping time, and $\mathbb{E} Z_T = \mathbb{E} Z_t$ reads $\mathbb{E}[\mathbf{1}_A (Z_t - Z_s)] = 0$. So $Z$ is a martingale. Since $X N - \langle X, N \rangle$ is a local martingale (@prop:qvs-covariation-properties, part 1), the difference $\langle X, N \rangle - \int H \, d\langle M, N \rangle$ is a continuous local martingale of finite variation with the start $0$, and it vanishes by @thm:qvs-fv-constant. So $X$ satisfies @eq:itoi-characterization.

*Uniqueness.* If $X$ and $X'$ both satisfy it, then $\langle X - X', N \rangle = 0$ for all $N$. With $N = X - X'$ this gives $\langle X - X' \rangle = 0$, and @prop:qvs-h2-bracket gives $\mathbb{E}(X_\infty - X'_\infty)^2 = 0$, so $X = X'$.
:::

@fig:itoi-riesz shows the geometry of the proof. The process $H \cdot M$ is the point of $\mathbb{H}^2$ that represents the functional $\Phi$, and the elementary integrals approach it.

::: figure fig:itoi-riesz {fig=p6-itoi-riesz width=0.6}
The plane stands for $\mathbb{H}^2$. The lines are the level sets $\Phi(N) = c$ of the functional $N \mapsto \mathbb{E} \int_0^\infty H \, d\langle M, N \rangle$. The arrow $H \cdot M$ is perpendicular to them, and the integrals $H^n \cdot M$ of elementary processes $H^n \to H$ approach its tip.
:::

::: corollary cor:itoi-isometry (Itô isometry)
The map $H \mapsto H \cdot M$ is a linear isometry from $L^2(M)$ into $\mathbb{H}^2$, and $\langle H \cdot M \rangle = \int_0^{\cdot} H_s^2 \, d\langle M \rangle_s$. In particular
$$ \mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s . $$ {#eq:itoi-isometry}
For an elementary $H$, $H \cdot M$ is the process of @eq:itoi-elementary-integral. If elementary $H^n$ tend to $H$ in $L^2(M)$, then $\mathbb{E} \sup_t |(H^n \cdot M)_t - (H \cdot M)_t|^2 \to 0$.
:::

::: proof
If $X = H \cdot M$ and $X' = H' \cdot M$, then $aX + bX'$ satisfies @eq:itoi-characterization for $aH + bH'$, so linearity follows from uniqueness. The characterization with $N = M$ gives $\langle M, H \cdot M \rangle = \int H \, d\langle M \rangle$, and with $N = H \cdot M$ it gives $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$, as in the proof of @prop:itoi-elementary-isometry. Then @prop:qvs-h2-bracket gives @eq:itoi-isometry. For an elementary $H$, the process of @eq:itoi-elementary-integral is in $\mathbb{H}^2$ and satisfies @eq:itoi-characterization by @prop:itoi-elementary-isometry, so it is $H \cdot M$. The last claim follows from the isometry for $H^n - H$ and Doob's inequality $\mathbb{E} \sup_t Y_t^2 \le 4 \mathbb{E} Y_\infty^2$.
:::

The Itô integral is also written $\int_0^t H_s \, dM_s = (H \cdot M)_t$. The name **Itô integral** covers this process and its extensions in Section 2.5, and @eq:itoi-isometry is the **Itô isometry**.

For a bounded continuous adapted $H$, with $|H| \le C$, the approximation is explicit, and it brings back the left sums. Let
$$ H^n = \sum_{k=0}^{n 2^n - 1} H_{k 2^{-n}} \mathbf{1}_{(k 2^{-n}, (k+1) 2^{-n}]} . $$
Each $H^n$ is elementary, $H^n_s \to H_s$ for every $s > 0$ by the continuity of $H$, and $|H^n - H| \le 2C$. The measure $\mu_M$ is finite, with the total mass $\mathbb{E} \langle M \rangle_\infty$, and it gives no mass to $\{0\} \times \Omega$, since $\langle M \rangle$ is continuous. So $H^n \to H$ in $L^2(M)$ by dominated convergence (@thm:mct-dominated), and @cor:itoi-isometry gives
$$ \mathbb{E} \sup_t \Bigl| \sum_{k=0}^{n 2^n - 1} H_{k 2^{-n}} \bigl( M_{t \wedge (k+1) 2^{-n}} - M_{t \wedge k 2^{-n}} \bigr) - (H \cdot M)_t \Bigr|^2 \to 0 . $$
So for such $H$ the integral is the limit in $L^2$ of the dyadic left sums. Section 2.5 removes the bound on $H$ and the condition $M \in \mathbb{H}^2$, at the cost of a limit in probability.

::: example ex:itoi-bdb-square (The second moment of $\int_0^1 B \, dB$)
The stopped process $B^1$ is in $\mathbb{H}^2$, with $\langle B^1 \rangle_t = t \wedge 1$. The process $H = B$ is continuous and adapted, hence progressive, and $\mathbb{E} \int_0^\infty B_s^2 \, d(s \wedge 1) = \int_0^1 s \, ds = 1/2$. So $\int_0^1 B \, dB = (B \cdot B^1)_\infty$ exists, and
$$ \mathbb{E} \Bigl( \int_0^1 B_s \, dB_s \Bigr)^2 = \int_0^1 \mathbb{E} B_s^2 \, ds = \frac12 . $$ {#eq:itoi-bdb-square}
Section 2.5 shows that the integral is $(B_1^2 - 1)/2$, and indeed $\mathbb{E}(B_1^2 - 1)^2/4 = (3 - 2 + 1)/4 = 1/2$. With $200$ steps and $20000$ paths, the mean of the squared left sums is $0.4935$ with the standard error $0.0124$, and @fig:itoi-isometry shows the histogram of the sums.
:::

::: figure fig:itoi-isometry {fig=p6-itoi-isometry width=0.95}
(a) The histogram of $20000$ left sums for $\int_0^1 B \, dB$ with $200$ steps, and the density of $(Z^2 - 1)/2$ for $Z \sim N(0, 1)$. (b) The running mean of the squared sums against the number of paths, with the value $1/2$ of @eq:itoi-bdb-square.
:::

::: example ex:itoi-sign (An integrand that jumps)
Let $H_s = \mathbf{1}_{\{B_s > 0\}}$. It is progressive, since $B$ is progressive and $\mathbf{1}_{(0, \infty)}$ is a Borel function, but its paths jump each time $B$ crosses $0$, so $H$ is neither continuous nor elementary. It is in $L^2(B^1)$, because $H^2 \le 1$, and @thm:itoi-integral defines $\int_0^1 H \, dB$. The isometry gives
$$ \mathbb{E} \Bigl( \int_0^1 \mathbf{1}_{\{B_s > 0\}} \, dB_s \Bigr)^2 = \int_0^1 \mathbb{P}(B_s > 0) \, ds = \frac12 . $$
In the same way, with $\operatorname{sgn}(0) = -1$ and a fixed $T$, the process $Y = \operatorname{sgn}(B) \cdot B^T$ has the bracket $\langle Y \rangle_t = \int_0^{t \wedge T} \operatorname{sgn}(B_s)^2 \, ds = t \wedge T$, as for a Brownian motion stopped at $T$. So $Y^2 - t \wedge T$ is a local martingale (@thm:qvs-bracket), and since $Y \in \mathbb{H}^2$, @prop:qvs-h2-bracket applied to $Y^t$ gives $\mathbb{E} Y_t^2 = t \wedge T$. Chapter 4 shows that $Y$ is a Brownian motion stopped at $T$, and Chapter 9 relates $Y$ to $|B|$ and the local time of $B$ at $0$.
:::

::: check chk:itoi-l2
1. For which $p$ is $H_s = s^{-p}$ in $L^2(B^1)$?
2. Compute $\mathbb{E} (\int_0^2 B_s \, dB_s)^2$.
:::
