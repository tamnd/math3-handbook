---
title: Solutions
---

## Check yourself

::: answer chk:acfm-opening
1. Here $a = 0$, $b = -1$, $c = 1$ and $d = 0$. So $b - d = -1$, $a - c = -1$ and $bc - ad = -1$, and $R = 1 - (-1)(-1) = 0$. Since $a \neq c$, the proof gives $r_0 = (d - b)/(a - c) = -1$. Indeed $f(-1) = g(-1) = 0$.
2. Take $f = g = x^2 - 2$. Then $R = 0$, and $f$ has no root in $\mathbb{Q}$. This is the second case of part 2.
3. The language has the symbols $+$, $-$, $\cdot$, $0$ and $1$. The term $-((1 + 1) \cdot t)$ stands for $-2 t$. So each polynomial with integer coefficients is the value of a term.
:::

::: answer chk:acfm-elimination
1. The element $b$ is a root of a nonzero $g \in A[x]$, so it is algebraic over $A$. The lemma gives a field $C$ that contains each element of $M$ that is algebraic over $A$.
2. The formula $a \neq 0$. If $a \neq 0$, then $x^2 - a$ has a root, and the root is not $0$. If $a = 0$, then $x = 0$ is the only root.
3. Yes: $\overline{\mathbb{Q}}$ is algebraically closed, so $\overline{\mathbb{Q}} \preccurlyeq \mathbb{C}$ by part 2 of @cor:acfm-complete. No: the sentence $\exists x \, (x^2 + 1 = 0)$ is true in $\mathbb{C}$ and false in $\mathbb{Q}$.
:::

::: answer chk:acfm-constructible
1. Here $P = \{x^2 - y\}$, $q = x$, $d = 2$ and $c = 1$. Step 4 gives $\operatorname{prem}(x^2, x^2 - y) = y$, so $F$ is $y \neq 0$. The output is $(1 = 0 \wedge \dots) \vee (1 \neq 0 \wedge y \neq 0)$, which is equivalent to $y \neq 0$.
2. Take $p = x^2$ and $q = x$. The only root of $p$ is a root of $q$, but $p$ does not divide $q$. It divides $q^2$. If $c \neq 0$ and each root of $p$ is a root of $q$, then each factor $(x - r)^k$ of $p$ has $k \leq d$, so $p$ divides $q^d$.
3. If $x \neq 0$, the quadratic has a root. If $x = 0$, then $y z + 1 = 0$ has a root exactly when $y \neq 0$. So the set is $\mathbb{C}^2 \setminus \{(0, 0)\}$. It is open, and it is not closed.
:::

::: answer chk:acfm-nullstellensatz
1. Both are used at one step: $K \preccurlyeq L$ by @cor:acfm-complete. That corollary needs two algebraically closed fields. The field $L$ is algebraically closed because it is an algebraic closure of $L_0$.
2. $f \notin I$, and $f^2 = x^2 + 2 x y + y^2$. The ideal $I$ contains the polynomials whose monomials are all divisible by $x^2$ or by $y^2$, and only these. So $f^2 \in I$ exactly when $2 = 0$ in $K$. Each monomial of $f^3$ is divisible by $x^2$ or $y^2$, so $f^3 \in I$. The answer is $m = 2$ in characteristic $2$ and $m = 3$ otherwise.
3. Let $\mathfrak{m}$ be a maximal ideal. It is proper, so it has a zero $(a, b)$ by part 1. Then $\mathfrak{m}$ lies in the ideal of the polynomials that are $0$ at $(a, b)$. That ideal is proper, since it does not contain $1$, so the two are equal.
:::

::: answer chk:acfm-closures
1. By @thm:acfm-closure, $\operatorname{dcl}(A) = \mathbb{Q}(i)$, since a field of characteristic $0$ is perfect. And $\operatorname{acl}(A)$ is the set of the elements that are algebraic over $\mathbb{Q}(i)$, which is $\overline{\mathbb{Q}}$.
2. The polynomial $x^2 - t$ is $(x - s)^2$ with $s^2 = t$, and $s$ is in the perfect closure of $k$. So $s \in \operatorname{dcl}(k)$. The polynomial $x^2 + x + t$ has the derivative $1$, so its two roots are different. It has no root in $k$: for $x \in k$ the degree of $x^2 + x$ in $t$ is even or at most $0$. A root is separable of degree $2$ over $k$, so it is not purely inseparable, and it is not in $\operatorname{dcl}(k)$. Both roots are in $\operatorname{acl}(k)$.
3. Let $\varphi(x)$ define $\{a\}$ and $\psi(x)$ define $\{b\}$ over $A$. Then $\exists u \, \exists v \, (\varphi(u) \wedge \psi(v) \wedge x = u + v)$ defines $\{a + b\}$ over $A$.
:::

