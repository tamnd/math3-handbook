---
title: Solutions
---

## Check yourself

::: answer chk:bzt-opening
1. The difference of the equations is $2x - 1 = 0$. So $x = \frac{1}{2}$ and $y = \pm\frac{1}{2}\sqrt{3}$. The other two points are $[1 : i : 0]$ and $[1 : -i : 0]$.
2. We get $t^4 - s^4 = 0$, with four different zeros $[s : t]$: $t = s$, $t = -s$, $t = is$ and $t = -is$. The points are $[1 : 1 : 1]$, $[-1 : 1 : 1]$, $[i : -1 : 1]$ and $[-i : -1 : 1]$. The last two are not real.
3. On the line $y = 0$ the equation becomes $x^2(x - 1) = 0$, with the zero $x = 0$ of order $2$. So the line meets the curve twice at the origin and once at $(1, 0)$.
:::

::: answer chk:bzt-number
1. On $y = x^2$ the second equation becomes $x^2 - x^3 = x^2(1 - x)$. The first quotient is $k[x]_{(x)}/(x^2)$, with the number $2$. At $x = 1$ the zero has order $1$, so the number is $1$.
2. The common factor is $x$. By @prop:bzt-finite the number is infinite exactly for the points $[0 : b : c]$. The other common point $[1 : 0 : 0]$ has the number $1$.
:::

::: answer chk:bzt-rules
1. We have $y^2 - x^3 - (y + x)(y - x) = x^2 - x^3$. So the number is $i_0(x^2(1 - x), y - x) = 2\,i_0(x, y - x) = 2\,i_0(x, y) = 2$. The multiplicities are $2$ and $1$, and $y = x$ is not a tangent of the cusp. So the lower bound $2$ is reached.
2. The polynomial $x + y^2$ divides $x^3 + y^6$. So by rule 7 we may replace $g$ by $y + x^3 - (x^3 + y^6) = y(1 - y^5)$. Then $i_0(f, g) = i_0(f, y) + i_0(f, 1 - y^5) = i_0(x, y) + 0 = 1$.
3. Exactly when $F$ and $G$ have the same tangent line at $p$. This is the case $m_p(F) = m_p(G) = 1$ of @prop:bzt-multiplicities.
4. If $(f, g)\mathcal{O}$ were this ideal, then $i_0(f, g) = 3$. But @prop:bzt-multiplicities gives $i_0(f, g) \ge 2 \cdot 2 = 4$.
:::

::: answer chk:bzt-theorem
1. The number at the node is $2 \cdot 2 = 4$, because there is no common tangent. The other numbers add up to $16 - 4 = 12$, so there are at most $12$ other points.
2. It is used three times. The set of the common points is finite. In @eq:bzt-koszul the equation $PF + QG = 0$ implies that $G$ divides $P$. Part 2 of @lem:bzt-graded needs a line that misses the common points.
3. With $y = x^2$ we get $R = x^4 - x^3$, of degree $4$. The point $[0 : 1 : 0]$ lies on $yz = x^2$ and on $y^2z = x^3$, so @prop:bzt-resultant does not apply. In the part $y = 1$ the curves are $z = x^2$ and $z = x^3$, and they have the number $2$ there. Indeed $4 + 2 = 6$.
:::

::: answer chk:bzt-consequences
1. The bound is $\frac{1}{2} \cdot 4 \cdot 3 = 6$. The triple point is worth $3$, so there are at most $3$ double points.
2. The proof needs $d - 1 \ne 0$ in $k$, and that the order of $\varphi''$ is $n - 2$. This is true if $n(n - 1) \ne 0$ in $k$. For $yz^3 = x^2z^2 + x^4$ in characteristic $3$ we have $d - 1 = 0$, and the determinant in the proof has a zero column. So $h_F = 0$. But the origin is no flex, since the tangent $y = 0$ has the number $2$ there.
3. $3 \cdot 5 \cdot 3 = 45$.
:::

::: answer chk:bzt-noether
1. Let $q \in L$ be different from the three points. Some cubic $H = aF + bG$ with $(a, b) \ne (0, 0)$ vanishes at $q$, and $H \ne 0$. The line $L$ meets $H$ in four points, so $H = LC$ with a conic $C$. Since $L$ is not a component of $F$, it holds at most three of the nine points. So the other six are not on $L$, and they lie on $C$.
2. We need it twice. The nine points are different, and at the end $r_3 \in V(QM)$ must imply that $r_3$ lies on $M$.
:::

::: answer chk:bzt-degree
1. The dimension is $1$ and the degree is $4$. By @prop:bzt-linear-section a general plane meets $X$ in $4$ points.
2. The lines have degree $1$, and the sum must be $1 \cdot 2$. So each line has multiplicity $1$.
3. The points belong to the zeros of $s^3 - t^3$. If $\operatorname{char} k \ne 3$, there are three. In characteristic $3$ we have $s^3 - t^3 = (s - t)^3$, and the only point is $[1 : 1 : 1 : 1]$. This plane is not general: the binary cubics with three different zeros form a nonempty open set also in characteristic $3$.
:::

