---
title: "Itô's representation theorem"
---

The answer to the question of Section 8.1 depends on the filtration, so we fix it first. Let $\mathcal{F}^0_t = \sigma(B_s : s \le t)$ be the natural filtration of $B$, and let $\mathcal{N}$ be the family of the null sets of $\mathcal{F}$.

::: definition def:mrep-brownian-filtration (Brownian filtration)
The **Brownian filtration** of $B$ is
$$ \mathcal{F}_t = \bigcap_{u > t} \sigma(\mathcal{F}^0_u \cup \mathcal{N}) \qquad (t \ge 0) . $$
:::

It satisfies the usual conditions (@def:ctm-usual-conditions): each $\mathcal{F}_t$ contains $\mathcal{N}$, and $\bigcap_{u > t} \mathcal{F}_u = \mathcal{F}_t$ by the definition. And $B$ is an $(\mathcal{F}_t)$ Brownian motion. For $t < t + \varepsilon < u$, the increment $B_u - B_{t + \varepsilon}$ is independent of $\mathcal{F}^0_{t + \varepsilon}$, so also of $\sigma(\mathcal{F}^0_{t + \varepsilon} \cup \mathcal{N})$, which contains $\mathcal{F}_t$. So $\mathbb{E}[\mathbf{1}_G e^{i \lambda (B_u - B_{t + \varepsilon})}] = \mathbb{P}(G) e^{-\lambda^2 (u - t - \varepsilon)/2}$ for $G \in \mathcal{F}_t$, and as $\varepsilon \to 0$ dominated convergence gives the same with $B_u - B_t$ and $u - t$. @thm:mrep-ito shows that the intersection over $u > t$ adds nothing.

