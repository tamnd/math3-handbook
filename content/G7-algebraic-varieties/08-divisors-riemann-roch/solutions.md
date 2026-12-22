---
title: Solutions
---

## Check yourself

::: answer chk:cdiv-opening
1. For $k = \mathbb{C}$ there is a zero of order $1$ at each of the three roots of $t^3 = 1$ and a pole of order $5$ at $0$. The order at $\infty$ is $5 - 3 = 2$. In characteristic $3$ we have $t^3 - 1 = (t - 1)^3$. So the only zeros are $1$, of order $3$, and $\infty$, of order $2$.
2. The functions $c \, t(t - 1)/(t - 2)^2$ with $c \ne 0$. The order at $\infty$ is $2 - 2 = 0$.
3. The orders are $-4$ and $-5$. On the curve $x^3 - y^2 = x$, so the last order is $-2$. The two terms $x^3$ and $y^2$ have order $-6$ and cancel in part.
:::

::: answer chk:cdiv-curves
1. At $(0, 0)$ the orders of $y$ and $x$ are $1$ and $2$, so $y - x$ has order $1$. At $(1, 0)$ its value is $-1$, so the order is $0$. At $O$ the orders are $-3$ and $-2$, so the order is $-3$.
2. Near $p$ the map is $[x : y]$. Both coordinates are regular and $x(p) = 1$. The value is $[1 : 0] = \infty$, and $x/y$ has a pole of order $1$.
3. Here $m = 2$ and $\tilde h(u) = 1 + u^6$. So there are two points, with $u = 0$ and $c = 1$ or $c = -1$.
:::

::: answer chk:cdiv-degree
1. The poles of $x^2$ are $4 \, O$, so the degree is $4$. The only point over $0$ is $(0, 0)$, with the index $4$.
2. Let $x(p) = x(q) = a$. The zeros of $x - a$ are $p$ and $q$, where $p = q$ if $y(p) = 0$, and its pole is $2 \, O$. So $p + q - 2 \, O = \operatorname{div}(x - a)$.
3. Yes. The function $x$ on $y^2 = x^3 - x$ has the pole $2 \, O$, and this curve is not isomorphic to $\mathbb{P}^1$.
:::

::: answer chk:cdiv-spaces
1. The functions are $(t - 1)P(t)/t^2$ with a polynomial $P$. The order at $\infty$ is $2 - 1 - \deg P \ge -1$, so $\deg P \le 2$. A basis is $(t - 1)/t^2$, $(t - 1)/t$, $t - 1$.
2. The space $L(3 \, O)$ consists of the $a + bx + cy$. The value at $(0, 0)$ is $a$, so $L(3 \, O - (0, 0))$ has the basis $x, y$. In $a + bx + cy + ex^2$ the orders at $(0, 0)$ are $0, 2, 1, 4$. Order at least $2$ means $a = c = 0$, and a basis is $x, x^2$.
3. $l(O) = l(0) = 1$, so $O$ is a base point of $|O|$. In fact $|O| = \{ O \}$. For $|3 \, O|$ the functions $1, x, y$ have no common zero outside $O$, and $l(2 \, O) = l(3 \, O) - 1$. So there is no base point.
:::

::: answer chk:cdiv-riemann
1. $4 \le l(D) \le 6$. (Section 8.7 shows that it is $4$.)
2. $l(D) \ge \deg D + 1 - g \ge 1$. So there is a nonzero $f \in L(D)$, and $\operatorname{div} f + D$ is effective and equivalent to $D$.
3. No. The polynomials have only simple roots, so the genera are $3$ and $2$. The genus depends only on the function field over $k$.
:::

::: answer chk:cdiv-repartitions
1. The functions $t^2 + 3/t + c$ with $c \in k$. These are all, since the difference of two of them has no pole.
2. Yes: $x$. It has the pole $2 \, O$, and its leading term is $1/w^2$.
3. In the proof of @lem:cdiv-form-divisor we saw $\mathcal{R}(\max(D, E)) = \mathcal{R}(D) + \mathcal{R}(E)$. So $\omega$ is a nonzero element of $\Omega(\max(D, E))$, and the dimension of this space is $i(\max(D, E))$.
:::

::: answer chk:cdiv-riemann-roch
1. $l(D) = 2 + l(K - D)$, and $\deg(K - D) = 0$. So $l(K - D) = 1$ if $D \sim K$, and it is $0$ otherwise. Hence $l(D) = 3$ for canonical $D$, and $l(D) = 2$ for all others.
2. If $2p$ is canonical, then $l(2p) = g = 2$. If $l(2p) = 2$, then $2p$ is canonical by @lem:cdiv-canonical-test, since $\deg 2p = 2 = 2g - 2$.
3. If $\deg D > 0$, then $l(D) = \deg D$. If $\deg D < 0$, then $l(D) = 0$. For $\deg D = 0$ we have $l(D) = 1$ if $D \sim 0$, and $l(D) = 0$ otherwise.
:::

