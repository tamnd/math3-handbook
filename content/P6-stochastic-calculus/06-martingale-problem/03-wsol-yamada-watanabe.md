---
title: "The theorem of Yamada and Watanabe"
---

Two weak solutions may live on different spaces, so pathwise uniqueness says nothing about them directly. The way around is to build one space that carries copies of both, with one Brownian motion (@fig:wsol-gluing). For this we first check that being a solution is a property of the joint law of $(X, B)$.

::: figure fig:wsol-gluing {fig=p6-wsol-gluing width=0.95}
The space of the proof of @thm:wsol-yamada-watanabe. Each solution $(X^j, B^j)$ on its own space gives the conditional law $Q^j(w, \cdot)$ of $X^j$ given $B^j = w$, and @eq:wsol-gluing joins the two laws on one product of path spaces, with one Brownian path $w$.
:::

::: lemma lem:wsol-law (A solution is a property of the joint law)
Let $X$ be a continuous adapted process in $\mathbb{R}^d$ and $B$ an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^m$, and let $\sigma$ be Borel with $\int_0^t \lvert \sigma(X_s) \rvert^2 \, ds < \infty$ for all $t$, almost surely. There are Borel maps $\Phi_n \colon C^d \times C^m \to C^d$, which depend only on $\sigma$, with $\rho(\Phi_n(X, B), \int_0^\cdot \sigma(X_s) \, dB_s) \to 0$ in probability. In particular:

1. the law of the triple $(X, B, \int_0^\cdot \sigma(X_s) \, dB_s)$ depends only on the law of the pair $(X, B)$;
2. Let $(X, B)$ be a weak solution of @eq:wsol-sde, and let $(X', B')$ be a pair of the same kind on another filtered space with the same law. Then $(X', B')$ is a weak solution with the same initial law.
:::

::: proof
Let $t_k = k/n$. For $x \in C^d$ let $H^n(x)$ be the step function equal to $n \int_{t_{k-1}}^{t_k} \sigma(x(r)) \, dr$ on $(t_k, t_{k+1}]$ for $k \ge 1$, and to $0$ on $[0, t_1]$ and wherever an integral diverges. Put $\Phi_n(x, w)(t) = \sum_k H^n_{t_{k+1}}(x) \, (w(t_{k+1} \wedge t) - w(t_k \wedge t))$. These maps are Borel by Fubini's theorem. The process $H^n(X)$ takes on $(t_k, t_{k+1}]$ a value measurable for $\mathcal{F}_{t_k}$, so its integral against $B$ is the sum $\Phi_n(X, B)$.

Fix $T$ and a path with $f = \sigma(X_\cdot) \in L^2[0, T]$, and write $A_n f = H^n(X)$. By the Cauchy-Schwarz inequality the value on $(t_k, t_{k+1}]$ has the square at most $n \int_{t_{k-1}}^{t_k} \lvert f \rvert^2 \, dr$, so $\lVert A_n f \rVert_{L^2[0, T]} \le \lVert f \rVert_{L^2[0, T]}$. For continuous $g$, $A_n g(s)$ is a mean of $g$ over points within $2/n$ of $s$, except on $[0, t_1]$, so $A_n g \to g$ in $L^2[0, T]$. Continuous functions are dense in $L^2[0, T]$ (@thm:lsp-dense), and with the bound $\lVert A_n \rVert \le 1$ this gives $A_n f \to f$. So $K^n = H^n(X) - \sigma(X)$ has $\int_0^T \lvert K^n_s \rvert^2 \, ds \to 0$ almost surely.

Let $\delta > 0$ and $\tau_n = \inf\{t : \int_0^t \lvert K^n_s \rvert^2 \, ds \ge \delta\}$. Doob's inequality (@prop:ctm-doob) and the isometry (@cor:itoi-isometry) give $\mathbb{E} \sup_{t \le T \wedge \tau_n} \lvert \int_0^t K^n \, dB \rvert^2 \le 4 \delta$, so
$$ \mathbb{P}\Bigl( \sup_{t \le T} \Bigl\lvert \int_0^t K^n_s \, dB_s \Bigr\rvert > \varepsilon \Bigr) \le \mathbb{P}\Bigl( \int_0^T \lvert K^n_s \rvert^2 \, ds \ge \delta \Bigr) + \frac{4 \delta}{\varepsilon^2} . $$
The first term tends to $0$, and $\delta$ is arbitrary. This holds for each $T$, which is the convergence for $\rho$.

