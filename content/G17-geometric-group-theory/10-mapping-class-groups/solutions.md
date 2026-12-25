---
title: Solutions
---

## Check yourself

::: answer chk:mcgs-opening
1. We have $T^{-1}(\theta, t) = (\theta - t, t)$. On the way from the outer circle to the inner one $t$ falls from $1$ to $0$, so the angle grows. Whoever walks towards the centre in the direction of growing angles turns right. So $T^{-1}$ turns right, from whichever side you come.
2. The angle on the segment grows from $\theta$ to $\theta + 3$. So the integer is $3$.
:::

::: answer chk:mcgs-curves
1. Here $\binom pq = \binom32$. With $a = \binom10$ we get $|3 \cdot 0 - 2 \cdot 1| = 2$ crossings, and with $b = \binom01$ we get $|3 \cdot 1 - 2 \cdot 0| = 3$.
2. None. A curve cuts the sphere into two discs. One of them contains at most one of the three marked points.
:::

::: answer chk:mcgs-definition
1. The map $-1$ reverses the direction of each curve. It acts on $H_1(\mathbb{T})$ as $-1$, and the identity acts as $1$. The action on curves without direction does not see the difference.
2. Two kinds. The pieces have the genera $1$ and $3$, or $2$ and $2$. By part 3 of @prop:mcgs-change the genera decide. A piece of genus $0$ would be a disc.
:::

::: answer chk:mcgs-twists
1. $T_a^3(b) = 3a + b$ and $T_a^{-1}(b) = b - a$. By @eq:mcgs-algebraic they cross $b$ at least $3$ times and once. The formula gives $|3| \cdot 1^2 = 3$ and $|-1| \cdot 1^2 = 1$.
2. $i(T_a^2(b), b) = 2 \cdot 3^2 = 18$.
:::

::: answer chk:mcgs-generators
1. @thm:mcgs-birman needs a negative Euler characteristic, and $2 - 2g - n = 0$ for $(1, 0)$. This is no loss, because @thm:mcgs-torus gives the group for $(1, 1)$ directly.
2. The two curves cross twice, with equal signs. Between two crossings $b$ runs to the right by $1$ and rises by $\frac12$. An arc of $a$ closes this piece, upwards or downwards. So $c$ has the slope $\frac11$ or $\frac01$. In both cases it crosses $a$ once and $b$ once.
:::

::: answer chk:mcgs-lantern
1. Let $L$ lie in $S_2$. The rest has the Euler characteristic $-2 - (-2) = 0$. If all $d_j$ are nontrivial, no part of the rest is a disc, so it consists of two annuli. Each annulus joins two of the circles of $L$. If one joins $d_2$ and $d_3$, then the curve $y$ separates $S_2$. In the same way $z$ or $x$ separates in the other two cases. So the seven twists are not all conjugate.
2. A subgroup of index $2$ is normal. The quotient has order $2$, so it is abelian, and the map to it is not trivial. This contradicts @thm:mcgs-perfect.
:::

::: answer chk:mcgs-homology
1. Let $c = b_1 - b_2$ be the class of $c_1$. Then $a_1 \cdot c = -1$, $a_2 \cdot c = 1$ and $b_1 \cdot c = b_2 \cdot c = 0$. So $a_1 \mapsto a_1 - b_1 + b_2$ and $a_2 \mapsto a_2 + b_1 - b_2$, and in the basis $a_1, b_1, a_2, b_2$ the matrix is
$$ \begin{pmatrix} 1 & 0 & 0 & 0 \\ -1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & -1 & 1 \end{pmatrix} . $$
2. The formula @eq:mcgs-transvection contains only the class of the curve. The twists are equal only if $a$ and $b$ are isotopic, by @cor:mcgs-twist-facts.
:::

::: answer chk:mcgs-graphs
1. There are six vertices. Each two of the three points are joined by one class of arcs, which gives $3$. At each point there is one class of loops, which separates the two other points, and this gives $3$ more.
2. Let $\pi$ be the crossing. Each choice gives a path $(a, c, b)$ with one unicorn arc $c = [\alpha, \pi]_a \cup [\pi, \beta]_b$. So the four choices give the four ways to go from an end of $a$ to $\pi$ and then to an end of $b$.
:::