::: answer chk:cdiv-differentials
1. $dy = \frac{1}{2}(3x^2 - 1) \, dx/y$, and $\operatorname{div}(dx/y) = 0$. So $\operatorname{div}(dy) = \operatorname{div}(3x^2 - 1)$. This is the sum of the four points with $3x^2 = 1$, minus $4 \, O$. The four points are different, since $x^3 - x \ne 0$ there.
2. $\frac{1}{t^2 - 1} = \frac{1}{2}\bigl( \frac{1}{t - 1} - \frac{1}{t + 1} \bigr)$. The residues are $\frac{1}{2}$ at $1$ and $-\frac{1}{2}$ at $-1$. At $\infty$ and at all other points $\omega$ is regular, and the residue is $0$.
3. $4p$ is a canonical divisor, so $l(4p) = g = 3$. Then $K - 3p \sim p$ and $l(3p) = 3 + 1 - 3 + l(p) = 2$.
:::

::: answer chk:cdiv-hurwitz
1. In degree $2$ each ramification point has $e_p = 2$. So $2g - 2 = 2 \cdot 0 + 4$ and $g = 3$.
2. The formula gives $2g - 2 = -2n$. Since $g \ge 0$ and $n \ge 1$, we get $g = 0$ and $n = 1$.
3. The ramification points are $1$ and $-1$ with $e_p = 2$, and $\infty$ with $e_p = 3$. The formula says $-2 = 3 \cdot (-2) + 1 + 1 + 2$, which is true.
:::

::: answer chk:cdiv-link-g6
1. The genus is $3$. So the surface has $3$ handles, and there are $3$ independent holomorphic differentials.
2. Here: the value $f(p)$ of a regular function lies in $k$, so one more point changes $l$ and $\dim \mathcal{R}(D)$ by at most $1$ or exactly $1$. The residue theorem also takes roots of series. In G6 the Laplace equation and the integrals over paths and surfaces need $\mathbb{C}$.
:::

## Exercises

::: solution exr:cdiv-line-function
1. Let $\operatorname{char} k \ne 2$. The zeros are $1$ and $-1$ of order $1$, the pole is $0$ of order $3$, and the order at $\infty$ is $3 - 2 = 1$. So $\operatorname{div} f = [1] + [-1] + [\infty] - 3[0]$. If $\operatorname{char} k = 2$, then $t^2 - 1 = (t - 1)^2$, and $\operatorname{div} f = 2[1] + [\infty] - 3[0]$.
2. The function $tf^2 = (t^2 - 1)^2/t^5$ has this divisor. Two functions with the same divisor differ by a constant factor. So the answer is $g = c(t^2 - 1)^2/t^5$ with $c \in k$, $c \ne 0$.
:::

::: solution exr:cdiv-line-spaces
Let $n = \deg D$, let $n_a$ be the coefficient of $D$ at $a \in k$ and $n_\infty$ the coefficient at $\infty$. Put $h = \prod_a(t - a)^{n_a}$. Let $f \ne 0$ and $P = fh$. The conditions at the points $a \in k$ say that $P$ has no pole in $k$, so $P$ is a polynomial. The order of $h$ at $\infty$ is $-\sum_a n_a = n_\infty - n$. So the condition at $\infty$ is $-\deg P - (n_\infty - n) \ge -n_\infty$, that is, $\deg P \le n$. Hence
$$ L(D) = \{ P/h : P \in k[t], \ \deg P \le n \} . $$
If $n < 0$, this space is $0$. If $n \ge 0$, the functions $t^i/h$ with $0 \le i \le n$ are a basis, and $l(D) = n + 1$.
:::

::: solution exr:cdiv-quintic
1. $g = 4 \cdot 3/2 = 6$, and $\deg K = 2g - 2 = 10$. Also $K = 2H$.
2. *Forms.* For $m \ge 0$, step 1 in the proof of @thm:cdiv-plane-genus gives $l(mH) = \dim S_m - \dim S_{m - 5}$. For $m = 0, 1, 2, 3, 4, 5$ these numbers are $1, 3, 6, 10, 15, 20$. For $m \ge 3$ they are $(m + 1)(m + 2)/2 - (m - 4)(m - 3)/2 = 5m - 5$. For $m < 0$ the degree is negative and $l(mH) = 0$.

   *Riemann-Roch.* Here $l(mH) = 5m - 5 + l((2 - m)H)$. For $m \ge 3$ this is $5m - 5$. For $m = 2$ it is $5 + l(0) = 6$. For $m = 0$ it is $-5 + l(2H) = 1$. For $m = 1$ the theorem says $l(H) = l(H)$, and we need the count of the forms.
3. Let $L$ and $M$ be linear forms with different zero lines through $p$, both not tangent to $C$ at $p$. Then $\operatorname{div} L = p + E$ and $\operatorname{div} M = p + E'$ with effective divisors $E, E'$ of degree $4$. The two lines meet only in $p$, so $E$ and $E'$ have no point in common. Hence $\operatorname{div}(L/M) = E - E'$, and the degree of $L/M$ is $4$.
:::

