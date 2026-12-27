---
title: "Densities on a filtration"
---

Let $T \in (0, \infty]$, and let $\mathbb{Q}$ be a probability on $\mathcal{F}_T$ with $\mathbb{Q} \ll \mathbb{P}$ on $\mathcal{F}_T$. By the Radon-Nikodym theorem (@thm:radn-radon-nikodym) there is an $\mathcal{F}_T$-measurable $D \ge 0$ with $\mathbb{Q}(A) = \mathbb{E}[D \mathbf{1}_A]$ for $A \in \mathcal{F}_T$, so $\mathbb{E} D = 1$ and $D = d\mathbb{Q}/d\mathbb{P}$ in the sense of @def:pexp-change-measure. A change of measure on a filtration has a density on each $\mathcal{F}_t$, and these densities form a martingale.

::: definition def:girs-density-process (Density process)
The density process of $\mathbb{Q}$ with respect to $\mathbb{P}$ on $[0, T]$ is a càdlàg version $(Z_t)_{t \le T}$ of the martingale $\mathbb{E}[D \mid \mathcal{F}_t]$, with $Z_T = D$.
:::

This is the **density process**. The version exists by @thm:ctm-cadlag. Three facts follow at once. First, $Z_t$ is the density of $\mathbb{Q}$ on $\mathcal{F}_t$: for $A \in \mathcal{F}_t$, $\mathbb{Q}(A) = \mathbb{E}[D \mathbf{1}_A] = \mathbb{E}[Z_t \mathbf{1}_A]$ by the tower rule (@thm:cexp-properties). Second, $Z$ is a closed martingale, closed by $D$, so it is uniformly integrable (@prop:mconv-cexp-ui, @thm:mconv-ui). Third, for a stopping time $\tau \le T$ with $\tau$ bounded, $Z_\tau$ is the density of $\mathbb{Q}$ on $\mathcal{F}_\tau$, by optional stopping (@thm:ctm-optional-stopping). When each $\mathcal{F}_n$ comes from a finite partition, $Z_n$ is the ratio $\mathbb{Q}(A)/\mathbb{P}(A)$ on each block $A$, and @prop:mconv-radon-nikodym is the model case of this section.

::: example ex:girs-density-drift (The density process of a drift)
Let $B$ be an $(\mathcal{F}_t)$ Brownian motion, $\theta \in \mathbb{R}$, $T < \infty$, and $D = e^{\theta B_T - \theta^2 T/2}$. Since $B_T - B_t$ is independent of $\mathcal{F}_t$ with the law $N(0, T - t)$,
$$ Z_t = e^{\theta B_t - \theta^2 T/2} \, \mathbb{E} \, e^{\theta (B_T - B_t)} = e^{\theta B_t - \theta^2 t/2} = \mathcal{E}(\theta B)_t , \qquad t \le T . $$
@fig:girs-density-process draws paths of $Z$ for $\theta = 1$. The mean of $Z_t$ stays $1$, while its median $e^{-t/2}$ falls to $0$.
:::

::: figure fig:girs-density-process {fig=p6-girs-density-process width=0.95}
(a) Twenty paths of the density process $Z_t = e^{B_t - t/2}$ of @ex:girs-density-drift on $[0, 4]$, on a logarithmic scale, with the median $e^{-t/2}$ (dashed). (b) The mean of $Z_t$ over $2000$ paths (solid), which stays near $1$, and the share of these paths with $Z_t < 1$ (dotted), which grows to $0.84$ at $t = 4$.
:::

Conditional means under $\mathbb{Q}$ are conditional means under $\mathbb{P}$, weighted by the density.