::: answer chk:bzt-computing
1. Here $r = 2$ and $s = 3$. Step 6 gives $g - xf = y^2(1 - x)$, since the terms $x^3$ cancel. Now $y$ divides one polynomial twice, and the other one is $-x^2$ on $y = 0$. So step 5 occurs twice and $n = 4$. What is left is $1 - x$, and the output is $4$.
2. Step 6 replaces $g$ by $g - xf = x - x^2y$, and then by $g - f = -xy(1 + x)$. Step 5 gives $n = 1$, and the pair is $-(x + x^2)$, $x + xy$. This is the first pair again, up to the order and a sign. So without step 7 the program would never stop. The curves have the common component $x = 0$, but neither polynomial divides the other. With step 7 it returns $\infty$ as soon as $n = 5 > 2 \cdot 2$.
3. The factor $q$ has three different zeros in a field with $101^3$ elements. So $R$ has four zeros of order $1$. Over each of them lies one common point, and the conics have four common points. The point over $x = 3$ is the only one on its line, so the Frobenius map fixes it, and it lies in $\mathbb{P}^2(\mathbb{F}_{101})$. The other three points do not.
:::

## Exercises

::: solution exr:bzt-parabola-circle
For $z = 0$ the first equation gives $x = 0$, and $[0 : 1 : 0]$ is not on the second conic. So all common points are points $(t, t^2)$ of the affine plane. The first conic is smooth, and $x - t_0$ is a uniformizer at $(t_0, t_0^2)$. So by @prop:bzt-order the number there is the order of the zero $t_0$ of $q(t) = t^4 + t^2 - 1$.

With $u = t^2$ we have $u^2 + u - 1$, with the discriminant $5$ and the constant term $-1$. If $\operatorname{char} k \ne 2, 5$, there are two values $u \neq 0$, each with two roots $t$. So there are four points with the number $1$. In characteristic $5$ we have $q = (t^2 - 2)^2$, and the two points $(t, 2)$ with $t^2 = 2$ have the number $2$. In characteristic $2$ we have $q = (t^2 + t + 1)^2$, and again there are two points with the number $2$. The sum is $4$ in all cases.
:::

::: solution exr:bzt-contact
By @eq:bzt-line the first number is the order of $-x^n$ at $0$, that is, $n$. For the second, rule 7 changes $y - x^n$ into $x^m - x^n = x^m(1 - x^{n - m})$. So the number is $m\,i_0(y - x^m, x) + 0 = m\,i_0(y, x) = m$.
:::

::: solution exr:bzt-quartics
By @thm:bzt-bezout the numbers add up to $16$. So there are at least $1$ and at most $16$ common points. One point occurs in @pit:bzt-points. Sixteen points occur for the four lines $x = a_iz$ and the four lines $y = a_iz$ with different $a_1, \dots, a_4 \in k$. The curves $y^4 = 0$ and $\prod_i(x - a_iz) = 0$ have exactly the four common points $[a_i : 0 : 1]$, each with the number $4$.
:::

::: solution exr:bzt-veronese
Let $z_0, \dots, z_5$ be the coordinates of $\mathbb{P}^5$. We substitute the six monomials of degree $2$ into the forms of degree $m$ in the $z_i$. The result is a form of degree $2m$ in $x_0, x_1, x_2$, and every monomial of degree $2m$ is a product of $m$ monomials of degree $2$. So the map onto the forms of degree $2m$ is surjective. Its kernel is $I(V)_m$, because a form vanishes on $V$ exactly when it becomes $0$. Hence
$$ \dim S(V)_m = \binom{2m + 2}{2} = (2m + 1)(m + 1) = 2m^2 + 3m + 1 . $$
The dimension is $2$, and $\deg V = 2! \cdot 2 = 4$. This agrees with @ex:mrat-veronese-degree.
:::

::: solution exr:bzt-two-cusps
The lowest parts are $y^2$ and $-x^2$. Both multiplicities are $2$, and the tangents $y = 0$ and $x = 0$ are different. So $i_0 = 4$ by @prop:bzt-multiplicities.

The forms are $y^2z - x^3$ and $y^3 - x^2z$. For $z = 0$ we get $x = 0$ and $y = 0$, so no common point is at infinity. The points of the first curve are $(t^2, t^3)$. In the second equation they give $t^9 - t^4 = t^4(t^5 - 1)$. For $t \neq 0$ the point is smooth on the first curve, and $t = y/x$ is a coordinate near it. So the number is the order of the zero of $t^5 - 1$. If $\operatorname{char} k \ne 5$, there are five points with the number $1$. In characteristic $5$ we have $t^5 - 1 = (t - 1)^5$, and the only other point is $(1, 1)$ with the number $5$. In both cases $4 + 5 = 9$.
:::