::: answer chk:acfm-functions
1. Here $e = 0$, and the pieces are quantifier-free definable over $\mathbb{Q}$ in one variable. So each piece is finite or cofinite, as in the proof of @cor:acfm-line. There are finitely many pieces, and $\mathbb{C}$ is infinite, so one of them is cofinite. On it $f = g / h$ with $g, h \in \mathbb{Q}[x]$.
2. $\mathfrak{N}$ satisfies the axioms of $\operatorname{ACF}$, which are in $\Sigma$. The proof uses this when it applies @thm:acfm-closure in $N$.
3. $X_1 = \{y = 0\}$ with $g_1 = x$ and $h_1 = 1$, and $X_2 = \{y \neq 0\}$ with $g_2 = 1$ and $h_2 = y$. Here $e = 0$.
:::

::: answer chk:acfm-imaginaries
1. $G_F = (t - u_1 - 2 u_2)(t - 3 u_1 - 4 u_2) = t^2 - 4 t u_1 - 6 t u_2 + 3 u_1^2 + 10 u_1 u_2 + 8 u_2^2$. So $d_F = (-4, -6, 3, 10, 8)$.
2. The element $a_1 - a_2$. The class is $\{(y_1, y_2) : y_1 - y_2 = a_1 - a_2\}$, so it is defined over $a_1 - a_2$. Two classes with the same difference are equal, so no other element defines it in this way.
3. In the case $n = 1$: a definable subset of $K$ is finite or cofinite by @cor:acfm-line. The proof also uses that the algebraically closed field $Q$ is infinite and equal to $\operatorname{acl}(\emptyset)$.
:::

::: answer chk:acfm-lefschetz
1. It is true in both, since each algebraically closed field satisfies it. This agrees with the theorem: it is a consequence of $\operatorname{ACF}_p$ for all $p$.
2. In $\mathbb{R}$ the polynomial $x^2 + 1$ has no zero, but $1 \notin (x^2 + 1)$. So the corollary is false with "no common zero in $K$".
3. $D = 0$. If some $f_i$ is a nonzero constant $c$, take $g_i = 1/c$ and the other one $0$. If some $f_i = 0$, the other one has no zero, so it is such a constant. Otherwise $f_1 = a x + b$ and $f_2 = c x + d$ have degree $1$ and different roots, so $a d - b c \neq 0$. Then the linear system $\alpha a + \beta c = 0$, $\alpha b + \beta d = 1$ has a solution, and $\alpha f_1 + \beta f_2 = 1$.
:::

::: answer chk:acfm-ax-grothendieck
1. The map $(u, v) \mapsto (u, v - u^2)$ is a two-sided inverse: it sends $(x, y + x^2)$ to $(x, y)$, and the map sends $(u, v - u^2)$ to $(u, v)$.
2. It uses part 3 of @thm:acfm-closure to get $\operatorname{dcl}(F) = F$. So $g$ maps $Y \cap F^n$ into itself.
3. The map $x \mapsto x^3$ is a homomorphism of the group $\mathbb{F}_q^{\times}$ of order $q - 1$, and it is one to one there exactly when $3$ does not divide $q - 1$. So it is a bijection for $q = 8$ and $q = 9$, and not for $q = 4$, $13$ and $16$.
:::

## Exercises

::: solution exr:acfm-resultant-values
Here $a = 0$, $b = -1$, $c = t$ and $d = 1$. Then $b - d = -2$ and $(a - c)(bc - ad) = (-t)(-t) = t^2$, so $R = 4 - t^2$. By part 1 of @prop:acfm-common-root a common root gives $t^2 = 4$. If $t^2 = 4$, part 2 gives a common root, or $f = g$. But $f = g$ needs $t = 0$ and $-1 = 1$, and $2 \neq 0$ in $K$. For $t = 2$, $g = (x + 1)^2$ and the common root is $-1$. For $t = -2$, $g = (x - 1)^2$ and the common root is $1$.
:::

::: solution exr:acfm-neither
The formula $x = 0 \vee \neg \, y = 0$ defines $S$. Suppose that $S$ is the zero set of a set $T$. Since $(1, 0) \notin S$, some $h \in T$ has $h(1, 0) \neq 0$. But $h(1, y)$ is $0$ for each $y \neq 0$, so it is the zero polynomial in $y$ by @prop:idom-roots, and $h(1, 0) = 0$.

