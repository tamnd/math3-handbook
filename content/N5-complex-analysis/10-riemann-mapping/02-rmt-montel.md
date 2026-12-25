---
title: Montel's theorem
---

In $\mathbb{C}$ every bounded sequence has a convergent subsequence. In $C(U)$ this fails: the functions $\sin(k x)$ on an interval are bounded by $1$, and no subsequence converges uniformly. For holomorphic functions the bound is enough. A bound on a family of holomorphic functions bounds their derivatives on smaller sets, by Cauchy's estimates, and the Arzelà-Ascoli theorem does the rest.

## Locally bounded and normal families

::: definition def:rmt-locally-bounded (Locally bounded family)
Let $U$ be open. A family $\mathcal{F}$ of functions on $U$ is **locally bounded** if for each compact $K \subseteq U$ there is a number $M_K$ with $|f(z)| \le M_K$ for all $f \in \mathcal{F}$ and all $z \in K$.
:::

::: lean def:rmt-locally-bounded
:::

It is the same to ask for a bound near each point: each $a \in U$ has a disc $D(a, r)$ on which all members of $\mathcal{F}$ are bounded by one number. Indeed, a compact set is covered by finitely many such discs. A family that is bounded on all of $U$ by one number is a **locally bounded family**, but the converse fails. The family $\{ n z^n : n \ge 1 \}$ on $\mathbb{D}$ is bounded by $\max_n n r^n$ on $\bar D(0, r)$, and it is not bounded on $\mathbb{D}$.

::: definition def:rmt-normal-family (Normal family)
A family $\mathcal{F} \subseteq H(U)$ is a **normal family** if every sequence in $\mathcal{F}$ has a subsequence that converges locally uniformly on $U$.
:::

::: lean def:rmt-normal-family
:::

The limit need not lie in $\mathcal{F}$, but it lies in $H(U)$ by @thm:cif-weierstrass. In the language of metric spaces, $\mathcal{F}$ is normal exactly when its closure in $H(U)$ is compact. Some books also allow subsequences that tend to $\infty$ locally uniformly. We do not.

::: example ex:rmt-powers (The powers of z)
Let $f_n(z) = z^n$. On $\mathbb{D}$ the family is bounded by $1$, and $f_n \to 0$ locally uniformly, since $|z^n| \le r^n$ on $\bar D(0, r)$. So the family is normal on $\mathbb{D}$. On a region that contains a point $a$ with $|a| = 1$ it is not normal. A subsequence that converges locally uniformly would converge on a disc about $a$. That disc contains points $z$ with $|z| > 1$, where $|z^n| \to \infty$. @fig:rmt-montel shows the functions on the real axis.
:::

::: figure fig:rmt-montel {fig=n5-rmt-montel width=0.5}
The functions $x^n$ on $[0, 1.25]$ for $n = 1, 3, 8, 20, 50$, cut off at height $1.25$. Left of $1$ they tend to $0$ uniformly on each interval $[0, r]$ with $r < 1$. Right of $1$ they grow without bound.
:::

## Equicontinuity from Cauchy's estimates

::: proposition prop:rmt-equicontinuous (Locally bounded families are equicontinuous)
Let $\mathcal{F} \subseteq H(U)$ be locally bounded, and let $K \subseteq U$ be compact. Then there is a number $L$ with $|f(z) - f(w)| \le L |z - w|$ for all $f \in \mathcal{F}$ and all $z, w \in K$ with $|z - w| < r$, where $r > 0$ depends only on $K$ and $U$. In particular the restrictions of the members of $\mathcal{F}$ to $K$ form an equicontinuous family (@def:asc-equicontinuous).
:::

