---
title: Solutions
---

## Check yourself

::: answer chk:crd-cardinals
1. The cardinals are $7$ and $\omega$. The ordinals $\omega + 7$, $\omega \cdot 2$ and $\omega^\omega$ are countable and larger than $\omega$, so each is equinumerous to the smaller ordinal $\omega$.
2. $|\omega^2 + 3| = \aleph_0$, as $\omega^2 + 3$ is countable and infinite. $|\{0, 2, 4, 6\}| = 4$.
3. The elements of $\omega \cdot 2$ are the $n$ and the $\omega + n$ for $n < \omega$. Send $n$ to $2n$ and $\omega + n$ to $2n + 1$.
:::

::: answer chk:crd-hartogs
1. $h(\{a, b, c\}) = 4$, as $0, 1, 2, 3$ inject and $4$ does not. The set $\omega + 5$ is countable, so the ordinals that inject into it are the countable ones, and $h(\omega + 5) = \omega_1$.
2. It is a set of ordinals, and it is closed downward, so it is transitive. A transitive set of ordinals is an ordinal, by @def:wo-ordinal.
3. No: $\omega_\omega$ is the supremum of the $\omega_n$, and each $\omega_n$ has a successor cardinal $\omega_{n + 1} < \omega_\omega$. Yes: it is an infinite cardinal, so a limit ordinal by @prop:crd-initial-limit.
:::

::: answer chk:crd-arithmetic
1. $3 + 4 = 7$, and $3 \cdot \aleph_0 = \aleph_0$, as $\aleph_0 \le 3 \cdot \aleph_0 \le \aleph_0 \cdot \aleph_0 = \aleph_0$. In the same way, $\aleph_0 + \aleph_1 = \aleph_1$ follows from @prop:crd-max of the next section.
2. For $(2, 3)$, $d = 5$, and the place is $15 + 3 = 18$. For $z = 12$, the largest $d$ with $d(d + 1)/2 \le 12$ is $d = 4$, with $10$, so $y = 2$, $x = 2$, and the pair is $(2, 2)$.
3. $\alpha = \omega$. The ordinal sum is $\omega + 1 \ne \omega$, while the cardinal sum is $\aleph_0 + 1 = \aleph_0 = \omega$.
:::

::: answer chk:crd-hessenberg
1. $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$, $(0, 2)$, $(1, 2)$, $(2, 0)$, $(2, 1)$, $(2, 2)$, $(0, 3)$.
2. $m = \lfloor \sqrt{30} \rfloor = 5$ and $r = 30 - 25 = 5$. As $r \ge m$, the pair is $(5, r - m) = (5, 0)$.
3. $\aleph_0 \cdot \aleph_1 = \aleph_1$, so the first sum is $\aleph_2 + \aleph_1 = \aleph_2$. And $\aleph_\omega \cdot 5 = \aleph_\omega$.
:::

::: answer chk:crd-exponentiation
1. $3^2 = 9$, $2^3 = 8$, $1^{\aleph_0} = 1$, as there is one function into a set of one element, and $\aleph_0^2 = \aleph_0 \cdot \aleph_0 = \aleph_0$.
2. By part 2 of @prop:crd-power-laws, $(2^{\aleph_0})^{\aleph_1} = 2^{\aleph_0 \cdot \aleph_1} = 2^{\aleph_1}$.
3. The cardinal. The ordinal $2^\omega$ is $\omega$, a countable set, while $2^{\aleph_0}$ is uncountable.
:::

::: answer chk:crd-sums-products
1. The term $n = 0$ adds nothing, and the others are nonzero, so @prop:crd-sum-sup gives $\sum_{n < \omega} n = \aleph_0 \cdot \aleph_0 = \aleph_0$. Also $\sum_{n < \omega} \aleph_1 = \aleph_0 \cdot \aleph_1 = \aleph_1$.
2. It picks one map $f_i$ from $\kappa$ onto $A_i$ for each $i$ at once. Here, it also uses a well-order on $I \times \kappa$, which choice gives.
3. The product $\prod_{n < \omega} 2$ is the set of the functions $f$ on $\omega$ with $f(n) \in 2$, that is ${}^{\omega}2$, of size $2^{\aleph_0}$.
:::

