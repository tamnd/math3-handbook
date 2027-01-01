---
title: Solutions
---

## Check yourself

::: answer chk:skpl-opening

1. $(2 D)(r f) = r \, (2 D) f + 2 r' f$, so $\sigma = 1$ and $\delta = 2 \, d/ds$. $E^2 (r f) = r(s + 2) \, E^2 f$, so $\sigma(r) = r(s + 2)$ and $\delta = 0$.
2. $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + (1 + q) \, x y + y^2 + 1$.
:::

::: answer chk:skpl-construction

1. Yes. $c \, \delta(r u) = c \, \sigma(r) \delta(u) + c \, \delta(r) u = \sigma(r) \, c \delta(u) + c \delta(r) \, u$, since $c$ is central. The proof uses only that $c$ is central, not $\sigma(c) = c$.
2. $x^2 r = x \bigl( \sigma(r) x + \delta(r) \bigr) = \bigl( \sigma^2(r) x + \delta(\sigma(r)) \bigr) x + \sigma(\delta(r)) x + \delta^2(r)$. So $a = \sigma^2(r)$, $b = \delta(\sigma(r)) + \sigma(\delta(r))$ and $c = \delta^2(r)$.
:::

::: answer chk:skpl-division

1. $(x - i)(x - i) = x^2 - x i - i x - 1 = x^2 + i x - i x - 1 = x^2 - 1$, since $x i = -i x$. So $q = x - i$ and $r = 1$.
2. Yes. For $g \in S$ and $r \in K$ we have $g t \cdot r = g \sigma(r) t \in S t$, and $t \sum_i r_i t^i = \bigl( \sum_i \sigma(r_i) t^i \bigr) t \in S t$. So $S t$ is closed under right multiplication by $K$ and by $t$. It is not equal to $t S$, since $s t \notin t S$, as in the text after @prop:skpl-division.
3. In $(\mathbb{Z}/4)[x]$ let $f = 2$ and $g = 2 x + 1$. Then $2 g = 4 x + 2 = 2$, so $f = 2 g + 0 = 0 \cdot g + 2$, two different divisions with remainders of degree $< 1$. The proof of uniqueness fails since the leading coefficient $2$ is a zero divisor, and $\deg(2 g) = 0 < \deg g$.
:::

::: answer chk:skpl-hilbert

1. Without $0$ the set is not closed under sums. If $a \neq 0$ lies in it, so does $-a$, but $a + (-a) = 0$ is not a leading coefficient.
2. $I$ consists of the $2 a + x^2 b$ with $a, b \in \mathbb{Z}[x]$. An element of degree $\leq 1$ has $b = 0$, so its coefficients are even. Thus $L_0 = L_1 = 2 \mathbb{Z}$, and $L_n = \mathbb{Z}$ for $n \geq 2$, since $x^n \in I$.
:::

::: answer chk:skpl-quantum-plane

1. Here $q$ has order $2$, so the center is $k[x^2, y^2]$ by @prop:skpl-centre. The central monomials with $i + j \leq 4$ are $1$, $x^2$, $y^2$, $x^4$, $x^2 y^2$, $y^4$.
2. No. The quantum plane is $k[x][y; \sigma]$ with an automorphism $\sigma$, so degrees in $y$ add by @prop:skpl-domain. If $x g = 1$, then $g$ has degree $0$, so $g \in k[x]$. But $x g = 1$ has no solution in $k[x]$.
:::

::: answer chk:skpl-binomial

1. The recursion gives $\binom{n}{1}_{q} = 1 + q \binom{n-1}{1}_{q}$, so $\binom{4}{1}_{q} = 1 + q + q^2 + q^3$. At $q = -1$ its value is $0$.
2. The words with one $x$ and two letters $y$ are $x y y$, $y x y$ and $y y x$, with $0$, $1$ and $2$ inversions. So $\binom{3}{1}_{q} = 1 + q + q^2$.
3. $i$ has order $4$ in $\mathbb{C}^\times$, so $(x + y)^4 = x^4 + y^4$ by part 2 of @prop:skpl-binomial. For example $\binom{4}{2}_{q} = 1 + i - 2 - i + 1 = 0$ at $q = i$.
:::