::: solution exr:bzt-one-double-point
1. Suppose that $F = GH$ with forms of degrees $a, b \ge 1$ and $a + b = d$. At every common point of $G$ and $H$ the multiplicity of $F$ is at least $2$. So $p$ is the only common point, there is no common factor, and $m_p(G) = m_p(H) = 1$. By @thm:bzt-bezout $i_p(G, H) = ab \ge d - 1 \ge 2$. So $G$ and $H$ have the same tangent line $L$ at $p$ (@prop:bzt-multiplicities). The tangents of $F$ at $p$ are those of $G$ and of $H$ (@exr:pcrv-product). Hence $L$ is the only tangent of $F$, and $p$ is not a node. If $p$ were a cusp, then $F|_L$ would be nonzero with a zero of order exactly $3$ at $p$ (@exr:pcrv-one-tangent). But $F|_L = G|_L \cdot H|_L$, and each factor is $0$ or has a zero of order at least $2$. So $p$ is not a cusp.
2. For $d = 2$ take $xy$, with a node at $[0 : 0 : 1]$. For $d = 3$ take the conic $yz = x^2$ and its tangent $y = 0$. They meet only at the origin of the part $z = 1$. There $y(y - x^2) = (y - \frac{1}{2}x^2)^2 - \frac{1}{4}x^4$, which is a tacnode.
:::

::: solution exr:bzt-quartic-three
1. Suppose that the irreducible quartic $F$ has four singular points. Choose a fifth point $q$ on $F$. The conics form a projective space of dimension $5$, and each point is one linear condition. So there is a conic $Q$ through the five points. Since $F$ is irreducible of degree $4$, it has no common factor with $Q$. But then the sum of the numbers is at least $4 \cdot 2 + 1 = 9 > 8$, against @thm:bzt-bezout.
2. Let $F = x^2y^2 + y^2z^2 + z^2x^2$. As a polynomial in $x$ it is $(y^2 + z^2)x^2 + y^2z^2$. The two coefficients have no common factor. So if $F$ is reducible, it has two factors of degree $1$ in $x$. Then $-(y^2 + z^2)y^2z^2$ is a square in $k(y, z)$, and so is $-(y^2 + z^2) = -(y + iz)(y - iz)$ with $i^2 = -1$. The two linear factors are not proportional because $\operatorname{char} k \ne 2$. So this is false, and $F$ is irreducible.

   The derivatives are $2x(y^2 + z^2)$, $2y(x^2 + z^2)$ and $2z(x^2 + y^2)$. If $xyz \ne 0$, then all three sums are $0$, so $y^2 = -z^2 = x^2$ and $x^2 + y^2 = 2x^2 \ne 0$, which is impossible. If $x = 0$, then $yz^2 = 0$ and $zy^2 = 0$, so $y = 0$ or $z = 0$. By symmetry the singular points are $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[0 : 0 : 1]$. So the bound $3$ is reached.
:::

::: solution exr:bzt-tangent-conic
1. The point $[0 : 1 : 0]$ is not on the cubic. At the point $(t, t^2)$ of the conic the cubic gives $t^6 + 1 - 2t^3 = (t^3 - 1)^2$. There are three cube roots of $1$, and each is a zero of order $2$.
2. The cubic $F$ is irreducible (@cor:bzt-smooth-irreducible). Let $T_i$ be the tangent line at $p_i$ and $H = T_1T_2T_3$. The curves $F$ and $Q$ have no common factor, and their only common points are the $p_i$, since $2 + 2 + 2 = 6$. We have $i_{p_i}(F, H) \ge i_{p_i}(F, T_i) \ge 2 = i_{p_i}(F, Q)$. So @cor:bzt-noether-smooth gives $H = AF + BQ$ with $A \in k$ and $B$ a linear form or $0$. If $B = 0$, then $F$ would divide a product of three lines. So $B$ is a line. By rules 7 and 6 we have for every point $q$
$$ i_q(F, B) + i_q(F, Q) = i_q(F, BQ) = i_q(F, H) = \sum_{i = 1}^{3} i_q(F, T_i) . $$
   The sum on the right counts $2p_1 + 2p_2 + 2p_3 + r_1 + r_2 + r_3$, and $Q$ counts $2p_1 + 2p_2 + 2p_3$. So $B$ meets $F$ exactly in $r_1, r_2, r_3$, with multiplicity.

For the cubic of part 1 the line is $x = 0$. The tangent at $(1, 1)$ is $y + z = 2x$, and it meets the cubic again at $[0 : 1 : -1]$.
:::

::: solution exr:bzt-reducible-bound
Let $F = F_1 \cdots F_c$ with irreducible $F_i$ of degree $d_i$, and write $m_{p, i} = m_p(F_i)$. Then $m_p = \sum_i m_{p, i}$, so
$$ \tfrac{1}{2}m_p(m_p - 1) = \sum_i \tfrac{1}{2}m_{p, i}(m_{p, i} - 1) + \sum_{i < j} m_{p, i}m_{p, j} . $$
We sum over all $p$. By @prop:bzt-singular-bound, @prop:bzt-multiplicities and @thm:bzt-bezout the result is at most
$$ \sum_i \tfrac{1}{2}(d_i - 1)(d_i - 2) + \sum_{i < j} d_id_j . $$
Now $\frac{1}{2}(d_i - 1)(d_i - 2) = \frac{1}{2}d_i^2 - \frac{3}{2}d_i + 1$. With $\sum d_i = d$ the bound becomes $\frac{1}{2}d^2 - \frac{3}{2}d + c = \frac{1}{2}(d - 1)(d - 2) + c - 1$.

