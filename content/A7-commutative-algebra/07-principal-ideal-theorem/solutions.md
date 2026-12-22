---
title: Solutions
---

## Check yourself

::: answer chk:kpit-opening
1. With $(x, y, z, w) = (s^3, s^2 t, s t^2, t^3)$: $xz - y^2 = s^4 t^2 - s^4 t^2 = 0$, $xw - yz = s^3 t^3 - s^3 t^3 = 0$ and $yw - z^2 = s^2 t^4 - s^2 t^4 = 0$.
2. On $y = z = 0$ both $xz - y^2$ and $yw - z^2$ vanish. The third quadric becomes $xw = 0$, so the line meets it in $(1 : 0 : 0 : 0)$ and $(0 : 0 : 0 : 1)$.
:::

::: answer chk:kpit-avoidance
1. Take $x + y^2$. It is not in $(x)$ or in $(y)$, as the terms $y^2$ and $x$ show. Modulo $x + y$ we may put $y = -x$, and $x + x^2 \neq 0$ in $k[x]$.
2. A prime that contains $x^2$ contains $x$, and $(x)$ is a prime that contains $(x^2, xy)$. So $(x)$ is the only minimal prime over the ideal, and the height is $\operatorname{ht}((x)) = 1$.
:::

::: answer chk:kpit-principal
1. The primes $(2)$ and $(3)$, each of height $1$ through the chain $(0) \subsetneq (p)$.
2. A nilpotent element lies in every prime. So the primes minimal over $(x)$ are the minimal primes of $A$, and they have height $0$.
:::

::: answer chk:kpit-height
1. By @thm:kpit-height the height is at most $2$. The ring is a domain, so height $0$ means $\mathfrak{p} = (0)$, which happens only for $f = g = 0$. Both other values occur: $(x_1)$ is minimal over $(x_1, x_1)$, and $(x_1, x_2)$ over itself.
2. If all $x_i$ were in $\mathfrak{q}$, then $\mathfrak{q}$ would be a prime with $I \subseteq \mathfrak{q} \subsetneq \mathfrak{p}$, and $\mathfrak{p}$ would not be minimal over $I$.
:::

::: answer chk:kpit-converse
1. Yes. The only prime minimal over $(x)$ is $(x)$, of height $1$, and $x + y^2 \notin (x)$. Then $(x, x + y^2) = (x, y^2)$ has radical $(x, y)$.
2. No. The proof picks $x_2$ outside the minimal primes of $(x_1)$, and $x^2 \in (x)$. Indeed $(x, x^2) = (x)$, and its minimal prime $(x)$ has height $1$, not $2$.
:::

::: answer chk:kpit-consequences
1. A principal ideal domain is Noetherian, and all its ideals are principal, the primes of height $1$ among them. So it is a unique factorization domain.
2. In $\mathbb{Z}[x]$ the chain $(0) \subsetneq (2)$ gives $(0) \subsetneq (2) \subsetneq (2, x)$. Passing to $\mathbb{Z}[x][y]$ in the same way gives $(0) \subsetneq (2) \subsetneq (2, x) \subsetneq (2, x, y)$.
:::

::: answer chk:kpit-examples
1. Replacing $y^2$ by $xz$ turns $x y^2 w$ into $x^2 z w$, of the type $x^i z w^j$ with $i = 2$ and $j = 1$. Both have the image $s^3 \cdot s^4 t^2 \cdot t^3 = s^6 \cdot s t^2 \cdot t^3 = s^7 t^5$.
2. The chain $(0) \subsetneq (x_4) \subsetneq (x_4, x_5) \subsetneq (x_4, x_5, x_6) = \mathfrak{p}_3$ consists of primes of $A$ inside $\mathfrak{p}_3$, so they do not meet $S$. By @thm:lclz-prime-correspondence their extensions to $S^{-1}A$ form a chain of primes of length $3$.
:::

