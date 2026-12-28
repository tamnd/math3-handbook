---
title: Support points are dense
---

By @thm:cvxs-supporting each boundary point of a closed convex set in $\mathbb{R}^n$ has a supporting hyperplane. In infinite dimension this fails, and the theorem of Bishop and Phelps puts a density statement in its place.

## Support points

::: definition def:csep-support-point (Support point) {lean="none: Mathlib has no support point"}
Let $C$ be a convex subset of a normed space $X$. A point $x_0 \in C$ is a **support point** of $C$ if some $f \in X^*$ with $f \ne 0$ has $f(x_0) = \sup_C f$. Such an $f$ is a supporting functional of $C$ at $x_0$.
:::

A support point lies on the boundary of $C$. If $x_0$ were an interior point and $f(z) > 0$, then $x_0 + t z \in C$ for small $t > 0$, and $f(x_0 + t z) > f(x_0)$.

The converse fails. In $\ell^2$ each point of the cone $\ell^2_+$ is a boundary point, by @sec:csep-core. Let $x_0 = (1, \frac12, \frac13, \dots)$, and let $f \in \ell^2$ have $f(x_0) = \sup f(\ell^2_+)$. The supremum is finite, so $f_n \le 0$ for each $n$, and the supremum is $0$. Then $\sum_n f_n / n = 0$ gives $f = 0$, so $x_0$ is not a support point. But a point with $x_m = 0$ is a support point, with the functional $-e_m$, and these points are dense in $\ell^2_+$.

## A cone with interior points

