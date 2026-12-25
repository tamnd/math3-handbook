---
title: Solutions
---

## Check yourself

::: answer chk:rroc-examples
1. The excess is $l(n [0]) - n$, which is $1$ for $n = 0$ and $0$ for $n \geq 1$. Also $l(-n [0])$ is $1$ for $n = 0$ and $0$ for $n \geq 1$. This fits the theorem with $K = 0$.
2. Let $f \in L(Q_0 + Q_1)$ and $h = (x - x(Q_0))(x - x(Q_1))$. The factors have zeros of order $2$ at $Q_0$ and $Q_1$. So $f h$ has its only pole at $\infty$, of order at most $4$, and zeros at $Q_0$ and $Q_1$. By the table $fh = a + b x + c x^2$. This polynomial has the roots $x(Q_0)$ and $x(Q_1)$, so $f h = c h$ and $f = c$.
3. Both. There are $1 + 1 + 1 = 3$ constants, and only the constant functions remain, so the equations remove $2$.
:::

::: answer chk:rroc-inequality
1. By @eq:rroc-inequality-rank, $r = 4 - (l(n \infty) - n + 1)$. This gives $2, 3, 3, 4, 4$.
2. By @eq:rroc-inequality-rank, $r(D) = \deg D + 1 + g - l(D)$. So $r(0) = g$ and $r(p) = 1 + 1 + g - 1 = g + 1$.
3. $W(2 [0])$ is spanned by $dz/z^2$ and $dz/z^3$. The form $dz/z$ is excluded, since its residue at $0$ is $1$. The dimension is $2 = \deg D + g$.
:::

::: answer chk:rroc-laurent-tails
1. By @prop:divl-sphere-spaces and @thm:divl-dimension-bound, $l(D) = \deg D + 1$ for $\deg D \geq -1$. The first form with $g = 0$ gives $h^1(D) = l(D) - \deg D - 1 = 0$.
2. The pairing with $dz$ is $\operatorname{Res}_0 (dz/z) = 1 \neq 0$, so the class in $H^1(0)$ is not $0$. The family lies in $\mathcal{R}([0])$, so its class in $H^1([0])$ is $0$.
3. The map $H^1(D) \to H^1(E)$ is onto, so $h^1(E) = 0$. Now use @eq:rroc-invariant.
:::

::: answer chk:rroc-serre-duality
1. $l(-p) = 0$, so $h^1(-p) = -(-1 + 1 - g) = g$. By duality $l(K + p) = g$. So $\Omega(-p)$ has the dimension $g$ and equals $\Omega(X)$: no differential has exactly one simple pole and no other pole. This also follows from the residue theorem.
2. $\deg(K - D) = 0$, so $l(K - D)$ is $1$ if $K - D$ is principal and $0$ otherwise. The theorem gives $l(D) = g - 1 + l(K - D)$.
3. Here $K = 0$. By @prop:divl-torus-spaces $l(D) = 0$ and $l(-D) = 0$, since $D$ and $-D$ are not principal. The right side is $0 + 1 - 1 = 0$.
:::

::: answer chk:rroc-consequences
1. The degrees are $2g$ and $2g - 1$, both larger than $2g - 2$. So $l(K + p + q) = g + 1$ and $l(K + p) = l(K + q) = g$. So $\Omega(-p) = \Omega(-q) = \Omega(X)$, and $\Omega(-p - q)$ contains a differential that is not in $\Omega(X)$. It has a pole at $p$ or at $q$, and by the residue theorem at both.
2. For $d < 0$ it is $0$, and for $d \geq 3$ it is $d - 1$. For $d = 0$ the values $0$ and $1$ occur, for $d = 1$ too, and for $d = 2$ the values $1$ and $2$.
3. By the Riemann-Roch theorem $l(K - D) = l(D) - 3 + g \geq 1$. So Clifford's theorem applies and gives $l(D) \leq 2$. Hence $l(D) = 2$.
:::

