---
title: Solutions
---

## Check yourself

::: answer chk:lext-opening
1. $(1 + \sqrt3)(1 - \sqrt3) = -2$ and $(3 + \sqrt3)(3 - \sqrt3) = 6$. So both have the size $2^{-1/2}$.
2. We need $\lvert a \rvert \leq 1$ and $\lvert b \rvert \leq 2^{1/2}$. Since $\lvert b \rvert$ is a power of $2$ with an integer exponent, both $a$ and $b$ are in $\mathbb{Z}_2$. So the answer is $\mathbb{Z}_2 + \mathbb{Z}_2\sqrt2$.
3. Let $c \in \mathbb{Z}_7$ with $c^2 = 2$. The maps $\sqrt2 \mapsto c$ and $\sqrt2 \mapsto -c$ embed $\mathbb{Q}(\sqrt2)$ in $\mathbb{Q}_7$, and each gives an absolute value.
:::

::: answer chk:lext-norms
1. We have $\lvert y \rvert \leq \max(\lvert x \rvert, \lvert x - y \rvert)$, which gives the first inequality. From $\lvert x - y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$ we get the second. At $(1, 1)$ both norms are $1$. At $(0, 1)$ they are $1$ and $3$.
2. For bases and the maximum norms the map satisfies $\lVert Ax \rVert \leq C\lVert x \rVert$ with a constant $C$ from the matrix. All norms are equivalent, so such a bound holds for all norms.
3. Yes. The elements $1, \alpha$ are part of a basis of $L$ over $K$. Convergence in $L$ is convergence of all coordinates.
:::

::: answer chk:lext-extension
1. The number $-1$ is a square in $\mathbb{Q}_5$, so $\mathbb{Q}_5(i) = \mathbb{Q}_5$. The answer depends on the choice of the root $i$. If $i \equiv 3 \pmod 5$, then $\lvert 2 + i \rvert = \frac15$, and if $i \equiv 2$, then $\lvert 2 + i \rvert = 1$. The norm over $\mathbb{Q}$ is not the norm over $\mathbb{Q}_5$.
2. The field $\mathbb{Q}$ is not complete. The step that fails is @cor:lhen-ends. The element $\frac{3 + \sqrt2}{3 - \sqrt2}$ has the norm $1$, but its minimal polynomial $x^2 - \frac{22}7x + 1$ does not have coefficients in $\mathbb{Z}_{(7)}$.
3. All conjugates of $a$ have the same size, which is less than $1$. The coefficients are sums of products of conjugates, up to the sign.
:::

::: answer chk:lext-ef
1. $e = 2$ from $\sqrt3$ and $f = 2$ from $i$, so the degree is $4$. A basis is $1, i, \sqrt3, i\sqrt3$.
2. $(1, l)$ and $(l, 1)$ for the degree $l$.
3. Both completions are $\mathbb{F}_p((t))$, since the polynomials in $t$ and $t^{-1}$ are dense there. So the degree is $1$.
:::

::: answer chk:lext-newton-polygon
1. The points are $(0, 2)$, $(1, 2)$, $(3, 1)$, $(4, 0)$. The segment from $(0, 2)$ to $(4, 0)$ is below the two others. So all four roots have the valuation $\frac12$.
2. The points $(i, v(a_i))$ with $0 < i < n$ must lie above the segment from $(0, 1)$ to $(n, 0)$, and this means $v(a_i) \geq 1$. So this is the case of an Eisenstein polynomial.
3. The residual polynomial is $y^2 + 1 = (y + 1)^2$, and the proposition says nothing about it. The substitution gives $4(z^2 + z - 1)$, with the residual polynomial $y^2 + y + 1$. This is irreducible over $\mathbb{F}_2$. So $\mathbb{Q}_2(\sqrt5)$ has $e = 1$ and $f = 2$.
:::

