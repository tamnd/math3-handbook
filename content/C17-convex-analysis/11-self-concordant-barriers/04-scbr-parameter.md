---
title: The parameter of a barrier
---

For $-\log x$ we found $\phi'(x)^2 = \phi''(x)$: in its own ruler the slope has the size $1$. For $\phi(x) = -\log x + x^2$ on $(0, \infty)$ the slope $2x - 1/x$ grows like $2x$, but $\sqrt{\phi''} = \sqrt{2 + 1/x^2}$ stays near $\sqrt2$. Far from the wall this function is steep in its own ruler. Why does that matter, and how do we measure it?

::: definition def:scbr-barrier (Self-concordant barrier) {lean="none: Mathlib has no self-concordant barriers"}
Let $\nu \ge 0$. A **self-concordant barrier** with parameter $\nu$, or a $\nu$-barrier, on $Q$ is a closed self-concordant function $\phi$ on $Q$ with
$$ \langle \phi'(x), h \rangle^2 \le \nu \lVert h \rVert_x^2 \qquad \text{for all } x \in Q , \ h \in \mathbb{R}^n . $$ {#eq:scbr-barrier}
The least such $\nu$ is the **barrier parameter** of $\phi$.
:::

Along a line, @eq:scbr-barrier reads $\psi'^2 \le \nu \psi''$. If $\phi$ is nondegenerate, it says $\lambda(x)^2 \le \nu$ for all $x$. The function $-\log x$ is a $1$-barrier on $(0, \infty)$. The function $-\log x + x^2$ is not a barrier, since $\psi'^2/\psi''$ is unbounded. In Chapter 12 the parameter fixes how far one Newton step can move along the [[central-path|central path]], so a small $\nu$ means few steps.

::: proposition prop:scbr-barrier-rules (Rules for barriers) {lean="none: Mathlib has no self-concordant barriers"}
1. If $\phi_i$ is a $\nu_i$-barrier on $Q_i$ for $i = 1, 2$, and $Q_1 \cap Q_2 \ne \emptyset$, then $\phi_1 + \phi_2$ is a $(\nu_1 + \nu_2)$-barrier on $Q_1 \cap Q_2$.
2. If $\phi$ is a $\nu$-barrier on $Q \subseteq \mathbb{R}^n$, and $A(u) = B u + d$ is an affine map from $\mathbb{R}^m$ to $\mathbb{R}^n$ with $A(\mathbb{R}^m) \cap Q \ne \emptyset$, then $\phi \circ A$ is a $\nu$-barrier on $A^{-1}(Q)$.
3. If $\phi_i$ is a $\nu_i$-barrier on $Q_i \subseteq \mathbb{R}^{n_i}$, then $\phi_1(u) + \phi_2(v)$ is a $(\nu_1 + \nu_2)$-barrier on $Q_1 \times Q_2$.
4. If $\phi$ is a $\nu$-barrier and $a \ge 1$, then $a \phi$ is an $a\nu$-barrier.
:::

::: proof
Part 1. The sum is self-concordant by @prop:ipm-self-concordant-calculus. Let $x_k \to \bar x \in \partial (Q_1 \cap Q_2)$. Then $\bar x$ lies in both closures but not in both open sets, say $\bar x \in \partial Q_1$. So $\phi_1(x_k) \to \infty$. A convex function is bounded below on bounded sets, since $\phi_2(y) \ge \phi_2(x_0) + \langle \phi_2'(x_0), y - x_0 \rangle$. So $\phi_1 + \phi_2 \to \infty$, and the sum is closed. With $a_i = \lVert h \rVert_{x, i}$, the local norm of $\phi_i$, Cauchy-Schwarz gives
$$ \lvert \langle \phi_1'(x) + \phi_2'(x), h \rangle \rvert \le \sqrt{\nu_1} \, a_1 + \sqrt{\nu_2} \, a_2 \le \sqrt{\nu_1 + \nu_2} \, \sqrt{a_1^2 + a_2^2} , $$
and $a_1^2 + a_2^2$ is the square of the local norm of the sum.

Part 2. Self-concordance is part 3 of @prop:ipm-self-concordant-calculus. A line in $\mathbb{R}^m$ goes to a line or a point in $\mathbb{R}^n$, so @eq:scbr-barrier carries over. The set $A^{-1}(Q)$ is open, convex and nonempty. If $u_k \to \bar u \in \partial A^{-1}(Q)$, then $A u_k \to A \bar u$, which lies in the closure of $Q$ but not in $Q$. So $\phi(A u_k) \to \infty$.

Part 3 follows from parts 1 and 2 with the projections $(u, v) \mapsto u$ and $(u, v) \mapsto v$. Part 4: $a\phi$ is self-concordant by @prop:ipm-self-concordant-calculus, and $\langle a\phi', h \rangle^2 \le a^2 \nu \lVert h \rVert_x^2 = a\nu \cdot a \lVert h \rVert_x^2$.
:::

