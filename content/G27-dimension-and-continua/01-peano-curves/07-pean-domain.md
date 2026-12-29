---
title: Invariance of domain
---

A space-filling curve raises dimension. An injective map cannot do this between Euclidean spaces of the same dimension: it maps open sets to open sets. This is [[invariance-of-domain|invariance of domain]]. G5 proves this with homology (@thm:exc-invariance-domain). Here we prove it from Brouwer's theorem of Section 1.6, following Tao [@tao2011a]. The proof needs one more fact: a Lipschitz map cannot fill space.

In this section $\lvert y \rvert_\infty = \max_i \lvert y_i \rvert$ is the sup norm on $\mathbb{R}^n$, and $\lvert y \rvert$ is the Euclidean norm.

::: lemma lem:pean-thin-image (Lipschitz images of a cube boundary are thin) {lean="none: this library has not stated it yet"}
Let $Z$ be the boundary of a cube in $\mathbb{R}^n$, with $n \ge 1$, and let $P \colon Z \to \mathbb{R}^n$ satisfy $\lvert P(y) - P(z) \rvert_\infty \le L \lvert y - z \rvert_\infty$. Then $P(Z)$ contains no nonempty open set.
:::

::: proof
Let the cube have side $s$. Its boundary is the union of $2n$ faces, which are cubes of dimension $n - 1$. For $m \ge 1$, cut each face into $m^{n-1}$ cubes of side $s / m$. The image of each piece lies in a cube of side $L s / m$. Suppose that $P(Z)$ contains a cube $R$ of side $a > 0$, and cut $R$ into $m^n$ cubes of side $a / m$. Each of them meets $P(Z)$, so it meets one of the $2n m^{n-1}$ image cubes. On each axis, an interval of length $L s / m$ meets at most $k = L s / a + 2$ of the intervals of length $a / m$. So each image cube meets at most $k^n$ of the small cubes of $R$. Hence $m^n \le 2n \, m^{n-1} k^n$, that is, $m \le 2n k^n$, for every $m$. This is false for large $m$.
:::

::: theorem thm:pean-domain (Invariance of domain) {lean="none: this library has not stated it yet"}
Let $U \subseteq \mathbb{R}^n$ be open, and let $f \colon U \to \mathbb{R}^n$ be continuous and injective. Then $f(U)$ is open, and $f$ is a homeomorphism of $U$ onto $f(U)$.
:::

::: proof
*Reduction.* It suffices to show: for each closed Euclidean ball $B \subseteq U$, the image of its centre is an interior point of $f(B)$. Then $f(U)$ is open, and so is $f(V)$ for each open $V \subseteq U$, so the continuous open bijection $f \colon U \to f(U)$ is a homeomorphism. After a translation and a scaling, $B = D^n$ with centre $0$. Let $h = f|_{D^n}$, $K = h(D^n)$ and $y_0 = h(0)$. By @thm:tcpt-homeomorphism, $h \colon D^n \to K$ is a homeomorphism; let $g \colon K \to D^n$ be its inverse. Note that $g(y) = 0$ only for $y = y_0$. Suppose that $y_0$ is not an interior point of $K$.

*Step 1.* The set $K$ is compact, so closed, and $\mathbb{R}^n$ is normal. By @thm:ury-tietze, applied to each coordinate, $g$ extends to a map $G \colon \mathbb{R}^n \to [-1, 1]^n$. As $G(y_0) = 0$, there is $\varepsilon > 0$ with $\lvert G(y) \rvert \le \tfrac{1}{10}$ whenever $\lvert y - y_0 \rvert_\infty \le 2 \varepsilon$. Choose $c \notin K$ with $\lvert c - y_0 \rvert_\infty < \varepsilon$. Let $Q_c = \{ y : \lvert y - c \rvert_\infty \le \varepsilon \}$, a cube that contains $y_0$, and let

$$ \Sigma_1 = \{ y \in K : \lvert y - c \rvert_\infty \ge \varepsilon \}, \qquad \Sigma_2 = \partial Q_c, \qquad \Sigma = \Sigma_1 \cup \Sigma_2 . $$

The point $y_0$ is not in $\Sigma_1$, so $g$ has no zero on the compact set $\Sigma_1$. Let $\delta = \min \{ \tfrac{1}{10}, \min_{\Sigma_1} \lvert g \rvert \}$, with $\delta = \tfrac{1}{10}$ if $\Sigma_1 = \varnothing$.