::: answer chk:mcgs-classification
1. The trace is $6 > 2$, so the class is pseudo-Anosov. The stretch factor is $\frac12(6 + \sqrt{32}) = 3 + 2\sqrt2 = 5.828$.
2. It is reducible, because it keeps $a$ and $b$. It is not periodic if $a$ and $b$ are not isotopic, since then $T_a^kT_b^k = 1$ only for $k = 0$, as in the proof of @prop:mcgs-not-hyperbolic. If they are isotopic, the class is $T_a^2$, and it has infinite order too.
:::

## Exercises

::: solution exr:mcgs-slopes
By @prop:mcgs-torus-curves the numbers are $|1 \cdot 4 - 2 \cdot 3| = 2$, $|2 \cdot 3 - 5 \cdot (-1)| = 11$ and $|5 \cdot 5 - 8 \cdot 3| = 1$.
:::

::: solution exr:mcgs-diagonal-twist
The class is $c = a + b$. From $a \cdot b = -1$ and $b \cdot a = 1$ we get $a \cdot c = -1$ and $b \cdot c = 1$. So @eq:mcgs-transvection gives $T_c(a) = a - c = -b$ and $T_c(b) = b + c = a + 2b$. The columns of the matrix are these images:
$$ T_c = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix} . $$
On the other way $T_c = T_aT_bT_a^{-1}$ by @eq:mcgs-conjugation, and
$$ \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix} . $$
:::

::: solution exr:mcgs-finite-order
The traces are $1$, $3$ and $-2$. By @prop:mcgs-torus-classes the first matrix has the order $6$. The second one has infinite order, because $|t| > 2$. The third one is $-T_a^{-1}$. It is not $\pm 1$, so it has infinite order too.
:::

::: solution exr:mcgs-regions
The crossings and the arcs between them form a graph on $S_2$. It has $n$ vertices and $2n$ edges, because four ends of edges meet at each vertex. The regions are discs, so $n - 2n + F = -2$, and there are $F = n - 2$ of them.

At each corner of a region a side on $a$ meets a side on $b$. So the sides alternate, and their number is even. A region with two sides would be a bigon, but the curves are tight. So each disc has at least $4$ sides.

Since $F \geq 1$, we have $n \geq 3$. Each edge is a side twice, so all discs together have $4n$ sides. For $n = 4$ there are two discs with $16$ sides together. (In fact $n = 3$ does not occur.) In general the numbers of sides minus $4$ have the sum $4n - 4(n - 2) = 8$.
:::

::: solution exr:mcgs-conjugation
Let $r(\theta, t) = (-\theta, t)$ be the reflection of the annulus. Then
$$ rTr^{-1}(\theta, t) = rT(-\theta, t) = r(-\theta + t, t) = (\theta - t, t) = T^{-1}(\theta, t) . $$
Let $\varphi$ be the homeomorphism in the definition of $T_a$. The map $f\varphi$ reverses the orientation, so $\psi = f\varphi r$ keeps it. It sends the middle circle to $f(a)$. So we can use $\psi$ in the definition of $T_{f(a)}$. On the annulus
$$ fT_af^{-1} = f\varphi T\varphi^{-1}f^{-1} = \psi r^{-1}Tr\psi^{-1} = \psi T^{-1}\psi^{-1} , $$
since $r^{-1} = r$. Outside both sides are the identity. This is $T_{f(a)}^{-1}$.

On the torus take $f = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, which keeps $a$. Then
$$ fT_af^{-1} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix} = T_a^{-1} . $$
:::

::: solution exr:mcgs-conjugate-twists
The braid relation @eq:mcgs-braid-relation gives $(T_aT_b)T_a = T_bT_aT_b = T_b(T_aT_b)$. So $T_b = (T_aT_b)T_a(T_aT_b)^{-1}$.