Since $c \le d$, the left side is at most $\frac{1}{2}(d - 1)(d - 2) + d - 1 = \frac{1}{2}d(d - 1)$. If equality holds, then $c = d$, and $F$ is a product of $d$ different lines. Conversely, for $d$ different lines $\frac{1}{2}m_p(m_p - 1)$ is the number of pairs of lines that meet at $p$. Each pair meets in one point, so the sum is $\frac{1}{2}d(d - 1)$.
:::

::: solution exr:bzt-multiplicities
1. The map is well defined, because $M^nf \subseteq M^{m + n}$ and $M^mg \subseteq M^{m + n}$. Its image is $(I + M^{m + n})/M^{m + n}$, which is the kernel of the second map. The second map is onto. Since $\dim P/M^j = \frac{1}{2}j(j + 1)$, the last space has at least the dimension
$$ \tfrac{1}{2}\bigl((m + n)(m + n + 1) - n(n + 1) - m(m + 1)\bigr) = mn , $$
   with equality exactly when the first map is injective.
2. Let $c$ be a common factor of $f_m$ and $g_n$ of degree at least $1$. Put $a = g_n/c$ and $b = -f_m/c$. Then $a \notin M^n$. In $af + bg$ the part $af_m + bg_n$ is $0$, and all other terms have degree at least $m + n - \deg c + 1$. For $\deg c = 1$ this is $m + n$, and we may choose $c$ linear, since $k$ is algebraically closed. So the map is not injective.

   Now let $f_m$ and $g_n$ have no common factor, and let $af + bg \in M^{m + n}$. Suppose that $a \notin M^n$. Let $a_i$ be the lowest part of $a$, with $i < n$. The term $a_if_m \ne 0$ has degree $i + m < m + n$. So it must cancel: $b$ has a lowest part $b_j$ with $j + n = i + m$ and $a_if_m + b_jg_n = 0$. (If $b$ had terms of smaller degree, then $b_jg_n$ would be the only term of its degree, which is less than $m + n$.) So $g_n$ divides $a_if_m$, and hence $a_i$. But $i < n$, a contradiction. So $a \in M^n$, and in the same way $b \in M^m$.

   Let there be a common tangent. Polynomials with a nonzero constant term are units in $P/M^{m + n}$. So $P/(I + M^{m + n})$ is a quotient of $\mathcal{O}/I\mathcal{O}$, and $i_0(f, g) \ge \dim P/(I + M^{m + n}) > mn$. Without a common tangent the same argument gives $i_0(f, g) \ge mn$.
3. Let $P_t$ be the space of the forms of degree $t$, of dimension $t + 1$ for $t \ge -1$. For $t \ge m + n - 1$ consider the map $P_{t - m} \times P_{t - n} \to P_t$, $(a, b) \mapsto af_m + bg_n$. Its kernel consists of the pairs $(cg_n, -cf_m)$ with $c \in P_{t - m - n}$. So the image has the dimension $(t - m + 1) + (t - n + 1) - (t - m - n + 1) = t + 1$, and the map is onto.

   Let $h = af_m + bg_n$ be a form of degree $t \ge m + n - 1$. Then $h - (af + bg)$ has only terms of degree at least $t + 1$. So $M^t \subseteq I + M^{t + 1}$. Let $N = (M^t\mathcal{O} + I\mathcal{O})/I\mathcal{O}$. This is a finitely generated module with $N = MN$, so $N = 0$ by Nakayama's lemma (@thm:jrad-nakayama). With $t = m + n - 1$ we get $M^{m + n - 1}\mathcal{O} \subseteq I\mathcal{O}$. Hence $\mathcal{O}/I\mathcal{O} = \mathcal{O}/(I + M^{m + n})\mathcal{O} = P/(I + M^{m + n})$, and by parts 1 and 2 its dimension is $mn$.

If $p$ is not on both curves, both sides of the inequality are $0$, and there is no common tangent line at $p$.
:::

::: solution exr:bzt-residual
Since $F$ and $G$ have finitely many common points, they have no common component. Choose a point $q$ on $E$ that is not one of the $n^2$ points. The condition $aF(q) + bG(q) = 0$ is one linear equation for $(a, b)$. So there is a form $H = aF + bG$ with $H(q) = 0$ and $(a, b) \ne (0, 0)$. It is not $0$, because $F$ and $G$ are not proportional. It vanishes at all $n^2$ points. So $E$ and $H$ have at least $mn + 1$ common points. By @thm:bzt-bezout they have a common factor. Since $E$ is irreducible, $H = EC$ with a form $C \neq 0$ of degree $n - m$. At the other $n(n - m)$ points $H$ is $0$ and $E$ is not. So $C$ is $0$ there.

For $n = 3$ and $m = 2$ this is Pascal's theorem again.
:::