::: answer chk:skpl-derivation

1. Let $J = (f) \neq 0$ with $f$ monic of degree $d$. Then $\delta(f) - d f = x f' - d f$ has degree $< d$ and lies in $J$, so it is $0$. For $f = \sum_i c_i x^i$ this says $(i - d) c_i = 0$, so $c_i = 0$ for $i \neq d$, and $f = x^d$. Conversely $\delta(x^d) = d x^d$. So the $\delta$-ideals are $0$ and the $(x^d)$ with $d \geq 0$.
2. $z = x - e$. For $r \in R$, $(x - e) r = r x + e r - r e - e r = r (x - e)$. Also $x e = e x + \delta(e) = e x$, so $z$ commutes with $x$.
:::

::: answer chk:skpl-quantum-weyl

1. $[3]_{-1} = 1 - 1 + 1 = 1$, so $\delta(x^3) = x^2$.
2. $y x = 1 - x y$ for $q = -1$. So $z x = x - 2 x y x = x - 2 x (1 - x y) = -x + 2 x^2 y = -x (1 - 2 x y) = -x z$.
3. $\psi(y x) = u x = (1 - q)^{-1}$. This agrees with $\psi(q x y + 1) = q (1 - q)^{-1} + 1$.
:::

::: answer chk:skpl-next

1. $k[x_1][x_2; \sigma_2][x_3; \sigma_3]$ with $\sigma_2(x_1) = -x_1$, $\sigma_3(x_1) = -x_1$ and $\sigma_3(x_2) = -x_2$.
2. For $q = 1$ we have $q^{-1} = 1$ and $q^{-1} - q = 0$. So the relations read $a b = b a$, $a c = c a$, $b d = d b$, $c d = d c$, $b c = c b$ and $a d = d a$: all six pairs commute.
:::

## Exercises

::: solution exr:skpl-square-swap
By @eq:skpl-plane-product, $y^2 x^2 = q^{2 \cdot 2} x^2 y^2 = q^4 x^2 y^2$. Next $(y x)^3 = (q x y)^3 = q^3 (x y)^3$. Here $(x y)(x y) = q x^2 y^2$ and $(x^2 y^2)(x y) = q^2 x^3 y^3$, so $(x y)^3 = q^3 x^3 y^3$ and $(y x)^3 = q^6 x^3 y^3$. With @eq:skpl-gauss-words, the word $y x y x y x$ has $3 + 2 + 1 = 6$ inversions.
:::

::: solution exr:skpl-delta-one
$\delta(1) = \delta(1 \cdot 1) = \sigma(1) \delta(1) + \delta(1) \cdot 1 = 2 \delta(1)$, so $\delta(1) = 0$. Let $r$ be a unit. Then $\sigma(r) \sigma(r^{-1}) = \sigma(1) = 1$ and $\sigma(r^{-1}) \sigma(r) = 1$, so $\sigma(r)$ is a unit. Now
$$ 0 = \delta(r r^{-1}) = \sigma(r) \, \delta(r^{-1}) + \delta(r) \, r^{-1} , $$
and multiplication by $\sigma(r)^{-1}$ on the left gives $\delta(r^{-1}) = -\sigma(r)^{-1} \delta(r) \, r^{-1}$.
:::

::: solution exr:skpl-shift-domain
For $n = 1$ the rule is $x f(y) = \sigma(f) x = f(y + 1) x$. If $x^{n-1} f(y) = f(y + n - 1) x^{n-1}$, then $x^n f(y) = x \, f(y + n - 1) x^{n-1} = f(y + n) x^n$. The map $\sigma$ is an automorphism with inverse $f(y) \mapsto f(y - 1)$, and $k[y]$ is a domain, so the ring is a domain by @prop:skpl-domain.