For part 1, the law of $(X, B, \Phi_n(X, B))$ is the image of the law of $(X, B)$, and these triples converge in probability, hence in law, to $(X, B, \int \sigma(X) \, dB)$. For part 2, the condition $\int_0^t (\lvert b(x(s)) \rvert + \lvert \sigma(x(s)) \rvert^2) \, ds < \infty$ for all $t$ is a Borel condition on the path $x$, so it holds for $X'$ almost surely. The set of triples $(x, w, y)$ with $x(t) = x(0) + \int_0^t b(x(s)) \, ds + y(t)$ for all rational $t$ is Borel, and by part 1 it has the same probability $1$ for both triples. By continuity the identity then holds for all $t$.
:::

The maps $\Phi_n$ do not involve the filtration. So the integral $\int \sigma(X) \, dB$ is the same for every filtration to which $X$ is adapted and for which $B$ is a Brownian motion.

::: theorem thm:wsol-yamada-watanabe (Yamada and Watanabe)
Let $x \in \mathbb{R}^d$. Suppose that @eq:wsol-sde has a weak solution from $x$, and that pathwise uniqueness holds for solutions from $x$. Then:

1. uniqueness in law holds from $x$;
2. there is a map $F \colon C^m \to C^d$ such that for each $t$ the path of $F(w)$ on $[0, t]$ is measurable for the $\mathbb{W}$-completion of $\mathcal{W}_t = \sigma(w(s) : s \le t)$. On every filtered space with an $(\mathcal{F}_t)$ Brownian motion $B$ in $\mathbb{R}^m$ the process $F(B)$ is a strong solution from $x$. Every strong solution from $x$ on that space equals $F(B)$ almost surely.
:::