::: answer chk:lext-krasner
1. The other conjugate has the distance $\lvert 2\sqrt3 \rvert = 1$. So the lemma applies for $\lvert b - a \rvert < 1$, for example $b = 5 + \sqrt3$.
2. The element $a$ is not separable. It has no other conjugate, so the condition @eq:lext-krasner holds for all $b$. The conclusion fails for $b = 0$, since $a \notin K$.
3. Here $\rho = \lvert 2\sqrt5 \rvert = \frac12$ and $R = 1$, so the bound is $\frac14$. For $x^2 - 9$ we have $\lVert g - h \rVert = \lvert 4 \rvert = \frac14$, and $x^2 - 9$ is reducible.
:::

::: answer chk:lext-several
1. The cubes modulo $13$ are $0, 1, 5, 8, 12$, and $10$ is not one of them. So $x^3 - 10$ is irreducible modulo $13$. There is one place, with $e = 1$ and $f = 3$.
2. For $m \equiv 1 \pmod 8$ there are two places with $e = f = 1$. For $m \equiv 5 \pmod 8$ there is one place with $e = 1$ and $f = 2$. For $m \equiv 2, 3 \pmod 4$ there is one place with $e = 2$ and $f = 1$.
3. For $y \in L^\times$ the product over all $w \mid v$ is $\lvert N_{L/\mathbb{Q}}(y) \rvert_v$. The product over all $v$ is $1$ by the product formula for the rational number $N_{L/\mathbb{Q}}(y)$.
:::

::: answer chk:lext-galois
1. The group $D_w$ has order $1$, and $L_w = K_v$.
2. For $p = 2$ and $p = 3$ none of $2, 3, 6$ is a square in $\mathbb{Q}_p$, so $D_w = G$ has order $4$. For $p = 5$ only $6$ is a square, and $D_w$ has order $2$ and fixes $\sqrt6$. For $p = 23$ we have $5^2 \equiv 2$ and $7^2 \equiv 3$, so $D_w$ has order $1$.
3. It is not a Galois extension, by part 3 of @thm:lext-decomposition.
:::

::: answer chk:lext-complex
1. By the argument in the proof, $\mathbb{Q}_p(s_m)$ contains $a_1, \dots, a_m$. All of them are powers of a root of unity of order $p^{m!} - 1$, and $a_m$ is one. So $\mathbb{Q}_p(s_m) = \mathbb{Q}_p(a_m)$. The minimal polynomial of the class of $a_m$ has degree $m!$, and it lifts to a factor of $x^N - 1$ of the same degree. So the degree is $m!$.
2. In characteristic $p$. There the completion of an algebraic closure of $\mathbb{F}_p((t))$ is algebraically closed, and not only closed under separable extensions.
3. No. A finite extension of $\mathbb{Q}_p$ is complete, so it is its own completion. The union would lie in $\bar{\mathbb{Q}}_p \neq \mathbb{C}_p$.
:::

## Exercises

::: solution exr:lext-root-minus-three
The number $-3 \equiv 5 \pmod 8$ is not a square in $\mathbb{Q}_2$, and it is not a square in $\mathbb{Q}_3$ because its valuation is odd. So both extensions have degree $2$. The norm of $1 + \sqrt{-3}$ is $4$, which gives the sizes $\lvert 4 \rvert_2^{1/2} = \frac12$ and $\lvert 4 \rvert_3^{1/2} = 1$. The norm of $\sqrt{-3}$ is $3$, which gives $1$ and $3^{-1/2}$. In fact $\frac{1 + \sqrt{-3}}2$ is a root of unity of order $6$.
:::

::: solution exr:lext-quartic-polygon
The points are $(0, 3)$, $(2, 1)$ and $(4, 0)$, and all are vertices. The slopes are $-1$ and $-\frac12$, each with length $2$. So two roots have the valuation $1$, and two have the valuation $\frac12$. The residual polynomial of the first side is $1 + y^2$, which is irreducible over $\mathbb{F}_3$. So its factor has $e = 1$ and $f = 2$. The factor of the second side has $e = 2$ and $f = 1$.
:::

