---
title: The centre manifold
---

When the derivative at an equilibrium has eigenvalues on the imaginary axis, the linear part no longer decides what happens: $x' = -x^3$ and $x' = x^3$ have the same linear part $0$, and opposite behaviour. The stable and unstable manifolds still exist, but they miss the directions that matter. These directions form a third invariant manifold, on which the nonlinear terms decide, and the system can be reduced to it. Chapter 5 uses this reduction to study bifurcations.

## The theorem

Let $0$ be an equilibrium of $x' = f(x)$, after a translation, with $f$ of class $C^k$, $1 \le k < \infty$. Write $f(x) = Bx + g(x)$ with $B = Df(0)$, so that $g(0) = 0$ and $Dg(0) = 0$. Let $E^s$, $E^c$ and $E^u$ be the sums of the generalized eigenspaces of $B$ for the eigenvalues with negative, zero and positive real parts. They are invariant under $B$, and $\mathbb{R}^n = E^s \oplus E^c \oplus E^u$. The subspace $E^c$ is the *centre subspace*. Subscripts $c$ and $su$ denote the parts of vectors and of $B$ in $E^c$ and in $E^s \oplus E^u$.

::: definition def:stm-center-manifold (Centre manifold)
A **centre manifold** of $0$ is a $C^1$ manifold $M$ through $0$, tangent to $E^c$ at $0$, that is locally invariant. This means that there is a neighbourhood $U$ of $0$ such that a solution that starts on $M \cap U$ stays on $M$, forwards and backwards in time, as long as it stays in $U$.
:::

::: theorem thm:stm-center-manifold (Centre manifold theorem)
In this setting $0$ has a centre manifold of class $C^k$, which is the graph $\{ a + h(a) \}$ of a $C^k$ map $h$ from a neighbourhood of $0$ in $E^c$ to $E^s \oplus E^u$ with $h(0) = 0$ and $Dh(0) = 0$. If $E^u = 0$, the following reduction holds. If $0$ is stable, asymptotically stable or unstable for the reduced equation
$$ a' = B_c \, a + g_c\big( a + h(a) \big) $$ {#eq:stm-reduced}
on $E^c$, then $0$ is stable, asymptotically stable or unstable for $x' = f(x)$.
:::

We do not prove the theorem; see Kelley [@kelley1967] for the existence and Carr's book [@carr1981] for the reduction. The existence proof is the graph transform of @sec:stm-graph-transform, with the centre directions playing the role of the unstable ones, after a cut-off. The cut-off is where the uniqueness is lost, since different cut-offs can give different manifolds. The same theorem holds for maps, with the eigenvalues of modulus $1$ in place of those on the imaginary axis.

To find $h$, substitute $x = a + h(a)$ into the equation. Invariance says that the velocity along the graph is tangent to it:
$$ Dh(a) \, \big( B_c a + g_c(a + h(a)) \big) = B_{su} h(a) + g_{su}\big( a + h(a) \big) . $$ {#eq:stm-center-equation}
One solves it by power series.

::: example ex:stm-center-reduction (A reduction to the centre manifold)
Let $x' = xy$, $y' = -y - x^2$. The origin is an equilibrium with $B = \operatorname{diag}(0, -1)$, so $E^c$ is the $x$-axis and $E^s$ the $y$-axis. The system is unchanged by $x \mapsto -x$, so we try an even $h(x) = c_2 x^2 + c_4 x^4 + O(x^6)$. Then @eq:stm-center-equation reads $h'(x) \, x h(x) = -h(x) - x^2$, that is
$$ (2c_2 x + 4c_4 x^3)(c_2 x^3 + c_4 x^5) = -(c_2 + 1) x^2 - c_4 x^4 + O(x^6) . $$
The coefficient of $x^2$ gives $c_2 = -1$, and that of $x^4$ gives $2c_2^2 = -c_4$, so $c_4 = -2$ and $h(x) = -x^2 - 2x^4 + O(x^6)$. The reduced equation is
$$ x' = x \, h(x) = -x^3 - 2x^5 + O(x^7) , $$
and $0$ is asymptotically stable for it. By @thm:stm-center-manifold the origin is asymptotically stable, although its linearization has the eigenvalue $0$. Nearby solutions first fall onto the centre manifold at the rate $e^{-t}$, and then creep along it to $0$ like $x \approx 1/\sqrt{2t}$ (@fig:stm-center).
:::

::: figure fig:stm-center {fig=n10-stm-center width=0.62}
Solutions of $x' = xy$, $y' = -y - x^2$ near the origin. They fall quickly onto the centre manifold $y = h(x) \approx -x^2 - 2x^4$ (accent) and then move slowly along it into the origin. Dots mark the solutions at the times $t = 0, 1, 2, 4, 8, 16, 32$.
:::

## Centre manifolds need not be unique

::: proposition prop:stm-center-nonunique (Many centre manifolds)
For the system $x' = x^2$, $y' = -y$ and every $c \in \mathbb{R}$, the curve
$$ M_c = \{ (x, c \, e^{1/x}) : x < 0 \} \cup \{ (x, 0) : x \ge 0 \} $$
is a $C^\infty$ centre manifold of the origin.
:::

::: proof
The eigenvalues at $0$ are $0$ and $-1$, with $E^c$ the $x$-axis. The function $k(x) = c e^{1/x}$ for $x < 0$ and $k(0) = 0$ is $C^\infty$ on $(-\infty, 0]$ with all derivatives $0$ at $0$, since each derivative of $e^{1/x}$ is a polynomial in $1/x$ times $e^{1/x}$, which tends to $0$ as $x \to 0^-$. So $M_c$ is the graph of a $C^\infty$ function on $\mathbb{R}$, tangent to the $x$-axis at $0$. On $x < 0$, along a solution, $\frac{d}{dt} \big( c e^{1/x} \big) = -\frac{x'}{x^2} c e^{1/x} = -c e^{1/x}$, which is $y'$ for $y = c e^{1/x}$, so the solutions starting on $M_c$ with $x < 0$ stay on it; their $x$ increases to $0$. The half-line $y = 0$, $x \ge 0$, is invariant too.
:::

All the manifolds $M_c$ agree for $x \ge 0$, where the solutions move away from $0$ along the centre direction. On the side $x < 0$, where they approach $0$ so slowly that the stable direction has time to pull every nearby solution in, there is one for each $c$. Non-uniqueness does no harm to the reduction: all centre manifolds carry the same reduced equation to every order in the power series, here $x' = x^2$. A centre manifold of a $C^\infty$ system need not be $C^\infty$ either; for each $k$ it is $C^k$ on a neighbourhood that may shrink as $k$ grows [@carr1981].

::: check chk:stm-center
1. Find the centre subspace of the equilibrium $0$ of $x' = -x + y^2$, $y' = y^3$, and the first term of a centre manifold.
2. In @prop:stm-center-nonunique, why is there no centre manifold other than $y = 0$ on the side $x > 0$?
3. Does @thm:stm-center-manifold decide the stability of $0$ for $x' = x^2$, $y' = -y$?
:::