::: answer chk:kpit-fibres
1. Here $\mathfrak{m}B = t^2 B$ and $B/\mathfrak{m}B \cong k[t]/(t^2)$, of dimension $0$. Then @eq:kpit-fibre reads $1 \le 1 + 0$, with equality.
2. A prime of $B$ over $\mathfrak{m}$ contains $\mathfrak{m}B = (x)$. The primes of $k[x, u]$ inside $(x, u)$ that contain $x$ are $(x)$, and $(x, g)$ for an irreducible $g \in k[u]$ with $g(0) = 0$, that is $g = u$ up to a unit. So the primes are $(x)$ and $(x, u)$.
:::

## Exercises

::: solution exr:kpit-heights-xyz
Both ideals are prime, with quotients $k[y, z]$ and $k[z]$. The chain $(0) \subsetneq (x) \subsetneq (x, y)$ gives heights at least $1$ and $2$, and @thm:kpit-height gives at most $1$ and $2$. So $\operatorname{ht}((x)) = 1$ and $\operatorname{ht}((x, y)) = 2$. The quotients have dimensions $2$ and $1$ by @cor:nlst-polynomial-dimension. In both cases @eq:kpit-height-dim holds with equality, $1 + 2 = 2 + 1 = 3$.
:::

::: solution exr:kpit-heights-z
The primes minimal over $(6)$ are $(2)$ and $(3)$, each of height $1$, so $\operatorname{ht}((6)) = 1$. The ideal $(2, x)$ of $\mathbb{Z}[x]$ is maximal, since $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. The chain $(0) \subsetneq (2) \subsetneq (2, x)$ gives height at least $2$, and @thm:kpit-height gives at most $2$. So $\operatorname{ht}((2, x)) = 2$.
:::

::: solution exr:kpit-principal-prime
Let $\mathfrak{p}$ be minimal over $(x)$. By @thm:kpit-principal, $\operatorname{ht}(\mathfrak{p}) \le 1$. As $A$ is a domain, $(0)$ is prime, and $(0) \subsetneq \mathfrak{p}$ because $x \neq 0$ lies in $\mathfrak{p}$. So $\operatorname{ht}(\mathfrak{p}) = 1$. If $\mathfrak{p} = (x)$ is a nonzero principal prime, then $x$ is a nonunit and $\mathfrak{p}$ is minimal over $(x)$, so it has height $1$.
:::

::: solution exr:kpit-avoidance
Induction on $n$. For $n = 1$ there is nothing to show. Let $n \ge 2$. If $I$ lies in the union of $n - 1$ of the ideals, the induction hypothesis applies to them. Otherwise, for each $j$ pick $a_j \in I$ outside every $I_i$ with $i \neq j$. Then $a_j \in I_j$.

For $n = 2$ put $a = a_1 + a_2 \in I$. If $a \in I_1$, then $a_2 = a - a_1 \in I_1$, which is false. In the same way $a \notin I_2$.

For $n \ge 3$ the ideal $I_n$ is prime. Put $a = a_n + a_1 a_2 \cdots a_{n - 1} \in I$. If $a \in I_n$, then $a_1 \cdots a_{n - 1} \in I_n$, so some $a_i$ with $i < n$ lies in the prime $I_n$, which is false. If $a \in I_j$ with $j < n$, then $a_1 \cdots a_{n - 1} \in I_j$ since $a_j \in I_j$, so $a_n \in I_j$, which is false.

In both cases $a \in I$ lies in no $I_j$. This contradicts $I \subseteq I_1 \cup \dots \cup I_n$.
:::

::: solution exr:kpit-avoidance-fails
The ring $A$ has the basis $1, x, y$ over $\mathbb{F}_2$, with $x^2 = xy = y^2 = 0$. So $\mathfrak{m} = \{0, x, y, x + y\}$. A multiple of $x$ is $(a + bx + cy)x = ax$ with $a \in \mathbb{F}_2$, so $(x) = \{0, x\}$. Likewise $(y) = \{0, y\}$ and $(x + y) = \{0, x + y\}$. Their union is $\mathfrak{m}$, which has four elements and lies in none of them. The ideals are not prime: $y \cdot y = 0$ lies in $(x)$ while $y$ does not, and similarly for the others. So none of the three ideals is prime, while the stronger form of @exr:kpit-avoidance allows at most two ideals that are not prime.
:::

