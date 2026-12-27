---
title: Global facts
---

So far we looked at one point. Now let $A$ be an analytic set in an open set $\Omega \subseteq \mathbb{C}^n$. It is *irreducible* if it is not empty and not the union of two analytic sets in $\Omega$ that are both different from $A$.

::: example ex:aset-ball (Two components in a small ball, one in a large ball)
Let $A$ be the curve $w^2 = z^2 + z^3$ in $\mathbb{C}^2$. Its points are $z = t^2 - 1$, $w = t(t^2 - 1)$ with $t \in \mathbb{C}$. The parameters $t = 1$ and $t = -1$ give $0$, and all other points have one parameter $t = w/z$. Let $B_R$ be the ball $|z|^2 + |w|^2 < R^2$. The point with the parameter $t$ is in $B_R$ exactly if
$$ \varphi(t) = |t^2 - 1|^2 (1 + |t|^2) < R^2 . $$ {#eq:aset-ball}

*For $R \le 1$ the set $A \cap B_R$ is reducible.* On the imaginary axis $t = is$ we have $\varphi = (1 + s^2)^3 \ge 1$. So the axis cuts the set $\varphi < R^2$ into two open parts, one around $1$ and one around $-1$ (@fig:aset-components). Each part gives a piece of $A \cap B_R$. The two pieces meet only in $0$, and near $0$ they are the two branches of @ex:wprp-split.

*For $R > 1$ it is irreducible.* On the segment from $-1$ to $1$ we have $\varphi(t) = (1 - t^2)(1 - t^4) \le 1$. So $1$ and $-1$ are in one connected component of $\{\varphi < R^2\}$. There are no other components: $\varphi$ has a minimum on each component, since $\varphi \to \infty$ for $t \to \infty$. At this point $\partial \log \varphi/\partial t = 0$ or $\varphi = 0$. For $\varphi \ne 0$ the first equation is
$$ \frac{2t}{t^2 - 1} + \frac{\bar t}{1 + |t|^2} = 0 , \qquad \text{that is,} \qquad t \, (2 + 3|t|^2) = \bar t . $$
The absolute values give $t = 0$. But $0$ is in the component of $1$ and $-1$. Without the point $0$ the set $A \cap B_R$ is the image of the connected set $\{\varphi < R^2\} \setminus \{1, -1\}$. So it is a connected submanifold, and the next theorem shows that $A \cap B_R$ is irreducible.
:::

::: figure fig:aset-components {fig=n15-aset-components width=1.0 panels=2}
Left: the real points of the curve of @ex:aset-ball and the spheres with $R = 0.8$ (solid) and $R = 1.2$ (dashed). Right: the sets $\varphi < R^2$ in the $t$-plane for the same two radii. The smaller one has two parts and the larger one has one.
:::

The example shows the rule: the components are the closures of the connected parts of $\operatorname{Reg} A$.

::: theorem thm:aset-global-components (Irreducible components) {lean="none: rests on thm:aset-parametrization"}
Let $A$ be an analytic set in $\Omega$. Let $M_l$ for $l \in \Lambda$ be the connected components of $\operatorname{Reg} A$, and let $A_l$ be the closure of $M_l$ in $\Omega$.

1. Each $A_l$ is an irreducible analytic set in $\Omega$ of pure dimension $\dim M_l$. Each compact subset of $\Omega$ meets only finitely many $A_l$, and $A = \bigcup_l A_l$.
2. No $A_l$ is contained in the union of the others. Each irreducible analytic set $B \subseteq A$ in $\Omega$ is contained in some $A_l$.
:::

The $A_l$ are the *irreducible components* of $A$. No other family $\mathcal{F}$ of irreducible analytic sets has the union $A$, if none of its sets contains another and compact sets meet only finitely many of them. By part 2 each set of $\mathcal{F}$ is in some $A_l$. The end of the proof of part 2 also shows that each $A_l$ is in a set of $\mathcal{F}$. So the two families are the same.

::: proof
*The sets near one point.* Let $x \in A$, and let $A^1, \dots, A^s$ be the components of the germ $A_x$, with $U_0$, $P_i$ and $S_i$ as in the proof of @thm:aset-dimension. The set $S_i$ is a connected subset of $\operatorname{Reg} A$, so it is in $M_{l(i)}$ for exactly one index $l(i)$. Let $V = P_1 \cap \dots \cap P_s$. We show
$$ A_l \cap V = \bigcup_{i : \, l(i) = l} A^i \cap V \text{ for each } l \in \Lambda . $$ {#eq:aset-local-global}
The set $S_i$ is dense in $A^i \cap P_i$, and it is in $M_{l(i)}$. This gives the inclusion $\supseteq$. Conversely let $y \in M_l \cap V$. Choose $i$ with $y \in A^i$. Near $y$ the set $A$ is a connected submanifold $N \subseteq M_l$. It contains points of $S_i$, since $y$ is a limit of such points. So $M_l$ meets $M_{l(i)}$, and $l = l(i)$. Hence $M_l \cap V$ is in the right side of @eq:aset-local-global. This side is closed in $V$, so $A_l \cap V$ is in it too.

*Part 1.* By @eq:aset-local-global $A_l$ is analytic near $x$, at most $s$ of the sets $A_l$ meet $V$, and the pure dimension is $\dim M_l$ by @cor:aset-dimension. A point $x \in \Omega \setminus A$ has a neighborhood without points of $A$. A compact set is covered by finitely many such neighborhoods. The union is $A$, since $\operatorname{Reg} A$ is dense in $A$. Now let $A_l = B \cup C$ with analytic sets $B$ and $C$. Then $M_l$ is the union of the closed subsets $M_l \cap B$ and $M_l \cap C$, so one of them, say $M_l \cap B$, contains a non-empty open subset of $M_l$. By @lem:aset-identity $M_l \subseteq B$, so $A_l = B$.

*Part 2.* The union of any of the $A_l$ is closed, since compact sets meet only finitely many. The sets $M_l$ are open in $A$ and disjoint. So $M_l$ does not meet $A_{l'}$ for $l' \ne l$, and $A_l$ is not in the union of the others. Let $B \subseteq A$ be irreducible. We apply part 1 to $B$. If $\operatorname{Reg} B$ had two components, then $B$ would be the union of the closure of one component and of the union of the closures of all others. Both are analytic and different from $B$. So $\operatorname{Reg} B$ is connected. Near one of its points it is covered by finitely many closed sets $A_l$, so one of them contains a non-empty open subset of $\operatorname{Reg} B$. By @lem:aset-identity it contains $\operatorname{Reg} B$, and also its closure $B$.
:::

## Compact analytic sets

::: proposition prop:aset-maximum (Maximum principle on analytic sets) {lean="none: rests on thm:aset-parametrization"}
Let $A$ be an analytic set and $x \in A$. Let $f$ be holomorphic in a neighborhood of $x$ in $\mathbb{C}^n$, with $|f(y)| \le |f(x)|$ for all $y \in A$ near $x$. Then $f$ is constant on $A$ near $x$.
:::

::: proof
It is enough to show this for each component $A^i$ of the germ. If $A^i = \{x\}$, there is nothing to show. In all other cases we use @thm:aset-parametrization for it, with $x = 0$ and a small $P$. For $z' \in P'_\delta$ let $g(z')$ be the mean of the $k$ values of $f$ at the points of $A^i$ over $z'$. As in the proof of the theorem, $g$ extends to a holomorphic function on $P'$ by @thm:hart-riemann. For $z' \to 0$ all points over $z'$ go to $0$, so $g(0) = f(0)$. Also $|g| \le |f(0)|$. By @thm:hsev-maximum $g$ is the constant $f(0)$. So over each $z' \in P'_\delta$ the mean of $k$ numbers of absolute value at most $|f(0)|$ is $f(0)$. Then all of them are $f(0)$. Hence $f = f(0)$ on $A^i_\delta$, which is dense in $A^i \cap P$.
:::

::: proposition prop:aset-compact (Compact analytic sets are finite) {lean="none: rests on prop:aset-maximum"}
Let $A$ be an analytic set in an open set $\Omega \subseteq \mathbb{C}^n$. If $A$ is compact, then $A$ is finite.
:::

::: proof
Let $A_l$ be an irreducible component. It is compact, so $|z_j|$ has a maximum on $A_l$ at some point $x$. By @prop:aset-maximum the function $z_j$ is a constant $c$ on $A_l$ near $x$. The set $\{z_j = c\}$ is analytic and contains an open part of $M_l$. By @lem:aset-identity it contains $M_l$ and so $A_l$. This holds for $j = 1, \dots, n$. So $A_l$ is one point. The compact set $A$ meets only finitely many components, and it is their union.
:::

This is a difference to real geometry, where the sphere $x_1^2 + \dots + x_n^2 = 1$ is compact. For $n \ge 2$ the complex set with this equation is not bounded.

## Extension over analytic sets

@thm:hart-riemann is about the zeros of one function. Now we can say it for all analytic sets. If the set has dimension at most $n - 2$, no bound is needed.

::: theorem thm:aset-riemann (Two extension theorems) {lean="none: rests on thm:hart-riemann"}
Let $A$ be an analytic set in $\Omega \subseteq \mathbb{C}^n$, and let $f \in \mathcal{O}(\Omega \setminus A)$.

1. Let $\dim A \le n - 1$, and let each point of $A$ have a neighborhood $U$ such that $f$ is bounded on $U \setminus A$. Then $f$ has exactly one extension in $\mathcal{O}(\Omega)$.
2. If $\dim A \le n - 2$, then $f$ has exactly one extension in $\mathcal{O}(\Omega)$, without any bound.
:::

::: proof
The set $\Omega \setminus A$ is dense in $\Omega$ by @cor:aset-dimension. So there is at most one continuous extension, and extensions near the points of $A$ fit together. It is enough to extend $f$ to a neighborhood of a point $x \in A$, and we take $x = 0$.

1. There is $g \in \mathcal{I}(A_0)$ with $g \ne 0$. On a small polydisc $A$ is in $\{g = 0\}$, and @thm:hart-riemann gives the extension.

2. Let $d = \dim_0 A \le n - 2$. By @thm:wprp-noether, after a linear change of coordinates $\mathcal{I}(A_0)$ contains Weierstrass polynomials $W_{n - 1}$ in $z_{n - 1}$ and $W_n$ in $z_n$ with coefficients that depend on $z_1, \dots, z_d$ only. Choose $\rho > 0$ and then a small polydisc $Q'$ in the variables $z_1, \dots, z_d$ such that for $(z_1, \dots, z_d) \in Q'$ all zeros of the two polynomials have absolute values less than $\frac{\rho}{2}$. Let $Q$ be the polydisc of all $z$ with $(z_1, \dots, z_d) \in Q'$ and $|z_j| < \rho$ for $j > d$. For $\rho$ and $Q'$ small, $f$ is defined on $Q \setminus A$, and $W_{n - 1}$ and $W_n$ vanish on $A \cap Q$. Fix $r$ with $\frac{\rho}{2} < r < \rho$. For $z \in Q$ with $|z_n| < r$ put
$$ \tilde f(z) = \frac{1}{2\pi i} \int_{|\zeta| = r} \frac{f(z_1, \dots, z_{n - 1}, \zeta)}{\zeta - z_n} \, d\zeta . $$ {#eq:aset-extension}
The points with $|z_n| = r$ are not in $A$. So the integrand is holomorphic in $z$, and it is continuous in $z$ and $\zeta$ together. Hence $\tilde f$ is continuous, and by @prop:cif-integral-holomorphic it is holomorphic in each variable. By @thm:hsev-equivalent it is holomorphic. If $|z_{n - 1}| > \frac{\rho}{2}$, then no point $(z_1, \dots, z_{n - 1}, \zeta)$ with $|\zeta| < \rho$ is in $A$. For these $z$ Cauchy's formula gives $\tilde f(z) = f(z)$. Let $Q_r = \{z \in Q : |z_n| < r\}$. By @cor:hart-connected the set $Q_r \setminus \{W_n = 0\}$ is connected. It is dense in $Q_r \setminus A$, so $Q_r \setminus A$ is connected too. By @thm:hsev-identity $\tilde f = f$ on $Q_r \setminus A$.
:::

For $n = 2$ and $A = \{0\}$ part 2 is a special case of the theorem of Hartogs: a holomorphic function has no isolated singularities in $\mathbb{C}^2$. The bound on the dimension is sharp. The function $1/z$ on $\mathbb{C}^2$ has no extension over the line $z = 0$.

Chapter 10 needs these facts on complex manifolds. A complex manifold is a Hausdorff space with charts in open sets of $\mathbb{C}^n$ and biholomorphic changes of charts. Chapter 10 gives the exact definition. A subset of a complex manifold is *analytic* if its part in each chart is analytic. Regular points and the dimension are defined near a point, and they do not change under biholomorphic maps. So @thm:aset-global-components and @thm:aset-riemann hold on complex manifolds of dimension $n$ too, with the same proofs. But @prop:aset-compact does not. The space $\mathbb{P}^1$ is compact and infinite, and it is an analytic set in itself.

::: check chk:aset-global
1. Find the irreducible components of $\{z^3 = zw^2\}$ in $\mathbb{C}^2$ and in $\{(z, w) : z \ne 0\}$.
2. Let $K$ be the circle $|z| = 1$ in $\mathbb{C}$. Show in two ways that $K$ is not an analytic set.
:::