::: answer chk:rroc-weierstrass
1. The numbers $0, 3, 4, 6, 7, 8, \dots$ are reached. The gaps are $1, 2, 5$, so $g = 3$, and the weight is $8 - 6 = 2$.
2. By @prop:rroc-gaps, $2g - 1$ is a gap if and only if some $\omega \in \Omega(X)$ has the order $2g - 2$ at $p$. As $\deg \omega = 2g - 2$, this says that $\operatorname{div} \omega = (2g - 2) p$.
3. $g = 3$, so there are $8$ points: $\infty$ and the seven points with $y = 0$. Each has the weight $3 \cdot 2/2 = 3$. The total is $24 = 3^3 - 3$.
:::

## Exercises

::: solution exr:rroc-sphere-spaces
Here $g = 0$ and $\deg K = -2$. For $\deg D \geq -1$ we have $\deg(K - D) \leq -1$, so $l(K - D) = 0$ and $l(D) = \deg D + 1 \geq 0$. For $\deg D \leq -1$, $l(D) = 0$. In both cases $l(D) = \max(0, \deg D + 1)$.
:::

::: solution exr:rroc-torus-terms
The differential $dz$ has no zeros and no poles, so $K = 0$ and $l(K) = 1$. By @eq:rroc-serre-dimension $h^1(D) = l(-D)$. So $h^1(0) = l(0) = 1$, $h^1([0]) = l(-[0]) = 0$ and $h^1(-[0]) = l([0]) = 1$.
:::

::: solution exr:rroc-sphere-gaps
The functions $(z - a)^{-k}$ with $0 \leq k \leq n$ lie in $L(n [a])$. They have different orders at $a$, so they are independent. Since $l(n [a]) = n + 1$, they form a basis. For each $n \geq 1$ the function $(z - a)^{-n}$ has a pole of order exactly $n$ at $a$ and no other pole. So $n$ is not a gap.
:::

::: solution exr:rroc-h1-sphere
1. With $K = -2 \infty$, $h^1(n \infty) = l((-2 - n) \infty) = \max(0, -1 - n)$. It is $0$ for $n \geq -1$, and $1, 2, 3, \dots$ for $n = -2, -3, -4, \dots$.
2. $\Omega(-3 [0])$ consists of the differentials whose only possible pole is $0$, of order at most $3$. With $w = 1/z$ we have $dz/z^m = -w^{m - 2} \, dw$, which is holomorphic at $\infty$ exactly for $m \geq 2$. So a basis is $dz/z^2$, $dz/z^3$, which agrees with $h^1(-3 [0]) = 2$. Let $r$ and $s$ have the germs $z$ and $z^2$ at $0$ and $0$ elsewhere. Then $\langle r, dz/z^2 \rangle = 1$, $\langle r, dz/z^3 \rangle = 0$, $\langle s, dz/z^2 \rangle = 0$ and $\langle s, dz/z^3 \rangle = 1$. So $r$ and $s$ represent the dual basis.
:::

::: solution exr:rroc-base-points
1. If $\deg D > 2g - 2$, then $\deg(K - D) < 0$, so $l(K - D) = 0$.
2. By part 1, $l(D) = g \geq 1$. The point $p$ is a base point if and only if $l(D - p) = g$. Since $\deg(D - p) = 2g - 2$, the theorem gives $l(D - p) = g - 1 + l(K - D + p)$, where $K - D + p$ has degree $0$. So $l(D - p) = g$ if and only if $K - D + p$ is principal, that is, $D \sim K + p$.
3. The divisor $K + p$ has the degree $2g - 1$ and the base point $p$.
:::

::: solution exr:rroc-genus-one-degree-two
1. By @prop:rroc-large-degree $l(p + q) = 2$, so $L(p + q)$ contains a nonconstant function $f$. Its poles are bounded by $p + q$. If it had only one pole, of order $1$, then $g = 0$ by @cor:brc-simple-pole. So the divisor of the poles is $p + q$, and $f$ has degree $2$.
2. By the Riemann-Hurwitz formula $0 = 2 \cdot (-2) + b$. Each ramification point has multiplicity $2$, so there are $b = 4$ of them. On a torus with $p = q = 0$ the function is $a \wp + c$ with $a \neq 0$, and they are the four points of order at most $2$.
:::