::: solution exr:kpit-local-finite
1. Every prime lies in $\mathfrak{m}$, so every chain of primes extends to a chain that ends at $\mathfrak{m}$, and $\dim A = \operatorname{ht}(\mathfrak{m})$. The ideal $\mathfrak{m}$ is finitely generated as $A$ is Noetherian. So $\mathfrak{m}/\mathfrak{m}^2$ has finite dimension $d$ over $k$, and $\mathfrak{m}$ has a generating set with $d$ elements by A6, @prop:jrad-minimal-generators. As $\mathfrak{m}$ is minimal over itself, @thm:kpit-height gives $\operatorname{ht}(\mathfrak{m}) \le d$.
2. A prime $\mathfrak{p}$ is generated by finitely many elements, say $n$, and is minimal over itself. So $\operatorname{ht}(\mathfrak{p}) \le n$ by @thm:kpit-height.
:::

::: solution exr:kpit-height-dim
1. The minimal primes of $A$ are $(x)$ and $(y, z)$, as in @ex:kpit-two-components, so $\operatorname{ht}(I) = 0$. The ring $A/I$ is $k[x]$ localized at $(x)$, of dimension $1$. The ring $A/(x)$ is $k[y, z]$ localized at $(y, z)$, of dimension $2$. Every chain of primes can be extended downwards to start at a minimal prime, and $\dim A/(y, z) = 1$, so $\dim A = 2$. Now $0 + 1 < 2$.
2. A nonzero prime $\mathfrak{p}$ satisfies $(0) \subsetneq \mathfrak{p} \subseteq \mathfrak{m}$. If $\mathfrak{p} \neq \mathfrak{m}$, this chain has length $2$. So the primes of $A$ are $(0)$ and $\mathfrak{m}$. For $I = 0$ both sides of @eq:kpit-height-dim equal $1$. For a proper $I \neq 0$ the only prime over $I$ is $\mathfrak{m}$, so $\operatorname{ht}(I) = 1$ and $\dim A/I = 0$. Again both sides equal $1$.
:::

::: solution exr:kpit-xy-zw
View $f = xy - zw$ as a polynomial of degree $1$ in $x$ over $R = k[y, z, w]$, with coefficients $y$ and $-zw$. If $f = gh$, the degrees in $x$ add up to $1$, so one factor, say $h$, lies in $R$. Then $h$ divides $y$ and $zw$, whose only common divisors in the unique factorization domain $R$ are units. So $f$ is irreducible. The ring $k[x, y, z, w]$ is a unique factorization domain by A4, @thm:pring-ufd, so $f$ is prime by A4, @prop:ufd-ufd-irreducible-prime. By @prop:kpit-principal-prime, $(f)$ has height $1$.
:::

::: solution exr:kpit-nonzerodivisor
1. By @thm:lclz-prime-correspondence the primes of $A_{\mathfrak{p}}$ match the primes of $A$ inside $\mathfrak{p}$, and $\mathfrak{p}$ is the only one. So $\mathfrak{p}A_{\mathfrak{p}}$ is the only prime of $A_{\mathfrak{p}}$, hence its nilradical. Let $a \neq 0$ in $\mathfrak{p}$. Then $a/1$ is nilpotent, so $s a^n = 0$ for some $s \notin \mathfrak{p}$ and $n \ge 1$. Take $n$ least with such an $s$. Put $b = s a^{n - 1}$. Then $b \neq 0$: for $n = 1$ this is $s \neq 0$, and for $n \ge 2$ it follows from the choice of $n$. Since $ab = 0$, the element $a$ is a zero divisor.
2. Let $\mathfrak{p}$ be minimal over $(x)$. Then $\operatorname{ht}(\mathfrak{p}) \le 1$ by @thm:kpit-principal. If $\operatorname{ht}(\mathfrak{p}) = 0$, then $\mathfrak{p}$ is a minimal prime of $A$ that contains $x$, so $x$, which is not $0$, is a zero divisor by part 1, which is false. So every prime minimal over $(x)$ has height $1$. Such primes exist by @prop:prsp-minimal-exist, as $(x) \neq A$. Hence $\operatorname{ht}((x)) = 1$.
:::