The complement is $\{(x, 0) : x \neq 0\}$. Suppose that it is the zero set of $T$. Since $(0, 0)$ is not in it, some $h \in T$ has $h(0, 0) \neq 0$. But $h(x, 0)$ is $0$ for each $x \neq 0$, so it is the zero polynomial, and $h(0, 0) = 0$.
:::

::: solution exr:acfm-integers
By @cor:acfm-line each definable subset of $\mathbb{C}$ is finite or cofinite. The set $\mathbb{Z}$ is infinite, and its complement contains the infinite set $\{1/2 + n : n \in \mathbb{Z}\}$.
:::

::: solution exr:acfm-all-but-two
1. Let $\sigma$ be $\neg \, 1 + 1 = 0$. In each field of characteristic $p \neq 2$ we have $1 + 1 \neq 0$, and in characteristic $2$ we have $1 + 1 = 0$. The sentence is true in $\mathbb{C}$.
2. Suppose that $\operatorname{ACF}_0 \models \sigma$. By @thm:acfm-lefschetz, $\operatorname{ACF}_p \models \sigma$ for each $p > N$, so the set is cofinite. Otherwise $\operatorname{ACF}_0 \models \neg \sigma$, since $\operatorname{ACF}_0$ is complete. Then $\operatorname{ACF}_p \models \neg \sigma$ for each $p > N$. The theory $\operatorname{ACF}_p$ has the model $\overline{\mathbb{F}_p}$, so $\operatorname{ACF}_p \not\models \sigma$ for $p > N$, and the set is finite.
:::

::: solution exr:acfm-two-curves
If $x y = 1$, then $x \neq 0$ and $y = 1/x$. Then $x^2 + y^2 = 1$ says $x^2 + x^{-2} = 1$, which is $x^4 - x^2 + 1 = 0$. Conversely, a root $x$ of $x^4 - x^2 + 1$ is not $0$, and $y = 1/x$ is a solution. So the formula is equivalent to $x^4 - x^2 + 1 = 0$. The argument holds in each field. In $\mathbb{R}$ no $x$ satisfies the formula, since $x^4 - x^2 + 1 = (x^2 - 1/2)^2 + 3/4 > 0$.
:::

::: solution exr:acfm-real-squares
The formula $\exists y \, (y \cdot y = x)$ defines the set $[0, \infty)$ of squares, and the complement $(-\infty, 0)$ is infinite. An atomic formula in $x$ with parameters in $\mathbb{R}$ is equivalent to $f(x) = 0$ with $f \in \mathbb{R}[x]$. It defines a finite set if $f \neq 0$, and $\mathbb{R}$ if $f = 0$. So a quantifier-free formula defines a finite or cofinite set. If the theory eliminated quantifiers, $\exists y \, (y \cdot y = x)$ would be equivalent to a quantifier-free formula, which is impossible.
:::