::: theorem thm:mrep-ito (Itô's representation theorem)
Let $F \in L^2(\mathcal{F}_T)$. There is $H \in L^2(B^T)$ with
$$ F = \mathbb{E} F + \int_0^T H_s \, dB_s \quad \text{almost surely}, $$ {#eq:mrep-ito}
and $H$ is unique up to a set of $[0, T] \times \Omega$ of measure $0$ for $ds \otimes \mathbb{P}$. Moreover $\mathcal{F}_T = \sigma(\mathcal{F}^0_T \cup \mathcal{N})$, and every set of $\mathcal{F}_0$ has probability $0$ or $1$.
:::

This is the **Itô representation theorem**. Its proof needs one lemma: a variable that is orthogonal to all exponentials of the path is orthogonal to every event of the path.

::: lemma lem:mrep-dense (Exponentials determine a variable)
Let $S > 0$ and $Z \in L^2(\mathbb{P})$, and let $\mathbb{E}[Z \exp(\sum_{j=1}^n \mu_j B_{t_j})] = 0$ for all $n \ge 1$, all times $t_1, \dots, t_n \in [0, S]$ and all real $\mu_1, \dots, \mu_n$. Then $\mathbb{E}[Z \mathbf{1}_G] = 0$ for every $G \in \sigma(\mathcal{F}^0_S \cup \mathcal{N})$.
:::

::: proof
Fix the times, let $Y = (B_{t_1}, \dots, B_{t_n})$ and $u \in \mathbb{R}^n$. For real $s$ the partial sums of $e^{s u \cdot Y} = \sum_k s^k (u \cdot Y)^k / k!$ are bounded by $e^{\lvert s \rvert \lvert u \cdot Y \rvert}$. The variable $u \cdot Y$ is normal, so $\mathbb{E} e^{2 \lvert s \rvert \lvert u \cdot Y \rvert} < \infty$, and by the Cauchy-Schwarz inequality $\mathbb{E} \lvert Z \rvert e^{\lvert s \rvert \lvert u \cdot Y \rvert} < \infty$. By dominated convergence (@thm:mct-dominated),
$$ 0 = \mathbb{E}[Z e^{s u \cdot Y}] = \sum_{k \ge 0} \frac{s^k}{k!} \mathbb{E}[Z (u \cdot Y)^k] \qquad (s \in \mathbb{R}) . $$
A power series that vanishes on $\mathbb{R}$ has all its coefficients $0$, so $\mathbb{E}[Z (u \cdot Y)^k] = 0$ for every $k$. The same domination with $i$ in place of $s$ gives $\mathbb{E}[Z e^{i u \cdot Y}] = \sum_k i^k \mathbb{E}[Z (u \cdot Y)^k]/k! = 0$.

Let $\nu^\pm(A) = \mathbb{E}[Z^\pm \mathbf{1}_A(Y)]$ for Borel sets $A \subseteq \mathbb{R}^n$, where $Z^+$ and $Z^-$ are the positive and the negative part of $Z$. These finite measures have the same Fourier transform, $\int e^{i u \cdot y} \, \nu^+(dy) = \int e^{i u \cdot y} \, \nu^-(dy)$ for all $u$. At $u = 0$ this says $\nu^+(\mathbb{R}^n) = \nu^-(\mathbb{R}^n) = c$. If $c > 0$, then $\nu^+/c$ and $\nu^-/c$ are laws of random vectors with the same characteristic function, so they are equal by @prop:chf-vector-uniqueness. So $\nu^+ = \nu^-$ in both cases, that is, $\mathbb{E}[Z \mathbf{1}_G] = 0$ for every $G \in \sigma(Y)$.

Let $\mathcal{P}$ consist of the null sets and of the sets of $\sigma(B_{t_1}, \dots, B_{t_n})$ for all finite sets of times in $[0, S]$. Two sets of the second kind lie in one such σ-algebra, for the union of their times, and a set meets a null set in a null set, so $\mathcal{P}$ is a π-system. The sets $G \in \mathcal{F}$ with $\mathbb{E}[Z \mathbf{1}_G] = 0$ form a Dynkin system, by dominated convergence for increasing unions, and it contains $\mathcal{P}$. By @thm:salg-pi-lambda it contains $\sigma(\mathcal{P}) = \sigma(\mathcal{F}^0_S \cup \mathcal{N})$.
:::

::: proof (Proof of @thm:mrep-ito)
For $S > 0$ let $R_S = \{ c + \int_0^S H \, dB : c \in \mathbb{R}, \, H \in L^2(B^S) \}$, a linear subspace of $L^2(\mathcal{F}_S)$.

Step 1: $R_S$ is closed, and a representation is unique. For $H \in L^2(B^S)$ the integral $H \cdot B^S$ lies in $\mathbb{H}^2$ (@thm:itoi-integral), so it is a martingale from $0$, and $\mathbb{E} \int_0^S H \, dB = 0$. With the isometry @eq:itoi-isometry,
$$ \mathbb{E} \Big( c + \int_0^S H \, dB \Big)^2 = c^2 + \mathbb{E} \int_0^S H_s^2 \, ds . $$ {#eq:mrep-norm}
So $(c, H) \mapsto c + \int_0^S H \, dB$ is a linear isometry from the Hilbert space $\mathbb{R} \times L^2(B^S)$ onto $R_S$. If $c_k + \int_0^S H^k \, dB$ converge in $L^2$, then $(c_k, H^k)$ is a Cauchy sequence, it converges to some $(c, H)$, and the limit is $c + \int_0^S H \, dB$. So $R_S$ is closed. If two representations give the same variable, @eq:mrep-norm for their difference shows that the constants agree and the integrands agree $ds \otimes \mathbb{P}$-almost everywhere.

Step 2: the exponentials lie in $R_S$. Let $f = \sum_{j=1}^n a_j \mathbf{1}_{(s_{j-1}, s_j]}$ be a step function with $0 = s_0 < \dots < s_n = S$. Then $X_t = \int_0^t f \, dB = \sum_j a_j (B_{t \wedge s_j} - B_{t \wedge s_{j-1}})$ is a continuous martingale with $\langle X \rangle_t = V_t = \int_0^t f^2 \, ds$, and $X_t$ has the law $N(0, V_t)$. By @thm:itof-exponential and associativity (@eq:itoi-associativity), $Z_t = \exp(X_t - V_t/2)$ satisfies
$$ Z_t = 1 + \int_0^t Z_r \, dX_r = 1 + \int_0^t Z_r f(r) \, dB_r . $$ {#eq:mrep-exponential}
The process $Z f$ is progressive, and $\mathbb{E} Z_r^2 = e^{-V_r} \mathbb{E} e^{2 X_r} = e^{V_r} \le e^{V_S}$, so $\mathbb{E} \int_0^S Z_r^2 f(r)^2 \, dr \le S \max_j a_j^2 \, e^{V_S} < \infty$. So $Z f \in L^2(B^S)$ and $Z_S \in R_S$. For times $t_j \in [0, S]$ and reals $\mu_j$, the step function $f = \sum_j \mu_j \mathbf{1}_{(0, t_j]}$ has $X_S = \sum_j \mu_j B_{t_j}$, and $\exp(\sum_j \mu_j B_{t_j}) = e^{V_S/2} Z_S$ lies in $R_S$.

Step 3: $R_S$ contains every $F \in L^2$ that is measurable for $\mathcal{G}_S = \sigma(\mathcal{F}^0_S \cup \mathcal{N})$. By @thm:hilb-decomposition in $L^2(\mathcal{F}_S)$, $F = F_1 + Z$ with $F_1 \in R_S$ and $Z$ orthogonal to $R_S$. By Step 2, $Z$ is orthogonal to the exponentials, and by @lem:mrep-dense $\mathbb{E}[Z \mathbf{1}_G] = 0$ for all $G \in \mathcal{G}_S$. The simple functions of $\mathcal{G}_S$ are dense in $L^2(\mathcal{G}_S)$ (@thm:lsp-dense), so $\mathbb{E}[Z F] = 0$. Then $\mathbb{E} Z^2 = \mathbb{E}[Z F] - \mathbb{E}[Z F_1] = 0$, and $F = F_1 \in R_S$.

Step 4: the theorem. Let $F \in L^2(\mathcal{F}_T)$ and $S = T + 1$. By the definition $\mathcal{F}_T \subseteq \mathcal{G}_S$, so Step 3 gives $F = c + \int_0^S H \, dB$. The integral $H \cdot B^S$ is a martingale and $F$ is measurable for $\mathcal{F}_T$, so $F = \mathbb{E}[F \mid \mathcal{F}_T] = c + \int_0^T H \, dB$, and $H$ on $[0, T]$ lies in $L^2(B^T)$. Taking means gives $c = \mathbb{E} F$, and Step 1 with $S = T$ gives uniqueness.

Step 5: the filtration. The paths of $H \cdot B$ are continuous, so $\int_0^T H \, dB = \lim_k \int_0^{T - 1/k} H \, dB$ almost surely. Each term is measurable for $\mathcal{F}_{T - 1/k} \subseteq \mathcal{G}_T$, and $\mathcal{G}_T$ contains the null sets, so $F$ agrees almost surely with a variable measurable for $\mathcal{G}_T$. For $G \in \mathcal{F}_T$ and $F = \mathbf{1}_G$ this makes $G$ differ from a set of $\mathcal{G}_T$ by a null set, so $G \in \mathcal{G}_T$. Last, let $G \in \mathcal{F}_0 \subseteq \mathcal{F}_T$, and write $\mathbf{1}_G = \mathbb{P}(G) + \int_0^T H \, dB$. Conditioning on $\mathcal{F}_0$ gives $\mathbf{1}_G = \mathbb{P}(G)$ almost surely, so $\mathbb{P}(G)$ is $0$ or $1$.
:::

The proof has the shape of @fig:mrep-dense. The represented variables form a closed subspace, it contains the exponentials, and a variable orthogonal to it is $0$. The last statement of the theorem is the zero-one law of Blumenthal for $B$: an event that is decided by the path on every interval $[0, \varepsilon]$ has probability $0$ or $1$.

::: figure fig:mrep-dense {fig=p6-mrep-dense width=0.95 panels=2}
(a) The represented variables $R$ form a closed subspace of $L^2(\mathcal{F}_T)$, here a plane, and the exponentials of step functions lie in it. A variable $Z$ orthogonal to $R$ stands at a right angle to the plane. (b) The steps of the proof: the exponentials lie in $R$ by Itô's formula, $R$ is closed by the isometry, a $Z$ orthogonal to the exponentials has $\mathbb{E}[Z e^{\lambda \cdot Y}] = 0$ for every vector $Y$ of values of $B$, and so $Z = 0$.
:::

::: example ex:mrep-exp (The integrand of $e^{B_1}$)
Take $S = 1$ and $f = 1$ in @eq:mrep-exponential: $e^{B_1 - 1/2} = 1 + \int_0^1 e^{B_s - s/2} \, dB_s$. Multiplied by $e^{1/2}$ this is
$$ e^{B_1} = e^{1/2} + \int_0^1 e^{B_s + (1 - s)/2} \, dB_s . $$
The constant is $\mathbb{E} e^{B_1} = e^{1/2}$, and the integrand is again the slope of the best guess: $\mathbb{E}[e^{B_1} \mid \mathcal{F}_s] = e^{B_s + (1 - s)/2}$, a function of $B_s$ that is its own derivative. On the path of @ex:mrep-cube, $e^{B_1} = 3.1417$ and $e^{B_1} - e^{1/2} = 1.4930$, and the left sums of the integrand end at $1.5189$.
:::

The theorem and its proof hold for a Brownian motion in $\mathbb{R}^d$ with its Brownian filtration, with $H$ a vector of $d$ progressive processes and $\int H \cdot dB = \sum_i \int H^i \, dB^i$. Only the exponentials change: $f$ is a step function with values in $\mathbb{R}^d$.

::: check chk:mrep-ito-representation
1. Where does the proof use that the filtration is generated by $B$, and not a larger one?
2. Let $F \in L^2(\mathcal{F}_{1/2})$ and write $F = \mathbb{E} F + \int_0^1 H \, dB$. Why is $H = 0$ on $(1/2, 1]$?
:::
