---
title: The proof
---

Let $U \ne \mathbb{C}$ be a simply connected region and $a \in U$. The proof looks for the wanted map in the family $\mathcal{S}_a$ of @eq:rmt-family: the injective holomorphic maps $g$ of $U$ into $\mathbb{D}$ with $g(a) = 0$. It takes a member with the largest value of $|g'(a)|$ and shows that it is onto. The idea of the extremal problem is due to Fejér and Riesz.

## The family is not empty

::: proposition prop:rmt-nonempty (A first map)
The family $\mathcal{S}_a$ is not empty.
:::

::: proof
Choose $b \in \mathbb{C} \setminus U$. The function $z - b$ is injective on $U$ and has no zeros there. By @prop:rmt-square-root it has an injective square root $h$ on $U$, and $h(U)$ misses $-h(U)$. The set $h(U)$ is open, so it contains a disc $D(h(a), \rho)$ with $\rho > 0$. Then $-h(U)$ contains $D(-h(a), \rho)$, and $h(U)$ misses it: $|h(z) + h(a)| \ge \rho$ for all $z \in U$. So
$$ g_0(z) = \frac{\rho}{h(z) + h(a)} $$
is holomorphic and injective on $U$ with $|g_0| \le 1$. It is not constant, so $|g_0| < 1$ by the maximum modulus principle. The map $\varphi_{g_0(a)} \circ g_0$ lies in $\mathcal{S}_a$, since $\varphi_{g_0(a)}$ is an automorphism of the disc that sends $g_0(a)$ to $0$ (@prop:conf-phi).
:::

::: lean prop:rmt-nonempty
:::

## A largest derivative