::: solution exr:kpit-height-quotient
1. Write $x = x_1$, $\bar A = A/(x)$ and $\bar{\mathfrak{p}} = \mathfrak{p}/(x)$, and let $h = \operatorname{ht}(\bar{\mathfrak{p}})$. It is finite by @cor:kpit-local-finite. By @thm:kpit-converse in the Noetherian ring $\bar A$, there are $y_1, \dots, y_h \in \mathfrak{p}$ whose classes have $\bar{\mathfrak{p}}$ as a minimal prime. Let $\mathfrak{q}$ be a prime with $(x, y_1, \dots, y_h) \subseteq \mathfrak{q} \subseteq \mathfrak{p}$. Then $\mathfrak{q}/(x)$ is a prime of $\bar A$ that contains the classes of the $y_i$ and lies in $\bar{\mathfrak{p}}$, so $\mathfrak{q} = \mathfrak{p}$. So $\mathfrak{p}$ is minimal over $h + 1$ elements, and $\operatorname{ht}(\mathfrak{p}) \le h + 1$ by @thm:kpit-height.
2. The case $n = 1$ is part 1. For $n \ge 2$, part 1 gives $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/(x_1)) + 1$. In the Noetherian ring $A/(x_1)$ the prime $\mathfrak{p}/(x_1)$ contains the classes of $x_2, \dots, x_n$. The quotient of $A/(x_1)$ by them is $A/I$, and the image of $\mathfrak{p}$ there is $\mathfrak{p}/I$. By induction $\operatorname{ht}(\mathfrak{p}/(x_1)) \le \operatorname{ht}(\mathfrak{p}/I) + n - 1$. Adding gives the claim. When $\mathfrak{p}$ is minimal over $I$, the right side is $n$, and we recover @thm:kpit-height.
:::

::: solution exr:kpit-converse-ideals
Put $J_i = (x_1, \dots, x_i)$, with $J_0 = (0)$. We choose $x_1, x_2, \dots$ in turn so that every prime minimal over $J_i$ has height exactly $i$. For $i = 0$ these are the minimal primes of $A$, of height $0$.

Let $i < n$ and suppose $J_i$ is chosen. By @thm:prsp-components there are finitely many primes $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ minimal over $J_i$, each of height $i < n$. If $I \subseteq \mathfrak{q}_j$, then $\operatorname{ht}(I) \le \operatorname{ht}(\mathfrak{q}_j) = i$, which is false. By @prop:kpit-avoidance there is $x_{i + 1} \in I$ outside every $\mathfrak{q}_j$. Let $\mathfrak{Q}$ be a prime minimal over $J_{i + 1}$. It contains some $\mathfrak{q}_j$ by @prop:prsp-minimal-exist, strictly since $x_{i + 1} \in \mathfrak{Q}$. A chain of length $i$ below $\mathfrak{q}_j$ extends by $\mathfrak{Q}$, so $\operatorname{ht}(\mathfrak{Q}) \ge i + 1$. @thm:kpit-height gives $\operatorname{ht}(\mathfrak{Q}) \le i + 1$.

Since $J_i \subseteq I \neq A$, primes minimal over $J_i$ exist, so $\operatorname{ht}(J_i) = i$ for each $i \le n$.
:::

::: solution exr:kpit-ufd
*From unique factorization.* Let $\mathfrak{p}$ be a prime of height $1$ and $a \neq 0$ in $\mathfrak{p}$. Then $a$ is a nonunit, and a product of irreducible elements, which are prime by A4, @prop:ufd-ufd-irreducible-prime. One of them, $\pi$, lies in $\mathfrak{p}$. So $(0) \subsetneq (\pi) \subseteq \mathfrak{p}$ with $(\pi)$ prime, and $\operatorname{ht}(\mathfrak{p}) = 1$ forces $\mathfrak{p} = (\pi)$.

