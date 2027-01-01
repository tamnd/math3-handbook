---
title: Segre's theorem
---

A conic of $\mathbf{P}^2(\mathbb{F}_q)$ is an oval by @prop:fnpl-conic-oval. The definition of an oval uses only points and lines, and a conic is given by an equation of degree $2$. In 1955 Beniamino Segre proved that for odd $q$ the two notions agree [@segre1955]. The proof below uses his lemma on the tangents at three points of an oval, and then a computation in coordinates. In this section $q$ is a prime power, and $O$ is an oval of $\mathbf{P}^2(\mathbb{F}_q)$.

## The lemma of tangents

We need one fact about the product of all nonzero elements of a field.

::: lemma lem:fnpl-wilson (The product of the units) {lean="none: Mathlib has the statement for the integers modulo a prime as ZMod.wilsons_lemma; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
The product of all elements of $\mathbb{F}_q^\times$ is $-1$.
:::

::: proof
The group $\mathbb{F}_q^\times$ has $q - 1$ elements, so $\lambda^{q - 1} = 1$ for each $\lambda \in \mathbb{F}_q^\times$. So the polynomial $x^{q - 1} - 1$ has the $q - 1$ different roots $\lambda \in \mathbb{F}_q^\times$, and $x^{q - 1} - 1 = \prod_{\lambda} (x - \lambda)$. Compare the constant terms: $-1 = (-1)^{q - 1} \prod_\lambda \lambda$. If $q$ is odd, then $(-1)^{q - 1} = 1$. If $q$ is even, then $-1 = 1$. In both cases $\prod_\lambda \lambda = -1$.
:::

We write a line of $\mathbf{P}^2(\mathbb{F}_q)$ as the zero set of a nonzero linear form $u(x) = u_1 x_1 + u_2 x_2 + u_3 x_3$. The form is fixed by the line up to a nonzero factor. For a point $X$ of $O$ we write $x$ for a vector of $X$ and $t_X$ for a linear form whose zero set is the tangent at $X$.

::: lemma lem:fnpl-tangents (Segre's lemma of tangents) {lean="none: this library has not stated it yet"}
Let $X_1, X_2, X_3$ be three different points of an oval $O$ of $\mathbf{P}^2(\mathbb{F}_q)$, with vectors $x_1, x_2, x_3$ and tangent forms $t_1, t_2, t_3$. Then
$$ t_1(x_2) \, t_2(x_3) \, t_3(x_1) = t_1(x_3) \, t_2(x_1) \, t_3(x_2) , $$ {#eq:fnpl-tangents}
and these six numbers are not $0$.
:::

::: proof
The tangent at $X_i$ meets $O$ only in $X_i$, so $t_i(x_j) \ne 0$ for $j \ne i$. Both sides of @eq:fnpl-tangents have each vector $x_j$ and each form $t_i$ once. So a nonzero factor on a vector or on a form multiplies both sides by the same number, and the claim does not depend on these choices.

The points $X_1, X_2, X_3$ are not on a line, so $x_1, x_2, x_3$ are a basis of $\mathbb{F}_q^3$. Let $M$ be the invertible matrix with the columns $x_1, x_2, x_3$. The projective transformation of $M^{-1}$ maps $O$ onto an oval $O'$ and maps $X_i$ to the point $E_i$ of the vector $e_i$. The tangent of $O'$ at $E_i$ is the zero set of $t_i \circ M$, and $(t_i \circ M)(e_j) = t_i(x_j)$. So @eq:fnpl-tangents for $O$ is the same equation as for $O'$. We may thus assume $x_i = e_i$, and we write the coordinates as $x, y, z$.

The tangent at $E_1 = [1 : 0 : 0]$ passes through $E_1$, so it is $y = k_1 z$ with $k_1 = -t_1(e_3)/t_1(e_2) \ne 0$. In the same way the tangent at $E_2$ is $z = k_2 x$ with $k_2 = -t_2(e_1)/t_2(e_3)$, and the tangent at $E_3$ is $x = k_3 y$ with $k_3 = -t_3(e_2)/t_3(e_1)$. Then
$$ k_1 k_2 k_3 = - \frac{t_1(e_3) \, t_2(e_1) \, t_3(e_2)}{t_1(e_2) \, t_2(e_3) \, t_3(e_1)} , $$
and @eq:fnpl-tangents says exactly that $k_1 k_2 k_3 = -1$.

The lines through $E_1$ are $z = 0$, which is $E_1 E_2$, and the lines $y = \lambda z$ for $\lambda \in \mathbb{F}_q$. The line $y = 0$ is $E_1 E_3$. So the lines $y = \lambda z$ with $\lambda \ne 0$ and $\lambda \ne k_1$ are $q - 2$ lines through $E_1$ that are not tangents and do not contain $E_2$ or $E_3$. Each of them contains exactly one point of $O \setminus \{E_1, E_2, E_3\}$.

Let $P = [p_1 : p_2 : p_3]$ be a point of $O \setminus \{E_1, E_2, E_3\}$. Then $p_3 \ne 0$, since otherwise $P$ is on the line $E_1 E_2$ and three points of $O$ are on a line. In the same way $p_1 \ne 0$ and $p_2 \ne 0$. The point $P$ is on the line $y = (p_2/p_3) z$ through $E_1$. The $q - 2$ points of $O \setminus \{E_1, E_2, E_3\}$ and the $q - 2$ lines above correspond in this way. So $p_2/p_3$ runs once through $\mathbb{F}_q^\times \setminus \{k_1\}$, and by @lem:fnpl-wilson
$$ \prod_P \frac{p_2}{p_3} = \frac{-1}{k_1} . $$
The same argument at $E_2$, with the lines $z = \mu x$, and at $E_3$, with the lines $x = \nu y$, gives
$$ \prod_P \frac{p_3}{p_1} = \frac{-1}{k_2} , \qquad \prod_P \frac{p_1}{p_2} = \frac{-1}{k_3} . $$
Multiply the three equations. On the left each factor is $(p_2/p_3)(p_3/p_1)(p_1/p_2) = 1$. So $1 = -1/(k_1 k_2 k_3)$, and $k_1 k_2 k_3 = -1$.
:::

The proof works for each $q$, odd or even. For $q = 2$ and $q = 3$ the set $O \setminus \{E_1, E_2, E_3\}$ is empty or has one point, and the argument still holds.

::: example ex:fnpl-tangents-conic (The lemma on the conic $C_0$)
Take $X_1 = [1 : 0 : 0]$, $X_2 = [0 : 0 : 1]$ and $X_3 = [1 : t : t^2]$ with $t \ne 0$ on $C_0$. By @prop:fnpl-conic-oval the tangent forms are $t_1 = z$, $t_2 = x$ and $t_3 = t^2 x - 2 t y + z$. Then $t_1(x_2) t_2(x_3) t_3(x_1) = 1 \cdot 1 \cdot t^2$ and $t_1(x_3) t_2(x_1) t_3(x_2) = t^2 \cdot 1 \cdot 1$. The two sides agree.
:::

## The theorem

Here is the plan of the proof.

1. Choose coordinates in which three points of $O$ are $E_1, E_2, E_3$, and scale them so that the tangents there are $y + z = 0$, $z + x = 0$ and $x + y = 0$.
2. For a fourth point $P$ of $O$, apply the lemma of tangents to the triangles $E_1 E_2 P$ and $E_2 E_3 P$. This gives the tangent at $P$.
3. The point $P$ is on its own tangent. Since $2 \ne 0$, this puts $P$ on the conic $y z + z x + x y = 0$.
4. Both $O$ and the conic have $q + 1$ points, so they are equal.

::: theorem thm:fnpl-segre (Segre) {lean="none: Mathlib has no ovals; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Let $q$ be odd. Then each oval of $\mathbf{P}^2(\mathbb{F}_q)$ is a conic.
:::

::: proof
*Step 1.* Let $O$ be an oval, and choose three points of $O$. As in the proof of @lem:fnpl-tangents, a projective transformation moves them to $E_1, E_2, E_3$. The image of a conic is a conic, so it is enough to show that the new oval, again called $O$, is a conic. The tangent forms at $E_1, E_2, E_3$ have the shape
$$ t_1 = a y + b z, \qquad t_2 = c x + d z, \qquad t_3 = e x + f y , $$
with nonzero $a, b, c, d, e, f$. By @lem:fnpl-tangents, $t_1(e_2) t_2(e_3) t_3(e_1) = t_1(e_3) t_2(e_1) t_3(e_2)$, that is $a d e = b c f$. Now change the coordinates by $w = \Delta w'$, where $\Delta = \mathrm{diag}(\delta_1, \delta_2, \delta_3)$ with $\delta_1 = d/c$, $\delta_2 = b/a$ and $\delta_3 = 1$. This is the projective transformation of $\Delta^{-1}$. It fixes $E_1, E_2, E_3$, and a form $t$ becomes $t \circ \Delta$. So the forms become
$$ t_1 = b (y + z), \qquad t_2 = d (x + z), \qquad t_3 = \frac{e d}{c} x + \frac{f b}{a} y = \frac{e d}{c} (x + y) , $$
where the last step uses $a d e = b c f$. So we may assume that the tangents at $E_1, E_2, E_3$ are $y + z = 0$, $z + x = 0$ and $x + y = 0$.

*Step 2.* Let $P = [p_1 : p_2 : p_3]$ be a point of $O \setminus \{E_1, E_2, E_3\}$, and let $u = u_1 x + u_2 y + u_3 z$ be a form of its tangent. The point $P$ is not on the tangent at $E_2$, so $p_1 + p_3 \ne 0$. In the same way $p_2 + p_3 \ne 0$ and $p_1 + p_2 \ne 0$. The lemma for the points $E_1, E_2, P$, with the forms $t_1, t_2, u$, gives
$$ t_1(e_2) \, t_2(p) \, u(e_1) = t_1(p) \, t_2(e_1) \, u(e_2), \quad \text{that is} \quad (p_1 + p_3) u_1 = (p_2 + p_3) u_2 . $$
The lemma for the points $E_2, E_3, P$, with the forms $t_2, t_3, u$, gives
$$ t_2(e_3) \, t_3(p) \, u(e_2) = t_2(p) \, t_3(e_2) \, u(e_3), \quad \text{that is} \quad (p_1 + p_2) u_2 = (p_1 + p_3) u_3 . $$
So $u_1 : u_2 : u_3 = (p_2 + p_3) : (p_1 + p_3) : (p_1 + p_2)$.

*Step 3.* The point $P$ is on its tangent, so $u(p) = 0$:
$$ p_1 (p_2 + p_3) + p_2 (p_1 + p_3) + p_3 (p_1 + p_2) = 2 (p_2 p_3 + p_3 p_1 + p_1 p_2) = 0 . $$
Since $q$ is odd, $2 \ne 0$ in $\mathbb{F}_q$, and so $p_2 p_3 + p_3 p_1 + p_1 p_2 = 0$. The points $E_1, E_2, E_3$ also satisfy this equation. So $O$ is contained in
$$ C = \{ [x : y : z] : y z + z x + x y = 0 \} . $$

*Step 4.* The set $C$ is the zero set of $x^{\mathsf T} S x$, where $S$ has the entries $0$ on the diagonal and $1/2$ off the diagonal. Then $\det S = 2 \cdot (1/2)^3 = 1/4 \ne 0$, and $C$ is not empty. So $C$ is a projective conic in the sense of @def:pmap-projective-conic. By @thm:pmap-conic-normal-form it is the image of $C_0$ under a projective transformation, so it is a conic in our sense and has $q + 1$ points. Now $O \subseteq C$ and both sets have $q + 1$ points. So $O = C$.
:::

The theorem is called **Segre's theorem on ovals**. The proof shows where $q$ odd enters: only in Step 3. For even $q$ the factor $2$ is $0$, and Step 3 says nothing. Indeed, then the tangent $(p_2 + p_3) x + (p_1 + p_3) y + (p_1 + p_2) z = 0$ passes through $[1 : 1 : 1]$, since the sum of the coefficients is $2(p_1 + p_2 + p_3) = 0$. The lines $y + z = 0$, $z + x = 0$ and $x + y = 0$ also pass through $[1 : 1 : 1]$. So for even $q$ Step 2 only finds again that all tangents pass through the nucleus.

::: example ex:fnpl-segre-three (The case $q = 3$)
For $q = 3$ an oval has four points, no three on a line. By @thm:pmap-frame a projective transformation moves them to $E_1, E_2, E_3$ and $[1 : 1 : 1]$. The lines through $E_1$ are $z = 0$ and $y = \lambda z$ for $\lambda = 0, 1, 2$. Three of them join $E_1$ to $E_2$, to $E_3$ and to $[1 : 1 : 1]$, namely $z = 0$, $y = 0$ and $y = z$. So the tangent at $E_1$ is $y = 2 z$, that is $y + z = 0$. In the same way the tangents at $E_2$ and $E_3$ are $z + x = 0$ and $x + y = 0$. The point $[1 : 1 : 1]$ gives $1 + 1 + 1 = 0$ in $y z + z x + x y$. So the oval is the conic $y z + z x + x y = 0$. The program confirms that $\mathbf{P}^2(\mathbb{F}_3)$ has $234$ ovals and that all of them are conics.
:::

## Even order

For even $q$ the answer depends on $q$. First a fact that holds for each $q$.

::: lemma lem:fnpl-five-points (Five points fix a conic) {lean="none: this library has not stated it yet"}
Two different conics of $\mathbf{P}^2(\mathbb{F}_q)$ have at most four common points.
:::

::: proof
Let $C = g(C_0)$ and $C' = g'(C_0)$ be conics with five common points, where $g$ and $g'$ are projective transformations. Apply $g^{-1}$. Then $C_0$ and $g^{-1} g'(C_0)$ have five common points, and it is enough to show that $g^{-1} g' (C_0) = C_0$.

Let $h = g^{-1} g'$ be the transformation of the matrix $H$. A point $[w]$ is on $h(C_0)$ if and only if $H^{-1} w$ satisfies $y^2 - x z = 0$. Write out $Q(w) = (y^2 - x z)(H^{-1} w)$. This is a nonzero quadratic form
$$ Q = a x^2 + b y^2 + c z^2 + d x y + e x z + f y z , $$
and $h(C_0)$ is its zero set. Put a point of $C_0$ into $Q$: $Q(0, 0, 1) = c$, and
$$ Q(1, t, t^2) = a + d t + (b + e) t^2 + f t^3 + c t^4 . $$
If $[0 : 0 : 1]$ is not one of the five common points, then this polynomial of degree at most $4$ has five roots, so it is $0$. If $[0 : 0 : 1]$ is one of them, then $c = 0$, and a polynomial of degree at most $3$ has four roots, so again it is $0$. In both cases $a = d = f = c = 0$ and $e = -b$. So $Q = b (y^2 - x z)$ with $b \ne 0$, and $h(C_0) = C_0$.
:::

::: proposition prop:fnpl-pointed-conic (Ovals for even $q$) {lean="none: this library has not stated it yet"}
Let $q$ be even, and let $N = [0 : 1 : 0]$ be the nucleus of $C_0$.

1. If $q = 2$ or $q = 4$, then each oval of $\mathbf{P}^2(\mathbb{F}_q)$ is a conic.
2. If $q \ge 8$ and $R \in C_0$, then $(C_0 \setminus \{R\}) \cup \{N\}$ is an oval that is not a conic.
:::

::: proof
First we find collineations that fix $C_0$ and $N$. For $s \in \mathbb{F}_q$ let $h_s$ be the transformation of the matrix
$$ \begin{pmatrix} 1 & 0 & 0 \\ s & 1 & 0 \\ s^2 & 2 s & 1 \end{pmatrix} , $$
which maps $[x : y : z]$ to $[x : y + s x : z + 2 s y + s^2 x]$. It maps $[1 : t : t^2]$ to $[1 : t + s : (t + s)^2]$ and fixes $[0 : 0 : 1]$, so it maps $C_0$ onto $C_0$. Since $2 s = 0$, it fixes $N$. Let $\tau$ map $[x : y : z]$ to $[z : y : x]$. It maps $[1 : t : t^2]$ to $[t^2 : t : 1] = [1 : t^{-1} : t^{-2}]$ for $t \ne 0$, and it exchanges $[1 : 0 : 0]$ and $[0 : 0 : 1]$. So $\tau$ maps $C_0$ onto $C_0$, and it fixes $N$. For each $R \in C_0$ some product $g$ of these maps sends $[0 : 0 : 1]$ to $R$: take $g = h_s \tau$ for $R = [1 : s : s^2]$, and the identity for $R = [0 : 0 : 1]$.

*Part 2.* By @thm:fnpl-nucleus, $C_0 \cup \{N\}$ is a hyperoval. A subset of an arc is an arc, so $O = (C_0 \setminus \{R\}) \cup \{N\}$ is a $(q + 1)$-arc, an oval. It has $q \ge 8$ points in common with $C_0$. If $O$ is a conic, then $O = C_0$ by @lem:fnpl-five-points. But $N \in O$ and $N \notin C_0$. So $O$ is not a conic.

*Part 1.* For $q = 2$ an oval is a set of three points not on a line. The vectors of three such points are a basis. A matrix that maps the vectors of the three points of $C_0$ to these vectors maps $C_0$ onto the oval. So each oval is a conic.

Let $q = 4$, and let $O$ be an oval. It has five points. Take four of them. They are a frame, and so are four points of $C_0$. By @thm:pmap-frame a projective transformation $g$ maps the four points of $C_0$ to the four points of $O$. Now $O' = g^{-1}(O)$ is an oval that contains four points $R_1, \dots, R_4$ of $C_0$. Count the points on the six secants of $K = \{R_1, \dots, R_4\}$. Each secant has $5$ points, $3$ of them not in $K$. A point not in $K$ is on at most two of these secants, since three of them through one point need six points of $K$. Exactly three points are on two secants: $R_1 R_2 \cap R_3 R_4$, $R_1 R_3 \cap R_2 R_4$ and $R_1 R_4 \cap R_2 R_3$. So the secants cover $4 + 6 \cdot 3 - 3 = 19$ of the $21$ points. The two other points are the fifth point $R_5$ of $C_0$ and $N$. Neither of them is on a secant of $K$, since $C_0 \cup \{N\}$ is a hyperoval.

The fifth point of $O'$ is on no secant of $K$, since $O'$ is an arc. So it is $R_5$ or $N$. If it is $R_5$, then $O' = C_0$. If it is $N$, then $O' = (C_0 \setminus \{R_5\}) \cup \{N\}$. We show that this set is a conic. Let $\sigma$ map $[x : y : z]$ to $[x : z : y]$. It maps $(C_0 \setminus \{[0 : 0 : 1]\}) \cup \{N\}$ onto
$$ \{ [1 : t^2 : t] : t \in \mathbb{F}_4 \} \cup \{ [0 : 0 : 1] \} . $$
In $\mathbb{F}_4$ we have $t^4 = t$. So with $r = t^2$ we get $t = r^2$, and $[1 : t^2 : t] = [1 : r : r^2]$. As $t$ runs through $\mathbb{F}_4$, so does $r$, and the image is $C_0$. So $(C_0 \setminus \{[0 : 0 : 1]\}) \cup \{N\} = \sigma(C_0)$ is a conic. Take $h$ as in the first paragraph with $h([0 : 0 : 1]) = R_5$. It fixes $N$ and maps $C_0$ onto $C_0$, so it maps $\sigma(C_0)$ onto $(C_0 \setminus \{R_5\}) \cup \{N\}$. This set is $h \sigma (C_0)$, a conic. In both cases $O = g(O')$ is a conic.
:::

So for $q = 2, 4$ the answer is as for odd $q$, and from $q = 8$ on there are ovals that are not conics. The program counts the ovals of $\mathbf{P}^2(\mathbb{F}_q)$ for $q \le 5$ and finds $28, 234, 1008, 3100$. It also counts the conics: $28, 234, 1008, 3100$ for the same $q$, and $16758$ and $32704$ for $q = 7$ and $q = 8$. These numbers are $q^5 - q^2$. We do not study the ovals of the larger planes $\mathbf{P}^2(\mathbb{F}_{2^e})$ here.

::: check chk:fnpl-segre
1. Compute the product of all elements of $\mathbb{F}_7^\times$ and compare with @lem:fnpl-wilson.
2. Which step of the proof of @thm:fnpl-segre fails for $q = 8$, and why?
3. Five points of $\mathbf{P}^2(\mathbb{F}_q)$, no three on a line, are on at most how many conics?
:::