::: solution exr:rroc-degree-one
The functions $1, f, f^2, \dots, f^n$ lie in $L(np)$, and their orders at $p$ are different. So $l(np) \geq n + 1$. For $n > 2g - 2$, @prop:rroc-large-degree gives $l(np) = n + 1 - g$. So $g \leq 0$, and $g = 0$. The proof of @prop:rroc-large-degree does not use @cor:brc-simple-pole for part 1.
:::

::: solution exr:rroc-gaps-seven
1. The pole orders of $x$ and $y$ are $2$ and $7$. By @prop:divl-hyperelliptic-basis the pole orders are $0, 2, 4, 6, 7, 8, \dots$, so the gaps are $1, 3, 5$. The weight is $9 - 6 = 3$.
2. The differential $dx/y$ has the divisor $4 \infty$, because $dx$ has the order $-3$ and $y$ the order $-7$ at $\infty$. So $x^2 \, dx/y$, $x \, dx/y$ and $dx/y$ have the orders $0$, $2$ and $4$ at $\infty$.
3. The point $(1, 0)$ is a ramification point of $x$, so its gaps are $1, 3, 5$. The point $(0, i)$ is not, so it is not a Weierstrass point, and its gaps are $1, 2, 3$.
:::

::: solution exr:rroc-genus-two-pairs
1. For $D = p + q$ the theorem gives $l(D) = 1 + l(K - D)$, with $\deg(K - D) = 0$. So $l(D) = 2$ if $K - D$ is principal, that is, if $D$ is a canonical divisor, and $l(D) = 1$ otherwise.
2. The effective canonical divisors are the elements of $|2 \infty|$. By @ex:divl-genus-two-map they are the fibres $P + \sigma(P)$ of $x$, with $\sigma(x, y) = (x, -y)$. So $q = \sigma(p)$, and $p = q$ occurs exactly at $\infty$ and at the five points with $y = 0$.
:::

::: solution exr:rroc-torus-principal-parts
1. The space $\Omega(\mathbb{C}/\Lambda)$ is spanned by $dz$. By @cor:rroc-mittag-leffler the condition is $\sum_i \operatorname{Res}_{a_i}(c_i \, dz/(z - a_i)) = \sum_i c_i = 0$.
2. At $0$ we have $\wp' = -2 z^{-3} + O(z)$ and $\wp = z^{-2} + O(z^2)$, so the quotient is $-2/z + O(z)$. The principal part is $-2/z$. The denominator has its other zeros at $\pm a$. They are different, and simple, since the denominator has degree $2$. At $a$ the numerator is $2 \wp'(a) \neq 0$ and the denominator is $\wp'(a)(z - a) + \cdots$, so the principal part is $2/(z - a)$. At $-a$ the numerator is $\wp'(-a) + \wp'(a) = 0$, so there is no pole. The sum of the coefficients is $0$.
:::

