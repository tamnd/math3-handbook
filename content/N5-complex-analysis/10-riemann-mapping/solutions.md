---
title: Solutions
---

## Check yourself

::: answer chk:rmt-space
Here $\lVert z \rVert_{K_n} = \frac{n}{n + 1} < 1$, so $\rho(z, 0) = \sum_{n \ge 1} 2^{-n} \frac{n}{n + 1} = 1 - \sum_{n \ge 1} \frac{2^{-n}}{n + 1}$. With $\sum_{n \ge 1} \frac{x^{n}}{n + 1} = \frac{-\log(1 - x) - x}{x}$ at $x = \frac12$ this is $1 - (2 \log 2 - 1) = 2 - 2 \log 2 \approx 0.6137$. For general $m$ the terms are $2^{-n} (\frac{n}{n + 1})^m$, which tend to $0$ as $m \to \infty$ for each $n$. The tail after $N$ terms is below $2^{-N}$, so $\rho(z^m, 0) \to 0$, as it must since $z^m \to 0$ locally uniformly on $\mathbb{D}$.
:::

::: answer chk:rmt-montel
(a) Normal: $|z^n + 1/n| \le 2$ on $\mathbb{D}$. (b) Not normal: at $z = 1/2$ the values $e^{n/2}$ have no convergent subsequence. (c) Normal: on $\bar D(0, r)$ the bound is $\frac{1}{1 - r}$, so the family is locally bounded and Montel's theorem applies.
:::

::: answer chk:rmt-roots
Take the principal root $h(z) = \sqrt z$. Then $h(U)$ is the right half plane $\{ \operatorname{Re} w > 0 \}$ and $-h(U)$ is the left half plane. The largest disc about $-1$ that misses $h(U)$ is $D(-1, 1)$, since the distance from $-1$ to the imaginary axis is $1$.
:::

::: answer chk:rmt-theorem
The map $f(z) = \frac{z - i}{z + i}$ sends $\mathbb{H}$ onto $\mathbb{D}$ with $f(i) = 0$ and $f'(z) = \frac{2i}{(z + i)^2}$, so $f'(i) = \frac{2i}{(2i)^2} = -\frac{i}{2}$. Multiply by $i$: the Riemann map is $i \frac{z - i}{z + i}$, with derivative $\frac12$ at $i$. The conformal radius is $2$.
:::