::: proposition prop:girs-bayes (The formula of Bayes)
Let $s \le t \le T$ with $t < \infty$, and let $X$ be $\mathcal{F}_t$-measurable with $\mathbb{E}_{\mathbb{Q}} \lvert X \rvert < \infty$. Then $Z_s > 0$ $\mathbb{Q}$-almost surely, and
$$ \mathbb{E}_{\mathbb{Q}}[X \mid \mathcal{F}_s] = \frac{\mathbb{E}[X Z_t \mid \mathcal{F}_s]}{Z_s} \qquad \mathbb{Q}\text{-almost surely.} $$ {#eq:girs-bayes}
:::

::: proof
$\mathbb{Q}(Z_s = 0) = \mathbb{E}[Z_s \mathbf{1}\{Z_s = 0\}] = 0$. The variable $XZ_t$ is $\mathbb{P}$-integrable, since $\mathbb{E} \lvert X \rvert Z_t = \mathbb{E}_{\mathbb{Q}} \lvert X \rvert$. Let $R$ be the right side of @eq:girs-bayes on $\{Z_s > 0\}$ and $0$ elsewhere; it is $\mathcal{F}_s$-measurable. For $A \in \mathcal{F}_s$, put $A' = A \cap \{Z_s > 0\}$. With the density $Z_s$ on $\mathcal{F}_s$, the density $Z_t$ on $\mathcal{F}_t$ and @thm:cexp-properties,
$$ \mathbb{E}_{\mathbb{Q}}[R \mathbf{1}_A] = \mathbb{E}[Z_s R \mathbf{1}_{A'}] = \mathbb{E}\big[\mathbb{E}[X Z_t \mid \mathcal{F}_s] \mathbf{1}_{A'}\big] = \mathbb{E}[X Z_t \mathbf{1}_{A'}] = \mathbb{E}_{\mathbb{Q}}[X \mathbf{1}_{A'}] = \mathbb{E}_{\mathbb{Q}}[X \mathbf{1}_A] , $$
the last step since $\mathbb{Q}(A \setminus A') = 0$. So $R$ is a version of $\mathbb{E}_{\mathbb{Q}}[X \mid \mathcal{F}_s]$.
:::

So an adapted process $Y$ with $\mathbb{E}_{\mathbb{Q}} \lvert Y_t \rvert < \infty$ is a $\mathbb{Q}$-martingale on $[0, T]$ if and only if $YZ$ is a $\mathbb{P}$-martingale on $[0, T]$. Indeed, @eq:girs-bayes with $X = Y_t$ gives $\mathbb{E}_{\mathbb{Q}}[Y_t \mid \mathcal{F}_s] = Y_s$ exactly when $\mathbb{E}[Y_t Z_t \mid \mathcal{F}_s] = Y_s Z_s$ on $\{Z_s > 0\}$. On $\{Z_s = 0\}$ both sides of the last equation are $0$, because $\mathbb{E}[Z_t \mathbf{1}\{Z_s = 0\}] = \mathbb{E}[Z_s \mathbf{1}\{Z_s = 0\}] = 0$ and $Z_t \ge 0$ force $Z_t = 0$ there.

From now on, $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_T$ and $\mathbb{Q} = \mathbb{P}$ on $\mathcal{F}_0$, so $Z_0 = 1$. For the filtration of a Brownian motion, every martingale has a continuous version (Chapter 8), and then so has $Z$.

::: proposition prop:girs-exponential-form (A positive density process is an exponential)
Let $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_T$, and let the density process $Z$ be continuous with $Z_0 = 1$. Then almost surely $Z_t > 0$ for all $t \le T$, the process $L_t = \int_0^t Z_s^{-1} \, dZ_s$ is a continuous local martingale on $[0, T]$, and $Z = \mathcal{E}(L)$. It is the only continuous local martingale $L$ with $L_0 = 0$ and $Z = \mathcal{E}(L)$.
:::

::: proof
Let $\tau = \inf\{t \le T : Z_t = 0\}$, with $\inf \emptyset = \infty$, and let $t \le T$ be finite. The set $\{\tau \le t\}$ lies in $\mathcal{F}_{\tau \wedge t}$, and $Z_{\tau \wedge t} = 0$ on it by continuity. Optional stopping for $\tau \wedge t \le t$ gives
$$ \mathbb{Q}(\tau \le t) = \mathbb{E}[Z_t \mathbf{1}\{\tau \le t\}] = \mathbb{E}[Z_{\tau \wedge t} \mathbf{1}\{\tau \le t\}] = 0 . $$
As $\mathbb{P} \ll \mathbb{Q}$ on $\mathcal{F}_t$, also $\mathbb{P}(\tau \le t) = 0$. Letting $t$ run through the integers up to $T$ and $T$ itself, $\tau = \infty$ almost surely. So each path of $Z$ is positive and continuous, hence bounded below by a positive number on each compact interval, and $Z^{-1}$ is continuous and adapted. The integral $L$ exists, and $\langle L \rangle = \int Z^{-2} \, d\langle Z \rangle$ by @prop:itoi-stopping.

Let $\tau_n = \inf\{t : Z_t \le 1/n\}$ and take $f \in C^2(\mathbb{R})$ with $f = \log$ on $[1/n, \infty)$. Itô's formula (@thm:itof-ito) for $f(Z^{\tau_n})$ gives
$$ \log Z_t = \int_0^t \frac{dZ_s}{Z_s} - \frac12 \int_0^t \frac{d\langle Z \rangle_s}{Z_s^2} = L_t - \frac12 \langle L \rangle_t \qquad \text{for } t \le \tau_n , $$
and $\tau_n \to \infty$, so $Z = \exp(L - \frac12 \langle L \rangle) = \mathcal{E}(L)$. If also $Z = \mathcal{E}(L')$, then $L - L' = \frac12 (\langle L \rangle - \langle L' \rangle)$ is a continuous local martingale of finite variation with the start $0$, hence $0$ by @thm:qvs-fv-constant.
:::

In @ex:girs-density-drift, $L = \theta B^T$. Without $\mathbb{P} \ll \mathbb{Q}$ the density process can reach $0$, as in the first question of @chk:girs-density.

::: check chk:girs-density
1. Let $\mathbb{Q}$ have the density $D = 2 \cdot \mathbf{1}\{B_1 > 0\}$ on $\mathcal{F}_1$. Find $Z_t$ for $t \le 1$. Is $\mathbb{Q} \sim \mathbb{P}$?
2. Show that $1/Z$ is a $\mathbb{Q}$-martingale on $[0, T]$ when $\mathbb{Q} \sim \mathbb{P}$, and find its meaning.
:::