The element $x^n$ commutes with $x$ and with $k$. It commutes with $y$ exactly when $(y + n) x^n = y x^n$, that is, when $n \cdot 1 = 0$ in $k$. Then it commutes with all of $k[y]$ and $x$, which generate the ring. So $x^n$ is central exactly when $p \mid n$. In characteristic $0$ no $x^n$ with $n \geq 1$ is central. `TestShiftAndDomain` checks the rule $x y = (y + 1) x$ and the degree formula on random elements.
:::

::: solution exr:skpl-minus-one-square
With @prop:skpl-binomial: $\binom{2}{1}_{q} = 1 + q = 0$, so $(x + y)^2 = x^2 + y^2$. Next $\binom{4}{1}_{q} = \binom{4}{3}_{q} = 1 + q + q^2 + q^3 = 0$ and $\binom{4}{2}_{q} = 1 + q + 2 q^2 + q^3 + q^4 = 2$ at $q = -1$. So $(x + y)^4 = x^4 + 2 x^2 y^2 + y^4$.

With the rule: $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + y^2$, since $y x = -x y$. Then $(x + y)^4 = (x^2 + y^2)^2 = x^4 + x^2 y^2 + y^2 x^2 + y^4$. Here $y^2 x^2 = (-1)^4 x^2 y^2 = x^2 y^2$, and we get $x^4 + 2 x^2 y^2 + y^4$ again.
:::

::: solution exr:skpl-inner-change

1. The map is additive. For $r, u \in R$,
$$ \begin{aligned} \sigma(r) \delta(u) + \delta(r) u &= \sigma(r) a u - \sigma(r) \sigma(u) a + a r u - \sigma(r) a u \\ &= a r u - \sigma(r u) a = \delta(r u) . \end{aligned} $$
2. $x' r = x r - a r = \sigma(r) x + a r - \sigma(r) a - a r = \sigma(r) (x - a) = \sigma(r) x'$. By @prop:skpl-domain part 1, $x'^n$ has degree $n$ and leading coefficient $1$. So a sum $\sum_{i \leq n} r_i x'^i$ with $r_n \neq 0$ has degree $n$ and is not $0$, and the $x'^i$ are independent over $R$. Every $f$ is a combination of them, by induction on the degree: if $f$ has degree $n$ and leading coefficient $r$, then $f - r x'^n$ is $0$ or has degree $< n$. So $S$, with $x'$, satisfies @def:skpl-skew-polynomial-ring for $\sigma$ and $\delta = 0$, and $S$ is $R[x'; \sigma]$. By part 3 of @prop:skpl-existence it is isomorphic to every other ring $R[x; \sigma]$.

`TestInnerChange` checks $(x - a) r = \sigma(r)(x - a)$ for $\sigma(t) = 2 t$ and $a = t + 1$, and that $x + a$ fails.
:::

::: solution exr:skpl-conj-centre

1. Let $f = \sum_j c_j x^j$. For $z \in \mathbb{C}$ we have $x^j z = \sigma^j(z) x^j$, so $z f - f z = \sum_j c_j \bigl( z - \sigma^j(z) \bigr) x^j$. With $z = i$ this is $\sum_{j \text{ odd}} 2 i \, c_j x^j$. Next $x f - f x = \sum_j (\bar c_j - c_j) x^{j+1}$. So $f$ is central exactly when $c_j = 0$ for odd $j$ and every $c_j$ is real. These $f$ commute with $\mathbb{C}$, since $x^2 z = z x^2$, and with $x$, since the $c_j$ are real. Moreover $\mathbb{C}$ and $x$ generate $S$. So the center is $\mathbb{R}[x^2]$.
2. The element $x^2 + 1$ is central, so $S (x^2 + 1)$ is a two-sided ideal. By @prop:skpl-division part 1, every $f$ is $q (x^2 + 1) + r$ with unique $r = c_0 + c_1 x$. So $Q = S / S(x^2 + 1)$ has the basis $1, x$ over $\mathbb{C}$, and dimension $4$ over $\mathbb{R}$. By @ex:divr-hamilton, $\mathbb{H}$ contains $\mathbb{C}$ and an element $u$ with $u^2 = -1$ and $u i = -i u$. So $u z = \bar z u$ for $z \in \mathbb{C}$. Part 2 of @prop:skpl-existence gives a homomorphism $\psi : S \to \mathbb{H}$ with $\psi(z) = z$ and $\psi(x) = u$. Then $\psi(x^2 + 1) = u^2 + 1 = 0$, so $\psi$ induces $Q \to \mathbb{H}$. The image contains $1, i, u, i u$, so the map is onto. It is $\mathbb{R}$-linear between spaces of dimension $4$, so it is an isomorphism.
3. Let $x^2 + 1 = g h$ with $\deg g = \deg h = 1$. Every nonzero element of $S (x^2 + 1)$ has degree $\geq 2$, by @prop:skpl-domain. So the classes of $g$ and $h$ in $Q$ are not $0$, and their product is $0$. This is impossible, since $Q \cong \mathbb{H}$ is a division ring.