::: answer chk:rmt-proof
The factor is $\frac{1}{|Q'(0)|} = \frac{1 + |c|}{2 \sqrt{|c|}} = \frac{1.36}{1.2} \approx 1.133$.
:::

::: answer chk:rmt-simply-connected
(a) No: the circle $|z| = 2$ winds once about $0 \notin U$. (b) Yes, by @ex:rmt-complement with the ray $E = [0, \infty)$. (c) Yes: the complement is the union of $[0, 1)$ and $\{ |z| \ge 1 \}$, a closed connected unbounded set. (d) No: the circle $|z| = \frac12$ winds once about $0$.
:::

::: answer chk:rmt-boundary
The map $f/2$ is normalized, so its image contains $D(0, \frac14)$. So $f(\mathbb{D})$ contains $D(0, \frac12)$.
:::

::: answer chk:rmt-computing
By @eq:rmt-koebe-step the factor is $\frac{1 + 0.64}{2 \cdot 0.8} = \frac{1.64}{1.6} = 1.025$.
:::

## Exercises

::: solution exr:rmt-locally-bounded
(a) Yes: $|z^n| \le 1$ on $\mathbb{D}$. (b) Yes. A compact set $K \subseteq \mathbb{D}$ lies in a disc $|z| \le r$ with $r < 1$, and $n r^n \to 0$, so $\sup_n n r^n$ is finite. (c) No: the compact set $\{ \frac12 \}$ has $\sup_n \frac{n}{2} = \infty$. (d) Yes: on $|z| \le r$ each map is bounded by $\frac{1}{1 - r}$.
:::

::: solution exr:rmt-normal-which
On $\mathbb{D}$ the family is bounded by $1$, so it is normal by Montel's theorem; in fact $z^n \to 0$ locally uniformly. On $\{ |z| > 1 \}$ we have $|2^n| \to \infty$, so no subsequence converges even at the point $2$. On $D(1, \frac12)$ the family is not normal. Suppose that a subsequence converges locally uniformly to $g$ there. On $D(1, \frac12) \cap \mathbb{D}$ the limit is $0$, so $g = 0$ by the identity theorem (@thm:cif-identity). But at $z = 1.2$ the subsequence tends to $\infty$.
:::

::: solution exr:rmt-half-planes
The map $f(z) = \frac{z - 1}{z + 1}$ sends the right half plane onto $\mathbb{D}$, since $|z - 1| < |z + 1|$ exactly when $\operatorname{Re} z > 0$. It is a Möbius map, so it is injective, and $f(1) = 0$. Its derivative $\frac{2}{(z + 1)^2}$ is $\frac12$ at $1$. So $f$ is the Riemann map, and the conformal radius is $2$. The distance from $1$ to the boundary is $d = 1$, and indeed $1 \le 2 \le 4$.
:::

::: solution exr:rmt-bounded-compact
Call the set $B$. It is locally bounded, so it is normal by Montel's theorem, and its closure in $H(U)$ is compact. The set $B$ is closed: if $\rho(f_k, f) \to 0$ with $f_k \in B$, then $f_k(z) \to f(z)$ for each $z$, so $|f(z)| \le 1$. So $B$ equals its closure and is compact.
:::

::: solution exr:rmt-slit-plane
The principal square root maps $\mathbb{C} \setminus (-\infty, 0]$ bijectively onto the right half plane and sends $1$ to $1$, with derivative $\frac12$ there. The map $\frac{w - 1}{w + 1}$ of @exr:rmt-half-planes sends the right half plane onto $\mathbb{D}$, with derivative $\frac12$ at $1$. So $f$ is conformal onto $\mathbb{D}$, $f(1) = 0$, and $f'(1) = \frac12 \cdot \frac12 = \frac14$. The conformal radius is $4$ and the distance to the boundary is $1$, so the upper bound of @eq:rmt-conformal-radius is attained.
:::

::: solution exr:rmt-plane-not-disc
1. A conformal map $f \colon \mathbb{C} \to \mathbb{D}$ is a bounded entire function, so it is constant by @thm:cif-liouville. A constant map is not injective.
2. Let $g \colon \mathbb{D} \setminus \{ 0 \} \to \mathbb{D}$ be conformal. It is bounded near $0$, so it extends holomorphically to $\mathbb{D}$ by @thm:laur-riemann-removable, with $|g| \le 1$. The extension is not constant, so $g(\mathbb{D})$ is open (@thm:argp-open-mapping), and $w = g(0)$ lies in $\mathbb{D}$. Since $g$ maps $\mathbb{D} \setminus \{ 0 \}$ onto $\mathbb{D}$, there is $z_1 \ne 0$ with $g(z_1) = w$. Take disjoint discs $D_0$ about $0$ and $D_1$ about $z_1$ in $\mathbb{D}$. The set $g(D_0) \cap g(D_1)$ is an open neighbourhood of $w$, so it contains a point $w' \ne w$. Then $w' = g(p) = g(q)$ with $p \in D_0$, $q \in D_1$, and $p \ne 0$ since $g(0) = w$. So $g$ takes the value $w'$ at two points of $\mathbb{D} \setminus \{ 0 \}$, which is a contradiction.
:::

::: solution exr:rmt-positive-real
Let $f \in \mathcal{P}$ and $g = \frac{f - 1}{f + 1}$. Since $|f - 1| < |f + 1|$ when $\operatorname{Re} f > 0$, the map $g$ sends $\mathbb{D}$ into $\mathbb{D}$, and $g(0) = 0$. By the Schwarz lemma $|g(z)| \le |z|$. Now $f = \frac{1 + g}{1 - g}$, so
$$ |f(z)| \le \frac{1 + |g(z)|}{1 - |g(z)|} \le \frac{1 + |z|}{1 - |z|}, $$
since $t \mapsto \frac{1 + t}{1 - t}$ increases on $[0, 1)$. On $|z| \le r$ every member of $\mathcal{P}$ is bounded by $\frac{1 + r}{1 - r}$. So $\mathcal{P}$ is locally bounded, and normal by Montel's theorem.
:::

::: solution exr:rmt-annulus
Suppose $g^2 = z$ on $A$. Then $g$ has no zeros, and $2 g g' = 1$, so $\frac{g'}{g} = \frac{1}{2z}$. Let $\gamma$ be the circle $|z| = \frac32$. Then $\oint_\gamma \frac{g'}{g} \, dz = \oint_{g \circ \gamma} \frac{dw}{w} = 2\pi i \, n(g \circ \gamma, 0)$, an integer multiple of $2\pi i$ by @thm:cint-index-integer. But $\oint_\gamma \frac{dz}{2z} = \pi i$. This is a contradiction.
:::

::: solution exr:rmt-conformal-radius
(a) The map $e^z$ sends the strip bijectively onto $\mathbb{H}$ and $\frac{i\pi}{2}$ to $i$. The map $h(w) = i \frac{w - i}{w + i}$ is the Riemann map of $\mathbb{H}$ with base point $i$, with $h'(i) = \frac12$. The derivative of $h(e^z)$ at $\frac{i\pi}{2}$ is $\frac12 \cdot i$. So the Riemann map is $f(z) = -i \, h(e^z)$, with $f'(\frac{i\pi}{2}) = \frac12$, and the conformal radius is $2$. The distance to the boundary is $d = \frac{\pi}{2}$, and $\frac{\pi}{2} \le 2 \le 2\pi$.

(b) The map $z^2$ sends the quadrant bijectively onto $\mathbb{H}$ and $1 + i$ to $2i$. The map $\frac{w - 2i}{w + 2i}$ sends $\mathbb{H}$ onto $\mathbb{D}$ with derivative $\frac{4i}{(4i)^2} = -\frac{i}{4}$ at $2i$. The composite has the derivative $-\frac{i}{4} \cdot 2(1 + i) = \frac{1 - i}{2} = \frac{\sqrt{2}}{2} e^{-i\pi/4}$ at $1 + i$. So the Riemann map is $f(z) = e^{i\pi/4} \frac{z^2 - 2i}{z^2 + 2i}$ with $f'(1 + i) = \frac{\sqrt{2}}{2}$, and the conformal radius is $\sqrt{2}$. Here $d = 1$, and $1 \le \sqrt{2} \le 4$.
:::

::: solution exr:rmt-real-symmetric
Put $g(z) = \overline{f(\bar z)}$. It is holomorphic on $U$, since its power series at each point are the conjugated series of $f$. It is a bijection of $U$ onto $\mathbb{D}$, with $g(a) = \overline{f(a)} = 0$ and $g'(a) = \overline{f'(a)} = f'(a) > 0$. By @thm:rmt-uniqueness, $g = f$. For real $x \in U$ this gives $f(x) = \overline{f(x)}$, so $f(x)$ is real.
:::