::: solution exr:cdiv-line-differentials
1. At $a \in k$ the function $t - a$ is a uniformizer and $dt = d(t - a)$, so the order is $0$. At $\infty$ the function $u = 1/t$ is a uniformizer, and $dt = d(u^{-1}) = -u^{-2}du$. So $\operatorname{div}(dt) = -2[\infty]$. Every nonzero differential is $f \, dt$, and its divisor has degree $0 - 2 = -2$. So it has a pole.
2. Let $\omega = f \, dt$. The condition is $\operatorname{div} f \ge [\infty] - [0] - [1]$. So $f = P/(t(t - 1))$ with a polynomial $P$ and $2 - \deg P \ge 1$. Thus $P = \alpha + \beta t$. The solutions form a space of dimension $2$ with the basis
$$ \frac{dt}{t} , \qquad \frac{dt}{t - 1} , $$
since these two have at most simple poles at $0$, $1$, $\infty$ and are linearly independent.
:::

::: solution exr:cdiv-inequivalent
1. There is $f$ with $\operatorname{div} f = q - p$. It has exactly one pole, of order $1$. By @cor:cdiv-one-pole $C \cong \mathbb{P}^1$. This has genus $0$.
2. Let $\operatorname{div} f = p + q - 2r$. The three points are different, so the only pole of $f$ is $r$, of order $2$. By @cor:cdiv-degree-zero $[k(C) : k(f)] = 2$. The fibre of $f$ over $\infty$ is the point $r$, and $e_r = 2$ by @thm:cdiv-degree.
:::

::: solution exr:cdiv-two-projections
1. The poles of $x$ are $2 \, O$, so the degree is $2$. Over $\infty$ there is one point $O$ with $e = 2$. Over $a \in k$ the points are $(a, b)$ with $b^2 = a^3 - a$. If $a^3 \ne a$, there are two of them, with $e = 1$. If $a \in \{ 0, 1, -1 \}$, there is one, with $e = 2$. So the branch points are $0, 1, -1, \infty$.
2. The poles of $y$ are $3 \, O$, so the degree is $3$, and $O$ has $e = 3$. Let $(a, b)$ be an affine point. The index is the order of $y - b$ at $(a, b)$. The tangent line is $2b(y - b) = (3a^2 - 1)(x - a)$. If $3a^2 \ne 1$, the line $y = b$ is not the tangent line, and $e = 1$.

   Let $\operatorname{char} k = 3$. Then $3a^2 - 1 = -1$, and $\infty$ is the only branch point.

   Let $\operatorname{char} k \ne 2, 3$. There are two numbers $a$ with $3a^2 = 1$. For them $b^2 = a(a^2 - 1) = -\frac{2}{3}a \ne 0$. So there are four points with $e > 1$, with four different values of $b$. The roots of $x^3 - x - b^2$ have the sum $0$, so the double root $a$ comes with the root $-2a \ne a$, and $e = 2$. The branch points are these four values of $b$ and $\infty$.
3. The genus of $C$ is $1$, so the left side is $0$. For $x$ the right side is $2 \cdot (-2) + 4 = 0$. For $y$ in characteristic $0$ it is $3 \cdot (-2) + 4 + 2 = 0$. For $y$ in characteristic $3$ it would be $3 \cdot (-2) + 2 = -4$. So the formula is false there.
:::

::: solution exr:cdiv-bound
Let $n = \deg D \ge -1$, and let $p \in C$. The divisor $D - (n + 1)p$ has degree $-1$, so $l(D - (n + 1)p) = 0$. We add $p$ again $n + 1$ times. By @lem:cdiv-one-step each step raises $l$ by at most $1$. So $l(D) \le n + 1$. If $\deg D < -1$, then $l(D) = 0$. So $l(D)$ is always finite.