::: solution exr:lext-two-quadratic
The number $2$ is not a square modulo $5$. So $\mathbb{Q}_5(\sqrt2)$ has $f = 2$ and $e = 1$, the uniformizer $5$ and the basis $1, \sqrt2$. In $\mathbb{Q}_5(\sqrt5)$ the element $\sqrt5$ has the valuation $\frac12$. So $e = 2$ and $f = 1$, with the uniformizer $\sqrt5$ and the basis $1, \sqrt5$.
:::

::: solution exr:lext-quintic-valuations
Over $\mathbb{Q}_5$ the vertices are $(0, 2)$, $(2, 1)$ and $(5, 0)$. So two roots have the valuation $\frac12$ and three have the valuation $\frac13$. By @prop:lext-residual the factors of degree $2$ and $3$ are irreducible, with $e = 2$ and $e = 3$. Over $\mathbb{Q}_2$ the points are $(0, 0)$, $(2, 1)$, $(5, 0)$. The polygon has one side of slope $0$, and all roots have the valuation $0$.
:::

::: solution exr:lext-dumas
1. We may pass to the completion of $K$, since a polynomial that is irreducible there is irreducible over $K$. Let $h = v(a_0) - v(a_n)$. A root $\alpha$ has the valuation $\frac hn$ by @thm:lext-newton-polygon, and this fraction is in lowest terms. So $n$ divides the ramification index of $K(\alpha)/K$, and the degree of $\alpha$ is at least $n$.
2. Let $v(a_n) = 0$, $v(a_0) = 1$ and $v(a_i) \geq 1$ for $0 < i < n$. The segment from $(0, 1)$ to $(n, 0)$ is below the height $1$ for $i > 0$. So it is the polygon, and $1$ is prime to $n$.
3. The points at $2$ are $(0, 2)$, $(1, 2)$ and $(3, 0)$. The segment from $(0, 2)$ to $(3, 0)$ has the height $\frac43$ at $1$, so it is the polygon. Since $2$ is prime to $3$, the polynomial is irreducible. Eisenstein's criterion does not apply, since $4$ divides the constant term.
:::

::: solution exr:lext-exponential
1. The valuations of $1/k!$ for $k = 0, \dots, 6$ are $0, 0, -1, -1, -3, -3, -4$. The vertices are $(0, 0)$, $(4, -3)$ and $(6, -4)$. So four roots have the valuation $\frac34$, and two have the valuation $\frac12$.
2. The heights are $-v_p(k!)$. The first slope is $-m_1$ with $m_1 = \max_{k \geq 1} \frac{v_p(k!)}k < \frac1{p - 1}$, and $m_1$ is the largest valuation of a root. Since $p \mid n$, we have $v_p(n!) > v_p(k!)$ for all $k < n$. So the last side goes down, and all slopes are negative. Hence all roots have a positive valuation.
3. Choose a prime $p$ that divides $n$. A rational root would have an integer valuation $m$ with $0 < m < 1$. This is impossible.
:::

::: solution exr:lext-not-equivalent
An absolute value that extends the one of $\mathbb{Q}$ is a norm. Let $y = 3 - \sqrt2$. Then $y(3 + \sqrt2) = 7$. We have $\lvert y \rvert_2 = \lvert 3 + c \rvert = 1$, since $3 + c \equiv 6$. So the image $3 - c$ of $y$ under the first map has the valuation $1$, and $\lvert y \rvert_1 = \frac17$. Hence $\lvert y^m \rvert_1 = 7^{-m}$ and $\lvert y^m \rvert_2 = 1$ for all $m$. There is no $a > 0$ with $a\lvert x \rvert_2 \leq \lvert x \rvert_1$ for all $x$.
:::