::: solution exr:rroc-exact-sequence
1. The first map is the inclusion. The second sends $f$ to its class. The third sends the class of $r$ to its class in $H^1(D)$, which is well defined since $\mathcal{R}(D)$ goes to $0$. The last is the natural map. *At $L(E)$:* $f \in L(E)$ has the class $0$ exactly when $f \in \mathcal{R}(D) \cap \mathcal{M}(X) = L(D)$. *At $\mathcal{R}(E)/\mathcal{R}(D)$:* $r \in \mathcal{R}(E)$ goes to $0$ exactly when $r = s + f$ with $s \in \mathcal{R}(D)$ and $f \in \mathcal{M}(X)$. Then $f = r - s \in L(E)$, so $r$ and $f$ have the same class. Conversely the classes of $f \in L(E)$ go to $0$. *At $H^1(D)$:* the class of $r$ goes to $0$ in $H^1(E)$ exactly when $r = s + f$ with $s \in \mathcal{R}(E)$, that is, when it is the class of an element of $\mathcal{R}(E)$. *At $H^1(E)$:* each $r \in \mathcal{R}$ has a class in $H^1(D)$, so the map is onto.
2. The third space has the dimension $\deg E - \deg D$. If one of $h^1(D)$, $h^1(E)$ is finite, then all spaces are finite dimensional, and the alternating sum of the dimensions is $0$:
$$ l(D) - l(E) + (\deg E - \deg D) - h^1(D) + h^1(E) = 0 . $$
So $l - h^1 - \deg$ has the same value for $D$ and $E$. Start at $0$, where it is $1 - g$, go up to $\max(D, 0)$, and then down to $D$.
:::

::: solution exr:rroc-period-proof
1. Take $\sigma = \theta_2 \in \Omega(X) \subseteq W(D)$. Then $\tilde\sigma$ and $\theta_2$ differ by an exact form. Since $\beta$ is closed, $\int_X \tilde\sigma \wedge \beta = \int_X \theta_2 \wedge \beta$. Since $\theta_2 \wedge \theta_1 = 0$, this gives $0 = \int_X \theta_2 \wedge \bar\theta_2$. With $\theta_2 = h \, dz$ this form is $-2i |h|^2 \, dx \wedge dy$, so $\theta_2 = 0$.
2. Let $X_\varepsilon$ be $X$ without small discs $|z_i| < \varepsilon$, on which $\tilde\sigma = 0$. On $X_\varepsilon$, $\sigma \wedge \theta = 0$, since both have type $(1, 0)$. So $\tilde\sigma \wedge \theta = - \sum_i d(\chi_i G_i \theta)$. The circles run clockwise in $\partial X_\varepsilon$, so Stokes's theorem gives $\int_X \tilde\sigma \wedge \theta = + \sum_i \int_{|z_i| = \varepsilon} G_i \theta = 2 \pi i \sum_i \operatorname{Res}_{p_i}(G_i \theta)$, with counterclockwise circles.
3. The bilinear form $([\alpha], [\beta]) \mapsto \int_X \alpha \wedge \beta$ on $H^1(X; \mathbb{C})$ is nondegenerate: for a harmonic differential $\alpha \neq 0$ the form $\beta = \star \bar\alpha$ is closed and $\int_X \alpha \wedge \star \bar\alpha > 0$. So the codimension of the image of $W(D)$ is the dimension of the space of the classes $[\beta]$ with $\int_X \tilde\sigma \wedge \beta = 0$ for all $\sigma \in W(D)$. By @thm:hodg-dimension we may take $\beta = \theta_1 + \bar\theta_2$, and by part 1 $\beta = \theta$ is holomorphic. Let $D = \sum n_i p_i$. For $\sigma = \sigma_{i, m}$ with $1 \leq m \leq n_i$ the primitive is $G_i = - z_i^{-m}/m$ plus a holomorphic function near $p_i$, and it is holomorphic near the other points. So by part 2 the condition says that the coefficient of $z_i^{m - 1}$ in $\theta$ is $0$ for $1 \leq m \leq n_i$. For all $i$ and $m$ this says that $\theta \in \Omega(D)$. So $2g - r(D) = \dim \Omega(D) = l(K - D)$, and @eq:rroc-inequality-rank becomes the theorem.
:::