For $f \in X^*$ with $\lVert f \rVert = 1$ and $0 < k < 1$, let
$$ K(f, k) = \{ x \in X : k \lVert x \rVert \le f(x) \} . $$ {#eq:csep-bp-cone}
This is a closed convex cone, since $x \mapsto k \lVert x \rVert - f(x)$ is continuous, convex and positively homogeneous. It has interior points. As $\lVert f \rVert = 1 > k$, some $z$ with $\lVert z \rVert = 1$ has $f(z) > k$. For $\lVert w \rVert < \delta$ we get $f(z + w) > f(z) - \delta$ and $k \lVert z + w \rVert < k (1 + \delta)$. So $z + w \in K(f, k)$ when $\delta \le (f(z) - k)/(1 + k)$. Also $K \cap (-K) = \{ 0 \}$, since $x, -x \in K$ give $k \lVert x \rVert \le f(x)$ and $k \lVert x \rVert \le -f(x)$.

So $x \preceq y$ when $y - x \in K(f, k)$ is a partial order on $X$. A point $x_0$ of a set $C$ is maximal for this order when $(x_0 + K) \cap C = \{ x_0 \}$. @fig:csep-cone-order shows such a point for an ellipse.

::: figure fig:csep-cone-order {fig=c17-csep-cone-order width=0.8}
The ellipse $C$, the functional $f(z) = z_2$ and $k = 0.9$. The cone $x + K$ at the point $x$ meets $C$ in a set with a maximal point $x_0$, and the cone $x_0 + K$ meets $C$ only at $x_0$.
:::

::: lemma lem:csep-cone-order (Maximal points for the cone order) {lean="none: no Lean tie is planned"}
Let $C$ be a nonempty closed subset of a Banach space $X$. Let $f \in X^*$ have $\lVert f \rVert = 1$ and be bounded above on $C$, let $0 < k < 1$, and let $K = K(f, k)$. Then for each $x \in C$ there is an $x_0 \in C$ with $x_0 - x \in K$ and $(x_0 + K) \cap C = \{ x_0 \}$.
:::

::: proof
Let $x_1 = x$. Given $x_n \in C$, let $C_n = C \cap (x_n + K)$, a closed set that contains $x_n$, and choose $x_{n+1} \in C_n$ with $f(x_{n+1}) \ge \sup_{C_n} f - 2^{-n}$. As $x_{n+1} \in x_n + K$ and $K + K \subseteq K$, we have $C_{n+1} \subseteq C_n$.

For $y \in C_{n+1}$ we have $y - x_{n+1} \in K$ and $y \in C_n$, so
$$ k \lVert y - x_{n+1} \rVert \le f(y) - f(x_{n+1}) \le \sup_{C_n} f - f(x_{n+1}) \le 2^{-n} . $$
So $C_{n+1}$ lies in the ball of radius $2^{-n}/k$ around $x_{n+1}$. For $m > n$ the point $x_m$ lies in $C_{n+1}$, so $(x_n)$ is a Cauchy sequence. Its limit $x_0$ lies in each closed set $C_n$, since $x_m \in C_n$ for $m \ge n$.

Then $x_0 \in C_1$ gives $x_0 - x \in K$. Let $y \in C$ with $y - x_0 \in K$. As $x_0 \in x_n + K$, also $y \in x_n + K$, so $y \in C_n$ for each $n$. Then $\lVert y - x_{n+1} \rVert \le 2^{-n}/k$ for each $n$, and $y = x_0$.
:::

## The theorem of Bishop and Phelps

In the proof of the **Bishop-Phelps theorem**, @lem:csep-cone-order gives a maximal point $x_0$ for the order of $K(g, k)$, with $\lVert g \rVert = 1$. A functional $h$ separates $C$ from the open cone $x_0 + \operatorname{int} K$, so it supports $C$ at $x_0$. As $h \ge 0$ on the cone, $h$ is close to $g$ when $k$ is small.

::: theorem thm:csep-bishop-phelps (Bishop-Phelps theorem) {lean="none: the proof is left to a later pass"}
Let $C$ be a nonempty closed convex subset of a Banach space $X$.

1. The support points of $C$ are dense in the boundary of $C$.
2. If $C$ is bounded, the functionals $f \in X^*$ that attain $\sup_C f$ are dense in $X^*$.
:::

::: proof
Step 1: maximal points are support points. Let $g \in X^*$ with $\lVert g \rVert = 1$, let $0 < k < 1$, and let $x_0 \in C$ have $(x_0 + K) \cap C = \{ x_0 \}$ for $K = K(g, k)$. The set $U = \{ w : k \lVert w \rVert < g(w) \}$ is open, convex and nonempty, and $U \subseteq K \setminus \{ 0 \}$. So $x_0 + U$ misses $C$. Part 1 of @thm:csep-separation gives $h \in X^*$ and $\alpha$ with $h(c) \le \alpha < h(x_0 + w)$ for $c \in C$ and $w \in U$, after a change of sign. Let $w \to 0$ in $U$ along a ray to get $h(x_0) \ge \alpha \ge \sup_C h$. As $x_0 \in C$, also $h(x_0) \le \sup_C h$, so $h(x_0) = \alpha = \sup_C h$, and $h \ne 0$. Then $x_0$ is a support point, and $h \ge 0$ on $U$.

Step 2: part 1. Let $x$ be a boundary point of $C$, and let $\varepsilon > 0$. Choose $y \notin C$ with $\lVert y - x \rVert < \varepsilon / 2$. By @thm:hahn-separation-strict some $g \in X^*$ with $\lVert g \rVert = 1$ has $g(y) > \sup_C g$. @lem:csep-cone-order with $k = \frac12$ gives $x_0 \in C$ with $x_0 - x \in K(g, \frac12)$ and $x_0$ maximal. By step 1 the point $x_0$ is a support point. And
$$ \tfrac12 \lVert x_0 - x \rVert \le g(x_0) - g(x) \le \sup_C g - g(x) < g(y) - g(x) \le \lVert y - x \rVert < \tfrac{\varepsilon}{2} . $$
So $\lVert x_0 - x \rVert < \varepsilon$.

Step 3: part 2. Let $g \in X^*$ and $\varepsilon > 0$. If $g = 0$, then $g$ attains its supremum. Otherwise we can scale and let $\lVert g \rVert = 1$. Let $k = \min(\frac18, \frac{\varepsilon}{3})$. As $C$ is bounded, $g$ is bounded above on $C$. @lem:csep-cone-order and step 1 give $x_0$ and $h$, scaled so that $\lVert h \rVert = 1$, with $h(x_0) = \sup_C h$, $h \ge 0$ on $U$. We show $\lVert h - g \rVert \le \varepsilon$.

Choose $z$ with $\lVert z \rVert \le 1$ and $g(z) > 1 - k$. Then $z \in U$, since $k \lVert z \rVert \le k < 1 - k < g(z)$. Let $x \in \ker g$ with $\lVert x \rVert \le 1$, and let $0 < t < (1 - k)/k - 1$. Then $k \lVert z \pm t x \rVert \le k (1 + t) < 1 - k < g(z \pm t x)$, so $z \pm t x \in U$. Hence $h(z) \pm t h(x) \ge 0$, and $\lvert h(x) \rvert \le h(z) / t \le 1/t$. Let $t$ tend to its bound. On the unit ball of $\ker g$ this gives
$$ \lvert h(x) \rvert \le \delta , \qquad \delta = \frac{k}{1 - 2k} . $$
By @thm:hahn-norming the restriction of $h$ to $\ker g$ has an extension $\psi \in X^*$ with $\lVert \psi \rVert \le \delta$. Then $h - \psi$ vanishes on $\ker g$, so $h - \psi = \lambda g$ for a number $\lambda$, by @lem:csep-kernels.

Now $\lvert \lambda \rvert = \lVert h - \psi \rVert$ lies between $1 - \delta$ and $1 + \delta$. Also $\lambda g(z) = h(z) - \psi(z) \ge -\delta$, so $\lambda \ge -\delta/(1 - k)$. For $k \le \frac18$ we have $\delta \le \frac16$ and $\delta/(1 - k) < 1 - \delta$. So $\lambda \ge 1 - \delta$, and $\lvert \lambda - 1 \rvert \le \delta$. Finally
$$ \lVert h - g \rVert \le \lVert h - \lambda g \rVert + \lvert \lambda - 1 \rvert = \lVert \psi \rVert + \lvert \lambda - 1 \rvert \le 2 \delta = \frac{2k}{1 - 2k} \le \frac{8k}{3} \le \varepsilon . $$
:::

## An example in $c_0$

Let $C$ be the closed unit ball of $c_0$, so that $X^* = \ell^1$ (@sec:bop-dual) and $\sup_C f = \lVert f \rVert_1$. The functional $g = (2^{-n})_{n \ge 1}$ has $\lVert g \rVert_1 = 1$. For $x \in C$ we have $1 - g(x) = \sum_n 2^{-n} (1 - x_n)$. Each term is $\ge 0$, and the terms with $x_n < \frac12$ are positive, since $x_n \to 0$. So $g(x) < 1$, and $g$ does not attain its supremum on $C$.

The functional $h_N = (2^{-1}, \dots, 2^{-N}, 0, 0, \dots)$ attains its supremum $\lVert h_N \rVert_1$ at the point $(1, \dots, 1, 0, 0, \dots)$ of $C$, with $N$ ones. And $\lVert g - h_N \rVert_1 = 2^{-N}$. The same argument shows that the functionals that attain their supremum on $C$ are those of finite support, a dense set of $\ell^1$.

Part 2 needs a bounded set. For the unbounded cone $C = \ell^2_+$, the functionals that attain their supremum are the $f$ with $f_n \le 0$ for each $n$, which attain it at $0$. They do not form a dense set.

## James's theorem

James's theorem, stated without proof [@james1964], says when the functionals that attain their norm fill the dual.

::: theorem thm:csep-james (James's theorem) {lean="none: Mathlib has no proof of James's theorem"}
A Banach space $X$ is reflexive if each $f \in X^*$ attains its norm on $\overline{B}_X$.
:::

The converse is easy. If $X$ is reflexive, then $\overline{B}_X$ is weakly compact (@thm:wtop-reflexive-ball). Each $f \in X^*$ is weakly continuous, so it attains its maximum on $\overline{B}_X$, and this maximum is $\lVert f \rVert$.

::: check chk:csep-bishop-phelps
1. Find all support points of the closed unit disk of $\mathbb{R}^2$, and a supporting functional at each.
2. Does the functional $(1, 0, 0, \dots) \in \ell^1$ attain its supremum on the closed unit ball of $c_0$? Where?
3. In @eq:csep-bp-cone, describe $K(f, k)$ for $X = \mathbb{R}^2$ with the Euclidean norm, $f(x) = x_2$ and $k = \frac{1}{\sqrt 2}$.
:::
