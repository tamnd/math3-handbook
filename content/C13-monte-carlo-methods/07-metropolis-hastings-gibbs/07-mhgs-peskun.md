---
title: Comparing chains
---

Many kernels leave the same $\pi$ invariant. A chain is better when its averages have a smaller asymptotic variance. Peskun found an order on kernels that decides this without computing any variance.

::: definition def:mhgs-peskun-order (Peskun order) {lean="none: Mathlib has no Peskun order"}
Let the singletons of $E$ and the diagonal of $E \times E$ be measurable. Let $P$ and $Q$ be Markov kernels on $E$ that leave $\pi$ invariant. The kernel $P$ *dominates $Q$ off the diagonal*, written $P \succeq Q$, if for $\pi$-almost every $x$,
$$ P(x, A \setminus \{x\}) \ge Q(x, A \setminus \{x\}) \quad \text{for all } A \in \mathcal{E} . $$
This relation is the **Peskun order**. On a finite set it says $P(x, y) \ge Q(x, y)$ for all $x \ne y$.
:::

The definition follows Tierney [@tierney1998, Section 3]; Peskun stated it for finite sets [@peskun1973].

## The Metropolis rule is the largest

Fix $\pi$ and a proposal $q$ as in @sec:mhgs-kernel. Let $a : E \times E \to [0, 1]$ be measurable with $\pi(x) q(x, y) a(x, y) = \pi(y) q(y, x) a(y, x)$ for all $x, y$. By the remark after @thm:mhgs-detailed-balance, the kernel $P_a$ of @eq:mhgs-kernel with $a$ in place of $\alpha$ is reversible with respect to $\pi$. One example is the *Barker rule*
$$ a_B(x, y) = \frac{\pi(y) q(y, x)}{\pi(x) q(x, y) + \pi(y) q(y, x)} , $$ {#eq:mhgs-barker}
with $a_B = 0$ where the denominator is $0$.

::: proposition prop:mhgs-metropolis-optimal (The Metropolis rule is optimal) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
For every such $a$, $a(x, y) \le \alpha(x, y)$ wherever $\pi(x) q(x, y) > 0$. Hence the Metropolis-Hastings kernel $P$ satisfies $P \succeq P_a$.
:::

::: proof
Let $\pi(x) q(x, y) > 0$. Since $a \le 1$, $\pi(x) q(x, y) a(x, y) \le \pi(x) q(x, y)$, and by the symmetry, $\pi(x) q(x, y) a(x, y) = \pi(y) q(y, x) a(y, x) \le \pi(y) q(y, x)$. So by @eq:mhgs-min,
$$ \pi(x) q(x, y) a(x, y) \le \min\bigl( \pi(x) q(x, y), \pi(y) q(y, x) \bigr) = \pi(x) q(x, y) \alpha(x, y) , $$
and we divide by $\pi(x) q(x, y)$. For $x$ with $\pi(x) > 0$, which is $\pi$-almost every $x$, and for $A \in \mathcal{E}$,
$$ \begin{aligned} P_a(x, A \setminus \{x\}) &= \int_{A \setminus \{x\}} a(x, y) q(x, y) \, \lambda(dy) \\ &\le \int_{A \setminus \{x\}} \alpha(x, y) q(x, y) \, \lambda(dy) = P(x, A \setminus \{x\}) , \end{aligned} $$
since the integrands agree where $q(x, y) = 0$ and $a \le \alpha$ elsewhere.
:::

## Peskun's theorem on a finite set

Let $E$ be finite, and let $P$ be irreducible with $\pi P = \pi$ and $\pi > 0$ on $E$. For $f : E \to \mathbb{R}$, let $\bar f = f - \pi(f)$. By @thm:renw-chain-clt of P4, the averages of $f$ along the chain satisfy a central limit theorem with the variance
$$ \sigma^2(f, P) = \frac{1}{\mathbb{E}_x \tau_x^+} \, \mathbb{E}_x \Bigl[ \Bigl( \sum_{k=0}^{\tau_x^+ - 1} \bar f(X_k) \Bigr)^2 \Bigr] , $$ {#eq:mhgs-block-variance}
for any $x \in E$, where $\tau_x^+$ is the first return time to $x$. Chapter 8 writes $\sigma^2_\infty(f)$ for this number when the chain is fixed; here we name the chain, since we compare two chains. P4 notes that the second moment is finite on a finite set, since return times have geometric tails. On $L^2_0 = \{g : \pi(g) = 0\}$ we use the inner product $\langle g, h \rangle_\pi = \sum_x \pi(x) g(x) h(x)$.

::: lemma lem:mhgs-variance-formula (The variance by the Poisson equation) {lean="none: Mathlib has no central limit theorem for Markov chains"}
The operator $I - P$ maps $L^2_0$ onto $L^2_0$ and is invertible there. Let $g \in L^2_0$ solve $g - Pg = \bar f$. Then
$$ \sigma^2(f, P) = 2 \langle \bar f, g \rangle_\pi - \langle \bar f, \bar f \rangle_\pi = \bigl\langle \bar f, (I + P)(I - P)^{-1} \bar f \bigr\rangle_\pi . $$ {#eq:mhgs-variance-formula}
:::

::: proof
*Invertibility.* Since $\pi(Pg) = (\pi P)(g) = \pi(g)$, $P$ maps $L^2_0$ into itself. Let $h = Ph$, and let $h$ take its largest value at $x$. Then $h(x) = \sum_y P(x, y) h(y)$ forces $h(y) = h(x)$ whenever $P(x, y) > 0$. So the set where $h$ is largest is closed under steps of the chain, and by irreducibility it is $E$. Thus $h$ is constant, and $h \in L^2_0$ gives $h = 0$. So $I - P$ is injective on the finite-dimensional space $L^2_0$, hence invertible.

*A martingale.* Start the chain at $x$, let $\mathcal{F}_k = \sigma(X_0, \ldots, X_k)$ and $\tau = \tau_x^+$. Let $D_k = g(X_k) - Pg(X_{k-1})$ for $k \ge 1$. By the Markov property, $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$ and $\mathbb{E}[D_k^2 \mid \mathcal{F}_{k-1}] = \phi(X_{k-1})$ with $\phi = P(g^2) - (Pg)^2$. Since $\bar f = g - Pg$,
$$ \sum_{k=0}^{\tau - 1} \bar f(X_k) = \sum_{k=1}^{\tau} D_k + g(X_0) - g(X_\tau) = \sum_{k=1}^{\tau} D_k , $$
because $X_\tau = x = X_0$.

*The second moment.* Let $M_n = \sum_{k=1}^{n} \mathbf{1}\{k \le \tau\} D_k$. The event $\{k \le \tau\}$ is the complement of $\{\tau \le k - 1\}$, so it lies in $\mathcal{F}_{k-1}$. For $j < k$, the cross term $\mathbf{1}\{j \le \tau\} D_j \, \mathbf{1}\{k \le \tau\} D_k$ has the mean $0$, by conditioning on $\mathcal{F}_{k-1}$. So
$$ \mathbb{E}_x M_n^2 = \sum_{k=1}^n \mathbb{E}_x \bigl[ \mathbf{1}\{k \le \tau\} D_k^2 \bigr] = \sum_{k=1}^n \mathbb{E}_x \bigl[ \mathbf{1}\{k \le \tau\} \phi(X_{k-1}) \bigr] . $$
As $n \to \infty$, $M_n \to \sum_{k \le \tau} D_k$ and $|M_n| \le 2 \|g\|_\infty \tau$. Here $\mathbb{E}_x \tau^2 < \infty$. Indeed, by irreducibility there are $N \ge 1$ and $c > 0$ with $\mathbb{P}_y(X_k = x \text{ for some } 1 \le k \le N) \ge c$ for every $y \in E$. By the Markov property at the times $N, 2N, \ldots$, this gives $\mathbb{P}_x(\tau > jN) \le (1 - c)^j$ for $j \ge 0$, so $\tau$ has a geometric tail. By dominated convergence on the left and monotone convergence on the right,
$$ \mathbb{E}_x \Bigl[ \Bigl( \sum_{k=0}^{\tau - 1} \bar f(X_k) \Bigr)^2 \Bigr] = \mathbb{E}_x \sum_{k=0}^{\tau - 1} \phi(X_k) = \sum_{y \in E} \mu_x(y) \phi(y) , $$
where $\mu_x(y)$ is the expected number of visits to $y$ before the return to $x$ (@eq:cmc-excursion-measure). By @thm:cmc-invariant-measure and @eq:cmc-kac, $\mu_x = (\mathbb{E}_x \tau) \, \pi$.

*The formula.* Dividing by $\mathbb{E}_x \tau$ gives $\sigma^2(f, P) = \pi(\phi) = \pi(g^2) - \pi((Pg)^2)$, by $\pi P = \pi$. With $Pg = g - \bar f$, $\pi((Pg)^2) = \pi(g^2) - 2 \langle \bar f, g \rangle_\pi + \langle \bar f, \bar f \rangle_\pi$, which gives the first form. The second form is the same, since $(I + P) g = 2g - \bar f$.
:::

The solution $g$ of the Poisson equation is $Z \bar f$, where $Z = (I - P + \mathbf{1}\pi)^{-1}$ is the fundamental matrix of the chain. The lemma does not use reversibility. The theorem does.

::: theorem thm:mhgs-peskun (Peskun's theorem) {lean="none: Mathlib has no central limit theorem for Markov chains"}
Let $E$ be finite and $\pi > 0$ on $E$. Let $P$ and $Q$ be irreducible and reversible with respect to $\pi$, with $P \succeq Q$. Then $\sigma^2(f, P) \le \sigma^2(f, Q)$ for every $f : E \to \mathbb{R}$.
:::

::: proof
The plan has four steps.

1. By @lem:mhgs-variance-formula, $\sigma^2(f, R) = 2 \langle \bar f, (I - R)^{-1} \bar f \rangle_\pi - \langle \bar f, \bar f \rangle_\pi$ for $R = P, Q$.
2. The kernels $P_t = Q + t(P - Q)$, $t \in [0, 1]$, are reversible and irreducible.
3. The function $V(t) = \langle \bar f, (I - P_t)^{-1} \bar f \rangle_\pi$ has $V'(t) = \langle u, (P - Q) u \rangle_\pi$ with $u = (I - P_t)^{-1} \bar f$.
4. This is at most $0$, since $P - Q$ has rows with the sum $0$ and nonnegative entries off the diagonal.

*Step 2.* $P_t = (1 - t) Q + t P$ is a stochastic matrix, and it is reversible, since detailed balance is linear in the kernel. For $x \ne y$, $P_t(x, y) \ge Q(x, y)$, so every path of $Q$ with positive steps is a path of $P_t$, and $P_t$ is irreducible. By the lemma, $A_t = I - P_t$ is invertible on $L^2_0$.

*Step 3.* Let $D = P - Q$. Then $D$ maps $L^2_0$ into itself, and $A_t = A_0 - tD$. In a basis of $L^2_0$, the entries of $A_t^{-1}$ are rational functions of $t$ without poles on $[0, 1]$. Differentiating $A_t A_t^{-1} = I$ gives $(A_t^{-1})' = A_t^{-1} D A_t^{-1}$. Reversibility makes $P_t$ self-adjoint for $\langle \cdot, \cdot \rangle_\pi$, so $A_t^{-1}$ is self-adjoint too. Hence $V'(t) = \langle \bar f, A_t^{-1} D A_t^{-1} \bar f \rangle_\pi = \langle u, D u \rangle_\pi$.

*Step 4.* Since $\sum_y D(x, y) = 0$,
$$ \langle u, D u \rangle_\pi = \sum_{x, y} \pi(x) D(x, y) \, u(x) \bigl( u(y) - u(x) \bigr) . $$
Both kernels are reversible, so $\pi(x) D(x, y) = \pi(y) D(y, x)$. Exchanging the names $x$ and $y$ and taking the mean of the two forms,
$$ \langle u, D u \rangle_\pi = -\frac{1}{2} \sum_{x \ne y} \pi(x) D(x, y) \bigl( u(x) - u(y) \bigr)^2 \le 0 , $$
because $D(x, y) = P(x, y) - Q(x, y) \ge 0$ for $x \ne y$. So $V$ is nonincreasing on $[0, 1]$, and by Step 1, $\sigma^2(f, P) = 2V(1) - \langle \bar f, \bar f \rangle_\pi \le 2V(0) - \langle \bar f, \bar f \rangle_\pi = \sigma^2(f, Q)$.
:::

On a general space, Tierney proved the same order for the limit $v(f, P) = \lim_n n^{-1} \operatorname{Var}(\sum_{i=1}^n f(X_i))$ of a stationary chain. Let $P \succeq Q$ be $\pi$-reversible, and let $f \in L^2(\pi)$ with $\pi(f) = 0$. Then the limits exist in $[0, \infty]$, and $v(f, P) \le v(f, Q)$ [@tierney1998, Theorem 4]. We do not prove it here; @exr:mhgs-tierney-peskun follows his proof. Chapter 8 treats the asymptotic variance of general chains in Section 8.8.

## Metropolis against Barker

Let $E = \{0, 1, 2\}$, $\pi = (1, 2, 3)/6$, and $q(x, y) = 1/2$ for $x \ne y$. The Metropolis and Barker rules give the kernels
$$ P_M = \begin{pmatrix} 0 & 1/2 & 1/2 \\ 1/4 & 1/4 & 1/2 \\ 1/6 & 1/3 & 1/2 \end{pmatrix} , \qquad P_B = \begin{pmatrix} 7/24 & 1/3 & 3/8 \\ 1/6 & 8/15 & 3/10 \\ 1/8 & 1/5 & 27/40 \end{pmatrix} . $$
Each entry of $P_M$ off the diagonal is at least the entry of $P_B$, so $P_M \succeq P_B$. The program builds both kernels in exact rational arithmetic and solves the Poisson equation. For $f(x) = x$ it gets $\sigma^2(f, P_M) = 23/45 \approx 0.511$ and $\sigma^2(f, P_B) = 1$; for $f = \mathbf{1}_{\{2\}}$ it gets $1/4$ and $23/44 \approx 0.523$. Since $\operatorname{Var}_\pi(x) = 5/9 \approx 0.556$, the Metropolis chain beats independent draws for $f(x) = x$. A data augmentation chain never does, by @thm:mhgs-two-block.

::: check chk:mhgs-peskun

1. Show that $P \succeq Q$ and $Q \succeq P$ imply $P = Q$ on a finite set.
2. Let $Q = I$, the kernel that never moves. Is $Q$ irreducible? What does Peskun's order say about $Q$?
3. Check that $P_M$ above is reversible with respect to $\pi$ at the pair $(0, 2)$.
:::