::: solution exr:rroc-genus-two-equation
1. The gaps at $p$ are $1$ and $3$ by @prop:rroc-genus-two. So there are functions $x$ and $y$ with poles of the orders $2$ and $5$ at $p$ and no others. By @prop:rroc-large-degree $l(10 p) = 9$. The ten functions $1, x, x^2, x^3, x^4, x^5, y, xy, x^2 y, y^2$ lie in $L(10p)$. Their pole orders are $0, 2, 4, 6, 8, 10, 5, 7, 9, 10$. So there is a nontrivial relation, and as only $x^5$ and $y^2$ have the same order, both occur in it. After division, $y^2 + q(x) \, y = k(x)$ with $\deg q \leq 2$ and $\deg k = 5$. Replace $y$ by $y + \frac{1}{2} q(x)$, which has again a pole of order $5$. Then $y^2 = h(x)$ with $h = k + \frac{1}{4} q^2$ of degree $5$.
2. Suppose that $h = (x - a)^2 k_1(x)$, and let $w = y/(x - a)$. Then $w^2 = k_1(x)$ with $\deg k_1 = 3$, so $w$ has its only pole at $p$, of order $3$. But $3$ is a gap.
3. Let $Y$ be the compact surface of $y^2 = h(x)$. The map $q \mapsto (x(q), y(q))$ is holomorphic from $X \setminus \{ p \}$ to the affine curve, since $x$ or $y$ is a chart at each point of this curve. For $q \to p$ we have $x(q) \to \infty$, so the map extends continuously with $p \mapsto \infty$, and the extension $\Phi \colon X \to Y$ is holomorphic by Riemann's theorem on removable singularities. The function $x$ on $X$ is $x_Y \circ \Phi$ with the function $x_Y$ on $Y$. Both have degree $2$, and degrees multiply. So $\Phi$ has degree $1$, and it is biholomorphic.
:::

::: solution exr:rroc-clifford-cases
1. If $l(D) = 0$, there is nothing to prove. If $l(D) > 0$ and $l(K - D) > 0$, use @prop:rroc-clifford. If $l(K - D) = 0$, then $l(D) = \deg D + 1 - g$. This is at most $\frac{1}{2} \deg D + 1$, since $\deg D \leq 2g$.
2. By @prop:rroc-hyperelliptic-weierstrass the numbers from $0$ to $2k \leq 2g - 2$ that are not gaps are $0, 2, \dots, 2k$. There are $k + 1$.
3. If $X$ is hyperelliptic, let $f$ be a holomorphic map of degree $2$ to $\mathbb{P}^1$ and $D$ the divisor of its poles. Then $1, f \in L(D)$, so $l(D) \geq 2$, and $l(D) = 2$ by part 1. Conversely let $\deg D = 2$ and $l(D) = 2$. For a nonzero $h \in L(D)$ the divisor $E = \operatorname{div} h + D$ is effective of degree $2$ and $l(E) = 2$. A nonconstant $f \in L(E)$ has at most two poles, counted with multiplicity. It does not have exactly one, since $g \neq 0$. So its degree is $2$.
4. On a hyperelliptic surface of genus $3$ there are Weierstrass points of weight $3$, with the gaps $1, 3, 5$. On a smooth plane quartic each point has the gaps $1, 2, m + 1$ by @eq:rroc-quartic-weight.
:::