::: solution exr:acfm-one-variable
The ring $K[x]$ is a principal ideal domain, so $(g_1, \dots, g_m) = (g)$ with $g$ a greatest common divisor of the $g_i$. Each common zero of the $g_i$ is a zero of $g = \sum_i h_i g_i$, and each zero of $g$ is a zero of each $g_i$, since $g$ divides $g_i$. If $g = 0$, then $f$ is $0$ on the infinite field $K$, so $f = 0$. If $g$ is a nonzero constant, then $(g) = K[x]$. In both cases $e = 1$ works. Otherwise $g = c \, (x - a_1)^{e_1} \cdots (x - a_s)^{e_s}$ with different $a_j$, since $K$ is algebraically closed. Since $f(a_j) = 0$, each $x - a_j$ divides $f$. Let $e = \max_j e_j$. Then $(x - a_1)^e \cdots (x - a_s)^e$ divides $f^e$, so $g$ divides $f^e$. For $f = (x - a_1) \cdots (x - a_s)$ the power $f^{e'}$ is in $(g)$ only when $e' \geq e_j$ for all $j$. So the least $e$ for all $f$ is the largest multiplicity $\max_j e_j$ of a root of $g$.
:::

::: solution exr:acfm-prime-points
The ring $R = k[x] / P$ is a domain, since $P$ is prime. Let $F$ be its field of fractions and $L$ an algebraic closure of $F$ (@thm:aclo-existence). The map $k \to R$ is one to one, since its kernel is an ideal of $k$ without $1$. So $k \subseteq R \subseteq F \subseteq L$. Let $a = (x_1 + P, \dots, x_n + P)$. Evaluation at $a$ is the ring homomorphism $k[x] \to R$ that sends $x_i$ to $x_i + P$, so $f(a) = f + P$. Thus $f(a) = 0$ exactly when $f \in P$.
:::

::: solution exr:acfm-no-root-function
Suppose that $s$ is definable over a finite set, and let $k$ be the field that the set generates. By @thm:acfm-functions with $e = 0$, finitely many quantifier-free pieces cover $\mathbb{C}$. Each is finite or cofinite, so one piece $X$ is cofinite. On it $s = g / h$ with $h \neq 0$. Then $g(a)^2 = a \, h(a)^2$ for each $a \in X$, so $g^2 = x h^2$ as polynomials by @prop:idom-roots. Here $h$ is not the zero polynomial, and so $g$ is not either. The degree $2 \deg g$ is even, and the degree $1 + 2 \deg h$ is odd. This is a contradiction.
:::

::: solution exr:acfm-automorphisms
As in the last solution, there is a cofinite set $U$ and $g, h \in \mathbb{C}[x]$ with $h \neq 0$ on $U$ and $\sigma = g / h$ on $U$. We cancel a greatest common divisor of $g$ and $h$, so $g$ and $h$ have no common root.

*$h$ is a constant.* For all but finitely many $a$, both $a$ and $a + 1$ lie in $U$, and $\sigma(a + 1) = \sigma(a) + 1$. So
$$ g(x + 1) \, h(x) = (g(x) + h(x)) \, h(x + 1) $$
at infinitely many points, and so as polynomials. Let $b$ be a root of $h$. At $x = b$ the left side is $0$, so $g(b) h(b + 1) = 0$. Since $g(b) \neq 0$, $b + 1$ is a root of $h$. Then $b, b + 1, b + 2, \dots$ are infinitely many roots, which is impossible.

*$\sigma(a) = a$ on $U$.* So $\sigma = r$ on $U$ for a polynomial $r$, and $r(x + 1) = r(x) + 1$ as before. Then $q = r - x$ has $q(n) = q(0)$ for all integers $n \geq 0$, so $q$ is a constant $d$. For all but finitely many $a$, both $a$ and $a^2$ lie in $U$. Then $\sigma(a^2) = \sigma(a)^2$ gives $a^2 + d = a^2 + 2 a d + d^2$. As a polynomial identity in $a$ this gives $2 d = 0$, so $d = 0$.

*All $a$.* For each $a$ there is an integer $n$ with $a + n \in U$. Then $\sigma(a) = \sigma(a + n) - n = a$.
:::

::: solution exr:acfm-lines
For $v = (a, b)$ let $\ell_v = b x - a y$. The zero set of $\ell_v$ in $K^2$ is the line $K v$. For a tuple $w = (v_1, \dots, v_n)$ that gives $n$ different lines, let $H_w = \ell_{v_1} \cdots \ell_{v_n}$. Its coefficients of $x^n, x^{n - 1} y, \dots, y^n$ are a nonzero tuple in $K^{n + 1}$. Let $d_w$ be this tuple divided by its first nonzero entry. For the other class let the code be $0 \in K^{n + 1}$.

If $v'$ is $c v$ with $c \neq 0$, then $\ell_{v'} = c \, \ell_v$. So tuples that give the same set of lines give proportional products, and the same $d_w$. Conversely, the zero set of $H_w$ is the union of the lines of $w$. If $d_w = d_{w'}$, the two products have the same zero set. A line through $0$ in a union of finitely many such lines is one of them, since two different lines meet only at $0$. So $w$ and $w'$ give the same set of lines.

Let $\psi(w, z)$ say one of two things. Either $w$ gives $n$ different lines, the first nonzero entry of $z$ is $1$, and the coefficients of $H_w$ are $c z$ for some $c \neq 0$. Or $w$ does not give $n$ different lines and $z = 0$. This is a formula, and $\psi(K, d_w)$ is the class of $w$. If $\psi(K, z)$ is the class of $w$, then $z = d_w$: for $n$ different lines $z$ is a multiple of $d_w$ with first nonzero entry $1$, and for the other class $z = 0$. By @lem:mstr-codes, $d_w$ is a code.
:::

::: solution exr:acfm-rational-cube
If $x < y$, then $y^3 - x^3 = (y - x)(x^2 + x y + y^2)$, and $x^2 + x y + y^2 = (x + y/2)^2 + 3 y^2 / 4 > 0$ unless $x = y = 0$. So the map is one to one. Suppose $(p/q)^3 = 2$ with $p$ and $q$ coprime. Then $p^3 = 2 q^3$, so $p$ is even, $8$ divides $2 q^3$, and $q$ is even. So $2$ has no preimage.

The proof shows $\operatorname{ACF}_0 \models \tau$, and then uses that $K$ is a model of $\operatorname{ACF}_0$. The field $\mathbb{Q}$ is not one, and $\tau$ is false in it.
:::

::: solution exr:acfm-real-line
A constant map is not one to one, so $f$ is not constant. Suppose that $\deg f$ is even, and let the leading coefficient be positive. Then there is $M > 0$ with $f(M) > f(0)$ and $f(-M) > f(0)$. Let $v = \min(f(M), f(-M))$. By the intermediate value theorem, $f$ takes the value $v$ on $[-M, 0)$ and on $(0, M]$, which contradicts one to one. A negative leading coefficient is the same with $-f$. So $\deg f$ is odd. Then $f(x)$ goes to $+\infty$ at one end and to $-\infty$ at the other. For each $c$ there are $x_1, x_2$ with $f(x_1) < c < f(x_2)$, and by the intermediate value theorem some $x$ has $f(x) = c$. For $\mathbb{Q}$ the statement is false, by @exr:acfm-rational-cube.
:::

::: solution exr:acfm-five
The function `IsBijection` of the package `acf` computes the table of values of a polynomial on $\mathbb{F}_p$.

```go file=examples/F8/acf/acfm_example_test.go region=five
for p := int64(2); p < 50; p++ {
    if big.NewInt(p).ProbablyPrime(0) && acf.IsBijection([]int64{0, 1, 0, 0, 0, 1}, p) {
        fmt.Println(p)
    }
}
```

It prints $3$ and $5$. On $\overline{\mathbb{F}_p}$ we have $x^5 + x = x (x^4 + 1)$. The polynomial $x^4 + 1$ has a root $r$ in the algebraically closed field, and $r \neq 0$. Then $r^5 + r = 0 = 0^5 + 0$, so the map is not one to one.
:::

::: solution exr:acfm-onto-only
Each $c$ has a square root in an algebraically closed field, and $1 \neq -1$ when the characteristic is not $2$. So $x \mapsto x^2$ is onto and not one to one, in $\mathbb{C}$ and in $\overline{\mathbb{F}_p}$ for $p$ odd. The sentence "onto implies one to one" is already false in $\overline{\mathbb{F}_p}$, so the proof must fail there.

It fails at the finite field $F$. From "$g$ is onto $Y$" we cannot conclude that $g$ maps $Y \cap F^n$ onto $Y \cap F^n$, since a preimage of a point of $F^n$ need not lie in $F^n$. For example $-1 \in \mathbb{F}_3$ has the preimages $\pm i \in \mathbb{F}_9 \setminus \mathbb{F}_3$.
:::

::: solution exr:acfm-degree-one
1. If all $f_i$ are $0$, each point is a common zero. Otherwise let $u$ be a greatest common divisor of the $f_i$ in $K[x]$. A root of $u$ in $\overline{K}$ is a common zero, so $u$ is a constant, and $1 = \sum_i h_i f_i$ for some $h_i$. Let $f_1$ have the largest degree $d_1$. If $d_1 = 0$, take $g_1 = 1/f_1$. Let $d_1 \geq 1$. For $i \geq 2$ divide: $h_i = q_i f_1 + g_i$ with $\deg g_i < d_1$. Then $1 = g_1 f_1 + \sum_{i \geq 2} g_i f_i$ with $g_1 = h_1 + \sum_{i \geq 2} q_i f_i$. The right side of $g_1 f_1 = 1 - \sum_{i \geq 2} g_i f_i$ has degree at most $2 d_1 - 1$, so $\deg g_1 \leq d_1 - 1 \leq d - 1$.
2. Let $d \geq 2$, and suppose that $g_1 x^d + g_2 (x - 1) = 1$ with $\deg g_2 \leq d - 2$. Then $x^d$ divides $g_2 (x - 1) - 1$, which has degree at most $d - 1$. So $g_2 (x - 1) = 1$, which is impossible. For $d = 1$ the bound $0$ is the least possible.
:::

::: solution exr:acfm-fixed-point
Let $g_1, \dots, g_N$ be the elements of $G$, and let $\delta$ bound the degrees of the maps $u \mapsto g_i u$. A polynomial map of degree at most $\delta$ is given by finitely many coefficients. Let $\sigma$ be the sentence: for all coefficients of $N$ such maps $\phi_1, \dots, \phi_N$, if $\phi_i \circ \phi_j = \phi_k$ at each point whenever $g_i g_j = g_k$, and $\phi_i$ is the identity for $g_i = 1$, then some point is fixed by all $\phi_i$. We show that $\operatorname{ACF}_\ell \models \sigma$ for each $\ell \neq p$, prime or $0$.

Let $\ell \neq p$ be prime, and take coefficients in $\overline{\mathbb{F}_\ell}$ that satisfy the hypothesis. By @prop:aclo-fpbar they lie in a finite field $\mathbb{F}_{q_0}$. Let $q = q_0^{p - 1}$. Then $\mathbb{F}_{q_0} \subseteq \mathbb{F}_q$, and $q \equiv 1 \pmod p$ by Fermat's little theorem, since $p$ does not divide $q_0$. The maps send $\mathbb{F}_q^n$ into itself, so $G$ acts on this finite set. An orbit has $|G| / |G_u|$ points, a power of $p$. So the number of fixed points is $\equiv q^n \equiv 1 \pmod p$, and some point is fixed. So $\overline{\mathbb{F}_\ell} \models \sigma$, and $\operatorname{ACF}_\ell \models \sigma$ by @cor:acfm-complete. Since this holds for infinitely many primes, $\operatorname{ACF}_0 \models \sigma$ by @thm:acfm-lefschetz.
:::

::: solution exr:acfm-inverse-p
1. Follow the proof of @thm:acfm-inverse. The inverse $g$ exists by @thm:acfm-ax-grothendieck. For each $j$, @thm:acfm-functions gives $e_j$ and pieces with $g_j^{p^{e_j}} = P_i / Q_i$. The same steps give $x_j^{p^{e_j}} Q(f(x)) = P(f(x))$ as polynomials, and we may assume that $P$ and $Q$ have no common prime factor. If $Q(y) = 0$, then $P(y) = 0$, and the theorem of the zeros shows that $Q$ is a constant. So $g_j^{p^{e_j}}$ is the polynomial $P / Q$. Let $e = \max_j e_j$. Then $g_j^{p^e} = (P/Q)^{p^{e - e_j}}$ is a polynomial for each $j$.
2. If $y^p + x = y'^p + x$, then $(y - y')^p = 0$, so $f$ is one to one. Its inverse is $g(u, v) = (u, (v - u)^{1/p})$, and $g_2^p = v - u$, so $e = 1$. The case $e = 0$ is impossible. If $g_2$ were a polynomial $P(u, v)$, then $P(0, v)^p = v$ for all $v$, and so as polynomials. The degree of the left side is a multiple of $p$.
:::