::: solution exr:bzt-segre
Let $z_{ij}$ be the coordinates, with $z_{ij} = x_iy_j$ on $\Sigma_{a, b}$. The substitution sends the forms of degree $m$ in the $z_{ij}$ to the polynomials that have degree $m$ in the $x_i$ and degree $m$ in the $y_j$. It is surjective: a monomial $x_{i_1} \cdots x_{i_m}y_{j_1} \cdots y_{j_m}$ is the image of $z_{i_1j_1} \cdots z_{i_mj_m}$. A form in the $z_{ij}$ vanishes on $\Sigma_{a, b}$ exactly when its image is $0$, since $k$ is infinite. Hence
$$ P(m) = \binom{m + a}{a}\binom{m + b}{b} , $$
with the leading term $m^{a + b}/(a!\,b!)$. So the dimension is $a + b$, and
$$ \deg \Sigma_{a, b} = \frac{(a + b)!}{a!\,b!} = \binom{a + b}{a} . $$
For $a = 1$ and $b = n$ this is $n + 1$. For $a = b = 1$ it is the degree $2$ of the quadric surface.
:::

::: solution exr:bzt-flex-line
The cubic $F$ is irreducible (@cor:bzt-smooth-irreducible). Let $L$ be the line through $p$ and $q$, and let $T_x$ be the tangent line at $x \in V(F)$. We have $i_p(F, T_p) = 3$, so $T_p$ meets $F$ only in $p$. The same holds for $q$. So $L$ is neither $T_p$ nor $T_q$, and $i_p(F, L) = i_q(F, L) = 1$. Since the sum is $3$, there is a third point $s$ with $i_s(F, L) = 1$, different from $p$ and $q$.

Let $G = L^2$ and $H = T_pT_qT_s$. The common points of $F$ and $G$ are $p$, $q$, $s$, each with the number $2$. At these points $i(F, H) \ge 2$. So by @cor:bzt-noether-smooth $H = AF + BL^2$ with $A \in k$ and $B$ a linear form or $0$. Here $B \ne 0$, because $F$ does not divide a product of three lines. By rules 6 and 7
$$ i_x(F, B) + 2\,i_x(F, L) = i_x(F, H) $$
for every point $x$. At $x = p$ this gives $i_p(F, B) \ge 3 - 2 = 1$, and in the same way $i_q(F, B) \ge 1$. So $B$ is the line $L$ up to a factor. At $x = s$ we get $i_s(F, H) = 3$. The lines $T_p$ and $T_q$ do not pass through $s$. So $i_s(F, T_s) = 3$, and $s$ is a flex.
:::

::: solution exr:bzt-dual-degree
By @cor:bzt-smooth-irreducible $F$ is irreducible. Let $C = V(F)$, and let $T_p$ be the tangent line at $p$. The map $\gamma : C \to \check{\mathbb{P}}^2$, $p \mapsto T_p = [F_x(p) : F_y(p) : F_z(p)]$ is a morphism. Its image is closed (@thm:mrat-complete), so it is $C^*$.

*Lines with two points of contact.* We use @exr:tspc-biduality. For all $p \in C$ outside a finite set $E$ the point $T_p$ is smooth on $C^*$, and the tangent space of $C^*$ there is contained in the line $p^\vee$ of all lines through $p$. The curve $C^*$ is not a point: otherwise all $T_p$ would be one line $T$, and $C \subseteq T$. So $\dim C^* = 1$, and the tangent line of $C^*$ at $T_p$ is $p^\vee$ for $p \notin E$. If $T_p = T_q$ with $p, q \notin E$, then $p^\vee = q^\vee$, and $p = q$.

*A general point.* The curve has finitely many flexes (@cor:bzt-flexes). Let $a \in \mathbb{P}^2$ lie neither on $C$ nor on the tangent lines at the flexes and at the points of $E$. These points $a$ form a nonempty open set. The form $F_a$ is the derivative of $F$ in the direction $a$. It is not $0$: otherwise we take coordinates with $a = [1 : 0 : 0]$, and $F$ depends on $y$ and $z$ only. Then it is a product of $d \ge 2$ linear forms, but it is irreducible. The degree of $F_a$ is $d - 1$, so $F$ does not divide it. By @thm:bzt-bezout $\sum_p i_p(F, F_a) = d(d - 1)$.

A point $p \in C$ is a zero of $F_a$ exactly when $a \in T_p$. In this case choose coordinates with $p = [0 : 0 : 1]$, $a = [1 : 0 : 0]$ and $T_p : y = 0$. Then $F_a = F_x$. As in the proof of @cor:bzt-flexes let $y = \varphi(x)$ be the power series of $C$ at $p$. Its order is $2$, because $p$ is not a flex. On $C$ we have $f_x = -f_y\varphi'$ with $f_y(p) \ne 0$. So $i_p(F, F_a) = 1$.

*The count.* So there are exactly $d(d - 1)$ points $p \in C$ with $a \in T_p$. Their tangent lines are different: if $T_p = T_q$ with $p \ne q$, then $p \in E$ or $q \in E$, and $a$ is not on this line. Therefore the line $a^\vee$ in $\check{\mathbb{P}}^2$ meets $C^*$ in exactly $d(d - 1)$ points. This holds for all $a$ in a nonempty open set, and by @prop:bzt-linear-section $\deg C^*$ is the number for a general line. Two nonempty open subsets of $\mathbb{P}^2$ have a common point, so $\deg C^* = d(d - 1)$.
:::

