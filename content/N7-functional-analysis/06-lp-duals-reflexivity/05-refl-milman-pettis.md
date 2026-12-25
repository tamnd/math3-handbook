---
title: Uniform convexity implies reflexivity
---

Section 6.4 proved that $L^p$ is reflexive by computing its dual and its bidual. This section gives a second route, which computes nothing. A uniformly convex space is reflexive. The proof needs a vector of $X$ that agrees with a given $\Phi \in X^{**}$ on finitely many functionals.

## Helly's lemma

::: lemma lem:refl-helly (Helly's lemma)
Let $X$ be a normed space, let $f_1, \dots, f_n \in X^*$, let $c_1, \dots, c_n$ be real numbers, and let $M \ge 0$. The following are equivalent.

1. For each $\eta > 0$ there is an $x \in X$ with $\lVert x \rVert \le M + \eta$ and $f_i(x) = c_i$ for $i = 1, \dots, n$.
2. For all real $a_1, \dots, a_n$,
$$ \Big| \sum_{i=1}^n a_i c_i \Big| \le M \, \Big\lVert \sum_{i=1}^n a_i f_i \Big\rVert . $$
:::

::: lean lem:refl-helly
:::

@exr:refl-helly proves the lemma.

Let $\Phi \in X^{**}$, let $f_1, \dots, f_n \in X^*$, and let $c_i = \Phi(f_i)$. Then condition 2 holds with $M = \lVert \Phi \rVert$, since $\big| \sum_i a_i \Phi(f_i) \big| = \big| \Phi \big( \sum_i a_i f_i \big) \big| \le \lVert \Phi \rVert \, \big\lVert \sum_i a_i f_i \big\rVert$. So for each $\eta > 0$ some $x \in X$ has
$$ \lVert x \rVert \le \lVert \Phi \rVert + \eta \quad \text{and} \quad f_i(x) = \Phi(f_i) \ \text{ for } i = 1, \dots, n . $$ {#eq:refl-helly-bidual}
A vector of the bidual agrees with a vector of $X$ of almost the same norm on each finite set of functionals. Chapter 7 turns this into a statement about a topology on $X^{**}$. In a reflexive space we can take $x$ with $\Phi = J x$ and $\eta = 0$.

## The modulus of convexity

Uniform convexity (@def:bsp-uniformly-convex) asks for a number $\delta > 0$ for each $\varepsilon \in (0, 2]$. The largest such number measures how round the unit ball is.

::: definition def:refl-modulus (Modulus of convexity)
Let $X$ be a normed space with $X \ne \{ 0 \}$. The **modulus of convexity** of $X$ is the function
$$ \delta_X(\varepsilon) = \inf \Big\{ 1 - \Big\lVert \frac{x + y}{2} \Big\rVert : \lVert x \rVert \le 1, \ \lVert y \rVert \le 1, \ \lVert x - y \rVert \ge \varepsilon \Big\} \qquad (0 < \varepsilon \le 2) . $$
:::

::: lean def:refl-modulus
:::

So $X$ is uniformly convex exactly when $\delta_X(\varepsilon) > 0$ for each $\varepsilon \in (0, 2]$. For a Hilbert space, @ex:bsp-l2-uniformly-convex gives $\delta_X(\varepsilon) \ge 1 - \sqrt{1 - \varepsilon^2/4}$. If the dimension is at least $2$, each pair of unit vectors with $\lVert x - y \rVert = \varepsilon$ shows equality, by the parallelogram law. For $\mathbb{R}^2$ with $\lVert \cdot \rVert_\infty$ the points $(1, 1)$ and $(1, -1)$ have the midpoint $(1, 0)$ on the unit sphere, so $\delta_X(\varepsilon) = 0$ for each $\varepsilon \le 2$. @fig:refl-uniform-convex shows the two cases for $\varepsilon = 1$.

::: figure fig:refl-uniform-convex {fig=n7-refl-uniform-convex width=0.9}
Two unit vectors $x$ and $y$ at the distance $1$, and their midpoint $m$. Left: in the disc, $m$ lies at the depth $\delta_X(1)$ below the sphere, on the dashed circle. The midpoint of each pair of unit vectors at the distance $1$ lies on this circle. Right: in the square, $x = (1, \frac12)$ and $y = (1, -\frac12)$ have their midpoint $(1, 0)$ on the sphere.
:::

For $\ell^p$ in the plane the modulus has no simple formula when $p < 2$, but a program can find it. In a space of dimension at least $2$ the infimum is the same over the pairs of unit vectors with $\lVert x - y \rVert = \varepsilon$ [@goebelkirk1990]. In the plane, one vector $x$ of the unit sphere and a turn along the sphere to the vector $y$ at the distance $\varepsilon$ describe such a pair.

::: algorithm alg:refl-modulus (The modulus of convexity of $\ell^p$ in the plane)
1. given $1 < p < \infty$, $0 < \varepsilon < 2$ and a number $K$ of angles
2. for $k = 0, \dots, K - 1$, let $x$ be the unit vector of $\lVert \cdot \rVert_p$ in the direction of the angle $\theta_k = 2 \pi k / K$
3. find by bisection the angle $u \in (0, \pi)$ for which the unit vector $y$ in the direction $\theta_k + u$ has $\lVert x - y \rVert_p = \varepsilon$
4. return the least of the numbers $1 - \lVert (x + y)/2 \rVert_p$
:::

```go file=examples/N7/lpdual/lpdual.go region=modulus
best := 1.0
for k := 0; k < K; k++ {
    t := 2 * math.Pi * float64(k) / float64(K)
    x := unit(p, t)
    lo, hi := 0.0, math.Pi // the distance from x grows with the turn u
    for range 60 {
        mid := (lo + hi) / 2
        if norm(p, sub(x, unit(p, t+mid))) < eps {
            lo = mid
        } else {
            hi = mid
        }
    }
    y := unit(p, t+hi)
    best = math.Min(best, 1-norm(p, mid2(x, y)))
}
return best
```

For $p = 2$ and $\varepsilon = 1$ the program returns $0.13397$, the value $1 - \sqrt3/2$ of the formula for Hilbert spaces, as in @ex:bsp-delta-numbers. @fig:refl-modulus shows the modulus for four values of $p$. The ball of $\ell^2$ is the roundest of them, and the moduli for $p = 3$ and $p = 4$ are smaller.

::: figure fig:refl-modulus {fig=n7-refl-modulus width=0.8}
The modulus of convexity $\delta_X(\varepsilon)$ of $\ell^p$ in the plane, computed by @alg:refl-modulus, for $p = 1.5$, $2$, $3$ and $4$. Each curve is $0$ at $\varepsilon = 0$ and $1$ at $\varepsilon = 2$.
:::

## The Milman-Pettis theorem

In a uniformly convex space, two vectors of the unit ball on which a functional of the norm $1$ is close to $1$ are close to each other. Their midpoint has a norm close to $1$, so it is not far below the sphere, and @def:refl-modulus bounds their distance.

::: theorem thm:refl-milman-pettis (Uniformly convex spaces are reflexive)
Each uniformly convex Banach space is reflexive.
:::

::: lean thm:refl-milman-pettis
:::

This is the **Milman-Pettis theorem** [@milman1938; @pettis1939]. The proof below follows [@brezis2011, Section 3.7].

::: proof
Let $X$ be uniformly convex, and let $\Phi \in X^{**}$ with $\lVert \Phi \rVert = 1$. Since $J(X)$ is closed in $X^{**}$ (@prop:hahn-bidual-isometry), it is enough to find, for each $\varepsilon \in (0, 2]$, an $x_0 \in X$ with $\lVert \Phi - J x_0 \rVert \le 2 \varepsilon$.

Let $\delta = \delta_X(\varepsilon) > 0$. Choose $f_0 \in X^*$ with $\lVert f_0 \rVert = 1$ and $\Phi(f_0) > 1 - \delta$, and then $\eta \in (0, 1)$ with $\Phi(f_0) > (1 + \eta)(1 - \delta)$. Let $x, y \in X$ with $\lVert x \rVert, \lVert y \rVert \le 1 + \eta$ and $f_0(x) = f_0(y) = \Phi(f_0)$. Then $f_0 \big( (x + y)/2 \big) > (1 + \eta)(1 - \delta)$, so
$$ \Big\lVert \frac{x + y}{2(1 + \eta)} \Big\rVert > 1 - \delta . $$
By the definition of $\delta$, the vectors $x/(1 + \eta)$ and $y/(1 + \eta)$ of the unit ball have a distance $< \varepsilon$. So $\lVert x - y \rVert < (1 + \eta) \varepsilon \le 2 \varepsilon$.

By @eq:refl-helly-bidual with $f_0$ there is an $x_0$ with $\lVert x_0 \rVert \le 1 + \eta$ and $f_0(x_0) = \Phi(f_0)$. Now let $f \in X^*$. By @eq:refl-helly-bidual with $f_0$ and $f$ there is an $x_f$ with $\lVert x_f \rVert \le 1 + \eta$, $f_0(x_f) = \Phi(f_0)$ and $f(x_f) = \Phi(f)$. Then $\lVert x_f - x_0 \rVert < 2 \varepsilon$, and
$$ |\Phi(f) - f(x_0)| = |f(x_f - x_0)| \le 2 \varepsilon \lVert f \rVert . $$
So $\lVert \Phi - J x_0 \rVert \le 2 \varepsilon$.
:::

The vector $x_0$ does not depend on $f$. This is where uniform convexity enters: all the vectors that agree with $\Phi$ at $f_0$ lie close together.

By Clarkson's theorem (@prop:bsp-clarkson), $L^p(\mu)$ is uniformly convex for $1 < p < \infty$. So the Milman-Pettis theorem proves again that $L^p(\mu)$ is reflexive, without @thm:refl-lp-dual. Each Hilbert space is uniformly convex, so it is reflexive too. The converse fails. The plane with $\lVert \cdot \rVert_\infty$ is reflexive, and it is not uniformly convex.

::: check chk:refl-milman-pettis
1. Let $X = c_0$, let $\Phi \in c_0^{**}$ be given by $\mathbf{1} \in \ell^\infty$ as in @prop:refl-c0-bidual, and let $f_i = \varphi_{e_i}$ for $i = 1, \dots, n$. Find a vector $x$ as in @eq:refl-helly-bidual with $\eta = 0$.
2. Find $\delta_X(1)$ for the plane with $\lVert \cdot \rVert_1$.
3. Where does the proof of @thm:refl-milman-pettis use that $X$ is complete?
:::