So $-\sum_{i=1}^m \log (b_i - \langle a_i, x \rangle)$ is an $m$-barrier on $\{ x : \langle a_i, x \rangle < b_i \text{ for all } i \}$ when this set is nonempty. The parameter counts the rows, not the dimension.

## What the parameter controls

If $\nu = 0$, then @eq:scbr-barrier gives $\phi' = 0$, so a $0$-barrier is constant. A constant is closed only on $Q = \mathbb{R}^n$. So $\nu > 0$ for each $\nu$-barrier on $Q \ne \mathbb{R}^n$.

::: proposition prop:scbr-semiboundedness (Semiboundedness) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a $\nu$-barrier on $Q$ with $\nu > 0$, and let $x \in Q$. Then $\langle \phi'(x), y - x \rangle < \nu$ for each $y \in Q$, and $\langle \phi'(x), y - x \rangle \le \nu$ for each $y$ in the closure of $Q$.
:::

::: proof
Let $y \in Q$ and $g(t) = \langle \phi'(x + t(y - x)), y - x \rangle$ for $t \in [0, 1]$. Then $g'(t) = \lVert y - x \rVert_{x + t(y - x)}^2 \ge g(t)^2/\nu$ by @eq:scbr-barrier. If $g(0) \le 0$, we are done. Otherwise $g$ is increasing and positive on $[0, 1]$, and $(-1/g)' = g'/g^2 \ge 1/\nu$. So $1/g(0) - 1/g(1) \ge 1/\nu$, and $1/g(0) > 1/\nu$. For $y$ in the closure, the points $x + s(y - x)$ with $s < 1$ lie in $Q$, since $Q$ is open and convex. Let $s \to 1$.
:::

::: theorem thm:scbr-centre (Analytic centre) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a $\nu$-barrier on a bounded set $Q$. Then $\phi$ is nondegenerate, and it has a unique minimizer $x_\phi$. Moreover
$$ W(x_\phi) \subseteq Q \subseteq W(x_\phi, \nu + 2\sqrt\nu) . $$
:::

The point $x_\phi$ is the **analytic centre** of $Q$ for $\phi$. It depends on $\phi$ and not only on $Q$ (@ex:scbr-two-squares).

::: proof
If $\phi''(x) h = 0$ with $h \ne 0$, then $\psi(0) = 0$ in the proof of @thm:scbr-dikin, and its step 2 puts the whole line $x + \mathbb{R} h$ into $Q$. This is impossible for bounded $Q$. Fix $x_0 \in Q$. The set $\{ y : \phi(y) \le \phi(x_0) \}$ is closed in $\mathbb{R}^n$, as in the proof of @prop:scbr-minimum, and bounded, so $\phi$ has a minimum on it. The minimizer is unique by strict convexity, and $W(x_\phi) \subseteq Q$ by @thm:scbr-dikin.

For the outer bound, first note that $\nu > 0$, since $Q \ne \mathbb{R}^n$. Let $y \in Q$, $h = y - x_\phi$ and $r = \lVert h \rVert_{x_\phi} > 0$. For $t \in [0, 1]$ put $z = x_\phi + th$ and $g(t) = \langle \phi'(z), h \rangle$. Since $\phi'(x_\phi) = 0$, part 3 of @thm:scbr-dikin for the pair $x_\phi$, $z$ gives $t g(t) \ge t^2 r^2/(1 + tr)$. Semiboundedness at $z$ toward $y$ gives $(1 - t) g(t) < \nu$. So
$$ (1 - t) \frac{t r^2}{1 + tr} < \nu \qquad \text{for } 0 \le t \le 1 . $$
If $r \le \sqrt\nu$, the claim holds. Otherwise put $t = \sqrt\nu / r < 1$. The inequality becomes $(r - \sqrt\nu) \sqrt\nu < \nu (1 + \sqrt\nu)$, that is, $r < \nu + 2\sqrt\nu$.
:::

The outer ellipse is often far from tight. For the polygon of the volume, $\nu = 5$ and $\nu + 2\sqrt\nu \approx 9.47$ (@fig:scbr-centre), but each vertex has the local distance at most $3.15$ from the centre, by the test `TestVolumeCentre` of the program. But for the cube $(0, 1)^n$ with the logarithmic barrier, the vertices have the local distance $\sqrt{2n}$ from the centre (@exr:scbr-symmetric), and the parameter is $n$ (@exr:scbr-box). So the radius must grow with $\nu$.

::: figure fig:scbr-centre {fig=c17-scbr-centre width=0.65}
The polygon of @ex:scbr-volume-centre with its analytic centre, the ellipse $W(x_\phi)$ inside, and the ellipse $W(x_\phi, \nu + 2\sqrt\nu)$ with $\nu = 5$ outside. The real polygon lies within the local distance $3.15$ of the centre.
:::