::: solution exr:rmt-montel-converse
Suppose that a normal family $\mathcal{F}$ is not locally bounded. Then there are a compact $K \subseteq U$ and $f_n \in \mathcal{F}$ with $\sup_K |f_n| \ge n$. A subsequence converges uniformly on $K$ to a continuous function $f$, which is bounded on $K$, say by $C$. Then $\sup_K |f_n| \le C + 1$ for large $n$ in the subsequence, a contradiction.
:::

::: solution exr:rmt-vitali
By Montel's theorem every subsequence of $(f_n)$ has a further subsequence that converges locally uniformly. Let $g$ and $h$ be two such limits. Both equal $\lim f_n(z)$ for $z \in E$, so $g = h$ on $E$, and $g = h$ on $U$ by the identity theorem (@thm:cif-identity). Call this common limit $f$. Suppose $f_n \not\to f$ locally uniformly. Then there are a compact $K$, an $\varepsilon > 0$ and a subsequence with $\sup_K |f_n - f| \ge \varepsilon$. A further subsequence converges locally uniformly, and its limit is $f$, which is a contradiction.
:::

::: solution exr:rmt-automorphisms
1. If $T$ is an automorphism of $\mathbb{D}$, then $f^{-1} \circ T \circ f$ is a holomorphic bijection of $U$ onto itself. Conversely, for an automorphism $S$ of $U$ the map $T = f \circ S \circ f^{-1}$ is an automorphism of $\mathbb{D}$, and $S = f^{-1} \circ T \circ f$.
2. If $S(a) = a$, then $T(0) = 0$, so $T(w) = e^{i\theta} w$ by @thm:conf-disc-automorphisms. By the chain rule $S'(a) = (f^{-1})'(0) \, e^{i\theta} f'(a) = e^{i\theta}$. If $S'(a) > 0$, then $e^{i\theta} = 1$ and $S$ is the identity.
3. For $b \in U$ the map $S = f^{-1} \circ \varphi_{-f(b)} \circ f$ is an automorphism of $U$ with $S(a) = b$, since $\varphi_{-f(b)}(0) = f(b)$. Call this map $S_b$. Then $S_c \circ S_b^{-1}$ is an automorphism of $U$ that moves $b$ to $c$.
:::

