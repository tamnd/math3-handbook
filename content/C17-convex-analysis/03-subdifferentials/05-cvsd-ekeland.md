---
title: Ekeland's principle
---

The function $e^{-t}$ on $\mathbb{R}$ is bounded below by $0$ and has no minimum. Still, at each $t$ with $e^{-t} \le \varepsilon$ the slope is at most $\varepsilon$ in size, so $t$ minimizes $e^{-w} + \varepsilon \lvert w - t \rvert$. Ekeland's principle finds such points for each proper lower semicontinuous function on a complete metric space that is bounded below. With it we find, near each $\varepsilon$-subgradient, an exact subgradient at a near point.

## The principle

::: theorem thm:cvsd-ekeland (Ekeland's variational principle) {lean="none: Mathlib has no form of Ekeland's principle for this statement"}
Let $(E, d)$ be a complete metric space, and let $f \colon E \to (-\infty, +\infty]$ be proper, lower semicontinuous and bounded below. Let $\varepsilon > 0$, $\lambda > 0$, and let $x_0 \in E$ have $f(x_0) \le \inf f + \varepsilon$. Then some $z \in E$ has

1. $f(z) + \frac{\varepsilon}{\lambda} d(z, x_0) \le f(x_0)$, so $f(z) \le f(x_0)$;
2. $d(z, x_0) \le \lambda$;
3. $f(w) > f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ for all $w \ne z$.
:::

Part 3 says that the cone $w \mapsto f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ lies under the graph of $f$ and meets it only at its vertex. @fig:cvsd-ekeland shows such a cone. The theorem is **Ekeland's variational principle** [@ekeland1974].

::: proof
Put $\alpha = \varepsilon / \lambda$ and, for $x \in \operatorname{dom} f$,
$$ S(x) = \{ w \in E : f(w) + \alpha \, d(w, x) \le f(x) \} . $$
The function $w \mapsto f(w) + \alpha d(w, x)$ is lower semicontinuous, so $S(x)$ is closed, and $x \in S(x)$. If $w \in S(x)$ and $u \in S(w)$, then the triangle inequality gives
$$ f(u) + \alpha d(u, x) \le f(u) + \alpha d(u, w) + \alpha d(w, x) \le f(w) + \alpha d(w, x) \le f(x) , $$
so $S(w) \subseteq S(x)$. Also $S(x) \subseteq \operatorname{dom} f$.

Choose $x_{n+1} \in S(x_n)$ with $f(x_{n+1}) \le \inf_{S(x_n)} f + 2^{-n}$. The infimum is finite, since $f$ is bounded below. The sets $S(x_n)$ decrease. For $w \in S(x_{n+1}) \subseteq S(x_n)$ we have $f(w) \ge \inf_{S(x_n)} f$, so
$$ \alpha \, d(w, x_{n+1}) \le f(x_{n+1}) - f(w) \le 2^{-n} . $$
So $S(x_{n+1})$ has a diameter of at most $2^{1-n}/\alpha$. For $m > n$ the point $x_m$ lies in $S(x_{n+1})$, so $(x_n)$ is a Cauchy sequence. Its limit $z$ lies in each closed set $S(x_n)$, and by the diameters $\bigcap_n S(x_n) = \{ z \}$.

As $z \in S(x_0)$, part 1 holds. Then $\alpha d(z, x_0) \le f(x_0) - f(z) \le f(x_0) - \inf f \le \varepsilon$, which is part 2. For part 3, let $w \ne z$ have $f(w) + \alpha d(w, z) \le f(z)$. Then $w \in S(z) \subseteq S(x_n)$ for each $n$, so $w = z$, a contradiction.
:::

::: figure fig:cvsd-ekeland {fig=c17-cvsd-ekeland width=0.8}
A lower semicontinuous function $f$ on an interval, the start $x_0$, and the point $z$ of @thm:cvsd-ekeland. The cone $w \mapsto f(z) - \alpha \lvert w - z \rvert$ (dashed) lies under the graph and meets it only at $(z, f(z))$. The thick segment on the axis is the set $S(x_0)$ of the proof.
:::

For $f(t) = e^{-t}$, $\lambda = 1$ and $\varepsilon = 0.1$, part 3 says that $z$ minimizes $e^{-w} + 0.1 \lvert w - z \rvert$, so the one-sided derivatives give $e^{-z} \le 0.1$, that is, $z \ge \ln 10 = 2.3026$. Each $x_0 \ge \ln 10$ is a valid start, and $z = x_0$ works. Indeed, for $w \ne z$ strict convexity and $e^{-z} \le 0.1$ give $e^{-w} > e^{-z} - e^{-z}(w - z) \ge e^{-z} - 0.1 \lvert w - z \rvert$.

The principle needs lower semicontinuity. On $E = [0, 1]$ let $f(t) = t$ for $t > 0$ and $f(0) = 1$. Then $\inf f = 0$, and for $\varepsilon \le \lambda$ no point satisfies part 3, since then $\alpha = \varepsilon / \lambda \le 1$. For $z > 0$ the point $w = z/2$ gives $f(w) = z / 2 \le z - \alpha z / 2$. For $z = 0$ the point $w = \frac12$ gives $\frac12 \le 1 - \frac{\alpha}{2}$. Completeness is needed too: @exr:cvsd-ekeland-complete shows that the principle characterizes complete metric spaces.

## The theorem of Brøndsted and Rockafellar

::: theorem thm:cvsd-brondsted-rockafellar (Brøndsted-Rockafellar) {lean="none: Mathlib has no subdifferential of an extended real valued function on a Banach space"}
Let $X$ be a Banach space, let $f \in \Gamma_0(X)$, let $\varepsilon \ge 0$, let $x_0 \in \operatorname{dom} f$, and let $y_0 \in \partial_\varepsilon f(x_0)$. Then some $z \in \operatorname{dom} f$ and $y \in \partial f(z)$ have
$$ \lVert z - x_0 \rVert \le \sqrt{\varepsilon} , \qquad \lVert y - y_0 \rVert \le \sqrt{\varepsilon} . $$
:::

::: proof
For $\varepsilon = 0$ take $z = x_0$ and $y = y_0$. Let $\varepsilon > 0$, and put $g(u) = f(u) - \langle u, y_0 \rangle$. Then $g$ is proper, convex and lower semicontinuous for the norm. The definition of $y_0$ gives $g(u) \ge g(x_0) - \varepsilon$ for all $u$, so $g$ is bounded below and $g(x_0) \le \inf g + \varepsilon$.

Apply @thm:cvsd-ekeland to $g$ on the complete metric space $X$, with $\lambda = \sqrt{\varepsilon}$. Then $\varepsilon / \lambda = \sqrt{\varepsilon}$, and we get $z$ with $\lVert z - x_0 \rVert \le \sqrt{\varepsilon}$, $g(z) \le g(x_0)$, and
$$ g(w) \ge g(z) - \sqrt{\varepsilon} \, \lVert w - z \rVert \qquad \text{for all } w \in X . $$
So $z \in \operatorname{dom} f$, and $z$ minimizes $g + h$ with $h(w) = \sqrt{\varepsilon} \lVert w - z \rVert$. Thus $0 \in \partial (g + h)(z)$. The function $h$ is convex and continuous on $X$, so @thm:cvsd-sum-rule gives $\partial (g + h)(z) = \partial h(z) + \partial g(z)$. By @ex:cvsd-norm, $\partial h(z) = \sqrt{\varepsilon} \, \overline{B}_{X^*}$. So $0 = v + (y - y_0)$ with $\lVert v \rVert \le \sqrt{\varepsilon}$ and $y - y_0 \in \partial g(z)$, that is, $y \in \partial f(z)$. And $\lVert y - y_0 \rVert = \lVert v \rVert \le \sqrt{\varepsilon}$.
:::

The same proof with a general $\lambda > 0$ gives $\lVert z - x_0 \rVert \le \lambda$ and $\lVert y - y_0 \rVert \le \varepsilon / \lambda$. In @sec:cvsd-opening the points $z^{(N)}$ give the theorem by hand, with $y = y_0 = y^{(N)}$.

::: corollary cor:cvsd-dense-domain (Points with subgradients) {lean="none: Mathlib has no subdifferential of an extended real valued function on a Banach space"}
Let $X$ be a Banach space and let $f \in \Gamma_0(X)$. Then $\operatorname{dom} \partial f$ is dense in $\operatorname{dom} f$.
:::

::: proof
Let $x \in \operatorname{dom} f$ and $\delta > 0$. By @sec:cvsd-epsilon the set $\partial_{\delta^2} f(x)$ is not empty. @thm:cvsd-brondsted-rockafellar gives $z \in \operatorname{dom} \partial f$ with $\lVert z - x \rVert \le \delta$.
:::

## A second proof of the Bishop-Phelps theorem

Let $C$ be a nonempty closed convex subset of a Banach space $X$. Then $\iota_C \in \Gamma_0(X)$, and $\partial \iota_C(z) = N_C(z)$ is the set of functionals that attain $\sup_C$ at $z$. We prove @thm:csep-bishop-phelps again.

Part 2. Let $C$ be bounded, let $\varphi \in X^*$ and $\delta > 0$. Then $\sup_C \varphi$ is finite. Choose $x \in C$ with $\langle x, \varphi \rangle \ge \sup_C \varphi - \delta^2$. Then $\varphi \in \partial_{\delta^2} \iota_C(x)$. @thm:cvsd-brondsted-rockafellar gives $z \in C$ and $\psi \in N_C(z)$ with $\lVert \psi - \varphi \rVert \le \delta$, and $\psi$ attains $\sup_C \psi$ at $z$.

Part 1. Let $x$ be a boundary point of $C$, and let $0 < \delta < 1$. Choose $p \notin C$ with $\eta = \lVert p - x \rVert < \delta^2$. Part 2 of @thm:csep-separation, for the compact set $\{ p \}$ and $C$, gives, after a change of sign, $\varphi \ne 0$ with $\sup_C \varphi < \langle p, \varphi \rangle$. Scale it to $\lVert \varphi \rVert = 1$. For $u \in C$,
$$ \langle u - x, \varphi \rangle = \langle u - p, \varphi \rangle + \langle p - x, \varphi \rangle < \eta , $$
so $\varphi \in \partial_\eta \iota_C(x)$. @thm:cvsd-brondsted-rockafellar gives $z \in C$ and $\psi \in N_C(z)$ with $\lVert z - x \rVert \le \sqrt{\eta} < \delta$ and $\lVert \psi - \varphi \rVert \le \sqrt{\eta} < 1$. So $\psi \ne 0$, and $z$ is a support point of $C$ within $\delta$ of $x$.

::: check chk:cvsd-ekeland
1. Let $f(t) = t^2$ on $\mathbb{R}$, $x_0 = 1$, $\varepsilon = 1$ and $\lambda = 1$. Show that $z = \frac12$ satisfies the three parts of @thm:cvsd-ekeland.
2. Let $f(t) = \lvert t \rvert$ and $x_0 = 1$. Find the least $\varepsilon$ with $y_0 = 0 \in \partial_\varepsilon f(1)$, and find $z$ and $y$ as in @thm:cvsd-brondsted-rockafellar.
3. Where does the proof of @thm:cvsd-brondsted-rockafellar use the completeness of $X$?
:::