*Step 2.* By @ex:sw-lipschitz, applied to each coordinate with tolerance $\delta / (4 \sqrt{n})$ on the compact metric space $\Sigma$, there is a Lipschitz map $P \colon \Sigma \to \mathbb{R}^n$ with $\lvert P - G \rvert < \delta / 4$ on $\Sigma$. By @lem:pean-thin-image, $P(\Sigma_2)$ does not contain the ball $\lvert v \rvert < \delta / 4$, so we can choose $v$ in this ball with $v \notin P(\Sigma_2)$. Let $\Psi = P - v$. Then $\lvert \Psi - G \rvert < \delta / 2$ on $\Sigma$. The map $\Psi$ has no zero on $\Sigma_2$, by the choice of $v$, and none on $\Sigma_1$, since there $\lvert \Psi \rvert > \lvert g \rvert - \delta / 2 \ge \delta / 2$.

*Step 3.* Define $\Phi \colon K \to \Sigma$ by $\Phi(y) = y$ if $\lvert y - c \rvert_\infty \ge \varepsilon$, and

$$ \Phi(y) = c + \varepsilon \, \frac{y - c}{\lvert y - c \rvert_\infty} \qquad \text{if } \lvert y - c \rvert_\infty \le \varepsilon . $$

This makes sense because $c \notin K$, the two rules agree where $\lvert y - c \rvert_\infty = \varepsilon$, and $\Phi$ is continuous by @thm:tmap-pasting. For $y \in K \cap Q_c$, both $y$ and $\Phi(y)$ lie in $Q_c$, so within $2 \varepsilon$ of $y_0$ in the sup norm.

*Step 4.* The map $\widetilde{G} = \Psi \circ \Phi \colon K \to \mathbb{R}^n$ has no zero. We compare it with $g = G|_K$. If $y \in \Sigma_1$, then $\lvert \widetilde{G}(y) - g(y) \rvert = \lvert \Psi(y) - G(y) \rvert < \delta / 2$. If $y \in K \cap Q_c$, then

$$ \lvert \widetilde{G}(y) - g(y) \rvert \le \lvert \Psi(\Phi(y)) - G(\Phi(y)) \rvert + \lvert G(\Phi(y)) \rvert + \lvert G(y) \rvert < \tfrac{1}{20} + \tfrac{1}{10} + \tfrac{1}{10} < 1 . $$

*Step 5.* Let $F(x) = x - \widetilde{G}(h(x))$ for $x \in D^n$. Since $x = g(h(x))$, we get $\lvert F(x) \rvert = \lvert g(h(x)) - \widetilde{G}(h(x)) \rvert < 1$. So $F$ maps $D^n$ into $D^n$, and by @cor:pean-brouwer it has a fixed point $x$. Then $\widetilde{G}(h(x)) = 0$, which is impossible. So $y_0$ is an interior point of $K$.
:::

Here is the idea of the proof. If $y_0$ were on the edge of $K$, we could push $K$ off a small cube near $y_0$. A small change would then turn $g$ into a map with no zero. Brouwer's theorem says that a map close to $g$ must have a zero.

::: corollary cor:pean-invariance-dimension (Invariance of dimension) {lean="none: this library has not stated it yet"}
If $m \ne n$, then no open subset of $\mathbb{R}^m$ is homeomorphic to an open subset of $\mathbb{R}^n$.
:::

::: proof
Let $m < n$, let $U \subseteq \mathbb{R}^n$ and $V \subseteq \mathbb{R}^m$ be open and nonempty, and let $\varphi \colon U \to V$ be a homeomorphism. Compose it with the map $\mathbb{R}^m \to \mathbb{R}^n$, $y \mapsto (y, 0)$. The result is a continuous injection of $U$ into $\mathbb{R}^n$ whose image lies in the hyperplane $x_n = 0$, so it is not open. This contradicts @thm:pean-domain.
:::

So dimension is a topological invariant of open sets of Euclidean space. A continuous map can raise dimension, as the Hilbert curve does, but a homeomorphism cannot change it. Chapters 4 and 5 turn this into a definition of dimension for every compactum.

::: check chk:pean-domain
1. Where does the proof of @thm:pean-domain use that $f$ is injective?
2. Give a continuous injection of the open interval $(0, 1)$ into $\mathbb{R}^2$. Why is this no contradiction to @thm:pean-domain?
3. In @lem:pean-thin-image, what goes wrong if we replace $P$ by the Hilbert curve, as a map of $I$ onto $I^2$?
:::