::: solution exr:rmt-quarter
1. Write $g(z) = \sum_{k \le 1} c_k z^k$ with $c_1 = 1$, $c_0 = b_0$ and $c_{-n} = b_n$. On $z = r e^{i\theta}$ we have $\bar g = \sum_k \bar c_k r^k e^{-ik\theta}$ and $dg = \sum_k k c_k r^k e^{ik\theta} \, i \, d\theta$. The products of terms with different $k$ integrate to $0$ over $[0, 2\pi]$, so
$$ \frac{1}{2i} \oint \bar g \, dg = \pi \sum_k k |c_k|^2 r^{2k} = \pi \Big( r^2 - \sum_{n \ge 1} n |b_n|^2 r^{-2n} \Big). $$
Since $g$ is injective, the image of the circle is a Jordan curve, and the integral is the area of the bounded region inside it, which is not negative. So $\sum_{n \le N} n |b_n|^2 r^{-2n} \le r^2$ for each $N$. Let $r \to 1$ and then $N \to \infty$.
2. The function $f(z)/z$ has no zeros on $\mathbb{D}$, since $0$ is the only zero of $f$ and it is simple. So $f(z^2)/z^2$ has a holomorphic square root with value $1$ at $0$ (@cor:cint-log-simply-connected), and $h$ is holomorphic. It is odd, since $h(-z) = -z \sqrt{f(z^2)/z^2} = -h(z)$. If $h(z_1) = h(z_2)$, then $f(z_1^2) = f(z_2^2)$, so $z_1^2 = z_2^2$ and $z_1 = \pm z_2$. If $z_1 = -z_2$, then $h(z_1) = -h(z_2) = -h(z_1)$, so $h(z_1) = 0$ and $z_1 = z_2 = 0$. So $h$ is injective. Its series is $h(z) = z + \frac{a_2}{2} z^3 + \dots$, so $g(z) = 1/h(1/z) = z - \frac{a_2}{2} z^{-1} + \dots$ on $|z| > 1$. The map $g$ is injective, so part 1 gives $|b_1| = \frac{|a_2|}{2} \le 1$.
3. The map $F = \frac{w f}{w - f}$ is $f$ followed by a Möbius map, so it is univalent, and $F(0) = 0$. Its series is $F(z) = f(z) \big( 1 + \frac{f(z)}{w} + \dots \big) = z + \big( a_2 + \frac1w \big) z^2 + \dots$. By part 2, $|a_2 + \frac1w| \le 2$, so $\frac{1}{|w|} \le 2 + |a_2| \le 4$.
:::