::: answer chk:crd-beth
1. $|\mathcal{P}(\mathcal{P}(\mathbb{N}))| = 2^{2^{\aleph_0}} = \beth_2$.
2. Equal. Restriction to $\mathbb{Q} \cap [0, 1]$ is an injection into a set of size $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$, and the constant functions give $\mathfrak{c}$ of them.
3. Under the hypothesis, $\beth_\alpha = \aleph_\alpha$ for each $\alpha$, so $\beth_3 = \aleph_3$.
:::

## Exercises

::: solution exr:crd-compute
1. $12$, $35$, $32$ and $25$.
2. $\aleph_0 + 5 = \aleph_0$ and $\aleph_0 \cdot 5 = \aleph_0$, by @prop:crd-max. $5^{\aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, by @ex:crd-finite-powers. $\aleph_0^5 = \aleph_0$, by @thm:crd-hessenberg.
3. $\aleph_3$, $\aleph_3$ and $\aleph_\omega$, by @prop:crd-max.
4. $0^0 = 1$, as the empty function is the one function from $\emptyset$ to $\emptyset$. $0^{\aleph_0} = 0$, as there is no function from a nonempty set to $\emptyset$. $1^{\aleph_1} = 1$.
:::

::: solution exr:crd-familiar-sizes
- $|\mathbb{Z}| = \aleph_0$, as F1 listed $\mathbb{Z}$ as $0, 1, -1, 2, -2, \dots$
- $|\mathbb{Q} \times \mathbb{Q}| = \aleph_0 \cdot \aleph_0 = \aleph_0$, by @ex:crd-rationals.
- The finite subsets of $\omega$: send $S$ to $\sum_{n \in S} 2^n$. This is a bijection onto $\omega$, by the binary notation, so there are $\aleph_0$ of them.
- Let $\kappa = |\mathbb{R} \setminus \mathbb{Q}|$. Then $\mathfrak{c} = \aleph_0 + \kappa$. If $\kappa$ were at most $\aleph_0$, the sum would be $\aleph_0$. So $\kappa$ is infinite and $\mathfrak{c} = \max(\aleph_0, \kappa) = \kappa$.
- $|[0, 1]| = \mathfrak{c}$. It lies in $\mathbb{R}$, and it contains the interval $(0, 1)$, which F1 showed equinumerous to $\mathbb{R}$.
- $|{}^{\omega}\omega| = \aleph_0^{\aleph_0} = \mathfrak{c}$, by @prop:crd-continuum.
- $|\mathcal{P}(\mathbb{Q})| = 2^{\aleph_0} = \mathfrak{c}$.
:::

::: solution exr:crd-which-cardinals
The cardinals are $0$, $1$, $100$, $\omega$, $\omega_1$, $\omega_2$ and $\omega_\omega$. The ordinals $\omega + 1$, $\omega \cdot \omega$, $\omega^\omega$ and $\varepsilon_0$ are countable and infinite, with cardinal $\aleph_0$. The ordinals $\omega_1 + \omega$ and $\omega_1 \cdot 2$ have cardinal $\aleph_1$, as they lie between $\omega_1$ and $\omega_2$. The ordinal $\omega_1 + \omega$ is the disjoint union of a copy of $\omega_1$ and a copy of $\omega$, of size $\aleph_1 + \aleph_0 = \aleph_1$.
:::

::: solution exr:crd-ordinal-or-cardinal
1. The ordinal is $\omega \cdot 2$, and the cardinal is $\aleph_0$.
2. As ordinals, $1 + \omega = \omega$ and $\omega + 1 > \omega$. As cardinals, both sums are $\aleph_0$.
3. As ordinals, $\omega \cdot 2 = \omega + \omega$ and $2 \cdot \omega = \omega$. As cardinals, both products are $\aleph_0$.
4. As an ordinal, $2^\omega = \omega$. As a cardinal, $2^{\aleph_0} = \mathfrak{c} > \aleph_0$.
:::

::: solution exr:crd-double
As $2 \le \kappa$, part 5 of @prop:crd-laws gives $\kappa \le \kappa + \kappa = 2 \cdot \kappa \le \kappa \cdot \kappa = \kappa$. Here $\kappa + \kappa = 2 \cdot \kappa$, as both are the size of $\kappa \times 2$. For the second claim, let $|A| = \kappa$. Then $A \approx \kappa \approx \kappa \times 2$, as $2 \cdot \kappa = \kappa$. Let $g \colon \kappa \times 2 \to A$ be a bijection. The sets $g[\kappa \times \{0\}]$ and $g[\kappa \times \{1\}]$ are disjoint, each of size $\kappa$, and their union is $A$.
:::

::: solution exr:crd-aleph-zero-n
For $n = 1$ there is nothing to prove. If $\aleph_0^n = \aleph_0$, then $\aleph_0^{n + 1} = \aleph_0^n \cdot \aleph_0 = \aleph_0 \cdot \aleph_0 = \aleph_0$, by part 1 of @prop:crd-power-laws and Cantor's pairing function. Here $\aleph_0^{n + 1}$ is the size of ${}^{n + 1}\omega$, and ${}^{n + 1}\omega \approx {}^{n}\omega \times \omega$ by the restriction to $n$ and the last value. With $C$ for Cantor's pairing function, $(x, y, z) \mapsto C(C(x, y), z)$ is a bijection from $\omega \times \omega \times \omega$ to $\omega$. It is the composite of the bijection $((x, y), z) \mapsto (C(x, y), z)$ with $C$.
:::

::: solution exr:crd-plane
1. $|\mathbb{R} \times \mathbb{R}| = \mathfrak{c} \cdot \mathfrak{c} = 2^{\aleph_0} \cdot 2^{\aleph_0} = 2^{\aleph_0 + \aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, by part 1 of @prop:crd-power-laws.
2. Send $(S, T)$ to $\{2n : n \in S\} \cup \{2n + 1 : n \in T\}$. The inverse sends $U$ to $(\{n : 2n \in U\}, \{n : 2n + 1 \in U\})$. So $\mathcal{P}(\omega)^2 \approx \mathcal{P}(\omega)$, and with $\mathbb{R} \approx \mathcal{P}(\omega)$ of @prop:crd-continuum, $\mathbb{R}^2 \approx \mathbb{R}$.
:::

::: solution exr:crd-power-laws
1. For sets $A$, $A'$ and $C$, send $f \colon C \to A \times A'$ to the pair $(p \circ f, p' \circ f)$, where $p$ and $p'$ are the two projections. The inverse sends $(g, g')$ to $c \mapsto (g(c), g'(c))$. The two maps undo each other, so the first map is a bijection from ${}^{C}(A \times A')$ to ${}^{C}A \times {}^{C}A'$.
2. Here $\kappa^\lambda = 0^0 = 1$ and $\kappa'^{\lambda'} = 0^1 = 0$, and $1 \le 0$ is false.
3. $(2^2)^3 = 4^3 = 64$, while $2^{(2^3)} = 2^8 = 256$.
:::

::: solution exr:crd-pairings
1. In Cantor's listing, both pairs lie on the diagonal $d = 10$, after $d(d + 1)/2 = 55$ earlier pairs. So $(7, 3)$ has place $55 + 3 = 58$, and $(3, 7)$ has place $55 + 7 = 62$. In the canonical order, $(7, 3)$ has $m = 7$ and $x = m$, so its place is $49 + 7 + 3 = 59$. The pair $(3, 7)$ has $x < m = 7$, so its place is $49 + 3 = 52$.
2. In Cantor's listing, place $100$ has $d = 13$, as $91 \le 100 < 105$, so $y = 9$ and the pair is $(4, 9)$. Place $1000$ has $d = 44$, as $990 \le 1000 < 1035$, so $y = 10$ and the pair is $(34, 10)$. In the canonical order, place $100$ has $m = 10$ and $r = 0 < m$, so the pair is $(0, 10)$. Place $1000$ has $m = 31$ and $r = 39 \ge 31$, so the pair is $(31, 8)$.
3. The pairs $(0, 0)$, $(0, 3)$ and $(2, 1)$, with places $0$, $9$ and $7$.
:::

::: solution exr:crd-hartogs-bound
For $\alpha < h(A)$, let $F(\alpha)$ be the set of the relations $R \subseteq A \times A$ such that $R$ is a well-order of its field $B \subseteq A$ of type $\alpha$. Each $R$ is in $\mathcal{P}(A \times A)$, so $F(\alpha) \in \mathcal{P}(\mathcal{P}(A \times A))$. As $\alpha < h(A)$, there is an injection from $\alpha$ into $A$, and it carries the order of $\alpha$ to such an $R$, so $F(\alpha) \ne \emptyset$. A well-order has one order type, so the sets $F(\alpha)$ are pairwise disjoint. Two disjoint nonempty sets differ, so $F$ is injective. No step chose anything: $F(\alpha)$ is defined from $\alpha$ by separation.
:::

::: solution exr:crd-omega-one-square
1. Let $(\beta, \gamma) \in \omega_1 \times \omega_1$ and $\delta = \max(\beta, \gamma)$. Its predecessors lie in $(\delta + 1) \times (\delta + 1)$, by @prop:crd-canonical-order. The set $\delta + 1$ is countable, so its square is countable, as $\aleph_0 \cdot \aleph_0 = \aleph_0$. Let $\theta$ be the type of the order. Each $\xi < \theta$ is the type of the predecessors of some pair, so it is countable, and $\xi < \omega_1$. So $\theta \le \omega_1$. The map $\beta \mapsto (\beta, \beta)$ keeps the order, so $\theta \ge \omega_1$.
2. By Chapter 5, $\omega_1 \cdot \omega_1 \ge \omega_1 \cdot 2 = \omega_1 + \omega_1 > \omega_1$. As a set, $\omega_1 \cdot \omega_1$ is the type of an order on $\omega_1 \times \omega_1$, so its cardinal is $\aleph_1 \cdot \aleph_1 = \aleph_1$.
:::

::: solution exr:crd-monotone
Let $f$ be nondecreasing. At each $x$ it has a left limit $f(x^-)$ and a right limit $f(x^+)$, with $f(x^-) \le f(x) \le f(x^+)$. At a point of discontinuity, $f(x^-) < f(x^+)$. The open intervals $(f(x^-), f(x^+))$ for different such $x$ are disjoint, and each one holds a rational, so the set $D_f$ of these points is countable. At each $x \notin D_f$, $f(x)$ is the limit of $f(q)$ for rationals $q \to x$. So $f$ is fixed by $f \restriction \mathbb{Q}$ and $f \restriction D_f$. The function $f \restriction D_f$ is a countable subset of $\mathbb{R}^2$, and there are $\mathfrak{c}$ of those, by @exr:crd-countable-subsets with $\mathbb{R}^2 \approx \mathbb{R}$. So there are at most $\mathfrak{c}^{\aleph_0} \cdot \mathfrak{c} = \mathfrak{c}$ such functions. The constant functions give $\mathfrak{c}$ of them.
:::

::: solution exr:crd-countable-subsets
1. Each nonempty countable subset of $\mathbb{R}$ is the range of a sequence $\omega \to \mathbb{R}$. There are $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$ sequences, so there are at most $\mathfrak{c}$ countable subsets. The singletons give $\mathfrak{c}$ of them.
2. In the same way, there are at most $\aleph_1^{\aleph_0}$ countable subsets of $\omega_1$, and $\aleph_1^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$, as $\aleph_1 \le 2^{\aleph_0}$. Each subset of $\omega$ is a countable subset of $\omega_1$, which gives $2^{\aleph_0}$ of them.
:::

::: solution exr:crd-aleph-omega-power
Suppose that the functions from $\omega$ to $\omega_\omega$ are $g_\xi$ for $\xi < \omega_\omega$. For each $n$, the set $\{g_\xi(n) : \xi < \omega_n\}$ has at most $\aleph_n$ elements, which is less than $\aleph_\omega$. So it is not all of $\omega_\omega$, and we let $h(n)$ be the least element of $\omega_\omega$ outside it. Each $\xi < \omega_\omega$ lies below some $\omega_n$, and then $h(n) \ne g_\xi(n)$, so $h \ne g_\xi$. So $h$ is not on the list, which is false. Hence $\aleph_\omega^{\aleph_0} \ne \aleph_\omega$. As $\aleph_\omega \le \aleph_\omega^{\aleph_0}$, the power is larger. Chapter 8 turns this proof into König's theorem.
:::

::: solution exr:crd-aleph-fixed-point
1. By induction, $\kappa_n < \kappa_{n + 1}$: $\kappa_0 = \omega < \omega_\omega = \kappa_1$, and if $\kappa_n < \kappa_{n + 1}$, then $\omega_{\kappa_n} < \omega_{\kappa_{n + 1}}$. So $\kappa$ is a limit ordinal, and the $\kappa_n$ are cofinal in it. By case 3 of @def:crd-aleph, $\omega_\kappa = \sup_{\alpha < \kappa} \omega_\alpha = \sup_n \omega_{\kappa_n} = \sup_n \kappa_{n + 1} = \kappa$.
2. Let $\aleph_\mu = \mu$. Then $\mu = \aleph_\mu \ge \omega = \kappa_0$. If $\mu \ge \kappa_n$, then $\mu = \omega_\mu \ge \omega_{\kappa_n} = \kappa_{n + 1}$. So $\mu \ge \kappa_n$ for each $n$, and $\mu \ge \kappa$.
3. As a set, $\kappa = \bigcup_n \kappa_n$, and each $\kappa_n$ is a smaller cardinal.
:::

::: solution exr:crd-hessenberg-paper
This is a reading exercise. Look for the order that Hessenberg puts on the pairs, and for the step where a set of pairs below a given pair is shown to be smaller than $\aleph_\alpha$. In @thm:crd-hessenberg, that step is the square $(\delta + 1) \times (\delta + 1)$ of @prop:crd-canonical-order, together with the induction hypothesis on the smaller aleph.
:::

::: solution exr:crd-hartogs-paper
This is a reading exercise. In place of an ordinal, Hartogs builds a well-ordered set from the well-ordered subsets of the given set, and shows that it is larger than each of them. For the second result, let $A$ be a set. By hypothesis, $A \preceq h(A)$ or $h(A) \preceq A$. The second is false, by @thm:crd-hartogs. So there is an injection $f \colon A \to h(A)$. Define $a < b$ in $A$ when $f(a) < f(b)$. Then $f$ is an isomorphism onto a subset of the ordinal $h(A)$, and $A$ has a well-order.
:::

::: solution exr:crd-cantor-1878
This is a reading exercise. The paper shows that the points of a square can be put in one-to-one correspondence with the points of a segment. The difficulty is that a real such as $0.1000\dots$ is also $0.0999\dots$, so interleaving digits does not give a bijection at once. Compare the way the paper deals with this with @prop:crd-continuum, which uses no digits of reals, and with @exr:crd-plane.
:::