::: solution exr:bzt-plucker
We keep the notation of the last solution, and $C_0$ is the set of the smooth points of $C$. Let $\Omega = k[[x, y]]$. If $i_p(f, g)$ is finite, it is also $\dim_k \Omega/(f, g)$, because $\mathfrak{m}^N \subseteq (f, g)$ for some $N$, and $\mathcal{O}/\mathfrak{m}^N = \Omega/(x, y)^N$.

*Part 1.* The variety $C_X$ of @exr:tspc-biduality is an irreducible curve here, and it contains the set of the pairs $(p, T_p)$ with $p \in C_0$ as an open subset. So $C^*$ consists of the lines $T_p$ with $p \in C_0$ and of finitely many other lines. There are finitely many flexes: at a smooth point the proof of @cor:bzt-flexes gives $h_F(x, \varphi, 1) = (d - 1)^2f_y^3\varphi''$, and this is not $0$. Otherwise $\varphi$ would be linear, and since $\varphi$ has order at least $2$, it would be $0$. Then the tangent would be a component.

Choose $a$ outside $C$, outside the tangent lines at the flexes, at the points of $E$ and at the singular points, and outside the finitely many other lines in $C^*$. As before $\sum_p i_p(F, F_a) = d(d - 1)$. A point $p \in C_0$ occurs exactly when $a \in T_p$, and then the number is $1$. Each singular point occurs too, because all derivatives are $0$ there. We compute its number.

Let $p$ be the origin and $a = [1 : 0 : 0]$, so that $F_a = F_x$ and the line $y = 0$ through $p$ and $a$ is not a tangent at $p$. Let $q$ be the lowest part of $f$, of degree $2$. It contains $x^2$ with a coefficient that is not $0$. So $q_x$ is the lowest part of $f_x$, of degree $1$.

- Let $p$ be a node. If $q_x$ divided $q$, then by $2q = xq_x + yq_y$ it would divide $yq_y$. It is not proportional to $y$, so $q_y$ would be a multiple of $q_x$, and $q$ would be a square. This is false. So there is no common tangent, and $i_p(F, F_a) = 2 \cdot 1 = 2$.
- Let $p$ be a cusp. We may change $x$ into $x + cy$, which keeps $a$ and the line $y = 0$. So let the tangent be $x = 0$, and let $q = x^2$. The coefficient $c_3$ of $y^3$ in $f$ is not $0$, because the tangent has a zero of order exactly $3$ (@exr:pcrv-one-tangent). The curve $f_x = 2x + \cdots$ is smooth at $p$ with the tangent $x = 0$. On it $x = \psi(y)$ with a power series of order at least $2$. In $f(\psi(y), y)$ the term $c_3y^3$ has order $3$, and all others have order at least $4$. So $i_p(F, F_a) = 3$.

Hence exactly $d(d - 1) - 2\delta - 3\kappa$ points $p \in C_0$ have $a \in T_p$. Their tangent lines are different as before, and $a^\vee$ contains none of the finitely many other points of $C^*$. By @prop:bzt-linear-section this number is $\deg C^*$.

*Part 2.* An irreducible conic is smooth, and both sides are $0$. Let $d \ge 3$. By part 1 $F$ does not divide $h_F$, so $\sum_p i_p(F, h_F) = 3d(d - 2)$. A smooth point has the number $i_p(F, T_p) - 2$, by the proof of @cor:bzt-flexes. We show that a node has the number $6$ and a cusp has the number $8$. Put
$$ B = f_{xx}f_y^2 - 2f_{xy}f_xf_y + f_{yy}f_x^2 . $$
By @eq:bzt-hessian-affine, which holds modulo $f$, we have $i_p(F, h_F) = \dim \Omega/(f, B)$.

*A node.* Let the tangents be $y = 0$ and $x = 0$. A node is formally equivalent to $y^2 = x^2$. So $f = gh$ in $\Omega$, where $g$ and $h$ have order $1$ and the lowest parts $y$ and $cx$ with $c \neq 0$. By Hensel's lemma $g$ is a unit times $y - \varphi(x)$, and we move the unit to $h$. So let $g = y - \varphi(x)$, with $\varphi$ of order at least $2$. The order of $f(x, 0) = -\varphi(x)h(x, 0)$ is $3$ by assumption, and $h(x, 0)$ has order $1$. So $\varphi$ has order exactly $2$. On $y = \varphi(x)$ we have $f = 0$. Two derivatives give $B = -f_y^3\varphi''$, as in the proof of @cor:bzt-flexes. Here $f_y = h$ on this branch, of order $1$, and $\varphi''$ has order $0$. So $\Omega/(g, B) = k[[x]]/(x^3)$ has dimension $3$. Since $B$ is symmetric in $x$ and $y$, also $\dim \Omega/(h, B) = 3$. The sequence
$$ 0 \longrightarrow \Omega/(h, B) \xrightarrow{\ g\ } \Omega/(gh, B) \longrightarrow \Omega/(g, B) \longrightarrow 0 $$
is exact. For if $gu = \alpha gh + \beta B$, then $\beta B = 0$ in the domain $\Omega/(g) = k[[x]]$, where $B \ne 0$. So $\beta = g\beta'$ and $u = \alpha h + \beta'B$. Hence the number is $3 + 3 = 6$.