`TestConjCenter` checks which monomials $c x^j$ with $j \leq 5$ are central.
:::

::: solution exr:skpl-torus-units
The lexicographic order is total, and it respects addition: if $(a, b) < (a', b')$, then $(a, b) + (c, d) < (a', b') + (c, d)$. Let $c_1 x^a y^b$ and $c_2 x^c y^d$ be the largest terms of $f$ and $g$. Each other product of a term of $f$ and a term of $g$ has a pair $(a', b') + (c', d')$ with $(a', b') \leq (a, b)$ and $(c', d') \leq (c, d)$, and at least one inequality strict. So its pair is $< (a + c, b + d)$. The coefficient of $x^{a+c} y^{b+d}$ in $f g$ is therefore $c_1 c_2 q^{bc}$, which is not $0$, since $q \neq 0$. The smallest terms behave in the same way. So $f g \neq 0$ for $f, g \neq 0$, and $T \neq 0$, so $T$ is a domain.

Let $f g = 1$. The largest and the smallest pair of $f g$ are both $(0, 0)$. So $\max(f) + \max(g) = \min(f) + \min(g)$. Since $\min(f) \leq \max(f)$ and $\min(g) \leq \max(g)$, both are equalities. So $f$ has one term, $f = c x^a y^b$ with $c \neq 0$. Conversely $c x^a y^b$ has the inverse $c^{-1} q^{ab} x^{-a} y^{-b}$.
:::

::: solution exr:skpl-automorphisms

1. The free algebra $k\langle x, y \rangle$ has a homomorphism to $k_q[x, y]$ with $x \mapsto \alpha x$ and $y \mapsto \beta y$. It sends $y x - q x y$ to $\alpha \beta (y x - q x y) = 0$. By the presentation in @sec:skpl-quantum-plane it induces an endomorphism $\theta_{\alpha, \beta}$ of $k_q[x, y]$. The endomorphisms $\theta_{\alpha, \beta} \theta_{\alpha^{-1}, \beta^{-1}}$ and $\theta_{\alpha^{-1}, \beta^{-1}} \theta_{\alpha, \beta}$ fix $x$ and $y$, so they are the identity.
2. If $\theta$ swaps $x$ and $y$, then applying $\theta$ to $y x = q x y$ gives $x y = q y x = q^2 x y$. Since $x y \neq 0$, $q^2 = 1$. Conversely, let $q^2 = 1$. The map with $x \mapsto y$ and $y \mapsto x$ sends $y x - q x y$ to $x y - q y x = (1 - q^2) x y = 0$, so it induces an endomorphism $\theta$. Then $\theta^2$ fixes $x$ and $y$, so $\theta^2 = 1$ and $\theta$ is an automorphism.

`TestAutomorphisms` checks both parts for $q = 2$, $-1$, $1$ and an element of order $4$.
:::

::: solution exr:skpl-minus-one-free