*Factorizations exist.* Suppose some nonzero nonunit is not a product of irreducible elements. As $A$ is Noetherian, among the ideals $(a)$ for such $a$ there is a maximal one. This $a$ is not irreducible, so $a = bc$ with nonunits $b$ and $c$. If $(a) = (b)$, then $b = ad$ for some $d$, and $a = adc$ gives $dc = 1$, which is false. So $(a) \subsetneq (b)$, and likewise $(a) \subsetneq (c)$. By maximality $b$ and $c$ are products of irreducible elements, and then so is $a$, a contradiction.

*Irreducible elements are prime.* Let $a$ be irreducible. A prime $\mathfrak{p}$ minimal over $(a)$ exists by @prop:prsp-minimal-exist and has height $1$ by @prop:kpit-principal-prime. By hypothesis $\mathfrak{p} = (\pi)$. Then $a = \pi c$, and $c$ is a unit since $a$ is irreducible and $\pi$ is not a unit. So $(a) = (\pi)$ is prime.

By A4, @prop:ufd-prime-criterion, $A$ is a unique factorization domain.
:::

::: solution exr:kpit-polynomial-bound
1. By @thm:lclz-fibre the primes of $A[x]$ over a prime $\mathfrak{p}$ of $A$ match, with inclusions, the primes of $A[x] \otimes_A k(\mathfrak{p}) \cong k(\mathfrak{p})[x]$. This is a principal ideal domain, and its chains have at most two primes.
2. The lower bound of the proof of @thm:kpit-polynomial holds for every ring. If $\dim A = r$ is finite, a chain of $m + 1$ primes of $A[x]$ contracts to at most $r + 1$ distinct primes of $A$, since these form a chain. By part 1 each is the contraction of at most two primes of the chain. So $m + 1 \le 2(r + 1)$, and $m \le 2r + 1$. If $\dim A = \infty$ there is nothing to show.
3. Only the upper bound uses it. It needs @cor:kpit-local-finite for the finite height $d$ and @thm:kpit-converse in the Noetherian local ring $A_{\mathfrak{p}}$. It also needs @thm:kpit-height in $A_{\mathfrak{p}}[x]$, which is Noetherian by A4, @thm:noeth-hilbert-basis.
:::

::: solution exr:kpit-nagata
Write $V_i$ for the $i$-th block of variables, so $\mathfrak{p}_i = (V_i)$. A polynomial lies in $\mathfrak{p}_i$ exactly when each of its terms contains a variable of $V_i$. So a nonzero $f$ lies in $\mathfrak{p}_i$ only for the finitely many $i$ with $V_i$ meeting the variables of $f$.