*A cusp.* Let the tangent be $y = 0$. The ring $R = \Omega/(f)$ is isomorphic to $k[[t^2, t^3]] \subset k[[t]]$, because a cusp is formally equivalent to $y^2 = x^3$. For $b \ne 0$ in $R$ we have $\dim R/bR = \operatorname{ord}_t(b)$. Indeed $\dim k[[t]]/bk[[t]] = \operatorname{ord}_t(b)$, and $\dim k[[t]]/R = 1 = \dim bk[[t]]/bR$. Let $x(t)$ and $y(t)$ be the images of $x$ and $y$. The line $y = 0$ has the number $3$ with $f$, and $x = 0$ has the number $2$. So $\operatorname{ord}_t y(t) = 3$ and $\operatorname{ord}_t x(t) = 2$.

We write $f = cy^2 + \cdots$ with $c \ne 0$ and terms of degree at least $3$. So $f_y = 2cy + \cdots$, where the other terms have degree at least $2$ in $x$ and $y$, and so order at least $4$ in $t$. Hence $f_y$ has order $3$. Put $\sigma = y'(t)/x'(t)$, of order $2 - 1 = 1$. From $f(x(t), y(t)) = 0$ we get $f_x + \sigma f_y = 0$. We differentiate this and divide by $x'$:
$$ f_{xx} + 2\sigma f_{xy} + \sigma^2f_{yy} + f_y\,\frac{\sigma'}{x'} = 0 . $$
With $f_x = -\sigma f_y$ we have $B = f_y^2(f_{xx} + 2\sigma f_{xy} + \sigma^2f_{yy}) = -f_y^3\sigma'/x'$. Its order is $9 + 0 - 1 = 8$. So $i_p(F, h_F) = 8$.

*Part 3.* By part 1 the dual $C^*$ has degree $12$. By @cor:bzt-flexes $C$ has $24$ flexes with multiplicity, and each counts once, because no line has a contact of order $4$. A flex tangent has only one contact, since $3 + 2 > 4$. So the $24$ tangents are different, and $C^*$ has $24$ cusps. Let $\delta$ be the number of its nodes. The curve $C^*$ is irreducible, and its dual is $C$ (@exr:tspc-biduality), of degree $4$. By part 1 for $C^*$
$$ 4 = 12 \cdot 11 - 2\delta - 3 \cdot 24 . $$
So $\delta = 28$. The solution does not prove the statement on the singular points of $C^*$ that part 3 permits us to use. For the formulas of Plücker see Chapter 9 of the book of Brieskorn and Knörrer [@brieskornknorrer1986].
:::

::: solution exr:bzt-cayley-bacharach
Since $\Gamma$ is finite, $F$ and $G$ have no common factor. By @thm:bzt-bezout all $de$ numbers are $1$. So $(F, G)_p$ is the maximal ideal of $\mathcal{O}_p$ for $p \in \Gamma$, and by @thm:bzt-noether a form lies in $(F, G)$ exactly when it vanishes on $\Gamma$.

*Part 1.* Suppose that $H$ has degree $s$, vanishes on $\Gamma \setminus \{ p \}$, and $H(p) \ne 0$. Let $\ell_1, \ell_2$ be independent linear forms that vanish at $p$. Then $\ell_iH$ vanishes on $\Gamma$, so $\ell_iH = A_iF + B_iG$ with $\deg A_i = s + 1 - d = e - 2$ or $A_i = 0$. From
$$ (\ell_2A_1 - \ell_1A_2)F = (\ell_1B_2 - \ell_2B_1)G $$
we see that $G$ divides the first bracket. This bracket is $0$ or has degree $e - 1 < e$. So it is $0$, and so is the second. Hence $\ell_1$ divides $A_1$ and $B_1$, and $H \in (F, G)$ vanishes at $p$, a contradiction.

*Part 2.* Let $L$ be a linear form without a zero on $\Gamma$. Let $B_m \subseteq k^\Gamma$ be the space of the functions $H/L^m$ on $\Gamma$ with $H \in S_m$. The kernel of $S_m \to B_m$ is $(F, G)_m$, the part of degree $m$ of the ideal. So $\dim B_m = \dim A_m$ with $A = S/(F, G)$. Put $D(j) = \frac{1}{2}(j + 1)(j + 2)$ and $D^+(j) = \dim S_j$, which is $D(j)$ for $j \ge 0$ and $0$ for $j < 0$. By @eq:bzt-koszul
$$ \dim B_m = D^+(m) - D^+(m - d) - D^+(m - e) + D^+(m - d - e) . $$
For every integer $j$ we have $D(-3 - j) = D(j)$ and $D(-1) = D(-2) = 0$. So $D^+(j) + D^+(-3 - j) = D(j)$. The four arguments for $m = s - h$ are, in the reverse order, $-3 - h$, $-3 - (h - d)$, $-3 - (h - e)$ and $-3 - (h - d - e)$. Therefore
$$ \dim B_h + \dim B_{s - h} = D(h) - D(h - d) - D(h - e) + D(h - d - e) = de , $$
by the computation in the proof of @lem:bzt-graded, which holds for all integers $h$.