::: proof
The distance $d$ from $K$ to the closed set $\mathbb{C} \setminus U$ is positive, since $K$ is compact. Choose $r > 0$ with $3 r < d$, and let $K' = \{ z : \operatorname{dist}(z, K) \le 2 r \}$. Then $K'$ is a compact subset of $U$, and $|f| \le M$ on $K'$ for all $f \in \mathcal{F}$. Each point $\zeta$ with $\operatorname{dist}(\zeta, K) \le r$ has $\bar D(\zeta, r) \subseteq K'$, so by Cauchy's estimates (@thm:cif-estimates) $|f'(\zeta)| \le M/r$. Let $z, w \in K$ with $|z - w| < r$. The segment $[z, w]$ lies in $D(z, r)$, where $|f'| \le M/r$, so
$$ |f(z) - f(w)| = \Big| \int_{[w, z]} f'(\zeta) \, d\zeta \Big| \le \frac{M}{r} |z - w| . $$
So $L = M/r$ works. Given $\varepsilon > 0$, the number $\delta = \min(r, \varepsilon / L)$ serves every $f$ at every point of $K$.
:::

::: lean prop:rmt-equicontinuous
:::

## Montel's theorem

::: theorem thm:rmt-montel (Montel's theorem) {lean="none: this library has only that the limits are holomorphic, not that a locally bounded family is normal"}
A locally bounded family $\mathcal{F} \subseteq H(U)$ is normal. The limits of its convergent sequences are holomorphic on $U$.
:::

::: proof
Let $(f_k)$ be a sequence in $\mathcal{F}$ and let $(K_n)$ be an exhaustion of $U$. On the compact set $K_1$ the functions $f_k$ are bounded by one number and equicontinuous by @prop:rmt-equicontinuous. The real parts $\operatorname{Re} f_k$ on $K_1$ are then a bounded and equicontinuous family in $C(K_1)$, so by the Arzelà-Ascoli theorem (@thm:asc-arzela-ascoli) a subsequence of them converges uniformly on $K_1$. Apply the theorem again to the imaginary parts of this subsequence. The result is a subsequence $(f_{1, k})$ of $(f_k)$ that converges uniformly on $K_1$.

In the same way $(f_{1, k})$ has a subsequence $(f_{2, k})$ that converges uniformly on $K_2$, and so on. The diagonal sequence $g_k = f_{k, k}$ is a subsequence of $(f_k)$, and from the index $n$ on it is a subsequence of $(f_{n, k})$, as in @prop:asc-diagonal. So $(g_k)$ converges uniformly on every $K_n$. Every compact subset of $U$ lies in some $K_n$, so $(g_k)$ converges locally uniformly. Its limit is holomorphic by @thm:cif-weierstrass.
:::

We call @thm:rmt-montel **Montel's theorem**. It gives compactness for free once a bound is known, and the bounds in the mapping theorem come from the disc: a family of maps into $\mathbb{D}$ is bounded by $1$. The converse holds too: a normal family is locally bounded (@exr:rmt-montel-converse). So in $H(U)$ a set has a compact closure exactly when it is locally bounded, as in $\mathbb{C}^n$, where a set has a compact closure exactly when it is bounded.

::: example ex:rmt-normal-families (Normal and not normal)
The family of all holomorphic $f \colon \mathbb{D} \to \mathbb{D}$ is bounded by $1$, so it is normal. The family $\{ n z : n \ge 1 \}$ on $\mathbb{D}$ is not normal: at $z = 1/2$ the values $n/2$ have no convergent subsequence. The family of the polynomials $p$ with $|p| \le 1$ on $\mathbb{D}$ is normal, and its limits include $e^{z - 1}$, which is not a polynomial. So the limit of a normal family can leave the family.
:::

The last claim is easy to check. The polynomials $s_n(z) = e^{-1} \sum_{k = 0}^{n} \frac{z^k}{k!}$ satisfy $|s_n(z)| \le e^{-1} \sum_{k} \frac{1}{k!} = 1$ on $\mathbb{D}$, and $s_n \to e^{z - 1}$ locally uniformly.

::: check chk:rmt-montel
Which of these families on $\mathbb{D}$ are normal: (a) $\{ z^n + 1/n \}$; (b) $\{ e^{n z} \}$; (c) $\{ f \in H(\mathbb{D}) : |f(z)| \le \frac{1}{1 - |z|} \}$?
:::