1. The case $J = 0$ is trivial. Let $f \neq 0$ in $J$, and let $F$ be the finite set of $i$ with $f \in \mathfrak{p}_i$. Suppose $J \not\subseteq \mathfrak{p}_i$ for every $i \in F$, and pick $h_i \in J \setminus \mathfrak{p}_i$. Let $A'$ be the polynomial ring in the finitely many variables that occur in $f$ and the $h_i$, and $J'$ the ideal of $A'$ generated by these elements. Every $g \in J'$ lies in $J$, so in some $\mathfrak{p}_i$, and then in the prime $\mathfrak{p}_i \cap A'$. For the finitely many blocks $V_i$ that meet the variables of $A'$ this prime is proper and nonzero. For the other blocks $\mathfrak{p}_i \cap A' = 0$, which lies in the others. So $J'$ lies in a finite union of primes of $A'$, and in one of them, $\mathfrak{p}_i \cap A'$, by @prop:kpit-avoidance. Then $f \in \mathfrak{p}_i$, so $i \in F$, and $h_i \in \mathfrak{p}_i$, a contradiction.
2. By @thm:lclz-prime-correspondence the primes of $B = S^{-1}A$ come from the primes of $A$ that do not meet $S$, that is, that lie in $\bigcup_i \mathfrak{p}_i$. By part 1 these are the primes inside some $\mathfrak{p}_i$. Distinct blocks give incomparable $\mathfrak{p}_i$, so the maximal ideals of $B$ are the $\mathfrak{p}_i B$. A nonzero $f/s$ lies in $\mathfrak{p}_i B$ exactly when $f \in \mathfrak{p}_i$, so in finitely many of them.
3. Localizing $B$ at $\mathfrak{p}_i B$ inverts $A \setminus \mathfrak{p}_i$, so $B_{\mathfrak{p}_i B} \cong A_{\mathfrak{p}_i}$. The nonzero polynomials in the variables outside $V_i$ lie outside $\mathfrak{p}_i$. Inverting them first gives $L[V_i]$, where $L$ is the field of fractions of the polynomial ring in those variables. So $A_{\mathfrak{p}_i}$ is the localization of $L[V_i]$ at the prime $(V_i)$. It is Noetherian by A4, @thm:noeth-hilbert-basis and @prop:lclz-noetherian. By @prop:lclz-height its dimension is the height of $(V_i)$ in $L[V_i]$. This height is $i$. The chain of ideals generated by the first $j$ variables of $V_i$ has length $i$, and @thm:kpit-height gives at most $i$.
4. Let $I_1 \subseteq I_2 \subseteq \dots$ be ideals of $R$. If all are $0$ there is nothing to show. Otherwise pick $f \neq 0$ in some $I_N$, and let $\mathfrak{m}_1, \dots, \mathfrak{m}_r$ be the maximal ideals that contain $f$. For each $j$ the chain $(I_n)_{\mathfrak{m}_j}$ stops in the Noetherian ring $R_{\mathfrak{m}_j}$, say from $n_j$ on. At any other maximal ideal $\mathfrak{m}$, the image of $f$ is a unit, so $(I_n)_{\mathfrak{m}} = R_{\mathfrak{m}}$ for $n \ge N$. Let $n_0$ be the largest of $N, n_1, \dots, n_r$. For $n \ge n_0$ the module $I_n/I_{n_0}$ vanishes at every maximal ideal, so it is $0$ by @prop:lclz-exact-local. So the chain stops, and $R$ is Noetherian. By parts 2 and 3, $B$ satisfies these hypotheses, so it is Noetherian. Its maximal ideal $\mathfrak{p}_i B$ has height $i$ by @prop:lclz-height and part 3, so $\dim B = \infty$.
:::

::: solution exr:kpit-not-noetherian
1. The map $A \to D$, $f \mapsto f(0)$, is onto, since $D \subseteq A$ as constants. Its kernel is $\mathfrak{q} = sK[s]$, as every polynomial without constant term lies in $A$. Since $D$ is a domain, $\mathfrak{q}$ is prime. The ideal $\mathfrak{m}$ is the kernel of the map onto $D/tD \cong k$, so it is maximal.
2. The element $t$ lies in $\mathfrak{m}$. If $f \in \mathfrak{m}$, then $f/t \in K[s]$ has constant term $f(0)/t \in D$, so $f/t \in A$ and $f \in tA$. So $\mathfrak{m} = tA$ is prime and minimal over $(t)$. Also $0 \neq s \in \mathfrak{q}$, and $\mathfrak{q} \subsetneq \mathfrak{m}$ since $t \notin \mathfrak{q}$. So $(0) \subsetneq \mathfrak{q} \subsetneq \mathfrak{m}$, and $\operatorname{ht}(\mathfrak{m}) \ge 2$.
3. The ring $A$ is not Noetherian. Each $s/t^n$ lies in $A$, and $s/t^n = t \cdot s/t^{n + 1}$, so $(s/t^n) \subseteq (s/t^{n + 1})$. If $s/t^{n + 1} = g \cdot s/t^n$ with $g \in A$, then $g = 1/t$ in the domain $K[s]$, but $g(0) = 1/t \notin D$. So the chain $(s) \subsetneq (s/t) \subsetneq (s/t^2) \subsetneq \dots$ never stops.
:::