Now let $l(D) = n + 1$ and $n \ge 1$. Then each of the $n + 1$ steps raises $l$ by exactly $1$. So the divisor $D' = D - (n - 1)p$, which has degree $1$, has $l(D') = 2$. Take a nonzero $f \in L(D')$. The divisor $\operatorname{div} f + D'$ is effective of degree $1$, so it is a point $q$, and $l(q) = l(D') = 2$. So there is a function in $L(q)$ that is not constant. It has exactly one pole, of order $1$, and $C \cong \mathbb{P}^1$ by @cor:cdiv-one-pole.
:::

::: solution exr:cdiv-third-point
1. The line is $y = mx$ with $m = b/a$. We put this into the equation: $x^3 - m^2x^2 - x = 0$. The roots are $0$, $a$ and the $x$ of $r$. After division by $x$ the polynomial is $x^2 - m^2x - 1$, and the product of its roots is $-1$. So $x(r) = -1/a$ and
$$ r = \Bigl( -\frac{1}{a} , \ -\frac{b}{a^2} \Bigr) . $$
   We have $r = q$ if and only if $a^2 = -1$, since then $-b/a^2 = b$. For these $q$ the line is the tangent line at $q$. With $b^2 = a^3 - a = -2a \ne 0$ there are four such points.
2. Let $p' + q' + r$ be a line section. All line sections are equivalent, so $p' + q' + r \sim p + q + r$ and $p' + q' \sim p + q$. Conversely let $E = p' + q'$ be an effective divisor with $E \sim p + q$. Then $E + r \sim H$ for the line section $H = p + q + r$. So $E + r = \operatorname{div} f + H$ with $f \in L(H)$. Let $L_0$ be the linear form with $\operatorname{div} L_0 = H$. By step 1 in the proof of @thm:cdiv-plane-genus, $f = L/L_0$ with a linear form $L$. So $E + r = \operatorname{div} L$.
:::

::: solution exr:cdiv-genus-two
1. We have $l(K) = 2$ and $\deg K = 2$. A nonzero element of $L(K)$ gives an effective canonical divisor, so we may suppose $K \ge 0$. Then $1 \in L(K)$, and there is $f \in L(K)$ that is not constant. Its poles are at most $K$, so its degree is $1$ or $2$. Degree $1$ would give $C \cong \mathbb{P}^1$, which has genus $0$. So the degree is $2$.
2. Let $f_j$ have degree $2$, and let $D_j$ be the divisor of its poles. Then $\deg D_j = 2 = 2g - 2$, and $1, f_j \in L(D_j)$ gives $l(D_j) \ge 2 = g$. By @lem:cdiv-canonical-test both $D_j$ are canonical. So $l(D_j) = 2$, the functions $1, f_j$ are a basis of $L(D_j)$, and $D_1 - D_2 = \operatorname{div} h$ for some $h$. The map $f \mapsto fh$ is an isomorphism $L(D_1) \to L(D_2)$. So $1 = h(c + df_1)$ and $f_2 = h(a + bf_1)$ with $a, b, c, d \in k$. The quotient is the claim.
3. By @thm:cdiv-hurwitz $2 = 2 \cdot (-2) + \sum(e_p - 1)$, and $e_p \le 2$. So there are $6$ ramification points. No two of them are in one fibre, since the sum of the indices in a fibre is $2$. So there are $6$ branch points.
:::

::: solution exr:cdiv-embedding
*No base point.* By @lem:cdiv-one-step each point lowers $l$ by at most $1$. Since $l(D - p - q) = l(D) - 2$, we have $l(D - p) = l(D) - 1$ for every $p$, and
$$ L(D - p - q) \ne L(D - p) \ne L(D) \qquad \text{for all } p, q \in C . $$
Moreover $l(D) \ge 2$, so $r \ge 1$. Let $f_0, \dots, f_r$ be the basis of $L(D)$ that defines $\varphi = \varphi_D$. For a linear form $\Lambda = \sum a_iX_i$ let $f_\Lambda = \sum a_if_i$. By @eq:cdiv-hyperplanes we have $\Lambda(\varphi(p)) = 0$ if and only if $\operatorname{ord}_pf_\Lambda > -n_p(D)$, that is, if and only if $f_\Lambda \in L(D - p)$.

*Points.* Let $p \ne q$. Choose $f_\Lambda \in L(D - p)$ that is not in $L(D - p - q)$. Then it is not in $L(D - q)$. So the hyperplane $\Lambda = 0$ contains $\varphi(p)$ and does not contain $\varphi(q)$. Hence $\varphi$ is injective.

*Directions.* Choose $f_\Lambda \in L(D - p)$ that is not in $L(D - 2p)$, and $f_M \in L(D)$ that is not in $L(D - p)$. Then the orders at $p$ are $-n_p(D) + 1$ and $-n_p(D)$. The rational function $g = \Lambda/M$ on $\mathbb{P}^r$ is regular at $\varphi(p)$, and $\varphi^*g = f_\Lambda/f_M$ has order $1$ at $p$.

By @lem:cdiv-closed-embedding $\varphi$ is an isomorphism onto a smooth projective curve $C'$. This curve does not lie in a hyperplane. By @eq:cdiv-hyperplanes the divisor of $\Lambda$ on $C'$ corresponds to $\operatorname{div} f_\Lambda + D$ on $C$, and its degree is $\deg D$.
:::

::: solution exr:cdiv-genus-one-cubic
1. By @cor:cdiv-canonical-degree $l(nO) = n$ for $n \ge 1$. So there is $x \in L(2O)$ that is not in $L(O) = k$, and $y \in L(3O)$ that is not in $L(2O)$. Their pole orders are $2$ and $3$. The functions $1, x, y, x^2, xy, x^3$ have the pole orders $0, 2, 3, 4, 5, 6$. They are linearly independent, so they are a basis of $L(6O)$. The function $y^2$ lies in $L(6O)$ and not in $L(5O)$. So
$$ y^2 = c \, x^3 + \text{a combination of } xy, x^2, y, x, 1 \qquad \text{with } c \ne 0 . $$
   We multiply by $c^2$ and use $cx$ and $cy$ in place of $x$ and $y$. Then the coefficients of $y^2$ and $x^3$ are $1$, and the equation has the form @eq:cdiv-weierstrass.
2. The functions $1, x, y$ are a basis of $L(3O)$, and $3 = 2g + 1$. By @prop:cdiv-large-degree $\varphi = [1 : x : y]$ is an isomorphism onto a smooth curve $C' \subseteq \mathbb{P}^2$. The proof of @prop:cdiv-low-genus shows that $C' = V(F)$ with an irreducible form $F$ of degree $3$ that is smooth. The homogeneous form $G$ of @eq:cdiv-weierstrass vanishes on $C'$. So $F$ divides $G$, and both have degree $3$. Hence $G$ is a constant times $F$, and $C'$ is the cubic $G = 0$.
3. Put $Y = y + \frac{1}{2}(a_1x + a_3)$. The equation becomes $Y^2 = h(x)$ with a polynomial $h$ of degree $3$. The change of coordinates is a projective transformation, so this cubic is smooth too. If $h$ had a double root $a$, then both partial derivatives $2Y$ and $-h'(x)$ of $Y^2 - h(x)$ would be $0$ at the point $(a, 0)$ of the curve. So $h$ has only simple roots.
:::

::: solution exr:cdiv-cubic-classes
1. *Injective.* If $p - O \sim q - O$, then $p \sim q$, and $p = q$ by @exr:cdiv-inequivalent. *Surjective.* Let $E$ have degree $0$. The degree of $E + O$ is $1 \ge 2g - 1$, so $l(E + O) = 1$. So $E + O$ is equivalent to an effective divisor of degree $1$, a point $p$, and $E \sim p - O$. The bijection carries the group structure of $\operatorname{Cl}^0(C)$ to $C$, and $O$ corresponds to the class $0$.
2. We have $p + q + r = 0$ in the group if and only if $p + q + r - 3O \sim 0$ as divisors, that is, if and only if the divisor $E = p + q + r$ is equivalent to $H = 3O$. A line section is equivalent to $H$. Conversely, let $E \sim H$. Then $E = \operatorname{div} f + H$ with $f \in L(H)$. By step 1 in the proof of @thm:cdiv-plane-genus $f = L/L_0$ with linear forms $L$ and $L_0$, where $\operatorname{div} L_0 = H$. So $E = \operatorname{div} L$ is a line section.
3. The line at infinity gives $3O$, so part 2 applies. For $p = (a, b)$ the vertical line $x = a$ gives $\operatorname{div}(x - az) = (a, b) + (a, -b) + O$. So $-(a, b) = (a, -b)$. And $p + p = 0$ means $p = -p$. This holds for $p = O$ and for $b = 0$. The four points are $O$, $(0, 0)$, $(1, 0)$ and $(-1, 0)$.
:::

::: solution exr:cdiv-lueroth
1. If the degree is $1$, then $\varphi^* : k(t) \to k(C)$ is an isomorphism, and $C \cong \mathbb{P}^1$ by @cor:cdiv-fields. So $g = 0$.
2. Let $n \ge 1$ be the degree. If $g' = 0$, there is nothing to prove. Let $g' \ge 1$. Then $2g' - 2 \ge 0$, and @thm:cdiv-hurwitz gives
$$ 2g - 2 = n(2g' - 2) + \sum_p(e_p - 1) \ge 2g' - 2 . $$
   So $g \ge g'$. For $C = \mathbb{P}^1$ this says $g' = 0$.
3. Take $z \in M$ with $z \notin k$. Then $k(t)$ is finite over $k(z)$ (@cor:cdiv-degree-zero), and so is $M$. So $M$ is finitely generated over $k$ with transcendence degree $1$. By @thm:cdiv-model there is a smooth projective curve $C'$ with $k(C') \cong M$. The inclusion $M \subseteq k(t)$ gives a surjective morphism $\mathbb{P}^1 \to C'$ (@cor:cdiv-fields). By part 2 $C'$ has genus $0$, so $C' \cong \mathbb{P}^1$ by @prop:cdiv-low-genus. Hence $M \cong k(\mathbb{P}^1)$, and $M = k(s)$, where $s$ is the image of the coordinate.
:::

::: solution exr:cdiv-gaps
1. The number $n$ is a gap if and only if $l(np) = l((n - 1)p)$. Otherwise $l(np) = l((n - 1)p) + 1$. If $n - 1 \ge 2g - 1$, then both values follow from @cor:cdiv-canonical-degree, and they are different. So every gap is at most $2g - 1$. For $g = 0$ there is no gap. Let $g \ge 1$. We have $l(0) = 1$ and $l((2g - 1)p) = g$. So among the $2g - 1$ steps from $0$ to $2g - 1$, exactly $g - 1$ raise $l$. The other $g$ steps are the gaps.
2. Here $g = 3$ and $K = H$, so $l(np) = n - 2 + l(H - np)$, and all gaps are at most $5$. By step 1 in the proof of @thm:cdiv-plane-genus $l(H - np)$ is the dimension of the space of the linear forms $L$ with $\operatorname{ord}_pL \ge n$. This is $2$ for $n = 1$ and $1$ for $n = 2$. For $n \ge 3$ it is $1$ if $n \le m$, and $0$ if $n > m$.

   | $m$ | $l(np)$ for $n = 0, 1, 2, 3, 4, 5$ | Gaps |
   | --- | --- | --- |
   | $2$ | $1, 1, 1, 1, 2, 3$ | $1, 2, 3$ |
   | $3$ | $1, 1, 1, 2, 2, 3$ | $1, 2, 4$ |
   | $4$ | $1, 1, 1, 2, 3, 3$ | $1, 2, 5$ |
:::

::: solution exr:cdiv-clifford
1. If $f \in L(D)$ and $f' \in L(K - D)$ are not $0$, then $\operatorname{div}(ff') + K = (\operatorname{div} f + D) + (\operatorname{div} f' + K - D) \ge 0$. So $ff'$ is a nonzero element of $L(K)$, and $\dim L(K) = g$. In coordinates the map is given by bilinear forms without a common zero. So it is a composition of the Segre map (@prop:mrat-segre) with a map given by linear forms, and it is a morphism (@prop:mrat-forms). Write $E = \operatorname{div} f + D$ and $E' = \operatorname{div} f' + K - D$. These effective divisors determine $[f]$ and $[f']$. The image point determines the effective divisor $E + E'$. An effective divisor is a sum of two effective divisors in only finitely many ways. So the fibres are finite.
2. The variety $X = \mathbb{P}^r \times \mathbb{P}^s$ is irreducible of dimension $r + s$ (@prop:vdim-product). Its image $Y$ in $\mathbb{P}^{g - 1}$ is closed (@cor:mrat-image) and irreducible. Since the fibres are finite, $\dim Y = r + s$ (@thm:vdim-fibres). So $r + s \le g - 1$, that is, $l(D) + l(K - D) \le g + 1$. We add the Riemann-Roch theorem $l(D) - l(K - D) = \deg D + 1 - g$, and get $2 \, l(D) \le \deg D + 2$.
3. The genus is $m$ and $K = (2m - 2)O$. So $K - D = (2m - 2 - 2j)O$ is effective, and the hypotheses hold. The space $L(2jO)$ has the basis $1, x, \dots, x^j$, since $y$ has a pole of order $2m + 1 > 2j$. So $l(D) = j + 1 = \frac{1}{2}\deg D + 1$.
:::

::: solution exr:cdiv-tate
We say that a linear map has *finite rank* if its image has finite dimension. The trace is linear on the maps $A \to A$ of finite rank. If $X : U \to U'$ and $Y : U' \to U$ are linear and one of them has finite rank, then $\operatorname{Tr}(XY) = \operatorname{Tr}(YX)$. It is enough to see this for a map of rank $1$, and there both sides are the same value of a linear form.

1. The kernel of $1 - \pi$ is $A$. So the image of the map $(1 - \pi)g : A \to V$ is isomorphic to $(gA + A)/A$, and the map has finite rank for all $g \in k(C)$. For $a \in A$ we have $T_fT_g(a) = \pi f\pi g a = \pi fga - \pi f(1 - \pi)ga$. Since $fg = gf$,
$$ [T_f, T_g] = \pi g(1 - \pi)f - \pi f(1 - \pi)g \qquad \text{on } A , $$ {#eq:cdiv-tate-commutator}
   and both terms have finite rank.

   *Independence of $\pi$.* Let $\pi'$ be another projection and $T'_f = T_f + X_f$, so $X_f = (\pi' - \pi)f$ on $A$. The map $\pi' - \pi$ is $0$ on $A$, and $(fA + A)/A$ has finite dimension. So $X_f$ has finite rank. Then $[T'_f, T'_g] - [T_f, T_g] = [X_f, T_g] + [T_f, X_g] + [X_f, X_g]$, and each commutator with a map of finite rank has trace $0$.

   *Finite change.* Let $\pi' : V \to A'$ and $\rho : A' \to A$ be projections, and take $\pi = \rho\pi'$ for $A$. Let $T'_f$ belong to $A'$. The map $T_f\rho$ on $A'$ differs from $T'_f$ by a map of finite rank: on $A$ the difference is $(1 - \rho)\pi'f$, and $1 - \rho$ has finite rank on $A'$. The kernel of $\rho$ has finite dimension. As before, $\operatorname{Tr}[T'_f, T'_g] = \operatorname{Tr}[T_f\rho, T_g\rho]$. Since $\rho$ is the identity on $A$, $[T_f\rho, T_g\rho] = [T_f, T_g]\rho$, and its trace is $R_A(f, g)$.

2. Choose complements: $V = V_1 \oplus V_2 \oplus V_3 \oplus V_4$ with $A \cap B = V_1$, $A = V_1 \oplus V_2$ and $B = V_1 \oplus V_3$. Then $A + B = V_1 \oplus V_2 \oplus V_3$. Let $e_i$ be the projection to $V_i$. For a set $I$ of indices let $V_I$ be the sum of the $V_i$ with $i \in I$. It is stable if and only if $e_jfe_i$ has finite rank for all $f$ and all $i \in I$, $j \notin I$. For $A$ these are the pairs $(i, j) = (1, 3), (1, 4), (2, 3), (2, 4)$, and for $B$ the pairs $(1, 2), (1, 4), (3, 2), (3, 4)$. The pairs for $A \cap B$ are $(1, 2), (1, 3), (1, 4)$, and those for $A + B$ are $(1, 4), (2, 4), (3, 4)$. All of them occur in the first two lists. So $A \cap B$ and $A + B$ are stable. For each pair in the lists put
$$ c_{ij} = \operatorname{Tr}(e_ige_jfe_i) - \operatorname{Tr}(e_ife_jge_i) . $$ {#eq:cdiv-tate-blocks}
   By @eq:cdiv-tate-commutator $R_{V_I}(f, g)$ is the sum of the $c_{ij}$ with $i \in I$ and $j \notin I$. So
$$ R_A + R_B - R_{A \cap B} - R_{A + B} = c_{23} + c_{32} . $$
   For the pairs $(2, 3)$ and $(3, 2)$ all four blocks have finite rank. We have $\operatorname{Tr}(e_2ge_3 \cdot e_3fe_2) = \operatorname{Tr}(e_3fe_2 \cdot e_2ge_3)$, and the same with $f$ and $g$ exchanged. So $c_{23} + c_{32} = 0$.

3. Write $\mathcal{O} = \mathcal{O}_{C,p}$. It is stable, since $f\mathcal{O} = t^n\mathcal{O}$ with $n = \operatorname{ord}_pf$. Each element of $k(C)$ is in exactly one way a sum of an element of $\mathcal{O}$ and a combination of $t^{-1}, t^{-2}, \dots$. Let $\pi$ be the projection to the first part.

   *Powers of $t$.* Let $f = t^i$, $g = t^j$, and consider $Z = \pi g(1 - \pi)f$ on $\mathcal{O}$. If $i \ge 0$, then $Z = 0$. Let $i < 0$. Then $Z$ is $0$ on $t^{-i}\mathcal{O}$. For $0 \le n < -i$ it sends $t^n$ to $t^{n + i + j}$ or to $0$. So its trace is $0$ if $i + j \ne 0$, and it is $-i$ if $i + j = 0$. In the same way we find the trace of $\pi f(1 - \pi)g$. So $R(t^i, t^j) = 0$ if $i + j \ne 0$. If $i + j = 0$, then $R(t^i, t^j) = \max(-i, 0) - \max(-j, 0) = j$. The coefficient of $t^{-1}$ in $t^i \cdot jt^{j - 1}$ is the same number.

   *Small terms.* Let $\operatorname{ord}_pf + \operatorname{ord}_pg \ge 1$. We show $R(f, g) = 0$. If both orders are at least $0$, then $T_f$ and $T_g$ are multiplications, and they commute. Since $R(f, g) = -R(g, f)$, we may now suppose $\operatorname{ord}_pf = M > 0$ and $\operatorname{ord}_pg = -m < 0$ with $M > m$. Then $(1 - \pi)f = 0$ on $\mathcal{O}$. Let $Y = \pi f(1 - \pi)g$. For $n \ge m$ it is $0$ on $t^n\mathcal{O}$. For $0 \le n < m$ the map $(1 - \pi)g$ sends $t^n\mathcal{O}$ into $t^{n - m}\mathcal{O}$, and $Y$ sends it into $t^{n - m + M}\mathcal{O} \subseteq t^{n + 1}\mathcal{O}$. So $Y$ is nilpotent and has trace $0$. The coefficient of $t^{-1}$ in $f \, dg/dt$ is $0$ too, since this function has order at least $\operatorname{ord}_pf + \operatorname{ord}_pg - 1 \ge 0$.

   *All functions.* Both sides are bilinear in $f$ and $g$. We split off finitely many terms of the Laurent series of $f$ and of $g$. The rest does not matter by the second case, and the first case finishes the proof.

4. Let $\omega = h \, dt = h_1 \, ds$ with two uniformizers $t$ and $s$. Then $h_1 = h \, dt/ds$. We apply part 3 to $f = h$ and $g = t$, once with the uniformizer $t$ and once with $s$. The number $R_{\mathcal{O}}(h, t)$ is the coefficient of $t^{-1}$ in $h$, and it is the coefficient of $s^{-1}$ in $h \, dt/ds = h_1$. So the two residues agree. The same argument shows $\operatorname{Res}_p(f \, dg) = R_{\mathcal{O}}(f, g)$ for all $f, g \in k(C)$.

5. *The local parts.* The space $A = \mathcal{R}(0)$ is stable, since $f\mathcal{R}(0) = \mathcal{R}(-\operatorname{div} f)$ and $\dim_k \mathcal{R}(E)/\mathcal{R}(D)$ is finite for $D \le E$. We use a projection $\pi_p : k(C) \to \mathcal{O}_{C,p}$ at every point, and these form a projection $\pi : \mathcal{R} \to \mathcal{R}(0)$. Then $T_f$ and $T_g$ act at each point separately. If $f$ and $g$ are regular at $p$, then their parts at $p$ commute. This holds for all but finitely many $p$. So
$$ R_{\mathcal{R}(0)}(f, g) = \sum_{p \in C} R_{\mathcal{O}_{C,p}}(f, g) = \sum_{p \in C}\operatorname{Res}_p(f \, dg) . $$ {#eq:cdiv-tate-sum}

   *The global part.* On $B = k(C)$ and on $V = \mathcal{R}$ the maps $T_f$ are multiplications. So $R_B = R_V = 0$. The space $A \cap B = L(0) = k$ has finite dimension, and by the finite change from the space $0$ we get $R_{A \cap B} = 0$. The space $A + B = \mathcal{R}(0) + k(C)$ has the codimension $i(0) = g$ in $\mathcal{R}$ by @prop:cdiv-index, so $R_{A + B} = R_V = 0$. By part 2, $R_A = 0$. With @eq:cdiv-tate-sum the sum of the residues of $f \, dg$ is $0$. Every rational differential is $f \, dx$ with a fixed $x$ with $dx \ne 0$.
:::

::: solution exr:cdiv-count-points
1. For each $x$ the number of the $y$ with $y^2 = x^3 + ax + b$ is $0$, $1$ or $2$.

```go file=examples/G7/divisors/divisors.go region=count
// Counts returns, for all smooth cubics y^2 = x^3 + ax + b over F_p with
// p > 3, how often each number of points occurs. The point O is counted.
func Counts(p int) map[int]int {
    r := map[int]int{}
    for a := 0; a < p; a++ {
        for b := 0; b < p; b++ {
            if (4*a*a*a+27*b*b)%p == 0 {
                continue // x^3 + ax + b has a double root
            }
            c, n := Curve{p, Poly{b, a, 0, 1}}, 1
            for x := 0; x < p; x++ {
                n += len(c.Over(x))
            }
            r[n]++
        }
    }
    return r
}
```

   For $p = 13$ there are $156$ smooth cubics.

   | $n$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | cubics | $2$ | $9$ | $8$ | $15$ | $6$ | $20$ | $12$ | $12$ | $12$ | $20$ | $6$ | $15$ | $8$ | $9$ | $2$ |

   All $n$ satisfy $\lvert n - 14 \rvert \le 7 < 2\sqrt{13}$.
2. The cubic is smooth if and only if $h = x^3 + ax + b$ has only simple roots. A polynomial $h$ with a multiple root $c$ is $(x - c)^2(x + 2c)$, since the sum of the roots is $0$. So $a = -3c^2$ and $b = 2c^3$. The root $c$ lies in $\mathbb{F}_p$: if $a \ne 0$, then $c = -3b/(2a)$, and if $a = 0$, then $c = 0$. Different $c$ give different pairs, by the same formula. So there are $p$ pairs with a multiple root, and $p^2 - p$ others. For $p = 13$ this is $156$, as in part 1.
3. For $x \in \mathbb{F}_p$ let $h(x) = x^3 + ax + b$ and $h_c(x) = x^3 + c^2ax + c^3b$. Then $h_c(cx) = c^3h(x)$, and $c^3$ is no square. If $h(x) = 0$, both curves have one point over $x$ and over $cx$. If $h(x) \ne 0$, then exactly one of $h(x)$ and $c^3h(x)$ is a square. So one curve has two points and the other has none. In all cases the sum is $2$. With the two points $O$ the total is $2p + 2$.

   The map $(a, b) \mapsto (c^2a, c^3b)$ is a bijection of the set of the smooth cubics. So the numbers $n$ and $28 - n$ occur equally often in the table, and the mean value is $14$.
:::

::: solution exr:cdiv-lean
Write $f = a/b$ with nonzero $a, b \in R$. By the structure of the ideals of $R$ we have $a = ut^m$ and $b = vt^n$ with units $u, v$ and $m, n \ge 0$. So $f = uv^{-1}t^{m - n}$.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

example {R M : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    [Field M] [Algebra R M] [IsFractionRing R M] {t : R} (ht : Irreducible t)
    {f : M} (hf : f ≠ 0) :
    ∃ (n : ℤ) (u : Rˣ), f = algebraMap R M u * algebraMap R M t ^ n := by
  obtain ⟨a, b, hb, rfl⟩ := IsFractionRing.div_surjective (A := R) f
  have ha : a ≠ 0 := by
    rintro rfl
    simp at hf
  have hb0 : b ≠ 0 := nonZeroDivisors.ne_zero hb
  obtain ⟨m, u, rfl⟩ := IsDiscreteValuationRing.eq_unit_mul_pow_irreducible ha ht
  obtain ⟨n, v, rfl⟩ := IsDiscreteValuationRing.eq_unit_mul_pow_irreducible hb0 ht
  have htM : algebraMap R M t ≠ 0 := by
    simpa using ht.ne_zero
  have hv : algebraMap R M v ≠ 0 := by
    simp
  have hinv : algebraMap R M ((v⁻¹ : Rˣ) : R) * algebraMap R M v = 1 := by
    rw [← map_mul, ← Units.val_mul, inv_mul_cancel, Units.val_one, map_one]
  refine ⟨m - n, u * v⁻¹, ?_⟩
  rw [zpow_sub₀ htM, zpow_natCast, zpow_natCast, Units.val_mul, map_mul, map_mul,
    map_mul, map_pow, map_pow, div_eq_iff (mul_ne_zero hv (pow_ne_zero n htM))]
  field_simp
  linear_combination -hinv
```

The first lines write $f = a/b$ and replace $a$ and $b$ by a unit times a power. The rest is the calculation with $v^{-1}v = 1$ in $M$.
:::