::: solution exr:rroc-weil
1. If $\varphi_1$ and $\varphi_2$ are $0$ on $\mathcal{R}(D_1)$ and $\mathcal{R}(D_2)$, then both are $0$ on $\mathcal{R}(\min(D_1, D_2))$, and so is the sum. If $\varphi = 0$ on $\mathcal{R}(D)$ and $f \in L(A)$, then $f \varphi = 0$ on $\mathcal{R}(D - A)$, and $f \varphi = 0$ on $\mathcal{M}(X)$. So $\mathcal{W}$ is a vector space over $\mathcal{M}(X)$. It is not $0$: for $\deg D < \min(0, g - 1)$ the first form gives $h^1(D) = - \deg D - 1 + g > 0$. For two nonzero elements choose $D$ such that both are $0$ on $\mathcal{R}(D)$. By @lem:rroc-functionals they are dependent.
2. For $f \in L(D)$ the functional $f \varphi$ is $0$ on $\mathcal{R}(D - D) = \mathcal{R}(0)$, so it is a functional on $H^1(0)$. If $f \neq 0$, then $f \varphi \neq 0$, since every family is $f r$ for some $r$. So $f \mapsto f \varphi$ is injective, and $l(D) \leq h^1(0) = g$. By the first form $\deg D \leq l(D) - 1 + g \leq 2g - 1$.
3. We have $\mathcal{R}(D) + \mathcal{R}(E) = \mathcal{R}(\max(D, E))$, as one sees at each point. So with $D$ and $E$ also $\max(D, E)$ belongs to the set. By part 2 the degrees are bounded. Let $W$ be an element of largest degree. For every other element $E$, $\max(W, E) \geq W$ has no larger degree, so it is $W$, and $E \leq W$. Conversely $\varphi = 0$ on $\mathcal{R}(E)$ for each $E \leq W$. Now $f \varphi = 0$ on $\mathcal{R}(E)$ if and only if $\varphi = 0$ on $f \mathcal{R}(E) = \mathcal{R}(E - \operatorname{div} f)$, that is, $E - \operatorname{div} f \leq W$. So $\operatorname{div}(f \varphi) = \operatorname{div} f + W$.
4. The functionals on $H^1(D)$ are the elements of $\mathcal{W}$ that are $0$ on $\mathcal{R}(D)$. By part 1 they are the $f \varphi$ with $f \in \mathcal{M}(X)$, and by part 3 the condition is $f = 0$ or $\operatorname{div} f + W \geq D$. This says that $f \in L(W - D)$. So $h^1(D) = l(W - D)$. For $D = 0$ we get $l(W) = h^1(0) = g$. For $D = W$ we get $h^1(W) = l(0) = 1$, and the first form gives $g - 1 = \deg W + 1 - g$.
:::

::: solution exr:rroc-brill-noether
1. The differential $\sum_j c_j \omega_j$ lies in $\Omega(D)$ if and only if $\sum_j h_{ij}(p_i) c_j = 0$ for each $i$. So $l(K - D) = g - \operatorname{rank} B$, and the theorem gives $l(D) = d + 1 - g + g - \operatorname{rank} B$.
2. Since $K - D \sim D'$, $l(D) - l(D') = \deg D + 1 - g$. From $\deg D + \deg D' = 2g - 2$ we get $\frac{1}{2} (\deg D - \deg D') = \deg D - (g - 1)$.
3. Choose coordinates such that the points lie in $Z \neq 0$. A basis of $\Omega(C)$ is $dx/f_y$, $x \, dx/f_y$, $y \, dx/f_y$ by @prop:rroc-plane-differentials, and $dx/f_y$ has no zero there. So row $i$ of $B$ is a nonzero multiple of $(1, x(p_i), y(p_i))$. The rank is $2$ for points on a line and $3$ for three points that are not. The three values of $l(D)$ are $3 + 1 - 2 = 2$, $3 + 1 - 3 = 1$ and $4 + 1 - 2 = 3$.
:::

::: solution exr:rroc-compute
1. The program calls `Table(g, 4*g)`. The rows for $l(n \infty)$ are $1, 1, 2, 3, 4$ for $g = 1$, then $1, 1, 2, 2, 3, 4, 5, 6, 7$ for $g = 2$, then $1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10$ for $g = 3$, and $1, 1, 2, 2, 3, 3, 4, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13$ for $g = 4$. The test `TestTable` checks the theorem in each row.
2. A gap is an $n$ at which the row does not grow. These are $1, 3, \dots, 2g - 1$.
3. The number is $l(K - n \infty)$, the number of gaps larger than $n$. It is largest at $n = 0$, where it is $4$, and it is $0$ for the first time at $n = 7 = 2g - 1$.
:::

::: solution exr:rroc-lean-count
```lean
import Mathlib.Data.Finset.Prod

example : ((Finset.range 6 ×ˢ Finset.range 2).filter
    (fun p => 2 * p.1 + 5 * p.2 ≤ 10)).card = 9 := by
  decide
```

The six monomials $1, x, \dots, x^5$ and the three monomials $y, xy, x^2 y$ are counted.
:::
