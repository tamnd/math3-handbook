---
title: Klain's step
---

This section proves the main tool for @sec:vltn-volume. A simple valuation that is $0$ on the unit cube is $0$ on each centrally symmetric body. The proof only uses translations. It passes from cubes to parallelotopes, then to sums with segments, to zonoids, and at last to smooth bodies, which are differences of zonoids.

::: theorem thm:vltn-klain (Klain's step) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous, simple, translation invariant valuation on $\mathcal{K}^n$ with $\mu([0,1]^n) = 0$. Then $\mu(K) = 0$ for each centrally symmetric $K \in \mathcal{K}^n$.
:::

::: proof
We use induction on $n$. For $n = 1$, put $f(a) = \mu([0, a])$ for $a \ge 0$. Since $[0, a + b] = [0, a] \cup [a, a + b]$ and a point has value $0$, $f(a + b) = f(a) + f(b)$. As $f$ is continuous, $f(a) = a f(1) = 0$. Each body in $\mathbb{R}$ is a segment, so $\mu = 0$. Let $n \ge 2$, and assume the theorem in dimension $n - 1$.

Step 1: parallelotopes. For $v_1, \dots, v_n \in \mathbb{R}^n$ put $\varphi(v_1, \dots, v_n) = \mu([0, v_1] + \dots + [0, v_n])$. This is $0$ if the $v_i$ are linearly dependent, and it does not change under a permutation of the $v_i$. For $s, t \ge 0$, the parallelotope with $(s + t)v_1$ is the union of the one with $sv_1$ and a translate of the one with $tv_1$, and they meet in a facet. So $t \mapsto \varphi(tv_1, v_2, \dots)$ is additive and continuous on $[0, \infty)$, hence equal to $t\varphi(v_1, v_2, \dots)$. Since $[0, -v_1] = [0, v_1] - v_1$, we get $\varphi(tv_1, \dots) = |t| \varphi(v_1, \dots)$ for all $t$.

Next let $0 \le r \le 1$, let $Q = \sum_{i \ge 3} [0, v_i]$, and let the $v_i$ be independent. The triangle $C = \operatorname{conv}\{0, v_1, v_1 + rv_2\}$ and the quadrilateral $A = \operatorname{conv}\{0, v_1 + rv_2, v_1 + v_2, v_2\}$ form the parallelogram with the sides $v_1, v_2$. The bodies $A$ and $B = C + v_2$ form the parallelogram with the sides $v_1 + rv_2, v_2$. A hyperplane through $0$, $v_1 + rv_2$ and $Q$ separates $A + Q$ from $C + Q$, and in the same way $A + Q$ from $B + Q$. By @prop:vltn-simple-additive,
$$ \varphi(v_1 + rv_2, v_2, \dots) = \mu(A + Q) + \mu(C + Q + v_2) = \varphi(v_1, v_2, \dots) . $$
Repeated use extends this to all real $r$. These shears turn each invertible matrix into a diagonal matrix with the same determinant, by Gaussian elimination; a zero pivot is first made nonzero by adding another column. So $\varphi(v_1, \dots, v_n) = |\det(v_1, \dots, v_n)| \, \mu([0,1]^n) = 0$.

Step 2: cylinders. Let $v \ne 0$, $H = v^\perp$, and $\psi_v(C) = \mu(C + [0, v])$ for convex bodies $C \subseteq H$. Each point of $\mathbb{R}^n$ is $x + sv$ with unique $x \in H$ and $s \in \mathbb{R}$. So $(C \cup C') + [0, v]$ and $(C \cap C') + [0, v]$ are the union and the intersection of $C + [0, v]$ and $C' + [0, v]$, and $\psi_v$ is a valuation on the bodies in $H$. It is continuous by @prop:cbod-operations, translation invariant and simple. A unit cube of $H$ plus $[0, v]$ is a parallelotope, so Step 1 gives $\psi_v = 0$ on such cubes. By the induction hypothesis, applied after an isometry of $H$ onto $\mathbb{R}^{n-1}$, $\psi_v(C) = 0$ for each centrally symmetric $C \subseteq H$.

Step 3: a sum with a segment. Let $P$ be a polytope with interior points, let $v \ne 0$, and let $\pi$ be the orthogonal projection onto $H = v^\perp$. We show
$$ \mu(P + [0, v]) = \mu(P) + \psi_v(\pi(P)) . $$ {#eq:vltn-segment}
Call a facet $F$ of $P$ upper if its outer normal $u_F$ has $\langle u_F, v \rangle > 0$. Let $z \in (P + [0, v]) \setminus P$, and let $s^*$ be the least $s \in [0, 1]$ with $y = z - sv \in P$. Then $y \in \partial P$ and $y + \varepsilon v \notin P$ for small $\varepsilon > 0$. So some facet that contains $y$ is upper, by @thm:pltp-facets, and $z \in F + [0, v]$. Thus $P + [0, v]$ is the union of $P$ and the prisms $F + [0, v]$ over the upper facets. On each line $x + \mathbb{R}v$ that meets $P$, the top point of $P$ is unique. A point of $\operatorname{relint} F + (0, 1)v$ lies outside $P$, and the top point below it lies in $\operatorname{relint} F$. By @prop:pltp-faces, no two of these bodies have a common interior point. For the same reason the sets $\pi(F)$ over the upper facets cover $\pi(P)$, and no two of them have a common relative interior point in $H$. By @prop:vltn-simple-additive, $\mu(P + [0, v]) = \mu(P) + \sum_F \mu(F + [0, v])$.

Now we cut each prism again, as in @fig:vltn-segment. Let $e = v/|v|$ and $\tau(x) = \langle x, e \rangle$. Cut $F$ by hyperplanes $\tau = \text{const}$ into pieces $F'$ on which $\tau$ varies by at most $|v|$, and let $m$ be the least value of $\tau$ on $F'$. Cut $F' + [0, v]$ by the hyperplane $\tau = m + |v|$, and move the upper part by $-v$. Over a point $\pi(x)$, $x \in F'$, the prism has the segment of heights $[\tau(x), \tau(x) + |v|]$. The lower part keeps $[\tau(x), m + |v|]$, and the moved part has $[m, \tau(x)]$. So the two parts form the right prism $\pi(F') + me + [0, v]$ and meet only in $F'$. By @prop:vltn-simple-additive and translation invariance, $\mu(F' + [0, v]) = \psi_v(\pi(F'))$. Since $\pi$ is one to one on $F$, the prisms over different pieces have no common interior point. The sets $\pi(F')$ cover $\pi(P)$ without common relative interior points, so @prop:vltn-simple-additive in $H$ gives @eq:vltn-segment.

If $P$ is centrally symmetric, so is $\pi(P)$, and Step 2 gives $\mu(P + [0, v]) = \mu(P)$. Only the sum of the prisms vanishes, not each prism; the example after this proof shows this.

Step 4: zonoids. Let $K$ be centrally symmetric with centre $c$, and $\varepsilon > 0$. By @thm:cbod-polytopes there is a polytope $Q$ with $d_H(K, Q) \le \varepsilon$. Then $P = \frac{1}{2}(Q - Q) + c + \varepsilon[-1, 1]^n$ is a centrally symmetric polytope with interior points (@cor:pltp-operations), and $d_H(K, P) \le (1 + \sqrt{n})\varepsilon$. By Step 3 and @prop:cbod-operations, $\mu(K + [0, v]) = \mu(K)$ for all centrally symmetric $K$. Since $K + [0, v]$ is again centrally symmetric, induction on the number of segments gives $\mu(K + Z) = \mu(K)$ for each zonotope $Z$ (@def:pltp-zonotope). A zonoid is a convex body that is a limit of zonotopes in the Hausdorff metric, as @sec:mnkp-cosine repeats. So, by continuity, $\mu(K + Z) = \mu(K)$ for each zonoid $Z$. With $K = \{0\}$ this gives $\mu(Z) = 0$, since $\mu$ is simple.

Step 5: smooth bodies. Let $K$ be centrally symmetric, and by translation let $K = -K$. By @thm:cbod-smooth-approximation there is a body $L$ of class $C^\infty_+$ near $K$. The body $\frac{1}{2}(L - L)$ is symmetric, of class $C^\infty_+$, and at least as near to $K$, by @prop:cbod-metric. By continuity it suffices to prove $\mu(K) = 0$ when $K = -K$ is of class $C^\infty_+$. By compactness there is $c > 0$ with $\langle D^2 h_K(u) w, w \rangle \ge 2c|w|^2$ for unit $u$ and $w \perp u$.

Take a smooth radial function $\chi$ with $\chi = 1$ on $\{\frac{1}{2} \le |x| \le 2\}$ and $\chi = 0$ near $0$ and outside $\{|x| < 3\}$. Then $g = \chi h_K$ is smooth and even. Let $L_m(z) = c_m (1 - |z|^2/36)^m$ for $|z| \le 6$ and $L_m(z) = 0$ otherwise, with $c_m$ such that $\int L_m = 1$. For $|x| \le 3$ and $|y| \le 3$ we have $|x - y| \le 6$. So on $\{|x| \le 3\}$ the convolution $g * L_m$ equals the even polynomial $p_m(x) = c_m \int g(y)(1 - |x - y|^2/36)^m \, dy$. If we differentiate under the integral and integrate by parts, we get $D^\alpha p_m = (D^\alpha g) * L_m$ there. For $0 < \delta < 6$,
$$ \int_{|z| > \delta} L_m \le \frac{\int_{\delta < |z| \le 6} (1 - \delta^2/36)^m \, dz}{\int_{|z| \le \delta/2} (1 - \delta^2/144)^m \, dz} \le \Big(\frac{12}{\delta}\Big)^n \Big(\frac{1 - \delta^2/36}{1 - \delta^2/144}\Big)^m \to 0 . $$
Since each $D^\alpha g$ is uniformly continuous, $D^\alpha p_m \to D^\alpha g$ uniformly on $\{|x| \le 3\}$ for $|\alpha| \le 2$.

Let $F_m(x) = |x| \, p_m(x/|x|)$. By the chain rule, $F_m \to h_K$ with the derivatives of order at most $2$, uniformly on the sphere. So for large $m$, $\langle D^2 F_m(u) w, w \rangle \ge c|w|^2$ for $w \perp u$. As $D^2 F_m(u) u = 0$, the matrix $D^2 F_m(u)$ is positive semidefinite, and the proof of @prop:cbod-differences shows that $F_m$ is sublinear. So $F_m = h_{K_m}$ for a body $K_m = -K_m$, and $K_m \to K$ by @prop:cbod-metric.

By @prop:mnkp-even-polynomials there is a continuous even function $f$ on $S^{n-1}$ with $p_m(u) = \int f(v) |\langle u, v \rangle| \, d\sigma(v)$ on the sphere. Split $f = f^+ - f^-$ into its positive and negative parts. By @thm:mnkp-zonoid, the cosine transforms of the even measures $f^\pm \sigma$ are the support functions of zonoids $Z_\pm$. Both sides of $h_{K_m} + h_{Z_-} = h_{Z_+}$ are positively homogeneous and agree on the sphere, so $K_m + Z_- = Z_+$. Step 4 gives $\mu(K_m) = \mu(K_m + Z_-) = \mu(Z_+) = 0$. As $\mu$ is continuous, $\mu(K) = 0$.
:::

::: figure fig:vltn-segment {fig=g26-vltn-segment width=0.9}
A polygon $P$ plus a segment $[0, v]$. (a) $P$ and the prisms over the upper edges. (b) One prism, cut at the height $m + |v|$; its upper part moves down by $v$, and the two parts form a right prism over the shadow $\pi(F)$.
:::

The theorem needs central symmetry, and Step 3 needs the whole sum. For $n = 3$ let $\mu(K) = \int u_1^3 \, dS_K(u)$. By [@ludwig2023, Theorem 4.6], which we do not prove, $\mu$ is a continuous, simple, translation invariant valuation, since $u \mapsto u_1^3$ is odd. Odd functions integrate to $0$ against the even measure $S_K$ of a symmetric body, so $\mu([0,1]^3) = 0$. Let $C$ be a triangle in the plane $x_3 = 0$ with edges of length $1$ and outer normals at the angles $0$, $2\pi/3$ and $4\pi/3$. The prism $C + [0, e_3]$ has three side faces of area $1$, so $\mu(C + [0, e_3]) = 1 - \frac{1}{8} - \frac{1}{8} = \frac{3}{4}$. So $\psi_{e_3}(C) = 3/4$. In Step 3 the term of a single facet $F$ is $\psi_v(\pi(F))$, and it need not vanish when $\pi(F)$ is not symmetric.

::: check chk:vltn-klain

1. Let $v_1 = (2, 0)$ and $v_2 = (1, 3)$. Which value does Step 1 give for $\varphi(v_1, v_2)$ in terms of $\mu([0,1]^2)$?
2. Let $P = [0,1]^2$ and $v = (1, 1)$. Which edges of $P$ are upper, and what is $\pi(P)$?
3. Why does Step 4 need $K$ to be centrally symmetric?
:::
