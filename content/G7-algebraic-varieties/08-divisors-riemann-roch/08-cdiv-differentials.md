---
title: Differentials
---

## Differentials of the function field

We want to find the canonical class on a given curve. On $\mathbb{P}^1$ the form of @ex:cdiv-line-form reads a coefficient of an expansion at $\infty$. This is the residue of a differential.

A *derivation* of $k(C)$ is a $k$-linear map $\delta : k(C) \to k(C)$ with $\delta(fg) = f\delta(g) + g\delta(f)$. An example on the line is $d/dt$. The derivations form a vector space over $k(C)$.

::: lemma lem:cdiv-derivations (Derivations of the function field) {lean="none: Mathlib has derivations, but not that the derivations of a function field of transcendence degree 1 form a space of dimension 1, which needs a separating transcendental element"}
The space of the derivations of $k(C)$ has dimension $1$ over $k(C)$.
:::

::: proof
By @lem:vdim-separating there is $x$ such that $k(C)$ is finite and separable over $k(x)$. Then $k(C) = k(x)(y)$ for some $y$ (A5, @thm:sepn-primitive-element). Let $G(x, Y)$ be the minimal polynomial of $y$ over $k(x)$. Then $G_Y(x, y) \ne 0$. For a derivation $\delta$, $0 = \delta(G(x, y)) = G_x(x, y)\delta(x) + G_Y(x, y)\delta(y)$. So $\delta(x)$ determines $\delta(y)$, and with it $\delta$. The dimension is at most $1$.

Conversely, for $a \in k(x)[Y]$ put $\delta(a(x, y)) = a_x(x, y) - a_Y(x, y) \, G_x(x, y)/G_Y(x, y)$. If $a(x, y) = 0$, then $a = bG$. In this case $a_x(x, y) = b(x, y)G_x(x, y)$ and $a_Y(x, y) = b(x, y)G_Y(x, y)$, and the right side is $0$. So $\delta$ is well defined. It is a derivation with $\delta(x) = 1$.
:::

::: definition def:cdiv-differential (Rational differential)
A **rational differential** on $C$ is a $k(C)$-linear map from the space of the derivations of $k(C)$ to $k(C)$. For $f \in k(C)$ the differential $df$ is the map $\delta \mapsto \delta(f)$.
:::

::: lean def:cdiv-differential
:::

By the lemma the rational differentials form a vector space of dimension $1$ over $k(C)$. We have $d(fg) = f \, dg + g \, df$, and $dc = 0$ for $c \in k$. If $dx \ne 0$, then every rational differential is $f \, dx$ with exactly one $f \in k(C)$. In characteristic $0$, $dx \ne 0$ for every $x$ that is not constant, since $k(C)$ is separable over $k(x)$. In characteristic $p > 0$, $d(x^p) = px^{p - 1}dx = 0$.

::: lemma lem:cdiv-uniformizer-differential (Differentials at a point) {lean="none: Mathlib has no Taylor series in a uniformizer at a point of a curve, so the differential of f in terms of dt has no statement there"}
Let $t$ be a uniformizer at $p \in C$.

1. $dt \ne 0$.
2. Let $f$ be regular at $p$ with the Taylor series $\sum_n c_nt^n$. Then $df = h \, dt$, where $h$ is regular at $p$ with the Taylor series $\sum_n nc_nt^{n - 1}$.
:::