::: solution exr:acfm-lean
If $f - c$ had degree $0$, it would be a constant, and $f(0) = f(1)$. This contradicts one to one, since $0 \neq 1$. So $f - c$ has a root $x$, and $f(x) = c$.

```lean
import Mathlib.FieldTheory.IsAlgClosed.Basic

theorem surjective_of_injective_eval {K : Type*} [Field K] [IsAlgClosed K]
    (f : Polynomial K) (hf : Function.Injective fun x => f.eval x) :
    Function.Surjective fun x => f.eval x := by
  intro c
  have hdeg : (f - Polynomial.C c).degree ≠ 0 := by
    intro h0
    have h := Polynomial.eq_C_of_degree_eq_zero h0
    have h01 : f.eval 0 = f.eval 1 := by
      have e0 := congrArg (Polynomial.eval (0 : K)) h
      have e1 := congrArg (Polynomial.eval (1 : K)) h
      simp only [Polynomial.eval_sub, Polynomial.eval_C] at e0 e1
      linear_combination e0 - e1
    exact zero_ne_one (hf h01)
  obtain ⟨x, hx⟩ := IsAlgClosed.exists_root (f - Polynomial.C c) hdeg
  refine ⟨x, ?_⟩
  simpa [Polynomial.IsRoot, sub_eq_zero] using hx
```

The step `h` writes $f - c$ as the constant polynomial with its coefficient of degree $0$. The lines `e0` and `e1` evaluate this at $0$ and at $1$, and `linear_combination` subtracts them. The last two lines take the root and turn $f(x) - c = 0$ into $f(x) = c$. The proof checks with our version of Mathlib.
:::