The *Minkowski function* of $Q$ at $x \in Q$ is $\pi_x(y) = \inf \{ t > 0 : x + (y - x)/t \in Q \}$, the [[minkowski-functional|Minkowski functional]] of $Q - x$ at $y - x$. For $y \in Q$ it lies in $[0, 1)$. It is the fraction of the ray from $x$ through $y$ that $y$ has covered on its way to the boundary. The next bound says that a barrier grows at most like $\nu \log$ of the inverse distance to the boundary.

::: proposition prop:scbr-minkowski (Growth near the boundary) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a $\nu$-barrier on $Q$ and $x, y \in Q$. Then $\phi(y) \le \phi(x) + \nu \log \frac{1}{1 - \pi_x(y)}$.
:::

::: proof
If $\nu = 0$, then $\phi$ is constant, and the claim holds. Let $\nu > 0$ and $\pi = \pi_x(y)$. If $x + (y - x)/t \in Q$ and $t' > t$, then $x + (y - x)/t'$ lies on the segment from $x$ to that point, so it is in $Q$ too. Let $y_s = x + s(y - x)$ and $f(s) = \phi(y_s)$ for $s \in [0, 1]$. Then $f'(s) = \langle \phi'(y_s), y - x \rangle$. If $\pi > 0$, the point $p = x + (y - x)/\pi$ lies in the closure of $Q$. Semiboundedness at $y_s$ toward $p$, with $p - y_s = (1/\pi - s)(y - x)$, gives $f'(s) \le \nu \pi/(1 - s\pi)$. Integration over $[0, 1]$ gives $f(1) - f(0) \le -\nu \log (1 - \pi)$. If $\pi = 0$, the same argument with $x + T(y - x)$ in place of $p$ gives $f'(s) \le \nu/(T - s)$ for all $T > 1$, so $f' \le 0$ and $f(1) \le f(0)$.
:::

::: example ex:scbr-halflog (A barrier-like function that is not self-concordant)
Let $\phi(x) = \frac12 (-\log x - \log(1 - x))$ on $(0, 1)$. It is convex, it tends to $\infty$ at both ends, and its minimizer is $\frac12$. But
$$ \phi'' = \frac12 \Big( \frac{1}{x^2} + \frac{1}{(1 - x)^2} \Big) , \qquad \phi''' = \frac{1}{(1 - x)^3} - \frac{1}{x^3} . $$
As $x \to 0$ the ratio $\lvert \phi''' \rvert / \phi''^{3/2}$ tends to $x^{-3} / (2x^2)^{-3/2} = 2\sqrt2 > 2$. So $\phi$ is not self-concordant. The factor $\frac12 < 1$ is the cause: part 4 of @prop:scbr-barrier-rules needs $a \ge 1$. The program confirms the value $2.83$ at $x = 0.001$ (`TestHalfLog`), and $2.0000$ for all barriers of this chapter on $20\,000$ random lines (`TestRatios`).
:::

```go file=examples/C17/barriers/barriers.go region=ratios
third = math.Abs(j.D3) / math.Pow(j.D2, 1.5) // |φ'''| / (φ'')^{3/2}, at most 2
param = j.D1 * j.D1 / j.D2                   // (φ')² / φ'', at most ν
```

The program computes $\psi$, $\psi'$, $\psi''$ and $\psi'''$ exactly with jets. A jet carries a value and three derivatives, and each operation applies the product rule and the chain rule.

::: example ex:scbr-two-squares (Two descriptions of one square)
The open square $(0, 1)^2$ has the $4$-barrier $-\log x_1 - \log(1 - x_1) - \log x_2 - \log(1 - x_2)$, with the centre $(\frac12, \frac12)$ by symmetry. Add the row $x_1 + x_2 < 3$, which holds on the whole square. The $5$-barrier $\phi + (-\log(3 - x_1 - x_2))$ is symmetric under $x_1 \leftrightarrow x_2$, so its centre is $(s, s)$, where
$$ -\frac1s + \frac{1}{1 - s} + \frac{1}{3 - 2s} = 0 , \qquad \text{that is,} \quad 5s^2 - 9s + 3 = 0 . $$
So $s = (9 - \sqrt{21})/10 \approx 0.4417$. The set is the same, but the centre moved away from the new line, toward the corner $(0, 0)$. The analytic centre is a property of the description, not of the set.
:::

::: check chk:scbr-parameter
1. What is the parameter of $-\log x_1 - \log x_2 - \log(1 - x_1 - x_2)$ on the triangle by @prop:scbr-barrier-rules?
2. For $\phi = -\log x$ and $x = 1$, check semiboundedness for $y = 5$. What happens for $y$ in the closure $[0, \infty)$?
3. Why does the root $s = (9 + \sqrt{21})/10$ in @ex:scbr-two-squares not give the centre?
:::