::: solution exr:rmt-caratheodory
1. Write $z = z_0 + \rho e^{i\theta}$. The arc $C_\rho$ corresponds to an interval of $\theta$ of length less than $\pi$. By the Cauchy-Schwarz inequality,
$$ L(\rho)^2 = \Big( \int |g'(z)| \, \rho \, d\theta \Big)^2 \le \pi \rho^2 \int |g'(z)|^2 \, d\theta. $$
Divide by $\rho$ and integrate over $\rho \in (\delta, \sqrt\delta)$. The right side becomes $\pi$ times the integral of $|g'|^2$ over a part of $\mathbb{D}$, which is the area of its image, at most $\operatorname{area}(U)$. Since $\int_\delta^{\sqrt\delta} \frac{d\rho}{\rho} = \frac12 \log \frac1\delta$, the smallest value of $L(\rho)^2$ on the interval is at most $\frac{2\pi \operatorname{area}(U)}{\log(1/\delta)}$.
2. Suppose that $g$ is not uniformly continuous. Then there are $\varepsilon > 0$ and $z_n, z_n'$ with $|z_n - z_n'| \to 0$ and $|g(z_n) - g(z_n')| \ge \varepsilon$. Passing to a subsequence, both tend to a point $z_0$, and $|z_0| = 1$, since $g$ is uniformly continuous on compact subsets of $\mathbb{D}$. We may take $\varepsilon < \operatorname{dist}(g(0), J)$. Choose $\eta < \frac{\varepsilon}{3}$ as in the hint for $\frac{\varepsilon}{3}$, then $\delta$ so small that the bound of part 1 is less than $\eta^2$ and $0 \notin D(z_0, \sqrt\delta)$. Take $\rho$ from part 1. The curve $g(C_\rho)$ has length less than $\eta$, so it has end points $p, q$; they lie on $J$, since $g(z)$ leaves every compact subset of $U$ as $|z| \to 1$. So $|p - q| < \eta$, and one arc $\beta$ of $J$ from $p$ to $q$ has diameter less than $\frac{\varepsilon}{3}$. The curve $g(C_\rho)$ cuts $U$ into two parts, bounded by $g(C_\rho) \cup \beta$ and by $g(C_\rho)$ with the other arc. One part is $g(D(z_0, \rho) \cap \mathbb{D})$, and the other contains $g(0)$. The part inside $g(C_\rho) \cup \beta$ has diameter less than $\frac{2\varepsilon}{3}$ and its boundary meets $J$, so it does not contain $g(0)$, since $\varepsilon < \operatorname{dist}(g(0), J)$. So $g(D(z_0, \rho) \cap \mathbb{D})$ is this part. For large $n$ both $z_n$ and $z_n'$ lie in $D(z_0, \rho)$, so $|g(z_n) - g(z_n')| < \varepsilon$, a contradiction. A uniformly continuous function on $\mathbb{D}$ extends continuously to $\bar{\mathbb{D}}$, since it maps Cauchy sequences to Cauchy sequences and $\mathbb{C}$ is complete (@def:cmpl-complete).
:::

::: solution exr:rmt-square-compute
1. Simpson's rule, with the substitution $t = 1 - s^2$ for the first integral to remove the singularity at $1$, gives $K = 1.311029$ and $\int_0^1 (1 + t^4)^{-1/2} \, dt = 0.927037 = K/\sqrt{2}$. The map $G$ of @eq:rmt-square is real on $(-1, 1)$, and it sends $1$ to the middle $\frac12$ of the right side of $Q$. So $A \int_0^1 (1 + t^4)^{-1/2} \, dt = \frac12$, and the integral is $\frac{1}{2A} = \frac{K}{\sqrt{2}}$.
2. The test `TestSquare` in `riemannmap_test.go` does this: it calls `New` with a curve that runs once around the boundary of $Q$ and $400$ samples, then `Step` repeatedly, then `Bounds`. After $200$ steps the bracket is $[1.8094, 1.8666]$, and after $400$ steps it is $[1.8312, 1.8602]$. Both contain $\sqrt{2} K = 1.854075$.
3. From the table, $n (1 - r_n)$ is $5.4$, $5.8$, $6.1$ and $6.2$ for $n = 50, 100, 200, 400$, so $C \approx 6.2$. The width of the bracket is $|F_n'(a)| (\frac{1}{r_n} - 1) \approx 1.85 \cdot \frac{6.2}{n}$. It is below $10^{-3}$ for $n \approx 11\,500$ steps. The samples must then also be finer, since the sampling error must stay below $10^{-3}$.
:::

::: solution exr:rmt-lean
The first statement is `BoundedContinuousFunction.arzela_ascoli` with the compact set $\bar D(0, R)$ as the set of values. The second is `TendstoLocallyUniformlyOn.differentiableOn`, the Weierstrass theorem in Mathlib.

```lean
example {α : Type*} [TopologicalSpace α] [CompactSpace α]
    (A : Set (BoundedContinuousFunction α ℂ)) (R : ℝ)
    (hA : ∀ f ∈ A, ∀ x, ‖f x‖ ≤ R)
    (hE : Equicontinuous fun f : A => (f : α → ℂ)) :
    IsCompact (closure A) :=
  BoundedContinuousFunction.arzela_ascoli (Metric.closedBall 0 R)
    (isCompact_closedBall 0 R) A (fun f x hf => by simpa using hA f hf x) hE

example {U : Set ℂ} (hU : IsOpen U) {F : ℕ → ℂ → ℂ} {f : ℂ → ℂ}
    (hF : ∀ n, DifferentiableOn ℂ (F n) U)
    (hlim : TendstoLocallyUniformlyOn F f Filter.atTop U) :
    DifferentiableOn ℂ f U :=
  hlim.differentiableOn (Filter.Eventually.of_forall hF) hU
```
:::