1. $y x^2 = q^2 x^2 y = x^2 y$ and $y^2 x = q^2 x y^2 = x y^2$, so $x^2$ and $y^2$ commute with $x$ and $y$, and $C$ is central. Write $i = 2 a + \varepsilon$ and $j = 2 b + \eta$ with $\varepsilon, \eta \in \{0, 1\}$. Since $y^{2b}$ is central, $x^i y^j = x^{2a} y^{2b} \cdot x^{\varepsilon} y^{\eta}$. So the basis $x^i y^j$ of the ring is the set of products of the basis $x^{2a} y^{2b}$ of $C$ with $1, x, y, x y$, each product once. Thus $k_q[x, y] = C \oplus C x \oplus C y \oplus C x y$, and $C$ acts freely on each summand.
2. In characteristic $\neq 2$ the element $-1$ has order $2$, and @prop:skpl-centre gives the center $k[x^2, y^2] = C$.
3. In characteristic $2$, $q = -1 = 1$, and the ring is the commutative ring $k[x, y]$. Part 1 still holds, but the center is the whole ring, not $C$.

`TestMinusOne` checks the factorization $x^i y^j = x^{2a} y^{2b} x^{\varepsilon} y^{\eta}$ for $i, j < 7$, and the commutative case for $k = \mathbb{F}_2$.
:::

::: solution exr:skpl-right-chain

1. We show by induction on $N$: if $\sum_{n=0}^{N} b^n a s_n = 0$ with $s_n \in S$, then all $s_n = 0$. The relation gives $a s_0 = -b \sum_{n=1}^{N} b^{n-1} a s_n$. This lies in $a S \cap b S = 0$. Since $S$ is a domain, $s_0 = 0$ and $\sum_{n=1}^{N} b^{n-1} a s_n = 0$. This relation is shorter, so all $s_n = 0$ by induction. For $N = 0$ the relation is $a s_0 = 0$, so $s_0 = 0$.
2. Let $I_N = \sum_{n \leq N} b^n a S$, a right ideal. The element $b^{N+1} a$ is not $0$, so by part 1 it is not in $I_N$. Thus $I_0 \subsetneq I_1 \subsetneq \cdots$, and $S$ is not right Noetherian.
3. $K[t; \sigma]$ is a domain, and $t S \cap s t S = 0$ by @prop:oreq-one-sided. With $a = t$ and $b = s t$ the right ideals $\sum_{n \leq N} (s t)^n t S$ form a strictly ascending chain.
:::

::: solution exr:skpl-primes-xy

1. $x y^j = q^{-j} y^j x$ and $y x^i = q^i x^i y$, so $x S = S x$ and $y S = S y$. These are two-sided ideals. The ring homomorphism $k[x] \to k[y]$, $f \mapsto f(0)$, and the element $y$ satisfy the condition of part 2 of @prop:skpl-existence, since $f(q \cdot 0) = f(0)$. So there is $\psi : S \to k[y]$ with $\psi(x^i y^j) = 0$ for $i \geq 1$ and $\psi(y^j) = y^j$. Its kernel is spanned by the $x^i y^j$ with $i \geq 1$, and this span is $x S = S x$. So $S / S x \cong k[y]$. In the same way, the identity of $k[x]$ and the element $0$ give $S \to k[x]$ with kernel $S y$, so $S / S y \cong k[x]$.
2. For an ideal $A \supseteq S x$, the ideal $A$ is prime exactly when $A / S x$ is prime in $S / S x$. Indeed ideals of $S$ that contain $S x$ correspond to ideals of the quotient, and products correspond, since $(A B + S x) / S x$ is the product of $A / S x$ and $B / S x$. In the commutative ring $k[y]$, @prop:prsr-elements shows that prime ideals in the sense of @def:prsr-prime are the usual ones: $0$ and the $(g)$ with $g$ monic and irreducible. Their inverse images are $S x$ and $S x + S g(y)$.
3. The primes that contain $y$ are $S y$ and the $S y + S f(x)$ with $f \in k[x]$ monic and irreducible. A prime $S x + S g(y)$ contains $y$ exactly when $g = y$. So $S x + S y$ is the only prime that contains $x$ and $y$, and $S / (S x + S y) \cong k$.
:::