::: solution exr:kpit-krull-argument
1. The ideals of the ring $A/(x)$ are $A$-submodules, so $A/(x)$ is Artinian. Its primes are maximal by @thm:nart-akizuki, so $\mathfrak{m}$ is the only prime of $A$ that contains $x$, and $x \notin \mathfrak{q}$. Put $J_n = \mathfrak{q}^{(n)} + (x)$. These ideals decrease, and each $A/J_n$ is a quotient of $A/(x)$. By @thm:flen-length-additive the lengths $\ell(A/J_n)$ do not decrease and are at most $\ell(A/(x))$. So they are constant from some $N$ on, and then $\ell(J_n/J_{n + 1}) = 0$, again by @thm:flen-length-additive. So $J_n = J_{n + 1}$ for $n \ge N$.
2. Let $a \in \mathfrak{q}^{(n)}$ and write $a = b + cx$ with $b \in \mathfrak{q}^{(n + 1)}$. Then $cx \in \mathfrak{q}^{(n)}$. This ideal is $\mathfrak{q}$-primary by @prop:pdec-symbolic, which needs no chain condition, and $x \notin \mathfrak{q}$, so $c \in \mathfrak{q}^{(n)}$. Hence $M = \mathfrak{q}^{(n)}/\mathfrak{q}^{(n + 1)}$ satisfies $M = xM \subseteq \mathfrak{m}M$. It is finitely generated, so $M = 0$ by Nakayama's lemma (A6, @thm:jrad-nakayama).
3. Take such an $n$, and put $\mathfrak{n} = \mathfrak{q}A_{\mathfrak{q}}$. By the definition of the symbolic power and @lem:lclz-ideals, $\mathfrak{q}^{(n)}A_{\mathfrak{q}} = \mathfrak{n}^n$, and likewise for $n + 1$. So $\mathfrak{n}^n$ is finitely generated and equals $\mathfrak{n}^{n + 1} = \mathfrak{n} \cdot \mathfrak{n}^n$. Nakayama's lemma in the local ring $A_{\mathfrak{q}}$ gives $\mathfrak{n}^n = 0$. Hence $\mathfrak{n}$ is the only prime of $A_{\mathfrak{q}}$, and $\operatorname{ht}(\mathfrak{q}) = 0$.
4. In a Noetherian ring, localize at $\mathfrak{p}$ as in the proof of @thm:kpit-principal. Every ideal is finitely generated, and $A/(x)$ has finite length as in the text. So every prime strictly below $\mathfrak{p}$ has height $0$, and $\operatorname{ht}(\mathfrak{p}) \le 1$. In the example, $A_{\mathfrak{m}}/(t) \cong A/\mathfrak{m} = k$ has length $1$, by part 2 of @exr:kpit-not-noetherian. The prime $\mathfrak{q}A_{\mathfrak{m}}$ lies strictly inside $\mathfrak{m}A_{\mathfrak{m}}$ and contains $s \neq 0$, so its height is at least $1$ in the domain $A_{\mathfrak{m}}$. By part 3, only finitely many of its symbolic powers are finitely generated.
:::

::: solution exr:kpit-compute
For $(xy, xz)$ the program lists the sets $\{x\}$ and $\{y, z\}$, so the minimal primes are $(x)$ and $(y, z)$ and the height is $1$. The zero set is the plane $x = 0$ together with the $x$-axis. For $(xy, yz, xz)$ it lists $\{x, y\}$, $\{x, z\}$ and $\{y, z\}$, so the height is $2$. The zero set is the union of the three coordinate axes. The matrix with rows $(x, y, z, w)$ and $(y, z, w, v)$ has $\binom{4}{2} = 6$ minors:
$$ xz - y^2 , \quad xw - yz , \quad xv - yw , \quad yw - z^2 , \quad yv - zw , \quad zv - w^2 . $$
The minors vanish on the cone over the rational normal curve $(s^4 : s^3 t : s^2 t^2 : s t^3 : t^4)$ in four-dimensional projective space. That they cut out exactly this cone is stated here without proof.
:::

::: solution exr:kpit-lean
The ideal `Ideal.span {x}` is principal, and Mathlib finds this instance. The theorem `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes` is @thm:kpit-principal.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] (x : R) (p : Ideal R)
    (hp : p ∈ (Ideal.span {x}).minimalPrimes) : p.height ≤ 1 :=
  Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes _ p hp
```
:::