::: proposition prop:rmt-extremal (The extremal map) {lean="none: rests on thm:rmt-injective-limit"}
Let $M = \sup \{ |g'(a)| : g \in \mathcal{S}_a \}$. Then $0 < M < \infty$, and there is $f \in \mathcal{S}_a$ with $|f'(a)| = M$.
:::

::: proof
By @prop:rmt-nonempty the family has a member, and its derivative at $a$ is not $0$ (@prop:argp-univalent-derivative), so $M > 0$. Choose $r > 0$ with $\bar D(a, r) \subseteq U$. Each $g \in \mathcal{S}_a$ has $|g| < 1$, so $|g'(a)| \le 1/r$ by Cauchy's estimates (@thm:cif-estimates), and $M \le 1/r$.

Choose $g_n \in \mathcal{S}_a$ with $|g_n'(a)| \to M$. The family $\mathcal{S}_a$ is bounded by $1$, so by Montel's theorem (@thm:rmt-montel) a subsequence converges locally uniformly to some $f \in H(U)$. By Weierstrass's theorem $f'(a)$ is the limit of the derivatives of the subsequence at $a$, so $|f'(a)| = M > 0$. So $f$ is not constant, and $f \in \mathcal{S}_a$ by @thm:rmt-injective-limit.
:::

## The extremal map is onto

::: proposition prop:rmt-onto (The extremal map is onto) {lean="none: needs the square root trick of Koebe with a computation of the derivative; the proof is long"}
Let $f \in \mathcal{S}_a$ with $|f'(a)| = M$. Then $f(U) = \mathbb{D}$.
:::

::: proof
Suppose that some $c \in \mathbb{D}$ is not a value of $f$. Then $c \ne 0$, since $f(a) = 0$. The function $\varphi_c \circ f$ is injective on $U$, takes values in $\mathbb{D}$ and has no zeros. By @prop:rmt-square-root it has an injective square root $s$, with $s(U) \subseteq \mathbb{D}$ since $|s|^2 = |\varphi_c \circ f| < 1$. Put $w = s(a)$. Then $w^2 = \varphi_c(f(a)) = \varphi_c(0) = -c$, and $g = \varphi_w \circ s$ lies in $\mathcal{S}_a$.

We express $f$ through $g$. Since $s = \varphi_{-w} \circ g$ and $f = \varphi_{-c} \circ s^2$, we have $f = Q \circ g$ with
$$ Q(\zeta) = \varphi_{-c} \big( \varphi_{-w}(\zeta)^2 \big) . $$ {#eq:rmt-koebe-q}
The map $Q$ sends $\mathbb{D}$ into $\mathbb{D}$, and $Q(0) = \varphi_{-c}(w^2) = \varphi_{-c}(-c) = 0$. It is not injective, since the squaring takes the same value at $\pm \zeta \ne 0$, and $\varphi_{-w}$ is onto. So $Q$ is not a turn, and the Schwarz lemma (@thm:conf-schwarz-lemma) gives $|Q'(0)| < 1$. The derivative can also be computed. With @eq:conf-phi-derivative and $|w|^2 = |c|$,
$$ Q'(0) = \varphi_{-c}'(-c) \cdot 2 w \cdot \varphi_{-w}'(0) = \frac{2 w (1 - |w|^2)}{1 - |c|^2} = \frac{2 w}{1 + |c|} , \qquad |Q'(0)| = \frac{2 \sqrt{|c|}}{1 + |c|} < 1 . $$ {#eq:rmt-koebe-derivative}
By the chain rule $f'(a) = Q'(0) \, g'(a)$, so $|g'(a)| = |f'(a)| / |Q'(0)| > M$. This contradicts the definition of $M$, since $g \in \mathcal{S}_a$.
:::

The map $g$ of the proof is the *Koebe step*: a square root between two disc automorphisms. It increases the derivative at $a$ by the factor $\frac{1 + |c|}{2 \sqrt{|c|}}$ whenever the image misses the point $c$. @fig:rmt-koebe-step shows it for a region that misses $c = 1/2$.

::: figure fig:rmt-koebe-step {fig=n5-rmt-koebe-step width=1}
The Koebe step for $W = \mathbb{D} \setminus [\frac12, 1)$, which misses $c = \frac12$. (a) The region $W$ and the circles $|z| = 0.2$ and $0.4$. (b) After $\varphi_c$ and the square root with argument in $(0, \pi)$: the upper half disc, with $w = \sqrt{-c} = i/\sqrt 2$. (c) After $\varphi_w$: a region in $\mathbb{D}$ that contains $0$. The derivative at $0$ of the composite is $\frac{1 + c}{2 \sqrt c} \approx 1.061$.
:::

## The end of the proof

::: proof (Proof of @thm:rmt-riemann-mapping)
By @prop:rmt-extremal there is $f \in \mathcal{S}_a$ with $|f'(a)| = M$, and $f$ is onto by @prop:rmt-onto. So $f$ is a bijective holomorphic map of $U$ onto $\mathbb{D}$, and $f' \ne 0$ by @prop:argp-univalent-derivative, so $f$ is a conformal map. Write $f'(a) = M e^{i\theta}$. Then $e^{-i\theta} f$ is a conformal map onto $\mathbb{D}$ that sends $a$ to $0$ and has the derivative $M > 0$ at $a$. It is unique by @thm:rmt-uniqueness.
:::

The proof shows more. The Riemann map $f$ has the largest value of $|g'(a)|$ among all $g \in \mathcal{S}_a$, and it is the only member of $\mathcal{S}_a$ with $g'(a) = M$. In fact it is extremal among all holomorphic maps $g$ of $U$ into $\mathbb{D}$ with $g(a) = 0$, injective or not: $g \circ f^{-1}$ maps $\mathbb{D}$ into $\mathbb{D}$ and fixes $0$, so $|g'(a)| \le f'(a)$ by the Schwarz lemma.

The proof used simple connectivity only through square roots: in @prop:rmt-nonempty and in @prop:rmt-onto. So it proves more than it states. Every region $U \ne \mathbb{C}$ on which each holomorphic function without zeros has a square root is conformally equivalent to $\mathbb{D}$. The next section uses this.

::: check chk:rmt-proof
In the proof of @prop:rmt-onto let $c = 0.36$. By what factor does $g$ improve the derivative at $a$?
:::

