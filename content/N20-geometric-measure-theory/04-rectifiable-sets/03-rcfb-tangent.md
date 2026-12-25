---
title: Approximate tangent planes
---

The set of @ex:rcfb-dense is dense, so no ordinary tangent exists: near each of its points there are points of $E$ in all directions. But the points in the wrong directions carry little length. We need a tangent plane that looks at measure and ignores the rest.

Recall the map $\eta_{x,r}(y) = \frac{y - x}{r}$, which magnifies a neighborhood of $x$ by the factor $\frac1r$. By @prop:haus-scaling, a set $E$ and a function $\varphi \in C_c(\mathbb{R}^n)$ satisfy
$$ \int_{\eta_{x,r}(E)} \varphi \, d\mathcal{H}^m = r^{-m} \int_E \varphi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) . $$ {#eq:rcfb-blow-up}

::: definition def:rcfb-tangent-plane (Approximate tangent plane)
Let $E \subset \mathbb{R}^n$ be measurable and let $x \in \mathbb{R}^n$ be a point with $\mathcal{H}^m(E \cap B(x, R)) < \infty$ for some $R > 0$. The **approximate tangent plane** of $E$ at $x$ is the space $T \in \mathbf{G}(n, m)$ with
$$ \lim_{r \to 0} \ r^{-m} \int_E \varphi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) = \int_T \varphi \, d\mathcal{H}^m \qquad \text{for all } \varphi \in C_c(\mathbb{R}^n) , $$ {#eq:rcfb-tangent}
if there is such a $T$. We write $T = T_xE$.
:::

So the measures $\mathcal{H}^m \llcorner \eta_{x,r}(E)$ converge weak-star to $\mathcal{H}^m \llcorner T$ for $r \to 0$ (@def:hcov-weak-star). Three remarks are useful.

- There is at most one such $T$, because $T$ is the support of the limit measure.
- The plane does not change if $E$ changes by a null set. The point $x$ need not lie in $E$.
- If $T_xE$ exists, then @prop:hcov-weak-limits gives $r^{-m} \mathcal{H}^m(E \cap \overline{B}(x, r)) \to \omega_m$. So $E$ has the density $1$ at $x$.

::: example ex:rcfb-corner (A corner)
Let $E \subset \mathbb{R}^2$ consist of two rays from $0$ in different directions, not opposite to each other. Then $\eta_{0,r}(E) = E$ for all $r$, so the limit in @eq:rcfb-tangent is the integral over $E$. No line gives the same integrals. So $E$ has no approximate tangent line at $0$, although the density there is $1$. The converse of the third remark is false at a single point.

For a curve with a corner, two arcs of class $C^1$ that end at $x$ with different tangent rays, the limit is the integral over the two tangent rays. This follows from Step 1 of the next proof, applied to each arc. At every other point of the curve that is not an end point the tangent line exists.
:::

::: theorem thm:rcfb-tangent (Tangent planes exist almost everywhere)
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable with $\mathcal{H}^m(E \cap K) < \infty$ for every compact set $K$.

1. At $\mathcal{H}^m$-almost every $x \in E$ the approximate tangent plane $T_xE$ exists, and $\Theta^m(\mathcal{H}^m \llcorner E, x) = 1$.
2. If $M$ is an $m$-dimensional submanifold of class $C^1$, then $T_xE = T_xM$ for $\mathcal{H}^m$-almost every $x \in E \cap M$.
:::

::: proof
*Step 1: a surface.* Let $G$ be the graph of a $C^1$ function $\varphi \colon U \to T^\perp$ on an open set $U \subset T$, with $|D\varphi| \le 1$. Let $g(u) = u + \varphi(u)$ and $x = g(u_0)$. By @cor:arco-change and the substitution $u = u_0 + rv$, for $\psi \in C_c(\mathbb{R}^n)$
$$ r^{-m} \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) = \int_{\frac{U - u_0}{r}} \psi \Big( \frac{g(u_0 + rv) - g(u_0)}{r} \Big) Jg(u_0 + rv) \, dv . $$
If $\psi = 0$ outside $B(0, R)$, then the integrand is $0$ for $|v| \ge R$, because $|g(u) - g(u')| \ge |u - u'|$. On $B(0, R)$ it converges uniformly. So for $r \to 0$ we get
$$ r^{-m} \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m(y) \to \int_T \psi \big( Dg(u_0) v \big) Jg(u_0) \, dv = \int_{T_xG} \psi \, d\mathcal{H}^m . $$ {#eq:rcfb-smooth-blow-up}

*Step 2: from the surface to the set.* Let $M$ be a submanifold of class $C^1$. It is covered by countably many graphs $G$ of Step 1 of finite measure that are relatively open in $M$. By @cor:hcov-density-bounds the sets $E \setminus G$ and $G \setminus E$ have the density $0$ at almost every point of $E \cap G$. At such a point $x$, for $\psi$ with support in $B(0, R)$,
$$ r^{-m} \Big| \int_E \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m - \int_G \psi \Big( \frac{y - x}{r} \Big) d\mathcal{H}^m \Big| \le \sup |\psi| \; r^{-m} \mathcal{H}^m \big( (E \mathbin{\triangle} G) \cap B(x, Rr) \big) \to 0 . $$
So $E$ has the approximate tangent plane $T_xG = T_xM$ at $x$. This is part 2. Part 1 follows, because almost every point of $E$ lies in one of the countably many $M_i$ of @thm:rcfb-c1.
:::

::: corollary cor:rcfb-locality (Tangent planes are local)
Let $E$ and $E'$ be two $m$-rectifiable sets with finite measure on compact sets. Then $T_xE = T_xE'$ for $\mathcal{H}^m$-almost every $x \in E \cap E'$.
:::

::: proof
Almost every point of $E \cap E'$ lies in one of the submanifolds $M_i$ that belong to $E$. By part 2 of the theorem both planes are equal to $T_xM_i$ at almost every point of $E \cap E' \cap M_i$.
:::

@fig:rcfb-tangent shows what the theorem says at one point. The other parts of the set do not vanish from the picture, but their share of the length goes to $0$.

::: figure fig:rcfb-tangent {fig=n20-rcfb-tangent width=0.95}
A curve and many small segments, seen in the disc $B(x, r)$ for three radii $r$. Each disc is enlarged to the same size. The curve approaches its tangent line, and the segments keep a smaller and smaller share of the length.
:::

The theorem needs finite measure on compact sets: the plane $\mathbb{R}^2$ contains a $1$-rectifiable set that has infinite length in every ball, and then @eq:rcfb-tangent has no meaning at any point (@exr:rcfb-infinite). Also, an approximate tangent is weaker than a tangent. There can be points of $E$ close to $x$ in the normal direction, at almost every $x \in E$ (@exr:rcfb-normal-cone).

::: check chk:rcfb-tangent
1. Let $E$ be a line in the plane without one of its points $x$. What is $T_xE$?
2. What is the limit in @eq:rcfb-tangent at an end point of a segment?
3. Why can we not take $\varphi = 1$ in @eq:rcfb-tangent?
:::