::: solution exr:skpl-binomial-compute
Store an element as a map from words to coefficients. To reduce a word, find a factor $y x$, replace it by $x y$, and multiply the coefficient by $q$. Each move lowers $\operatorname{inv}(w)$ by one, so the reduction stops after $\operatorname{inv}(w)$ moves, at a multiple of $x^i y^{n-i}$. Compute $(x + y)^n$ in this way, and compare the coefficient of $x^i y^{n-i}$ with $\binom{n}{i}_{q}$ from @eq:skpl-gauss-recursion.

The package works in $\mathbb{F}_P$ with $P = 10^9 + 9$, and it multiplies with @eq:skpl-plane-product. `TestBinomial` checks part 1 of @prop:skpl-binomial for $n \leq 8$ and $q = 1, -1, 2, 3, 0$, and elements of order $3$ and $4$. It also checks $\mathbb{F}_2$ with $q = 1$, $\mathbb{F}_3$ with $q = -1$, $\mathbb{F}_5$ with $q = 2$ and $\mathbb{F}_7$ with $q = 3$. As a control, it checks that the formula fails at $n = 2$ with $q^{-1}$ in place of $q$, and with the order $y^{n-i} x^i$. `TestGaussIdentities` checks @eq:skpl-gauss-factorial in $\mathbb{Z}[q]$ for $n \leq 9$.
:::

::: solution exr:skpl-matrix-units

1. $z x = x - x (y x) = x - x = 0$, $y z = y - (y x) y = 0$, and $z^2 = z - (z x) y = z$.
2. From $y x = 1$ we get $y^j x^j = 1$, so $y^j x^l = y^{j-l}$ for $j \geq l$ and $y^j x^l = x^{l-j}$ for $j \leq l$. If $j = l$, then $e_{ij} e_{lm} = x^i z^2 y^m = e_{im}$. If $j > l$, then $e_{ij} e_{lm} = x^i z \, y^{j-l} z \, y^m = 0$, since $y z = 0$. If $j < l$, then $e_{ij} e_{lm} = x^i z \, x^{l-j} z \, y^m = 0$, since $z x = 0$.
3. $e_{ab} = x^a y^b - x^{a+1} y^{b+1} \neq 0$, since the $x^i y^j$ form a basis. If $\sum c_{ij} e_{ij} = 0$, then by part 2, $0 = e_{aa} \bigl( \sum c_{ij} e_{ij} \bigr) e_{bb} = c_{ab} e_{ab}$, so $c_{ab} = 0$. For $n \geq 1$ the linear map $M_n(k) \to S$ that sends the matrix unit $E_{ij}$ to $e_{ij}$, for $i, j < n$, is one to one, and it preserves products by part 2. Its image is a ring with the identity $\sum_{i < n} e_{ii} = 1 - x^n y^n$. This is not the identity $1$ of $S$, so this copy of $M_n(k)$ is not a subring of $S$ in the sense of A4, @def:rng-subring.
:::

::: solution exr:skpl-primes-generic
Let $I \neq 0$ be an ideal, and let $f = \sum c_{ij} x^i y^j \in I$ be nonzero with the fewest terms. Fix a term with $c_{i_0 j_0} \neq 0$. By @eq:skpl-plane-product, $f x = \sum c_{ij} q^j x^{i+1} y^j$ and $y f = \sum c_{ij} q^i x^i y^{j+1}$. So
$$ q^{j_0} x f - f x = \sum c_{ij} \bigl( q^{j_0} - q^j \bigr) x^{i+1} y^j \in I $$
has fewer terms than $f$, and it is $0$. So $q^{j - j_0} = 1$ and $j = j_0$ for every term, since $q$ is not a root of unity. In the same way $y f - q^{i_0} f y = \sum c_{ij} (q^i - q^{i_0}) x^i y^{j+1}$ gives $i = i_0$. So $f = c_{i_0 j_0} x^{i_0} y^{j_0}$, and $I$ contains a monomial.