::: solution exr:lext-gaussian-tensor
We factor $x^2 + 1$. For $p = 2$ the substitution $x = z + 1$ gives $z^2 + 2z + 2$, so the algebra is the field $\mathbb{Q}_2(i)$ with $e = 2$ and $f = 1$. For $p = 3$ the polynomial is irreducible modulo $3$, so it is the field $\mathbb{Q}_3(i)$ with $e = 1$ and $f = 2$. For $p = 5$ there is $c \in \mathbb{Z}_5$ with $c^2 = -1$. The algebra is $\mathbb{Q}_5 \times \mathbb{Q}_5$, by $i \mapsto (c, -c)$. The element $\frac12(1 \otimes 1 - i \otimes c)$ is mapped to $\frac12(1 - c^2, 1 + c^2) = (1, 0)$.
:::

::: solution exr:lext-krasner-root-two
1. The other conjugate is $-\sqrt2$, with the distance $\lvert 2\sqrt2 \rvert = 2^{-3/2}$. So the lemma holds for all $r \leq 2^{-3/2}$.
2. Let $s = \lvert \sqrt{10} - \sqrt2 \rvert$ and $t = \lvert \sqrt{10} + \sqrt2 \rvert$. Then $st = \lvert 8 \rvert = 2^{-3}$, and the difference of the two elements has the size $2^{-3/2}$. If $s \neq t$, the larger one is $2^{-3/2}$, and then the other is $2^{-3/2}$ too. So $s = t = 2^{-3/2}$. The field $\mathbb{Q}_2(\sqrt{10})$ does not contain $\sqrt2$, because $5$ is not a square in $\mathbb{Q}_2$. For a larger $r$ the statement fails with $b = \sqrt{10}$.
:::

::: solution exr:lext-trace-onto
Let $w_1, \dots, w_n \in \mathcal{O}_L$ have classes that are a basis of $\ell$ over $k$. By @thm:lext-ef they are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$, since $e = 1$. For $y \in \mathcal{O}_L$ the matrix of multiplication by $y$ reduces modulo $\pi$ to the matrix of multiplication by $\bar y$ on $\ell$. So $\operatorname{Tr}_{L/K}(y)$ has the class $\operatorname{Tr}_{\ell/k}(\bar y)$. For a separable extension the trace is not zero. So there is $y$ such that $u = \operatorname{Tr}_{L/K}(y)$ is a unit. For $c \in \mathcal{O}_K$ we get $\operatorname{Tr}_{L/K}(cu^{-1}y) = c$.

For $\mathbb{Q}_2(\sqrt2)$ we have $\mathcal{O}_L = \mathbb{Z}_2 + \mathbb{Z}_2\sqrt2$, and $a + b\sqrt2$ has the trace $2a$. So the image is $2\mathbb{Z}_2$.
:::

::: solution exr:lext-one-side
1. We have $v(\alpha) = \frac hn$ in lowest terms. So $n \mid e$, and $ef \leq n$ gives $e = n$, $f = 1$. The valuation of $\alpha^s\pi^t$ is $\frac{sh}n + t = \frac1n$, which is the smallest positive value.
2. Let $h = v_L(\alpha)$. Then $v(\alpha) = \frac hn$ is in lowest terms, and $n$ divides $e(K(\alpha)/K)$. So $[K(\alpha) : K] \geq n$ and $K(\alpha) = L$. The polygon of the minimal polynomial has one side by @cor:lext-slopes. Its slope is $-\frac hn$, and it ends at $(n, 0)$, so it starts at $(0, h)$.
3. Let $\alpha^5 = 27$, so $h = 3$ and $n = 5$. With $s = 2$ and $t = -1$ we get $\Pi = \alpha^2/3$. Then $\Pi^5 = 3^6/3^5 = 3$, and the minimal polynomial is $x^5 - 3$.
:::

