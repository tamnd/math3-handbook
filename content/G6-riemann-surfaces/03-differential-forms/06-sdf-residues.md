---
title: Residues
---

The coefficient of $1/z$ in a Laurent series of a function depends on the chart. For a differential it does not, and this coefficient is the residue. On a compact surface the residues of a meromorphic differential add up to $0$. This is Stokes's theorem on the surface minus small discs, and it restricts where a meromorphic function can have poles.

## The residue at a point

::: definition def:sdf-residue (Residue of a differential)
Let $p \in X$, and let $\omega$ be a holomorphic differential on $U \setminus \{ p \}$ for a neighbourhood $U$ of $p$. Let $z$ be a chart centred at $p$ and $\omega = f(z) \, dz$ with the Laurent series $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ on $0 < |z| < r$. The **residue of a meromorphic differential** $\omega$ at $p$, or of any $\omega$ as here, is
$$ \operatorname{Res}_p \omega = c_{-1} . $$ {#eq:sdf-residue}
:::

::: proposition prop:sdf-residue-chart (The residue does not depend on the chart)
For each small $\rho > 0$, $\operatorname{Res}_p \omega = \frac{1}{2 \pi i} \int_{|z| = \rho} \omega$, where the circle runs counterclockwise. The number $\operatorname{Res}_p \omega$ is the same for each chart centred at $p$.
:::

::: proof
The formula is @eq:res-residue-integral in the chart $z$. Let $w$ be another chart centred at $p$, and let $c'_{-1}$ be the coefficient of $\omega$ in $w$. For small $\rho$ the circle $|z| = \rho$ is a closed path in a punctured disc $0 < |w| < r'$. Its winding number in the $w$-plane about $0$ is the number of zeros of $w(z)$ in $|z| < \rho$ (@thm:argp-argument-principle), and this is $1$. So by @thm:res-residue-theorem in the chart $w$ the integral of $\omega$ along it is $2 \pi i \, c'_{-1}$. Hence $c'_{-1} = c_{-1}$.
:::

The function $1/z$ on $\mathbb{C}$ shows why a function has no residue on a surface. In the chart $w = 2z$ it is $2/w$, with another coefficient. For the differential the factor in $dz = \frac{1}{2} dw$ corrects this, and $dz/z = dw/w$.

By @prop:sdf-residue-chart the residue of $dF$ is $0$ if $F$ is holomorphic on $U \setminus \{ p \}$, since the integral of $dF$ round a loop is $0$. For a meromorphic function $f \neq 0$ the formula after @eq:sdf-order-df gives
$$ \operatorname{Res}_p \frac{df}{f} = \operatorname{ord}_p f . $$ {#eq:sdf-residue-log}

## The residue theorem

::: theorem thm:sdf-residue-theorem (Residue theorem on a compact surface)
Let $X$ be a compact Riemann surface, $S \subset X$ a finite set, and $\omega$ a holomorphic differential on $X \setminus S$. Then
$$ \sum_{p \in S} \operatorname{Res}_p \omega = 0 . $$ {#eq:sdf-residue-theorem}
In particular, the residues of a meromorphic differential on $X$ add up to $0$.
:::

::: proof
For each $p \in S$ take a chart $z_p$ centred at $p$, and a closed disc $D_p = \{ |z_p| \leq \rho \}$, so small that the discs are disjoint. Let $M$ be $X$ without the interiors of the discs. It is compact with smooth boundary, and $\omega$ is closed on it by @thm:sdf-closed. In the boundary orientation $M$ lies on the left of $\partial M$, so $\partial M$ runs along each circle $|z_p| = \rho$ clockwise (@fig:sdf-residues). By @eq:sdf-stokes and @prop:sdf-residue-chart,
$$ 0 = \int_M d\omega = \int_{\partial M} \omega = - \sum_{p \in S} \int_{|z_p| = \rho} \omega = - 2 \pi i \sum_{p \in S} \operatorname{Res}_p \omega . $$
A meromorphic differential on the compact surface $X$ has finitely many poles, so the first part applies to it.
:::

::: figure fig:sdf-residues {fig=g6-sdf-residues width=0.75}
The proof of the residue theorem on a surface of genus $2$. Discs round the three poles $p_1, p_2, p_3$ are removed. The shaded rest $M$ has the three circles as its boundary, and the boundary orientation, with $M$ on the left, runs clockwise round each pole.
:::

This is the **residue theorem on a compact Riemann surface**. If $D \subseteq X$ is any compact region with smooth boundary, and $\omega$ is holomorphic on a neighbourhood of $D$ except at finitely many interior points of $D$, the same proof gives
$$ \int_{\partial D} \omega = 2 \pi i \sum_{p \in D} \operatorname{Res}_p \omega . $$ {#eq:sdf-residue-region}

## Three cases

*The sphere.* Let $f$ be holomorphic on $\mathbb{C}$ except at finitely many points, and $\omega = f(z) \, dz$. At $\infty$, with $w = 1/z$, $\omega = - f(1/w) \, dw/w^2$. If $f(z) = \sum c_n z^n$ for large $|z|$, then $\operatorname{Res}_\infty \omega = - c_{-1}$, the number $\operatorname{Res}(f, \infty)$ of N5. So @eq:sdf-residue-theorem on $\mathbb{P}^1$ is @thm:res-sphere-sum again. The definition of the residue at $\infty$, with its sign, is no longer a special rule: it is the residue of the differential $f \, dz$ in the chart at $\infty$.

*The torus.* A meromorphic function on $\mathbb{C}/\Lambda$ is an elliptic function $f$, and $\operatorname{Res}_{[a]} (f \, dz) = \operatorname{Res}(f, a)$. This gives @thm:ell-residue-sum.

::: proposition prop:sdf-elliptic-residue (No single simple pole)
Let $f$ be a meromorphic function on $\mathbb{C}/\Lambda$. The residues of $f \, dz$ add up to $0$. So $f$ cannot have exactly one pole and that pole simple.
:::

::: proof
The first statement is @thm:sdf-residue-theorem. At a simple pole the residue of $f \, dz$ is not $0$, since $dz$ has no zero. So one simple pole and no other would give a sum that is not $0$.
:::

*Logarithmic differentials.* Let $f$ be a nonzero meromorphic function on a compact surface $X$. By @eq:sdf-residue-log the residue theorem for $df/f$ says $\sum_p \operatorname{ord}_p f = 0$. This is a second proof that $f$ has as many zeros as poles.

## A constraint on poles

Let $X$ be compact, $f$ a meromorphic function and $\omega$ a holomorphic differential on $X$. Then $f \omega$ is a meromorphic differential, and
$$ \sum_{p \in X} \operatorname{Res}_p (f \omega) = 0 \quad \text{for each } \omega \in \Omega(X) . $$ {#eq:sdf-pole-constraint}
Each $\omega$ gives one linear equation on the principal parts of $f$ at its poles. On $\mathbb{P}^1$ there is no equation, since $\Omega(\mathbb{P}^1) = 0$, and by partial fractions each choice of principal parts at finitely many points occurs (@prop:rsurf-sphere-functions).

::: example ex:sdf-two-poles (Two simple poles on $y^2 = x^5 - 1$)
Let $f$ be a meromorphic function on $X$, the surface $y^2 = x^5 - 1$, with exactly two poles, both simple, at $p_1 = (x_1, y_1)$ and $p_2 = (x_2, y_2)$ with $y_1, y_2 \neq 0$. Near $p_j$ the function $x - x_j$ is a chart, and $f = a_j/(x - x_j) + \cdots$ with $a_j \neq 0$. The differentials $dx/y$ and $x \, dx/y$ give
$$ \frac{a_1}{y_1} + \frac{a_2}{y_2} = 0 , \qquad \frac{a_1 x_1}{y_1} + \frac{a_2 x_2}{y_2} = 0 . $$
So $(x_1 - x_2) \, a_1/y_1 = 0$ and $x_1 = x_2$. Since $p_1 \neq p_2$, $y_2 = - y_1$, and then $a_1 = a_2$. So the two poles must lie over one point of the $x$-plane. The function $1/(x - x_1)$ has such poles, with $a_1 = a_2 = 1$. For any other pair of points with $y \neq 0$ there is no such function.
:::

On a surface of genus $g \geq 1$ the constraint is not empty. Chapter 6 shows that it is the only one: principal parts at finitely many points of a compact surface come from a meromorphic function if and only if @eq:sdf-pole-constraint holds for all $\omega \in \Omega(X)$.

::: check chk:sdf-residues
1. Find the residues of $z^3 \, dz/(z^2 - 1)$ at all points of $\mathbb{P}^1$, and check their sum.
2. Can a meromorphic differential on a compact surface have exactly one pole, a simple one? Can it have exactly one pole, a double one?
3. Find all residues of $x^2 \, dx/y$ on $y^2 = x^5 - 1$.
:::