Let $P \neq 0$ be prime, with $x^i y^j \in P$. Since $x$ and $y$ are normal, $(S x)^i (S y)^j = S x^i y^j \subseteq P$. By @def:prsr-prime, applied $i + j - 1$ times, $S x \subseteq P$ or $S y \subseteq P$. Here $i + j \geq 1$, since $1 \notin P$. So $x \in P$ or $y \in P$.

The ideal $0$ is prime, since $S$ is a domain: if $A B = 0$ with $A \neq 0$, then $a B = 0$ for some $a \neq 0$, and $B = 0$. With @exr:skpl-primes-xy the prime ideals are: $0$, $S x$, $S y$, the $S x + S g(y)$ with $g \neq y$, the $S y + S f(x)$ with $f \neq x$, and $S x + S y$. Here $g$ and $f$ are monic and irreducible.
:::

::: solution exr:skpl-char-p

1. $d/dy (y^p h) = p y^{p-1} h + y^p h' = y^p h'$, since $p = 0$ in $k$. So $d/dy$ maps $(y^p)$ into itself, and $\delta(r + (y^p)) = r' + (y^p)$ is well defined. It is a derivation of $R$, since $d/dy$ is one.
2. $R \neq 0$, and its ideals are the $(y^m)$ with $0 \leq m \leq p$, the images of the ideals of $k[y]$ that contain $y^p$. The classes of $1, y, \dots, y^{p-1}$ form a basis of $R$, and $(y^m)$ is spanned by $y^m, \dots, y^{p-1}$. For $1 \leq m \leq p - 1$, $\delta(y^m) = m y^{m-1}$ with $m \neq 0$ in $k$, so $\delta(y^m) \notin (y^m)$. So only $(y^0) = R$ and $(y^p) = 0$ are $\delta$-ideals. The ring $R$ is commutative, so every inner derivation is $0$, while $\delta(y) = 1 \neq 0$.
3. $\delta^p(y^j) = 0$ for $j < p$, since $p$ derivatives of a polynomial of degree $< p$ give $0$. So $\delta^p = 0$. In @eq:skpl-leibniz with $n = p$, the binomial coefficients $\binom{p}{m}$ with $0 < m < p$ are divisible by $p$. So $x^p r = r x^p + \delta^p(r) = r x^p$. Thus $x^p$ commutes with $R$ and $x$, and it is central. The ideal $S x^p$ is not $0$, and each of its nonzero elements has degree $\geq p$, so $1 \notin S x^p$. So $R[x; \delta]$ is not simple.
4. In $k[y]$ we have $d/dy(y^p) = 0$, so $(y^p)$ is a proper nonzero $\delta$-ideal, and $k[y]$ is not $\delta$-simple.

`TestCharP` checks for $p = 2, 3, 5, 7$ that $x^p$ commutes with $y$ and $x^{p-1}$ does not, and that $\delta(y^m) \notin (y^m)$ for $1 \leq m \leq p - 1$.
:::

::: solution exr:skpl-lean
```lean
import Mathlib.Algebra.SkewPolynomial.Basic
open SkewPolynomial

example {R : Type*} [Semiring R] [MulSemiringAction (Multiplicative ℕ) R] (a : R) :
    (X : SkewPolynomial R) * C a = C (φ a) * X := by
  rw [C_mul_X_eq_monomial, ← monomial_zero_left (a := a), X_mul_monomial, zero_add]
```

`C_mul_X_eq_monomial` turns the right side into `monomial 1 (φ a)`. The lemma `monomial_zero_left` says that `monomial 0 a = C a`, and we use it from right to left on the left side. Then `X_mul_monomial` gives `monomial (0 + 1) (φ a)`, and `zero_add` makes the two sides equal. In Mathlib the endomorphism `φ` is the action of `ofAdd 1`, so `SkewPolynomial R` has no derivation term.
:::