::: solution exr:lext-finitely-between
1. The extension is separable and lies in a finite Galois extension $N$ of $\mathbb{Q}_p$. The fields between $\mathbb{Q}_p$ and $N$ belong to the subgroups of a finite group.
2. The value group of $L$ contains $v(\tau) = \frac1p$, so $p \mid e$. The residue field of $K$ is $\mathbb{F}_p(s)$, and the one of $L$ contains a $p$-th root of $s$, so $p \mid f$. The degree is at most $p^2$. Hence $e = f = p$, and the degree is $p^2$.
3. We have $(\sigma + c\tau)^p = s + c^pt \in K$. So $M_c = K(\sigma + c\tau)$ has at most the degree $p$. If $M_c = M_{c'}$ with $c \neq c'$, then this field contains $(c - c')\tau$, so it contains $\tau$ and $\sigma$. Then it is $L$, which has the degree $p^2$. This is a contradiction. The field $K$ is infinite.
:::

::: solution exr:lext-fourth-root
1. At $2$ the polynomial $x^4 - 2$ has one side of slope $-\frac14$. So there is one place with $e = 4$ and $f = 1$, and the completion is $\mathbb{Q}_2(\sqrt[4]2)$. A root of $x^4 - 2$ in a field of characteristic $5$ has the order $16$, since $2$ has the order $4$. The smallest $d$ with $16 \mid 5^d - 1$ is $4$, so the polynomial is irreducible modulo $5$. There is one place, with $e = 1$ and $f = 4$. At $7$ we have $x^4 - 2 \equiv (x - 2)(x + 2)(x^2 + 4)$, and $-4 \equiv 3$ is not a square modulo $7$. So there are three places with $e = 1$ and $f = 1, 1, 2$.
2. The norm of $2 - \alpha$ is $2^4 - 2 = 14$. At $2$ we have $v(\alpha) = \frac14 < v(2)$, so $\lvert 2 - \alpha \rvert_w = 2^{-1/4}$. The fourth power is $\frac12 = \lvert 14 \rvert_2$. At $7$ let $c \in \mathbb{Z}_7$ be the root with $c \equiv 2$. For $\alpha \mapsto -c$ the element $2 + c$ is a unit. For the place of degree $2$ the norm of $2 - \alpha$ is $4 + c^2 \equiv 1$, a unit. We have $(2 - c)(2 + c)(4 + c^2) = 16 - c^4 = 14$. So the place with $\alpha \mapsto c$ has $\lvert 2 - \alpha \rvert_w = \lvert 14 \rvert_7 = \frac17$, and the others have the size $1$. The product is $\frac17 = \lvert 14 \rvert_7$.
:::

::: solution exr:lext-cp-invariants
1. By @prop:lcmp-invariants we can replace $\mathbb{C}_p$ by $\bar{\mathbb{Q}}_p$. The value group is $p^{\mathbb{Q}}$ by @cor:lext-conjugates. The residue field is the union of the residue fields of finite extensions, so it is algebraic over $\mathbb{F}_p$. It contains the classes of the roots of unity of order $p^n - 1$ for all $n$, and so all fields $\mathbb{F}_{p^n}$.
2. The field $\bar{\mathbb{Q}}_p$ is dense in $\mathbb{C}_p$. Let $\beta \in \bar{\mathbb{Q}}_p$ with the minimal polynomial $g(x)$ over $\mathbb{Q}_p$. For $h \in \mathbb{Q}[x]$ monic of the same degree and near $g(x)$, @lem:lext-continuity gives a root of $h(x)$ near $\beta$. The algebraic numbers are countable (@prop:aclo-countable).
3. Choose $c \in \mathbb{C}_p$ with $0 < \lvert c \rvert \leq r$. For different roots of unity $\zeta$, $\zeta'$ of orders prime to $p$ we have $\lvert c\zeta - c\zeta' \rvert = \lvert c \rvert$. There are infinitely many such roots of unity. So the ball contains a sequence without a convergent subsequence.
:::

::: solution exr:lext-henselian-unique
**Extensions exist.** Let $\hat K$ be the completion of $K$. A finite extension $L$ of $K$ embeds in an algebraic closure of $\hat K$ over $K$, and the absolute value there gives one on $L$.

1. Suppose that extensions are unique. Then $\bar K$ has only one absolute value that extends the one of $K$, and $x \mapsto \lvert \sigma(x) \rvert$ is equal to it for each automorphism $\sigma$ over $K$. Let $g \in \mathcal{O}[x]$ be monic and irreducible, with the roots $\alpha_1, \dots, \alpha_n$ in $\bar K$. They have size at most $1$, and they are conjugate. An automorphism $\sigma$ gives an automorphism of the residue field of $\bar K$ over $k$. So the classes $\bar\alpha_i$ are conjugate over $k$, and they all have the same minimal polynomial $r(x)$. Each irreducible factor of $\bar g(x)$ has a root $\bar\alpha_i$, so $\bar g(x)$ is a power of $r(x)$.

    Now let $f \in \mathcal{O}[x]$ be monic, and let $\bar f(x)$ have a simple root $\bar a \in k$. The monic irreducible factors of $f(x)$ over $K$ have roots of size at most $1$, so they are in $\mathcal{O}[x]$. The reduction of one of them, $g(x)$, has the root $\bar a$. It is a power of $x - \bar a$, and since the root is simple, $\bar g(x) = x - \bar a$. So $g(x)$ has degree $1$, and its root lies in $\mathcal{O}$ in the class $\bar a$. Hence $\mathcal{O}$ is henselian.
2. Suppose that a finite extension $L/K$ has two different extensions of the absolute value. If $K$ has characteristic $p$, then each $y \in L$ has a power $y^{p^m}$ that is separable over $K$. So the two are different on the maximal separable subextension. This lies in a finite Galois extension $N$ of $K$, and both absolute values extend to $N$. So $N$ has at least two places over $v$. The absolute value $v$ is not trivial, because the trivial one has only one extension to a finite extension.

    Let $w$, $D_w$ and $Z$ be as in the exercise. The group $D_w = \operatorname{Gal}(N/Z)$ permutes the places of $N$ over $w|_Z$ transitively, and it fixes $w$. So a place $w' \neq w$ of $N$ over $v$ has a restriction to $Z$ that is different from $w|_Z$. By weak approximation on $Z$ (@thm:labs-weak-approximation) there is $b \in Z$ as in the exercise.

    For $\sigma \in D_w$ we have $\sigma(b) = b$. For $\sigma \notin D_w$ we have $\lvert \sigma(b) \rvert_w = \lvert b \rvert_{\sigma^{-1}w} < 1$, while $\lvert b \rvert_w = 1$. So all conjugates of $b$ except $b$ have size less than $1$ at $w$, and there is at least one more. The minimal polynomial $g(x)$ of $b$ over $K$ has coefficients in $\mathcal{O}$, and its reduction is $x^{m - 1}(x - 1)$ with $m \geq 2$. So $1$ is a simple root of the reduction. If $\mathcal{O}$ were henselian, $g(x)$ would have a root in $K$. But $g(x)$ is irreducible of degree $m \geq 2$. So $\mathcal{O}$ is not henselian.
:::

::: solution exr:lext-not-spherical
1. We may replace $r_n$ by the largest value of $\lvert x \rvert$ that is at most $r_n$, and the disks do not change. Then $r_1 \geq r_2 \geq \dots$, because $D_{n+1} \subseteq D_n$. If the $r_n$ do not go to $0$, they are constant from some $n$ on. Then the disks are equal from there on, since each point of a disk is a center. If $r_n \to 0$, the centers $a_n$ are a Cauchy sequence. Its limit lies in all disks, because they are closed.
2. By @exr:lext-cp-invariants there is a countable dense subset $\{c_1, c_2, \dots\}$. Let $r_n = p^{1/n}$. This sequence decreases to $1$. Let $D_1$ be a disk of radius $r_1$ with $c_1 \notin D_1$. If $D_{n - 1}$ is given with the center $a$, choose $y \in \mathbb{C}_p$ with $\lvert y \rvert = r_{n - 1}$. The disks of radius $r_n < r_{n - 1}$ around $a$ and around $a + y$ lie in $D_{n - 1}$ and have no common point. So one of them does not contain $c_n$, and we take it as $D_n$.

    Suppose that $x$ lies in all $D_n$. There is $m$ with $\lvert x - c_m \rvert \leq 1$. Since $1 < r_m$ and $x \in D_m$, we get $c_m \in D_m$. This is a contradiction.
:::

::: solution exr:lext-compute-degrees
The table counts the $99$ polynomials, and the types are the pairs $(e, f)$ of the factors.

| Factors $(e, f)$ | $p = 2$ | $p = 3$ |
|---|---|---|
| $(1, 1)$, $(1, 1)$, $(1, 2)$ | $25$ | $9$ |
| $(1, 1)$, $(1, 1)$, $(2, 1)$ | $1$ | $5$ |
| $(1, 1)$, $(1, 3)$ | $0$ | $28$ |
| $(1, 1)$, $(3, 1)$ | $16$ | $17$ |
| $(1, 2)$, $(1, 2)$ | $0$ | $12$ |
| $(1, 4)$ | $25$ | $21$ |
| $(2, 2)$ | $2$ | $1$ |
| $(4, 1)$ | $28$ | $6$ |
| not decided | $2$ | $0$ |

In each decided case the sum of the products $ef$ is $4$. For $p = 2$ the case is clear from $\bar g(x)$ if $a$ is odd. If $b$ is odd too, then $\bar g(x) = x^4 + x + 1$ is irreducible. If $b$ is even, then $\bar g(x) = x(x + 1)(x^2 + x + 1)$.

The algorithm does not decide $x^4 + 4x + 4$ and $x^4 + 8x + 4$ for $p = 2$. The polygon has one side of slope $-\frac12$, and the residual polynomial is $y^2 + 1 = (y + 1)^2$ over $\mathbb{F}_2$. To decide, let $\alpha$ be a root of $x^4 + ax + 4$ with $a = 4$ or $a = 8$, so $v(\alpha) = \frac12$. We have
$$ (\alpha^2 + 2\alpha + 2)(\alpha^2 - 2\alpha + 2) = \alpha^4 + 4 = -a\alpha . $$
The difference of the two factors is $4\alpha$, with the valuation $\frac52$. If the valuations of the factors were different, the smaller one would be $\frac52$, and their sum would be larger than $5$. But the sum is $v(a) + \frac12 \leq \frac72$. So the two valuations are equal, and they are $\frac54$ for $a = 4$ and $\frac74$ for $a = 8$. Hence $4$ divides $e$, and both polynomials are irreducible with $e = 4$ and $f = 1$.
:::

::: solution exr:lext-lean-spectral
```lean
import Mathlib.Analysis.Normed.Unbundled.SpectralNorm

variable {K L : Type*} [NontriviallyNormedField K] [Field L] [Algebra K L]

theorem spectral_extends (c : K) :
    spectralNorm K L (algebraMap K L c) = ‖c‖ :=
  spectralNorm_extends c

theorem spectral_sqrt [IsUltrametricDist K] [Algebra.IsAlgebraic K L]
    {a : L} {c : K} (h : a ^ 2 = algebraMap K L c) :
    spectralNorm K L a = ‖c‖ ^ (1 / 2 : ℝ) := by
  have h2 : spectralNorm K L a ^ 2 = ‖c‖ := by
    rw [← isPowMul_spectralNorm a one_le_two, h, spectralNorm_extends]
  rw [← h2, ← Real.sqrt_eq_rpow, Real.sqrt_sq (spectralNorm_nonneg a)]
```
The first theorem is a lemma of Mathlib. For the second we use the power rule, `isPowMul_spectralNorm`: the spectral norm of $a^m$ is the $m$-th power of the one of $a$. So $\lvert a \rvert^2 = \lvert c \rvert$, and we take the square root. The power rule needs no complete field. In Mathlib the product rule for two elements is `spectralMulAlgNorm`, and there $K$ must be complete, as in @thm:lext-extension.
:::