::: proof
*Step 1: one space.* Let $(X^1, B^1)$ and $(X^2, B^2)$ be weak solutions from $x$. By the remark after @thm:cexp-regular-exists, which extends it to complete separable metric spaces, $X^j$ has a regular conditional law $Q^j(w, \cdot)$ given $B^j$: $\mathbb{P}(X^j \in A, B^j \in D) = \int_D Q^j(w, A) \, \mathbb{W}(dw)$. On $\Omega = C^d \times C^d \times C^m$ with the coordinates $(x^1, x^2, w)$ put
$$ \mathbb{P}(dx^1, dx^2, dw) = \mathbb{W}(dw) \, Q^1(w, dx^1) \, Q^2(w, dx^2) . $$ {#eq:wsol-gluing}
The two solutions are now glued along $w$, and $(x^j, w)$ has the law of $(X^j, B^j)$.

*Step 2: $w$ is a Brownian motion for both.* Fix $t$ and let $\theta_t w = w(t + \cdot) - w(t)$. On the space of $X^j$, the pair $(X^j_{\cdot \wedge t}, B^j_{\cdot \wedge t})$ is $\mathcal{F}_t$-measurable and $\theta_t B^j$ is independent of $\mathcal{F}_t$. Checking on the sets $\{B^j_{\cdot \wedge t} \in D, \theta_t B^j \in E\}$ and using @thm:salg-pi-lambda, we get $\mathbb{P}(X^j \in A \mid B^j) = \mathbb{P}(X^j \in A \mid B^j_{\cdot \wedge t})$ for $A \in \mathcal{C}_t$. So $Q^j(\cdot, A)$ agrees $\mathbb{W}$-almost everywhere with a $\mathcal{W}_t$-measurable function $q_j$. Under $\mathbb{W}$ the path $\theta_t w$ is independent of $\mathcal{W}_t$ with the law $\mathbb{W}$ (@prop:brown-increments). Hence, for $A_1, A_2 \in \mathcal{C}_t$, $D \in \mathcal{W}_t$ and a Borel set $E$,
$$ \begin{aligned} \mathbb{P}(x^1 \in A_1, x^2 \in A_2, w \in D, \theta_t w \in E) &= \int \mathbf{1}_D \, q_1 \, q_2 \, \mathbf{1}_E(\theta_t w) \, d\mathbb{W} \\ &= \mathbb{P}(x^1 \in A_1, x^2 \in A_2, w \in D) \, \mathbb{W}(E) . \end{aligned} $$
By @thm:salg-pi-lambda, $\theta_t w$ is independent of $\sigma(x^1(s), x^2(s), w(s) : s \le t)$. Let $(\mathcal{G}_t)$ be this filtration, completed and made right-continuous. The independence passes to $\mathcal{G}_t$, since the increments after $t + \varepsilon$ are independent of $\mathcal{G}_t$ and $w$ is continuous. So $w$ is a $(\mathcal{G}_t)$ Brownian motion, and $x^1$ and $x^2$ are adapted.

*Step 3: pathwise uniqueness.* By @lem:wsol-law, part 2, each $(x^j, w)$ is a weak solution from $x$ on $(\Omega, (\mathcal{G}_t), \mathbb{P})$. These are two solutions on one space with one Brownian motion, so $x^1 = x^2$ almost surely. Then $X^1$ and $X^2$ have the laws of $x^1$ and $x^2$, which are equal. This is part 1.

*Step 4: a function of the noise.* Take one weak solution twice, so $Q^1 = Q^2 = Q$. Step 3 gives $\int (Q(w, \cdot) \otimes Q(w, \cdot))(\Delta) \, \mathbb{W}(dw) = 1$ for the diagonal $\Delta$ of $C^d \times C^d$. So for $\mathbb{W}$-almost every $w$ and every Borel $A$, $Q(w, A) \, Q(w, A^c) = 0$, and $Q(w, \cdot)$ takes only the values $0$ and $1$. Such a law on a separable metric space is a point mass. For each $k$, one of countably many balls of radius $1/k$ that cover the space has the mass $1$. The intersection of these balls has the mass $1$ and at most one point. The map $w \mapsto (Q(w, \cdot) \otimes Q(w, \cdot))(\Delta)$ is measurable, by @thm:salg-pi-lambda applied to product sets, so the set $N_0$ where it is less than $1$ is a measurable null set. Off $N_0$ the law $Q(w, \cdot)$ is a point mass. Let $F(w)$ be this point for $w \notin N_0$, and the constant path $x$ for $w \in N_0$. For $A \in \mathcal{C}_t$, $\mathbf{1}_A(F(w)) = Q(w, A)$ off $N_0$, and $Q(\cdot, A) = q$ almost everywhere, with $q$ measurable for $\mathcal{W}_t$ by Step 2. This is the measurability of $F$, and $(F(w), w)$ has the law of $(X^1, B^1)$.

*Step 5: every space.* Let $B$ be an $(\mathcal{F}_t)$ Brownian motion on a filtered space. It has the law $\mathbb{W}$, so the preimages of $\mathbb{W}$-null sets are null sets, which lie in $\mathcal{F}_0$. Hence $F(B)$ is continuous and adapted, and $(F(B), B)$ has the law of the weak solution $(X^1, B^1)$. By @lem:wsol-law it is a solution, hence a strong solution from $x$ on this space, and by pathwise uniqueness every other one equals it.
:::

This is the **Yamada-Watanabe theorem**. Steps 1 to 3 use only the two solutions that are given, so pathwise uniqueness by itself implies uniqueness in law. With a random start the same proof works: condition on the pair $(X_0, B)$ in place of $B$. Part 2 gives more than @def:ssde-strong-solution asks: the solution is a fixed function of the noise, the same on every space. Together with @thm:ssde-yamada the theorem turns weak solutions into strong ones. In dimension one, a Lipschitz drift and a diffusion coefficient with $\lvert \sigma(x) - \sigma(y) \rvert \le \sqrt{\lvert x - y \rvert}$ give pathwise uniqueness, and then one weak solution is enough. Section 6.5 finds one when $b$ and $\sigma$ are also bounded and $\sigma^2$ is bounded below, and states Skorokhod's theorem, which covers coefficients of linear growth. Uniqueness in law does not give pathwise uniqueness: Tanaka's equation in Section 6.8 has the first and not the second.

::: check chk:wsol-yamada-watanabe
1. Where does the proof use that $B^j$ is a Brownian motion for the filtration of the space of $X^j$, and not only a Brownian motion?
2. For $dX_t = dB_t$ from $0$, what are the kernel $Q(w, \cdot)$ and the map $F$ of the proof?
:::