Let $a$ and $a'$ be any two nonseparating curves on $S_g$. By @lem:mcgs-connected there are curves $a = v_0, v_1, \dots, v_m = a'$ with $i(v_j, v_{j+1}) = 1$. The twists about two neighbours are conjugate, so $T_a$ and $T_{a'}$ are conjugate. The proof of the lemma cuts surfaces and connects points by arcs, but it does not use @prop:mcgs-change.
:::

::: solution exr:mcgs-orders
The matrix $1$ has the order $1$ and $-1$ has the order $2$. Let $M \neq \pm 1$ have the trace $t$. By @prop:mcgs-torus-classes the order is $3$, $4$ or $6$ if $|t| < 2$, and it is infinite if $|t| = 2$. If $|t| > 2$, the matrix $M^k$ has the eigenvalue $\pm\lambda^k \neq \pm 1$ for $k \geq 1$, so the order is infinite too.

With @eq:mcgs-torus-twists we compute $T_aT_b = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ with the trace $1$ and $T_aT_bT_a = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ with the trace $0$. This gives all orders:

| Order | Element |
| --- | --- |
| $1$ | $(T_aT_b)^6$ |
| $2$ | $(T_aT_bT_a)^2 = -1$ |
| $3$ | $(T_aT_b)^2$ |
| $4$ | $T_aT_bT_a$ |
| $6$ | $T_aT_b$ |
:::

::: solution exr:mcgs-pants
*Plan.* We move the image of one arc back to the arc with twists about $d_0$ and $d_1$. Then we cut along the arc and get an annulus.

*The three twists generate.* Let $f$ fix each point of $\partial R$, and let $e$ be an arc from $d_0$ to $d_1$. The arc $f(e)$ has the same ends. By the hint there is an isotopy from $f(e)$ to $e$ in which the ends slide along the circles. Extend it to a continuous family of homeomorphisms $H_s$ of $R$ with $H_0 = \mathrm{id}$ and $H_1(f(e)) = e$, which rotates the circles $d_0, d_1$ and fixes $d_2$. At the end each circle has made some number of full turns, so $H_1$ fixes $\partial R$. In thin annuli at $d_0$ and $d_1$ we can turn back these rotations. So $H_1$ is isotopic, with fixed boundary, to a product $T_{d_0}^pT_{d_1}^q$.

Hence $h = T_{d_0}^pT_{d_1}^qf$ sends $e$ to an arc that is isotopic to $e$ with fixed ends. Change $h$ by an isotopy so that it fixes each point of $e$. If we cut $R$ along $e$, we get an annulus. One of its boundary circles is $d_2$. The map $h$ keeps the orientation, so it does not exchange the sides of $e$, and it gives a homeomorphism of this annulus that fixes the boundary. By @prop:mcgs-annulus it is a power of the twist, and this is $T_{d_2}^k$. So $f = T_{d_0}^{-p}T_{d_1}^{-q}T_{d_2}^k$.

*They are independent.* The three twists live in disjoint annuli, so they commute. Let $T_{d_0}^pT_{d_1}^qT_{d_2}^r = 1$. Glue a disc to $d_2$. Then $R$ becomes an annulus. The twist $T_{d_2}$ becomes $1$, and both $T_{d_0}$ and $T_{d_1}$ become the left twist $T$ that generates $\operatorname{Mod}(A) \cong \mathbb{Z}$. So $p + q = 0$. In the same way $p + r = 0$ and $q + r = 0$. The sum of the first two minus the third is $2p = 0$, and so $p = q = r = 0$.
:::

::: solution exr:mcgs-free
Let $X_a$ be the set of isotopy classes $c$ with $i(c, b) > i(c, a)$, and $X_b$ the set of those with $i(c, a) > i(c, b)$. They are disjoint. They are not empty: $i(a, b) = n > 0 = i(a, a)$ shows $a \in X_a$, and in the same way $b \in X_b$.

Let $c \in X_b$ and $k \neq 0$. Since $T_a^k(a) = a$, we have $i(T_a^k(c), a) = i(c, a)$. By @eq:mcgs-twist-formula
$$ i(T_a^k(c), b) \geq |k|\, n\, i(a, c) - i(b, c) \geq 2\, i(a, c) - i(b, c) > i(a, c) = i(T_a^k(c), a) . $$
So $T_a^k(X_b) \subseteq X_a$. With $a$ and $b$ exchanged we get $T_b^k(X_a) \subseteq X_b$. By @lem:hypg-ping-pong the twists $T_a$ and $T_b$ are a basis of a free group.
:::

::: solution exr:mcgs-centre
*Plan.* An element of the centre keeps each curve. So it keeps the pieces of a decomposition into pairs of pants, and it is a product of twists. Curves that cross the decomposition show that all exponents are $0$.

*It keeps each curve.* Let $f$ be in the centre, and let $c$ be an essential curve. By @eq:mcgs-conjugation $T_{f(c)} = fT_cf^{-1} = T_c$. So $f(c)$ is isotopic to $c$, by @cor:mcgs-twist-facts.

*A decomposition.* Take $2g - 2 \geq 4$ pairs of pants $R_0, \dots, R_{2g-3}$, with the indices modulo $2g - 2$. Glue $R_j$ along one circle to $R_{j+1}$, along one to $R_{j-1}$, and along one to $R_{j+g-1}$, so that the result is oriented. It is closed and connected with the Euler characteristic $-(2g - 2)$, so it is $S_g$. Let $u_1, \dots, u_{3g-3}$ be the curves along which we glued. Different pairs of pants have different sets of three curves, because $g \geq 3$. No curve $u_j$ is trivial, and no two of them are isotopic. Otherwise some of the pieces would form a disc or an annulus together, but the Euler characteristic of such a union is negative.

*We can move $f$ so that it maps each $u_j$ to itself.* We do this for one curve after the other. Let the curves before $u_j$ be done. They are disjoint from $u_j$ and from $f(u_j)$. Push $f(u_j)$ across bigons until it is disjoint from $u_j$. A bigon contains no other curve $u_l$, since $u_l$ is not trivial. Then $f(u_j)$ and $u_j$ bound an annulus by part 2 of @thm:mcgs-homotopy-isotopy. It contains no $u_l$, since $u_l$ is not isotopic to $u_j$. So we can move $f(u_j)$ to $u_j$ inside this annulus.

*The exponents.* Now $f$ sends each $R_l$ to a piece with the same three curves, so $f(R_l) = R_l$. The map keeps the orientation of $R_l$, so it keeps the directions of its boundary circles. Thus we can also reach that $f$ fixes each point of each $u_j$. By @exr:mcgs-pants $f$ is on each $R_l$ a product of twists about the boundary circles. Together $f = T_{u_1}^{k_1} \cdots T_{u_{3g-3}}^{k_{3g-3}}$.

Fix $j$. Cut $S_g$ along all $u_l$ with $l \neq j$. In the piece that contains $u_j$ this curve is essential. By @lem:mcgs-partner there is a curve $v$ in the piece that is tight with $u_j$ and crosses it. It is disjoint from the other $u_l$. So $v = f(v) = T_{u_j}^{k_j}(v)$, and
$$ 0 = i(T_{u_j}^{k_j}(v), v) = |k_j|\, i(u_j, v)^2 . $$
Hence $k_j = 0$ for each $j$, and $f = 1$.
:::

::: solution exr:mcgs-braids
*Plan.* The end of a motion of the points is a mapping class. We show that this map is well defined, onto and injective.

*The map.* Let $\gamma$ be a loop $P_t$ with $P_0 = P_1 = P$, and let $h_t$ belong to it as in the fact. Then $h_1(P) = P$. Let $\Psi(\gamma)$ be the class of $h_1$ in $\operatorname{Mod}(D)$.

This does not depend on the choice of $h_t$. If $h_t'$ is another one, then $h_t^{-1}h_t'$ sends $P$ to $P$ for each $t$. It is an isotopy from $\mathrm{id}$ to $h_1^{-1}h_1'$ through maps as in @def:mcgs-group. It does not depend on the choice of $\gamma$ in its homotopy class either. For a homotopy $\gamma_s$ of loops the fact gives maps $h_{t,s}$, and $h_{1,s}$ is an isotopy that keeps $P$.

*Products.* Let $\gamma\gamma'$ be the loop that runs first through $\gamma$ and then through $\gamma'$. The maps $h_t$, followed by $h'_th_1$, belong to it, since $h'_th_1(P) = h'_t(P) = P'_t$. So $\Psi(\gamma\gamma') = \Psi(\gamma')\Psi(\gamma)$. The order is reversed, because we read products of maps from right to left and products of loops from left to right. So $\gamma \mapsto \Psi(\gamma)^{-1}$ is a homomorphism $B_n \to \operatorname{Mod}(D)$.

*Onto.* Let $f$ represent a class in $\operatorname{Mod}(D)$. If we forget $P$, then @lem:mcgs-alexander gives an isotopy $h_t$ from $\mathrm{id}$ to $f$ that fixes the boundary. Then $P_t = h_t(P)$ is a loop, and $\Psi$ sends it to $f$.

*Injective.* Let $\Psi(\gamma) = 1$. Then there is an isotopy from $h_1$ to $\mathrm{id}$ that keeps $P$. If we go first through $h_t$ and then through this isotopy, the points follow $\gamma$ and then rest. So we can assume that $h_1 = \mathrm{id}$. For $0 \leq s < 1$ let
$$ h_{t,s}(x) = (1 - s)\, h_t\!\left( \frac{x}{1 - s} \right) \ \text{ if } |x| \leq 1 - s , \qquad h_{t,s}(x) = x \ \text{ if } |x| \geq 1 - s , $$
and $h_{t,1} = \mathrm{id}$. This is continuous in $(t, s, x)$, also at $s = 1$, because $|h_{t,s}(x) - x| \leq 2(1 - s)$. Each $h_{t,s}$ is a homeomorphism, and $h_{0,s} = h_{1,s} = \mathrm{id}$. So $t \mapsto h_{t,s}(P)$ is a loop of $n$-point sets for each $s$. For $s = 0$ it is $\gamma$, and for $s = 1$ it is constant. Hence $\gamma = 1$ in $B_n$.
:::

::: solution exr:mcgs-humphries
*Plan.* We compute in the fundamental group of a surface of genus $3$ with one hole. If $h(b_i) = b_{i+2}$, then $T_{b_{i+2}} = hT_{b_i}h^{-1}$ by @eq:mcgs-conjugation. So the twist about $b_{i+2}$ is a product of twists about $b_i$, $b_{i+1}$ and curves $a_j, c_j$. With $i = 1, 2, \dots, g - 2$ we get all twists about $b_3, \dots, b_g$.

*The model.* The curves $a_i, b_i, c_i, a_{i+1}, b_{i+1}, c_{i+1}, a_{i+2}, b_{i+2}$ lie in a part $H \subseteq S_g$ of genus $3$ with one boundary circle. We write $1, 2, 3$ for the indices $i, i + 1, i + 2$. We choose the base point on $\partial H$, and loops $a_j, b_j$ that are a basis of the free group $\pi_1(H)$, such that the boundary is the product of the commutators $a_jb_ja_j^{-1}b_j^{-1}$ for $j = 1, 2, 3$. In this word stands the piece $c_j = b_j^{-1}a_{j+1}b_{j+1}a_{j+1}^{-1}$. So the loop $c_j$ runs along a piece of the boundary and is simple. It bounds a pair of pants together with $b_j$ and $b_{j+1}$, as in @fig:mcgs-chain. As in @alg:mcgs-twist the left twists change the following letters, and all other letters stay:

| Twist | Images |
| --- | --- |
| $T_{a_j}$ | $b_j \mapsto b_ja_j$ |
| $T_{b_j}$ | $a_j \mapsto a_jb_j^{-1}$ |
| $T_{c_j}$ | $a_j \mapsto a_jc_j$, $\ b_j \mapsto c_j^{-1}b_jc_j$, $\ a_{j+1} \mapsto c_j^{-1}a_{j+1}$ |

All these maps keep the boundary word.

*The product.* Start with $b_1$. We write the curves as cyclic words, in the direction that is most convenient.

| Twist | Image | Twist | Image |
| --- | --- | --- | --- |
| $a_1$ | $a_1b_1$ | $c_1$ | $a_1b_1^{-1}a_2b_2a_2^{-1}a_3$ |
| $c_1$ | $a_1a_2b_2a_2^{-1}$ | $a_2$ | $a_1b_1^{-1}a_2b_2a_3$ |
| $a_2$ | $a_1a_2b_2$ | $a_1$ | $b_1^{-1}a_2b_2a_3$ |
| $b_2$ | $a_1a_2$ | $c_1$ | $a_2a_3$ |
| $c_2$ | $a_1a_2b_2^{-1}a_3b_3a_3^{-1}$ | $b_2$ | $a_2b_2^{-1}a_3$ |
| $a_3$ | $a_1a_2b_2^{-1}a_3b_3$ | $a_2$ | $b_2^{-1}a_3$ |
| $a_2$ | $a_1b_2^{-1}a_3b_3$ | $c_2$ | $a_3^{-1}b_3$ |
| $c_2$ | $a_1a_3$ | $a_3$ | $b_3$ |

Read the left half first, from top to bottom, and then the right half. So the product
$$ h = T_{a_3}T_{c_2}T_{a_2}T_{b_2}T_{c_1}T_{a_1}T_{a_2}T_{c_1} \cdot T_{c_2}T_{a_2}T_{a_3}T_{c_2}T_{b_2}T_{a_2}T_{c_1}T_{a_1} $$
sends $b_1$ to a curve that is homotopic to $b_3$, up to direction. By @thm:mcgs-homotopy-isotopy it is isotopic to $b_3$. Among the curves $b_j$ only $b_2$ occurs in $h$, as claimed.

The middle curve $a_1a_3$ goes around the first and the third hole. It explains the choice of $h$: the second half of the way is the first half, reflected and run backwards. The test `TestHumphries` in `examples/G17/mapping_class` repeats this computation, and it checks that $hT_{b_1} = T_{b_3}h$ on all letters.
:::

::: solution exr:mcgs-growth
The words become too long, so we keep only the class $pa + qb$. By @prop:mcgs-torus-curves the curve has $|q|$ crossings with $a$. The twist $T_a$ adds $q$ to $p$, and $T_b$ subtracts $p$ from $q$.

```go file=examples/G17/mapping_class/growth.go region=growth
// Growth starts with the curve a, applies random twists, and returns the number of digits of the
// intersection number with a after each 100 steps. The curve has the class p*a + q*b.
func Growth(seed int64, steps int) []int {
    rng := rand.New(rand.NewSource(seed))
    p, q := big.NewInt(1), big.NewInt(0)
    var digits []int
    for i := 1; i <= steps; i++ {
        switch rng.Intn(4) {
        case 0:
            p.Add(p, q) // the twist about a
        case 1:
            p.Sub(p, q)
        case 2:
            q.Sub(q, p) // the twist about b
        case 3:
            q.Add(q, p)
        }
        if i%100 == 0 {
            digits = append(digits, len(new(big.Int).Abs(q).String()))
        }
    }
    return digits
}
```

The output for the seed $1$ is:

| Steps | $100$ | $200$ | $300$ | $400$ | $500$ | $600$ | $700$ | $800$ | $900$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Digits of $i(\cdot, a)$ | $6$ | $10$ | $12$ | $13$ | $19$ | $24$ | $29$ | $33$ | $36$ | $41$ |

The number of digits grows roughly like the number of steps, with about $4$ digits for $100$ steps. So the intersection number grows exponentially, by a factor of about $1.1$ a step. The experiment is no proof. For the seeds $2$ and $3$ you get $53$ and $40$ digits at the end.
:::

::: solution exr:mcgs-lean
All entries are concrete integers, so Lean can decide both equations by computation. The last theorem says that no smaller power works.

```lean
def Ta : Matrix (Fin 2) (Fin 2) ℤ := !![1, 1; 0, 1]
def Tb : Matrix (Fin 2) (Fin 2) ℤ := !![1, 0; -1, 1]

theorem braid : Ta * Tb * Ta = Tb * Ta * Tb := by decide

theorem order_six : (Ta * Tb) ^ 6 = 1 := by decide

theorem order_six_least : ∀ k ∈ Finset.Icc 1 5, (Ta * Tb) ^ k ≠ 1 := by decide
```
:::
