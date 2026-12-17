---
title: Smoothness
---

The graph of @thm:stm-unstable-manifold is Lipschitz, but a $C^1$ map should have a $C^1$ unstable manifold, touching $E^u$ at $p$. To prove this we let $f$ act on tangent planes as well as on points. The derivative $Df(x)$ maps a plane in the unstable cone to another such plane, and this action is a contraction too. The argument needs a lemma about contractions that depend on a parameter.

::: theorem thm:stm-smooth (Smooth unstable manifolds)
In @thm:stm-unstable-manifold the map $\sigma$ is of class $C^1$, and $D\sigma(0) = 0$, so the local unstable set is a $C^1$ disc tangent to $E^u$ at $p$. If $f$ is of class $C^k$, $1 \le k \le \infty$, then $\sigma$ is of class $C^k$. The same holds for the local stable set, which is a $C^k$ disc tangent to $E^s$ at $p$.
:::

The set $W^u_{B_r}(p)$ is the *local unstable manifold* $W^u_{\mathrm{loc}}(p)$ of $p$, and $W^s_{\mathrm{loc}}(p) = W^s_{B_r}(p)$ is its local stable manifold. By @thm:stm-unstable-manifold the backward orbits in $W^u_{\mathrm{loc}}(p)$ tend to $p$, so @prop:stm-global applies and
$$ W^u(p) = \bigcup_{k \ge 0} f^k\big( W^u_{\mathrm{loc}}(p) \big) , \qquad W^s(p) = \bigcup_{k \ge 0} f^{-k}\big( W^s_{\mathrm{loc}}(p) \big) . $$ {#eq:stm-global-manifolds}
Each $f^k(W^u_{\mathrm{loc}}(p))$ is a $C^k$ disc of the dimension of $E^u$, and each contains the one before. The union is the *unstable manifold* of $p$, as in N4. It is a one-to-one image of $E^u$ by a smooth map with an injective derivative, but it can come back arbitrarily close to itself, so it need not be a closed subset or a graph.

## Fibre contractions

::: lemma lem:stm-fiber-contraction (Fibre contractions)
Let $X$ and $Y$ be complete metric spaces, let $T \colon X \to X$ be a contraction with the fixed point $x^*$, and let $S \colon X \times Y \to Y$ satisfy $d(S(x, y), S(x, y')) \le \kappa \, d(y, y')$ for all $x, y, y'$, with $\kappa < 1$. Let $y^*$ be the fixed point of $S(x^*, \cdot)$, and assume that $x \mapsto S(x, y^*)$ is continuous at $x^*$. Then every orbit of $\Phi(x, y) = (T(x), S(x, y))$ converges to $(x^*, y^*)$.
:::

::: proof
Let $(x_k, y_k) = \Phi^k(x_0, y_0)$, so $x_k \to x^*$, and let $e_k = d(y_k, y^*)$ and $\eta_k = d(S(x_k, y^*), S(x^*, y^*))$, which tends to $0$. By the triangle inequality
$$ e_{k+1} \le d\big( S(x_k, y_k), S(x_k, y^*) \big) + d\big( S(x_k, y^*), y^* \big) \le \kappa e_k + \eta_k . $$
So $e_k \le e_0 + \sup_j \eta_j / (1 - \kappa)$ is bounded, and with $e = \limsup e_k$ the inequality gives $e \le \kappa e$, so $e = 0$.
:::

The lemma does not ask $\Phi$ to be a contraction of $X \times Y$, which it need not be, since $S$ may depend on $x$ in a way that is only continuous.

## Proof of smoothness

::: proof (of @thm:stm-smooth for $k = 1$)
Take $\tilde f = A + \tilde F$ from the proof of @thm:stm-unstable-manifold. By the proof of @prop:hgr-cutoff, $\tilde F$ is $C^1$ with $\lVert D\tilde F(x) \rVert \le \delta$, and $D\tilde F$ vanishes outside a ball, so it is uniformly continuous. It suffices to show that $\sigma^*$ is $C^1$.

*Planes.* Let $L$ be the set of the linear maps $P \colon E^u \to E^s$ with $\lVert P \rVert \le 1$, and let $E$ be linear with $\lVert E \rVert \le \delta$. The proof of @lem:stm-graph-image uses the boundedness of $F$ only in its last sentence. Applied to the linear map $A + E$ in place of $f$, it shows that $A + E$ maps the graph of $P \in L$ onto the graph of a linear map, which we write $(A + E)_* P \in L$. The estimate in the proof of @prop:stm-global-graph, taken over the unit ball of $E^u$, gives $\lVert (A + E)_* P - (A + E)_* Q \rVert \le (\lambda + 2\delta) \lVert P - Q \rVert$.

*The fibre contraction.* Let $\Lambda$ be the space of the continuous maps from $E^u$ to $L$ with the uniform distance, a complete space. For $\sigma \in \Sigma$ and $P \in \Lambda$ let
$$ S(\sigma, P)(c) = D\tilde f(x)_* \, P(a) , \qquad a = g^{-1}(c) , \quad x = a + \sigma(a) , $$ {#eq:stm-plane-transform}
where $g$ is the map of @lem:stm-graph-image for $\sigma$. So $S$ moves the plane at the point $x$ of the graph of $\sigma$ to a plane at $f(x)$. It is a contraction in $P$ with the constant $\lambda + 2\delta$. It is continuous in $\sigma$: for $\sigma, \tau \in \Sigma$ the two maps $g$ differ by at most $\delta d(\sigma, \tau)$, so by @lem:stm-graph-image their inverses differ by at most $\mu^{-1} \delta d(\sigma, \tau)$, and $D\tilde F$ is uniformly continuous. By @lem:stm-fiber-contraction, the orbit of $(0, 0)$ under $\Phi(\sigma, P) = (\Gamma\sigma, S(\sigma, P))$ converges to $(\sigma^*, P^*)$.

*Derivatives.* Let $(\sigma_j, P_j) = \Phi^j(0, 0)$. We show by induction that $\sigma_j$ is $C^1$ with $D\sigma_j = P_j$, which holds for $j = 0$. Suppose it holds for $j$. The map $g(a) = \tilde f_u(a + \sigma_j(a))$ has the derivative $A_u + D\tilde F_u(x)(I + P_j(a))$, which is invertible because $\lVert A_u^{-1} D\tilde F_u(x)(I + P_j(a)) \rVert \le \lambda \delta < 1$. So $g^{-1}$ is $C^1$ by @thm:bder-inverse-function, and $\sigma_{j+1} = \tilde f_s \circ (I + \sigma_j) \circ g^{-1}$ is $C^1$. Its graph is $\tilde f(\text{graph } \sigma_j)$. The tangent plane of that graph at $\tilde f(x)$ is the image under $D\tilde f(x)$ of the tangent plane at $x$, which is the graph of $P_j(a)$. So $D\sigma_{j+1} = P_{j+1}$ by @eq:stm-plane-transform.

Thus $\sigma_j \to \sigma^*$ and $D\sigma_j \to P^*$ uniformly. A uniform limit of $C^1$ maps whose derivatives converge uniformly is $C^1$, with the limit of the derivatives as its derivative; this is @prop:nsp-derivative-limit, whose proof by the mean value inequality works in several variables. So $\sigma^*$ is $C^1$ with $D\sigma^* = P^*$. At $c = 0$ we have $x = 0$ and $D\tilde f(0) = A$, so $P^*(0) = A_* P^*(0) = A_s P^*(0) A_u^{-1}$. The map $P \mapsto A_s P A_u^{-1}$ has the constant $\lambda^2 < 1$, so its only fixed point is $0$, and $D\sigma^*(0) = 0$.
:::

For $k \ge 2$ one adds the derivatives of order up to $k$ as further fibres, each acted on by a contraction whose constant involves $\lambda^{k}$ and the lower derivatives. The details are in [@hirsch1977] and [@palis1982]; we use the result without proof. For the stable manifold apply all this to $f^{-1}$.

An unstable manifold of dimension one can be computed from @thm:stm-smooth. Near $p$ it is a curve tangent to the unstable eigenvector $v$, so a short segment from $p + s_0 v$ to $f(p + s_0 v)$ lies within $O(s_0^2)$ of it. The iterates of this *fundamental segment* cover the branch of $W^u(p)$ on the side of $v$, by @eq:stm-global-manifolds, and the error shrinks as it is pushed out, since the stable part of a difference contracts.

::: algorithm alg:stm-unstable (A branch of an unstable manifold)
1. input: a planar map $f$, a saddle $p$ with the unstable eigenvalue $\mu$ and the unit eigenvector $v$, a start $s_0$, a spacing $h$, a number $m$ of pieces; if $\mu < 0$ replace $f$ by $f \circ f$
2. $a \leftarrow p + s_0 v$, $b \leftarrow f(a)$, and let $z(t) = a + t(b - a)$ for $t \in [0, 1]$
3. for $k = 0, \dots, m - 1$: compute $f^k(z(0))$ and $f^k(z(1))$; bisect each parameter interval $[t_0, t_1]$ while $|f^k(z(t_0)) - f^k(z(t_1))| > h$; append the points $f^k(z(t))$ in the order of $t$
4. return the polyline, which runs from $a$ along the branch of $W^u(p)$ through $a$
:::

```go file=examples/N10/manifold/manifold.go region=unstable
a := Vec{p[0] + s0*v[0], p[1] + s0*v[1]}
b := g(a)
seg := func(t float64) Vec { return Vec{a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1])} }
iter := func(z Vec, k int) Vec {
    for i := 0; i < k; i++ {
        z = g(z)
    }
    return z
}
curve := []Vec{a}
for k := 0; k < pieces; k++ {
    // stack of parameter intervals, processed left to right
    type item struct {
        t0, t1 float64
        z0, z1 Vec
        depth  int
    }
    z0, z1 := iter(seg(0), k), iter(seg(1), k)
    stack := []item{{0, 1, z0, z1, 0}}
    for len(stack) > 0 {
        it := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if Dist(it.z0, it.z1) > h && it.depth < maxDepth {
            tm := (it.t0 + it.t1) / 2
            zm := iter(seg(tm), k)
            stack = append(stack, item{tm, it.t1, zm, it.z1, it.depth + 1},
                item{it.t0, tm, it.z0, zm, it.depth + 1})
            continue
        }
        curve = append(curve, it.z1)
    }
}
return curve, nil
```

The pieces join exactly, since the last point $f^k(b)$ of one piece is the first point $f^{k+1}(a)$ of the next. Each new point costs $k$ evaluations of $f$, so the cost of the $k$-th piece grows with $k$ and with its length. The package checks the method on the inverse of the map of @prop:stm-parabola, whose unstable manifold $y = x^2$ it finds to within $10^{-6}$. It also checks it on the Hénon map, where the images of sampled points lie within $3 \cdot 10^{-3}$ of the curve. @fig:stm-opening was drawn in this way.

::: check chk:stm-smoothness
1. For $E = 0$, show that $A_* P = A_s P A_u^{-1}$, and find the iterates $(A_*)^j P$.
2. Why does @alg:stm-unstable use $f \circ f$ when $\mu < 0$?
3. The parabola $y = x^2$ is the stable manifold of @eq:stm-parabola-map. Check directly that it is tangent to $E^s$ at $0$, and give the global unstable manifold.
:::