::: proof
Let $\delta$ be a nonzero derivation. The ring $\mathcal{O}_{C,p}$ is a localization of a ring $k[y_1, \dots, y_m]$. The finitely many functions $\delta(y_i)$ have orders at least $-N$ at $p$ for some $N \ge 0$. By the rules for products and quotients, $\operatorname{ord}_p\delta(f) \ge -N$ for all $f \in \mathcal{O}_{C,p}$. By @prop:tspc-power-series we have $f = \sum_{n < M}c_nt^n + t^Mh_M$ with $h_M \in \mathcal{O}_{C,p}$ for each $M \ge 1$. So
$$ \delta(f) = \Bigl( \sum_{n < M}nc_nt^{n - 1} + Mt^{M - 1}h_M \Bigr) \delta(t) + t^M\delta(h_M) . $$ {#eq:cdiv-derivation-series}
If $\delta(t) = 0$, then $\operatorname{ord}_p\delta(f) \ge M - N$ for all $M$. So $\delta(f) = 0$ for all $f \in \mathcal{O}_{C,p}$, and $\delta = 0$, which is false. This proves part 1. Now replace $\delta$ by $\delta/\delta(t)$, so $\delta(t) = 1$ and $df = \delta(f)dt$. By @eq:cdiv-derivation-series $\delta(f) - \sum_{n < M}nc_nt^{n - 1}$ has order at least $M - 1 - N$ for every $M$. For large $M$ this shows that $\delta(f)$ is regular and has the claimed series.
:::

Let $\omega \ne 0$ be a rational differential and $\omega = h \, dt$ with a uniformizer $t$ at $p$. We put $\operatorname{ord}_p\omega = \operatorname{ord}_ph$. If $s$ is another uniformizer, then $s = c_1t + \dots$ with $c_1 \ne 0$. By part 2 $ds = h'dt$ with $h'(p) = c_1 \ne 0$. So the order does not depend on $t$. We say that $\omega$ is *regular* at $p$ if $\operatorname{ord}_p\omega \ge 0$.

Only finitely many of these orders are not $0$. For let $\omega = f \, dx$, and let $\delta$ be the derivation with $\delta(x) = 1$. Let $k[y_1, \dots, y_m]$ be the ring of an affine open subset $U$ of $C$ on which $x$ is regular. Outside a finite subset of $U$ all $\delta(y_i)$ are regular. For such a point $p$, $\delta$ maps $\mathcal{O}_{C,p}$ to itself. Let $s$ be a uniformizer at $p$ and $dx = a \, ds$. Then $a$ is regular at $p$ by the lemma. The function $1/a = \delta(s)$ is regular at $p$ too, so $\operatorname{ord}_p dx = 0$. So we have a divisor
$$ \operatorname{div}\omega = \sum_{p \in C}(\operatorname{ord}_p\omega) \, p , \qquad \operatorname{div}(f\omega) = \operatorname{div} f + \operatorname{div}\omega . $$ {#eq:cdiv-differential-divisor}
The divisors of the nonzero differentials form one class.

::: example ex:cdiv-cubic-differential (A differential without zeros and poles)
On $y^2 = x^3 - x$ with $\operatorname{char} k \ne 2$ we have $2y \, dy = (3x^2 - 1)dx$. Let $\omega = dx/y$. At a point $(a, b)$ with $b \ne 0$ the function $x - a$ is a uniformizer and $y$ is not $0$. So the order of $\omega$ is $0$. At a point with $y = 0$ the function $y$ is a uniformizer. There $\omega = 2 \, dy/(3x^2 - 1)$ has order $0$, since the root $x$ of $x^3 - x$ is simple. At $O$ we have $x = w^{-2}(1 + wv)$, and $wv$ has order $4$. So $dx = (-2w^{-3} + \dots)dw$ has order $-3$, like $y$. The order of $\omega$ is $0$ again. Hence $\operatorname{div}(dx/y) = 0$.
:::

## Residues

Let $\omega = h \, dt$ at $p$. If $h$ has a pole of order $N$ at $p$, then $t^Nh$ has a Taylor series. So $h$ has a Laurent series $\sum_{n \ge -N}a_nt^n$ with coefficients in $k$. For all $n \ne -1$ the term $t^ndt$ is a multiple of $d(t^{n + 1})$, if $\operatorname{char} k = 0$. The coefficient $a_{-1}$ remains.

::: definition def:cdiv-residue (Residue)
Let $\operatorname{char} k = 0$. The **residue of a rational differential** $\omega = h \, dt$ at $p$ is $\operatorname{Res}_p\omega = a_{-1}$, the coefficient of $t^{-1}$ in the Laurent series of $h$ in a uniformizer $t$ at $p$.
:::

::: lean def:cdiv-residue
:::

::: lemma lem:cdiv-residue (The residue does not depend on $t$) {lean="none: Mathlib has Laurent series, but not the invariance of the residue under a change of the variable s = c_1 t + c_2 t^2 + ..."}
Let $\operatorname{char} k = 0$. Let $s = c_1t + c_2t^2 + \dots \in k[[t]]$ with $c_1 \ne 0$, and let $s'$ be its derivative. If the Laurent series $h = \sum a_nt^n$ and $\sum b_ns^n$ satisfy $h = s' \sum b_ns^n$, then $a_{-1} = b_{-1}$.
:::

::: proof
The derivative of a Laurent series in $t$ has no term $t^{-1}$. For $n \ne -1$ we have $s^ns' = (s^{n + 1}/(n + 1))'$, so this series has no term $t^{-1}$. For $n = -1$ write $s = tv$, where $v$ is a power series with $v(0) = c_1$. Then $s'/s = 1/t + v'/v$, and $v'/v$ is a power series. So the coefficient is $1$. The terms with $n \ge 0$ together are a power series. Hence $a_{-1} = b_{-1}$.
:::

Let $s$ be another uniformizer in $\mathcal{O}_{C,p}$. By @lem:cdiv-uniformizer-differential $ds = s'dt$, so the lemma shows that $\operatorname{Res}_p\omega$ is well defined. It is $0$ if $\omega$ is regular at $p$. The lemma also allows a series $s$ that is not a function on $C$. We need this in the next proof.

::: proposition prop:cdiv-residues (Residue theorem) {lean="none: Mathlib has no residues of rational differentials at the points of a curve, so the residue theorem has no statement there"}
Let $\operatorname{char} k = 0$. For every rational differential $\omega$ on a smooth projective curve $C$ we have $\sum_{p \in C}\operatorname{Res}_p\omega = 0$.
:::

::: proof
*The line.* A function $f \in k(t)$ is a linear combination of the functions $t^j$ with $j \ge 0$ and $(t - a)^{-j}$ with $j \ge 1$. Except for $j = 1$ in the second family, $f \, dt = dF$ for a function $F$, and all residues are $0$. The differential $dt/(t - a)$ has the residue $1$ at $a$. At $\infty$ let $u = 1/t$. Then $dt = -u^{-2}du$, and $dt/(t - a) = -u^{-1}(1 - au)^{-1}du$ has the residue $-1$. It is regular elsewhere.

*Reduction to the line.* Let $x \in k(C)$ be not constant, and consider it as a morphism $x : C \to \mathbb{P}^1$. Let $\omega = f \, dx$ and let $\operatorname{Tr}$ be the [[field-trace|trace]] of $k(C)$ over $k(x)$. We show for each $q \in \mathbb{P}^1$
$$ \sum_{p \in x^{-1}(q)}\operatorname{Res}_p(f \, dx) = \operatorname{Res}_q(\operatorname{Tr}(f) \, dx) . $$ {#eq:cdiv-trace-residue}
The sum over all $q$ is then $0$ by the first part. Let $s \in k(x)$ be a uniformizer at $q$. The differential $dx$ is a product of $ds$ and a function in $k(x)$, and $\operatorname{Tr}$ is linear over $k(x)$. So we may replace $f \, dx$ by $h \, ds$ in @eq:cdiv-trace-residue.

*Local form of the trace.* Let $p \in x^{-1}(q)$ and $e = e_p$. A uniformizer $t$ at $p$ gives $s = t^ev$, where $v$ is a power series in $t$ with $v(0) \ne 0$. In characteristic $0$ such a series has an $e$-th root: $k$ is algebraically closed, and we find the coefficients of the root one after the other, dividing by $e$ each time. So there is a power series $\tau = \tau_p$ in $t$ of order $1$ with $\tau^e = s$. Let $h = \sum_jb_j\tau^j$ be the Laurent series of $h$ in $\tau$ at $p$. We claim
$$ \operatorname{Tr}(h) = \sum_{p \in x^{-1}(q)} \ \sum_i e_p \, b_{ie_p}^{(p)}s^i $$ {#eq:cdiv-trace-series}
as Laurent series in $s$. Both sides are compatible with multiplication by powers of $s$, so we may suppose that $h$ is regular at all points over $q$. We use the ring $B_q$ in the proof of @thm:cdiv-degree. It is free over $\mathcal{O}_{\mathbb{P}^1,q}$, and $h \in B_q$. So $\operatorname{Tr}(h)$ modulo $s^M$ is the trace of the multiplication by $h$ on the free module $B_q/s^MB_q$ over $k[s]/(s^M)$. By the Chinese remainder theorem this module is the product of the rings $\mathcal{O}_{C,p}/(t^{Me_p}) = k[\tau]/(\tau^{Me_p})$. The powers $1, \tau, \dots, \tau^{e_p - 1}$ are a basis over $k[s]/(s^M)$. Multiplication by $\tau^j$ moves these basis elements to multiples of other basis elements if $e_p$ does not divide $j$, and its trace is $0$. If $j = ie_p$, it is multiplication by $s^i$ with the trace $e_ps^i$. This proves @eq:cdiv-trace-series modulo $s^M$ for every $M$.

*End.* The right side of @eq:cdiv-trace-residue is the coefficient of $s^{-1}$ in @eq:cdiv-trace-series, the sum of the numbers $e_pb_{-e_p}^{(p)}$. On the left, $ds = e\tau^{e - 1}\tau'dt$. So $h \, ds$ belongs to the series $\sum_jeb_j\tau^{j + e - 1}$ in $\tau$, and by @lem:cdiv-residue its residue is the coefficient with $j = -e$. This is $eb_{-e}$.
:::

::: proposition prop:cdiv-canonical (Differentials give the canonical class) {lean="none: Mathlib has no residues of rational differentials at the points of a curve and no duality of repartitions, so this statement is not there"}
Let $\operatorname{char} k = 0$, and let $\omega \ne 0$ be a rational differential on $C$. The map
$$ r \mapsto \sum_{p \in C}\operatorname{Res}_p(r_p \, \omega) $$ {#eq:cdiv-residue-pairing}
is a nonzero element of $\Omega$, and its divisor in the sense of @lem:cdiv-form-divisor is $\operatorname{div}\omega$. So $\operatorname{div}\omega$ is a canonical divisor, and every canonical divisor is of this form.
:::

::: proof
For almost all $p$ both $r_p$ and $\omega$ are regular at $p$, so the sum is finite. It is $k$-linear in $r$. For $r = f \in k(C)$ it is $0$ by the residue theorem for $f\omega$. If $r \in \mathcal{R}(\operatorname{div}\omega)$, then every $r_p\omega$ is regular at $p$, and the sum is $0$. So the map lies in $\Omega(\operatorname{div}\omega)$.

Let $D$ be a divisor that is not $\le \operatorname{div}\omega$. Then $n_p(D) \ge m + 1$ at some point $p$, where $m = \operatorname{ord}_p\omega$. Let $t$ be a uniformizer at $p$ and $\omega = (ct^m + \dots)dt$ with $c \ne 0$. The repartition $r$ with $r_p = t^{-m - 1}$ and $0$ elsewhere lies in $\mathcal{R}(D)$, and the map has the value $c \ne 0$ at $r$. So it is not in $\Omega(D)$. Hence $\operatorname{div}\omega$ is the largest divisor for this map, and it is a canonical divisor. The canonical divisors form one class, and the divisors $\operatorname{div}(f\omega)$ are this class.
:::

So in characteristic $0$ the space $L(\operatorname{div}\omega)$ corresponds to the space of the differentials without poles, by $f \mapsto f\omega$. Its dimension is the genus. On the cubic this space is $k \cdot dx/y$. The residues of $r_O \, dx/y$ and $r_p \, dx/y$ give the condition $a + b = 0$ of @ex:cdiv-cubic-condition.

What fails if $\operatorname{char} k = p > 0$? In @lem:cdiv-residue we divided by $n + 1$, which can be $0$ in $k$. And a series $s = t^ev$ need not have an $e$-th root if $p$ divides $e$. Both propositions remain true. In @exr:cdiv-tate you prove by another method that $a_{-1}$ does not depend on $t$ and that the sum of the residues is $0$ in every characteristic. The proof of @prop:cdiv-canonical then works without change.

## Plane curves

The next theorem holds in every characteristic, and its proof does not use differentials.

::: theorem thm:cdiv-plane-genus (Genus of a smooth plane curve) {lean="none: Mathlib has no Riemann-Roch theorem and no differentials on plane curves with their divisors, so the genus formula has no statement there"}
Let $F$ be a smooth form of degree $d \ge 1$ in three variables, let $C = V(F) \subseteq \mathbb{P}^2$, and let $H$ be a line section of $C$. The genus of $C$ is
$$ g = \frac{(d - 1)(d - 2)}{2} , $$ {#eq:cdiv-plane-genus}
and $(d - 3)H$ is a canonical divisor.
:::

::: proof
By @cor:bzt-smooth-irreducible $C$ is irreducible, and $I(C) = (F)$ (@prop:tspc-smooth-form). Let $L$ be a linear form that is not $0$ on all of $C$. We may take $H = \operatorname{div} L$. Then $\deg H = d$.

*Step 1. The spaces $L(mH)$ for $m \ge 0$.* A form $G \in S_m$ gives the function $G/L^m \in L(mH)$. This function is $0$ exactly if $F$ divides $G$. We show that every nonzero $f \in L(mH)$ is of this form. Write $f = A/B$ with forms $A$ and $B$ of the same degree $b$, where $B$ is not $0$ on all of $C$ (@prop:mrat-function-field). If $b = 0$, we multiply both by $L$, so $b \ge 1$. By hypothesis $\operatorname{div}(AL^m) - \operatorname{div} B = \operatorname{div} f + mH \ge 0$. This means $i_p(F, AL^m) \ge i_p(F, B)$ at every $p \in C$. The form $F$ is irreducible and does not divide $B$, so $F$ and $B$ have no common factor. All points of $C$ are smooth on $F$. By @cor:bzt-noether-smooth
$$ AL^m = PF + QB $$ {#eq:cdiv-noether}
with forms $P$ and $Q$, and $\deg Q = m$. On $C$ this gives $f = A/B = Q/L^m$.

*Step 2. The genus.* By step 1, $l(mH) = \dim S_m - \dim S_{m - d}$, where $S_j = 0$ for $j < 0$. For $m \ge d - 2$ the formula $\dim S_{m - d} = (m - d + 1)(m - d + 2)/2$ holds, also for $m = d - 1$ and $m = d - 2$, where both sides are $0$. So
$$ l(mH) = \frac{(m + 1)(m + 2) - (m - d + 1)(m - d + 2)}{2} = dm + 1 - \frac{(d - 1)(d - 2)}{2} . $$ {#eq:cdiv-plane-count}
Since $\deg mH = dm$, part 2 of Riemann's theorem for large $m$ gives the genus.

*Step 3. The canonical class.* The degree of $(d - 3)H$ is $d(d - 3) = (d - 1)(d - 2) - 2 = 2g - 2$. If $d \ge 3$, then $l((d - 3)H) = \dim S_{d - 3} = (d - 2)(d - 1)/2 = g$ by step 1. If $d \le 2$, then $g = 0$. In both cases $l((d - 3)H) \ge g$, and @lem:cdiv-canonical-test applies.
:::

The number $g$ is the count of the monomials in @fig:cdiv-genus-table. By @prop:cdiv-plane-differentials below, the products of these monomials with one differential are a basis of the differentials without poles.

::: figure fig:cdiv-genus-table {fig=g7-cdiv-genus-table width=0.95}
The genus of a smooth plane curve of degree $d$ is the number of the monomials $x^iy^j$ with $i + j \le d - 3$. For $d = 1, \dots, 7$ it is $0, 0, 1, 3, 6, 10, 15$. The numbers $2, 4, 5, 7, 8, 9$ do not occur.
:::

The curve $y^2 = x^5 - 1$ with $\operatorname{char} k \ne 2, 5$ has genus $2$. So it is not isomorphic to a smooth plane curve.

::: proposition prop:cdiv-plane-differentials (Differentials on a plane curve) {lean="none: Mathlib has no differentials on plane curves with their divisors, so the differential dx/f_y has no statement there"}
Let $C = V(F)$ be as in @thm:cdiv-plane-genus, and suppose that $z$ does not divide $F$. Let $f(x, y) = F(x, y, 1)$ and $H_\infty = \operatorname{div} z$. Then $f_x \, dx = -f_y \, dy$ on $C$, and the differential
$$ \omega = \frac{dx}{f_y} = -\frac{dy}{f_x} $$ {#eq:cdiv-plane-differential}
has the divisor $(d - 3)H_\infty$. The differentials without poles are the $h\omega$, where $h$ is a polynomial in $x$ and $y$ of degree at most $d - 3$.
:::

::: proof
The first equation is $df = 0$. The functions $f_x$ and $f_y$ are not both $0$ on $C$, so at least one of the two expressions in @eq:cdiv-plane-differential makes sense, and they agree if both do. Let $p = (a, b)$ be a point of the affine curve. If $f_y(p) \ne 0$, then the tangent line at $p$ is not $x = a$, and $x - a$ is a uniformizer (@thm:pcrv-dvr). So $\operatorname{ord}_p\omega = 0$. If $f_y(p) = 0$, then $f_x(p) \ne 0$, and $y - b$ is a uniformizer. Again $\operatorname{ord}_p\omega = 0$.

Let $p \in C$ be a point with $z = 0$ and $x \ne 0$. Put $u = z/x$ and $v = y/x$ there, so in the affine coordinates $x = 1/u$ and $y = v/u$. The curve has the equation $\tilde f(u, v) = F(1, v, u) = u^df(1/u, v/u)$ there. Hence $\tilde f_v = u^{d - 1}f_y$, and
$$ \omega = \frac{dx}{f_y} = \frac{-u^{-2} \, du}{u^{1 - d}\tilde f_v} = -u^{d - 3} \, \frac{du}{\tilde f_v} . $$ {#eq:cdiv-differential-infinity}
By the first part of the proof $du/\tilde f_v$ has order $0$ at $p$. So $\operatorname{ord}_p\omega = (d - 3)\operatorname{ord}_pu$, and $\operatorname{ord}_pu$ is the coefficient of $p$ in $H_\infty$. If $\tilde f_v = 0$ on $C$, use $-dv/\tilde f_u$ in place of $du/\tilde f_v$; the calculation with $dy$ and $f_x$ is similar. If $x = 0$ at $p$, then $y \ne 0$, and we exchange $x$ and $y$.

A differential $h\omega$ has no pole if and only if $h \in L((d - 3)H_\infty)$. If $d \ge 3$, then by step 1 of the last proof with $L = z$ these are the $G/z^{d - 3}$ with forms $G$ of degree $d - 3$, that is, the polynomials $h(x, y)$ of degree at most $d - 3$. If $d \le 2$, both sets are $\{ 0 \}$.
:::

::: example ex:cdiv-fermat-quartic (The Fermat quartic)
Let $F = x^4 + y^4 + z^4$ and $\operatorname{char} k \ne 2, 3$. The partial derivatives $4x^3, 4y^3, 4z^3$ have no common zero, so $F$ is a smooth form. The genus is $3$, and $K = H$: the canonical divisors $\ge 0$ are the line sections. So $\varphi_K$ is the inclusion $C \subseteq \mathbb{P}^2$, up to a change of coordinates (@fig:cdiv-canonical). This holds for every smooth plane quartic.

The points of $C$ with $xyz = 0$ are special. There are $4$ with $x = 0$, and $12$ in all. Let $p = [0 : b : c]$ with $b^4 = -c^4$. The tangent line at $p$ is $b^3y + c^3z = 0$, that is, $cy = bz$. On this line $y^4 + z^4 = 0$, so the restriction of $F$ is $x^4$. The tangent meets $C$ only at $p$, and $4p$ is a canonical divisor. The determinant of the second derivatives of $F$ is $12^3x^2y^2z^2$, and its divisor on $C$ is
$$ \operatorname{div}(x^2y^2z^2) = 2 \sum_{xyz(p) = 0}p , \qquad \deg = 6 \cdot 4 = 24 = 2 \cdot 12 . $$ {#eq:cdiv-fermat-flexes}
So each of the $12$ flexes counts twice in $24$.
:::

::: figure fig:cdiv-canonical {fig=g7-cdiv-canonical width=0.62}
The real points of a smooth plane quartic and a line. The four points of the line form a canonical divisor, and the map $\varphi_K$ is the inclusion of the curve in the plane. For other quartics or lines some of the four points are not real.
:::

::: check chk:cdiv-differentials
1. Find the divisor of $dy$ on $y^2 = x^3 - x$, with $\operatorname{char} k \ne 2, 3$.
2. Find all residues of $\omega = \frac{dt}{t^2 - 1}$ on $\mathbb{P}^1$ in characteristic $0$.
3. Let $p$ be one of the $12$ special points of the Fermat quartic. Find $l(4p)$ and $l(3p)$.
:::