For $h = 0$ this gives $\dim B_s = de - 1$. So $B_s$ is the kernel of a linear form $v \mapsto \sum_p \lambda_pv_p$ on $k^\Gamma$. All $\lambda_p$ are different from $0$. For if $\lambda_p = 0$, the function that is $1$ at $p$ and $0$ at the other points lies in $B_s$, against part 1. So
$$ \langle u, v \rangle = \sum_{p \in \Gamma} \lambda_pu_pv_p $$
is a nondegenerate symmetric bilinear form on $k^\Gamma$. If $u \in B_h$ and $v \in B_{s - h}$, then $uv \in B_s$, so $\langle u, v \rangle = 0$. By the dimensions $B_{s - h}$ is the whole orthogonal space of $B_h$, and conversely.

The first number in the exercise is $\dim(B_h \cap k^{\Gamma''})$, where $k^{\Gamma''}$ is the space of the functions that are $0$ on $\Gamma'$. Let $W$ be the image of $B_{s - h}$ under the restriction of functions to $\Gamma''$. Its dimension is the number of independent conditions that $\Gamma''$ imposes on the forms of degree $s - h$. A function $u \in k^{\Gamma''}$ is orthogonal to $W$ exactly when it is orthogonal to $B_{s - h}$, that is, when $u \in B_h$. The form is nondegenerate on $k^{\Gamma''}$ too. So $\dim(B_h \cap k^{\Gamma''}) = |\Gamma''| - \dim W$.

*Part 3.* For $d = e = 3$ we have $s = 3$. By part 1 a cubic $H$ through eight points of $\Gamma$ vanishes on $\Gamma$. So $H \in (F, G)$, and $H = aF + bG$ with $a, b \in k$.

The solution covers only pairs of curves with $de$ different common points. For points with multiplicity one replaces subsets by ideals, and this is in the paper of Eisenbud, Green and Harris [@eisenbudgreenharris1996].
:::

::: solution exr:bzt-compute
In one run with $20000$ pairs the test of the program found the following numbers.

| Number | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- |
| Pairs | $19789$ | $209$ | $2$ | $0$ |

*Proof.* Let $f = y^2 + c_1$ and $g = y^2 + c_2$ be the equations with $z = 1$, and $c = c_1 - c_2$. If $c = 0$, the curves are equal and the number is $\infty$. Otherwise $i_0(f, g) = i_0(f, c)$. Over an algebraically closed field $c$ is a product of three linear forms in $x$ and $y$. For the line $y = 0$ the number is the order $3$ of $f(x, 0)$. Every other line through the origin is not a tangent of the cusp, so its number is $2$. So
$$ i_0(f, g) = 6 + \mu , $$
where $\mu$ is the exponent of the highest power of $y$ that divides $c$. If the coefficients of $x^3$ in $c_1$ and $c_2$ are different, then $\mu = 0$. This is the case for $99$ of $100$ pairs, on average. The value $7$ needs one equation between the coefficients, $8$ needs two, and $9$ needs three. The expected shares are about $1/100$, $1/10^4$ and $1/10^6$. So $9$ is possible, but the program will seldom find it.
:::

::: solution exr:bzt-lean
Mathlib knows that the resultant is $0$ exactly when one polynomial is not $0$ and they are not coprime. So we have to connect this with a common factor. If $f$ and $g$ are not coprime, their greatest common divisor is not a unit, and it is not $0$ because $f \ne 0$. So it has positive degree. Conversely, a common divisor of coprime polynomials is a unit, and a unit has degree $0$.

```lean
import Mathlib.RingTheory.Polynomial.Resultant.Basic

open Polynomial

example {k : Type*} [Field k] {f g : k[X]} (hf : f ≠ 0) :
    f.resultant g = 0 ↔ ∃ h : k[X], 0 < h.degree ∧ h ∣ f ∧ h ∣ g := by
  classical
  rw [resultant_eq_zero_iff]
  constructor
  · rintro ⟨-, hn⟩
    have hu : ¬IsUnit (EuclideanDomain.gcd f g) := fun h =>
      hn (EuclideanDomain.gcd_isUnit_iff.mp h)
    have h0 : EuclideanDomain.gcd f g ≠ 0 := fun h =>
      hf (EuclideanDomain.gcd_eq_zero_iff.mp h).1
    exact ⟨_, degree_pos_of_ne_zero_of_nonunit h0 hu,
      EuclideanDomain.gcd_dvd_left f g, EuclideanDomain.gcd_dvd_right f g⟩
  · rintro ⟨h, hd, h1, h2⟩
    refine ⟨Or.inl hf, fun hc => ?_⟩
    have := degree_eq_zero_of_isUnit (hc.isUnit_of_dvd' h1 h2)
    exact hd.ne' this
```
:::
