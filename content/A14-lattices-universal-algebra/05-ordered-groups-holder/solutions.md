---
title: Solutions
---

## Check yourself

::: answer chk:ogh-opening

1. The condition $(0, 0) < (a, b)$ needs $a \ge 0$, and $(a, b) < (1, 0)$ needs $a \le 0$. So $a = 0$ and $b > 0$. The pairs are the $(0, b)$ with $b \ge 1$, infinitely many.
2. Now $(n, 0) < (0, 1)$ for every $n$. So $(1, 0)$ is infinitely small with respect to $(0, 1)$.
:::

::: answer chk:ogh-po-groups

1. Here $\{1\}\{1\} = \{1\}$, $\{1\} \cap \{1\} = \{1\}$ and $g 1 g^{-1} = 1$. The order is $a \le b$ when $a^{-1} b = 1$, that is, equality.
2. No. Both $(1, -1)$ and $(-1, 1)$ lie in the set, so it meets its negative in more than $(0, 0)$.
:::

::: answer chk:ogh-l-groups

1. $u^+ = (2, -3) \vee (0, 0) = (2, 0)$ and $u^- = (-2, 3) \vee (0, 0) = (0, 3)$. Indeed $u = u^+ - u^-$.
2. Suppose $0 < a$. Adding $a$ twice gives $a < 2a < 3a = 0$, so $0 < 0$, which is false. So no $a$ is above $0$, and $a < b$ would give $0 < b - a$. So the order is equality. Under equality, $0$ and $1$ have no upper bound, so this order is not a lattice order, as @prop:ogh-torsion-free predicts.
:::

::: answer chk:ogh-archimedean

1. It is Archimedean, as a subgroup of $\mathbb{R}$. It has no least positive element. The number $u = \sqrt{2} - 1$ satisfies $0 < u < 1$, and its powers lie in the ring $\mathbb{Z}[\sqrt{2}] = \mathbb{Z} + \mathbb{Z}\sqrt{2}$. They are positive and tend to $0$, so they go below each positive element.
2. $m = -3$, since $-9 \le -7 < -6$.
:::

::: answer chk:ogh-holder

1. $3m \le ng$ holds exactly when $m/n \le g/3$. So $\varphi_e(g) = g/3$.
2. $e^m \le g^n$ means $(m, 0) \le (0, n)$, that is, $m \le 0$. So the value is $0$, the same as for $(0, 0)$, and the map is not injective. Step 4 fails: no multiple of $g$ exceeds $e$.
:::

::: answer chk:ogh-convex

1. No. $0 \le 1 \le 2$ with $0, 2 \in 2\mathbb{Z}$ and $1 \notin 2\mathbb{Z}$.
2. There are three: the positive $(0, 0, c)$, the positive $(0, b, c)$ with $b \ne 0$, and the positive $(a, b, c)$ with $a \ne 0$. Two elements of one set bound each other by multiples. An element of a later set exceeds each multiple of an element of an earlier set.
:::

::: answer chk:ogh-orderable

1. $(1, 0) = v_1 - v_2$. The first coefficient is $1 > 0$, so $(1, 0)$ is positive.
2. The element $(0, 1)$ has order $2$, so the group is not torsion-free.
:::

::: answer chk:ogh-fields

1. Yes: $x + 1$ is monic and $x^2 - 3x$ has leading coefficient $1$. Also $x^2 - 100x$ has leading coefficient $1$, so $x^2 > 100x$.
2. Call the order $\le'$ and put $\sigma(a + b\sqrt{2}) = a - b\sqrt{2}$. Then $\sigma$ is a ring homomorphism into $\mathbb{R}$ that keeps $\le'$, by the definition of $\le'$. So $\le'$ is Archimedean, and by uniqueness the map is $\sigma$.
:::

::: answer chk:ogh-next

1. Step 1, which proves that an Archimedean ordered group is abelian without assuming it.
2. `hahnEmbedding_isOrderedAddMonoid`, with `hahnEmbedding_isOrderedModule` for ordered modules.
:::

## Exercises

::: solution exr:ogh-coordinate
The order by coordinates is a partial order kept by addition, since each coordinate is. For $u, v$ put $w_i = \max(u_i, v_i)$. Then $w \ge u$ and $w \ge v$. Each upper bound $z$ has $z_i \ge u_i$ and $z_i \ge v_i$, so $z \ge w$. So $w = u \vee v$, and in the same way the minimum in each coordinate is $u \wedge v$.
:::

::: solution exr:ogh-lex-total
If $u \ne v$, they differ at a first index, so $u < v$ or $v < u$. For transitivity let $u < v$ with first difference at $i$, and $v < w$ with first difference at $j$. Let $k = \min(i, j)$. The three vectors agree before $k$, and $u_k < w_k$ in each of the cases $i < j$, $i = j$ and $j < i$. So $u < w$. Adding $s$ to $u$ and $v$ keeps the first difference and its sign, so addition keeps the order.

For $n = 1$ this is $\mathbb{Z}$, which is Archimedean. For $n \ge 2$ let $a = (0, \dots, 0, 1)$ and $b = (1, 0, \dots, 0)$. Then $ka < b$ for all $k \ge 1$, so the order is not Archimedean.
:::

::: solution exr:ogh-inverse
Multiply $a < b$ on the left by $a^{-1}$ and on the right by $b^{-1}$. Strict inequalities survive multiplication, so $b^{-1} < a^{-1}$. With $a = 1$ and $b = g$ this gives: $g > 1$ implies $g^{-1} < 1$. With $a = g^{-1}$ and $b = 1$ it gives the converse.
:::

::: solution exr:ogh-cone-q
$P = \{ q \in \mathbb{Q} : q \ge 0 \}$. Sums of nonnegative numbers are nonnegative, and $q \ge 0$ with $-q \ge 0$ gives $q = 0$. The group is abelian, so the third condition holds. The reversed order has $a \le' b$ when $b \le a$, that is, when $0 \le a - b$, or $b - a \in -P$. So its cone is $-P$.
:::

::: solution exr:ogh-roots
Suppose $g \ne h$, say $g < h$, since the order is total. We show $g^k < h^k$ for $k \ge 1$ by induction. If $g^k < h^k$, then $g^{k+1} = g^k g < h^k g < h^k h = h^{k+1}$, since strict inequalities survive multiplication. So $g^n < h^n$, a contradiction. If $a^n = 1 = 1^n$, this gives $a = 1$.
:::

::: solution exr:ogh-chain
For $g \in G$ put $\lvert g \rvert = \max(g, g^{-1})$. By @exr:ogh-inverse, $\lvert g \rvert \ge 1$. A subgroup contains $g$ exactly when it contains $\lvert g \rvert$.

Let $C$ and $D$ be convex, and suppose $c \in C \setminus D$. Let $d \in D$. If $\lvert c \rvert \le \lvert d \rvert$, then $1 \le \lvert c \rvert \le \lvert d \rvert$, and convexity of $D$ gives $c \in D$, which is false. So $\lvert d \rvert < \lvert c \rvert$. Then $1 \le \lvert d \rvert \le \lvert c \rvert$ gives $\lvert d \rvert \in C$, so $d \in C$. Hence $D \subseteq C$.
:::

::: solution exr:ogh-join-identity
By @exr:ogh-inverse, $a \le b$ holds exactly when $b^{-1} \le a^{-1}$. So $z \le x$ and $z \le y$ hold exactly when $z^{-1} \ge x^{-1}$ and $z^{-1} \ge y^{-1}$. The map $z \mapsto z^{-1}$ is a bijection, so it sends the greatest lower bound of $x, y$ to the least upper bound of $x^{-1}, y^{-1}$. This is $(x \wedge y)^{-1} = x^{-1} \vee y^{-1}$.

Invert the identity of @thm:ogh-l-group-distributive (1): $(x \wedge y)^{-1} = y^{-1} (x \vee y) x^{-1}$. Multiply by $y$ on the left and by $x$ on the right: $y (x \wedge y)^{-1} x = x \vee y$.
:::

::: solution exr:ogh-parts
@thm:ogh-l-group-distributive (1) with $x = 1$ and $y = g$ gives $1 \wedge g = (1 \vee g)^{-1} g$, so $g = (g \vee 1)(g \wedge 1)$. By @exr:ogh-join-identity, $(g \wedge 1)^{-1} = g^{-1} \vee 1 = g^-$, so $(g^-)^{-1} = g \wedge 1$. Hence $g^+ (g^-)^{-1} = (g \vee 1)(g \wedge 1) = g$.

By @thm:ogh-l-group-distributive (2), $g^+ \wedge g^- = (g \vee 1) \wedge (g^{-1} \vee 1) = (g \wedge g^{-1}) \vee 1$. Put $a = g \wedge g^{-1}$. From $a \le g$ and $a \le g^{-1}$ we get $a^2 \le g g^{-1} = 1$. Let $b = a \vee 1$. By @eq:ogh-translate, $b^2 = (a \vee 1) a \vee (a \vee 1) = a^2 \vee a \vee 1 = a \vee 1 = b$, since $a^2 \le 1$. So $b = 1$, that is, $a \vee 1 = 1$. Hence $g^+ \wedge g^- = 1$.
:::

::: solution exr:ogh-lex-convex
The three subgroups are convex: for $\{0\} \times \mathbb{Z}$ this is @ex:ogh-lex-convex. Let $C$ be a convex subgroup other than $\{(0, 0)\}$, and write $\lvert u \rvert = \max(u, -u)$.

Suppose $C \subseteq \{0\} \times \mathbb{Z}$. Then $C = \{0\} \times k\mathbb{Z}$ for some $k \ge 1$ (@thm:cos-subgroups-of-z). Since $(0, 0) \le (0, 1) \le (0, k)$, we get $(0, 1) \in C$ and $C = \{0\} \times \mathbb{Z}$.

Otherwise $C$ contains some $(a, b)$ with $a \ne 0$, and so $(a, b) \in C$ with $a > 0$, after a change of sign. Let $u = (c, d)$, and take $n$ with $na > \lvert c \rvert$. Then $(0, 0) \le \lvert u \rvert < (na, nb)$, since the first coordinate of $\lvert u \rvert$ is $\lvert c \rvert$. So $\lvert u \rvert \in C$ and $u \in C$. Hence $C$ is the whole group.
:::

::: solution exr:ogh-compute
The function `Sign` of the package finds the sign of $a + b\sqrt{2}$ with integers only. The function `HolderFloor(g, n)` returns the largest $m$ with $\operatorname{Sign}(ng - m) \ge 0$, which is $m_n$. The function `HolderBounds(g, N)` returns the largest $m_n/n$ and the smallest $(m_n + 1)/n$ for $n \le N$. The test `TestCompute` runs it for $g = \sqrt{2}$ and $N = 50$. Here is the sign test.

```go file=examples/A14/ordered/ordered.go region=sign
sa, sb := sgn(x.A), sgn(x.B)
if sa == sb || sb == 0 {
    return sa
}
if sa == 0 {
    return sb
}
// A and B have opposite signs. Then A^2 = 2B^2 is impossible, since √2 is irrational, and the term with the
// larger square decides.
if x.A*x.A > 2*x.B*x.B {
    return sa
}
return sb
```

| bound | fraction | value, rounded outwards |
| --- | --- | --- |
| largest $m_n/n$ | $41/29$ | $1.4137$ |
| smallest $(m_n + 1)/n$ | $58/41$ | $1.4147$ |

So $41/29 \le \varphi_1(\sqrt{2}) \le 58/41$, that is, $1.4137 \le \varphi_1(\sqrt{2}) \le 1.4147$, and indeed $\sqrt{2} = 1.41421\ldots$. A check without the computer: $41/29 < \sqrt{2} < 99/70 < 58/41$, and $99 \cdot 29 - 41 \cdot 70 = 1 = 58 \cdot 70 - 99 \cdot 41$. So each fraction strictly between $41/29$ and $58/41$ is $99/70$ or has a denominator of at least $29 + 70 = 99$. So no fraction with denominator at most $50$ lies strictly between them.
:::

::: solution exr:ogh-orders-q
The usual order and its reverse are two such orders. Let $P$ be the positive cone of any such order. If $p \in P$, then $np = p + \dots + p \in P$ for $n \ge 1$. By @prop:ogh-cone (4), $1 \in P$ or $-1 \in P$; say $1 \in P$, so each positive integer lies in $P$. Let $a, b \ge 1$ be integers. If $a/b \notin P$, then $-a/b \in P$, so $-a = b(-a/b) \in P$. Together with $a \in P$ this contradicts $P \cap (-P) = \{0\}$. So $P$ contains the nonnegative rationals, and $P \cap (-P) = \{0\}$ forces $P$ to be the set of nonnegative rationals. So the order is the usual one. If $-1 \in P$, the same argument gives the reverse order.
:::

::: solution exr:ogh-polynomials
Let $P$ be the set of the positive polynomials with $0$. The leading coefficient of $p + q$ is that of $p$, that of $q$, or their sum, so $P + P \subseteq P$. Exactly one of $p$ and $-p$ lies in $P$ when $p \ne 0$. By @prop:ogh-cone this gives an ordered group. For each $n$, $x - n$ has leading coefficient $1$, so $n \cdot 1 < x$, and the group is not Archimedean.

Let $p, q > 0$. If $\deg p = \deg q = d$, take $n > \mathrm{LC}(p)/\mathrm{LC}(q)$. Then $nq - p$ has degree $d$ and a positive leading coefficient, so $p \le nq$. In the same way $q \le np$ for some $n$, so $p \asymp q$. If $\deg p < \deg q$, then $q - np$ has the leading coefficient of $q$, so $np < q$ for all $n$, and $p \not\asymp q$.
:::

::: solution exr:ogh-subgroups-r
(1) If $S = \{0\}$, it is cyclic. Otherwise $S$ has a positive element. Let $a$ be the infimum of the positive elements of $S$.

Let $a > 0$. If $a \notin S$, there are $b, c \in S$ with $a < c < b < 2a$, so $b - c \in S$ and $0 < b - c < a$, which is false. So $a \in S$. For $x \in S$ let $n$ be the integer with $na \le x < (n + 1)a$. Then $x - na \in S$ and $0 \le x - na < a$, so $x = na$. So $S = \mathbb{Z}a$ is cyclic.

Let $a = 0$, and let $s < t$. Take $d \in S$ with $0 < d < t - s$. Let $n$ be the least integer with $nd > s$; it exists by @thm:reals-archimedean. Then $(n - 1)d \le s$, so $s < nd \le s + d < t$. So $S$ meets each open interval and is dense.

(2) If $G$ had a least element above $1$, it would be isomorphic to $\mathbb{Z}$ by @prop:ogh-discrete, so cyclic. The map $\varphi_e$ is an injective homomorphism (@thm:ogh-holder), so $\varphi_e(G)$ is a subgroup of $\mathbb{R}$ isomorphic to $G$. It is not cyclic, so it is dense by (1).
:::

::: solution exr:ogh-rational-functions
The degree does not depend on the choice of $p$ and $q$: $p/q = p'/q'$ gives $pq' = p'q$, so $\deg p - \deg q = \deg p' - \deg q'$. If $f, g$ and $f + g$ are nonzero, then $\deg(f + g) \le \max(\deg f, \deg g)$. So each $R_k$ is a subgroup. We use a lemma.

(L) Let $f, g > 0$. If $\deg f < \deg g$, then $nf < g$ for all $n \ge 1$. If $\deg f = \deg g$, then $g \le nf$ for some $n$.

Write $f = p/q$ and $g = r/s$ with $q, s$ monic. If $\deg f < \deg g$, then $\deg(rq) > \deg(ps)$, so $g - nf = (rq - nps)/qs$ has the leading coefficient $\mathrm{LC}(r) > 0$. If the degrees are equal, then $rq$ and $ps$ have the same degree $d$. For $n > \mathrm{LC}(r)/\mathrm{LC}(p)$ the coefficient of $x^d$ in $nps - rq$ is $n \mathrm{LC}(p) - \mathrm{LC}(r) > 0$, so $nf - g > 0$.

$R_k$ is convex. Let $0 < g \le f$ with $f \in R_k$. By (L), $\deg g > \deg f$ would give $f < g$. So $\deg g \le \deg f \le k$ and $g \in R_k$.

Let $C$ be convex and $C \ne \{0\}$. Put $\lvert f \rvert = \max(f, -f)$, which has the degree of $f$. Let $f \in C$ be nonzero with $\deg f = k$. We claim $R_k \subseteq C$. Let $g \in R_k$ be nonzero. By (L), $\lvert g \rvert \le n \lvert f \rvert$ for some $n \ge 1$, with $n = 1$ when $\deg g < k$. Since $n \lvert f \rvert \in C$, convexity gives $\lvert g \rvert \in C$, so $g \in C$. Let $D$ be the set of the degrees of the nonzero elements of $C$. Then $C$ is the union of the $R_k$ with $k \in D$, and these sets increase with $k$. If $D$ has a largest element $k$, then $C = R_k$. Otherwise $C$ is the whole field. The sets $R_k$ are distinct, since $x^k \in R_k \setminus R_{k-1}$.
:::

::: solution exr:ogh-maximal
Write $\pi \colon G \to G/C$ for the quotient map. By @prop:ogh-quotient, $G/C$ is an ordered abelian group, and $g \le h$ gives $\pi(g) \le \pi(h)$.

Suppose that no convex subgroup lies strictly between $C$ and $G$. Let $x > 0$ and $y$ lie in $G/C$, with $x = \pi(a)$. Let $E = C_x$ in $G/C$ and $D = \pi^{-1}(E)$. Then $D$ is a subgroup that contains $C$ and $a$, and $a \notin C$ since $x \ne 0$. It is convex: $0 \le k \le h \in D$ gives $0 \le \pi(k) \le \pi(h) \in E$, so $\pi(k) \in E$ and $k \in D$. So $D = G$ and $E = G/C$. Hence $y \le \lvert y \rvert \le nx < (n + 1)x$ for some $n$, and $G/C$ is Archimedean.

Conversely, let $G/C$ be Archimedean, and let $D$ be convex with $C \subsetneq D$. Take $d \in D \setminus C$; after a change of sign, $d > 0$. Then $\pi(d) > 0$. Let $g > 0$. Some $n$ has $\pi(g) < n \pi(d) = \pi(nd)$, so $g < nd$ by the definition of the order of $G/C$. Convexity gives $g \in D$. So $D$ contains each $g > 0$, and so each $g$. Hence $D = G$. This exercise and its solution are ours.
:::

::: solution exr:ogh-conrad
Multiplication on the left keeps the order, so $a \le b$ holds exactly when $1 \le a^{-1} b$. If $x, y > 1$, then $xy > x > 1$. If $x \le 1$, then $x^{k+1} = x x^k \le x \le 1$, so $x^n \le 1$ for $n \ge 1$ by induction. Also $x < 1$ gives $1 < x^{-1}$.

Let $h > 1$. We show that $x = g^{-1} h g$ satisfies $x > 1$ for each $g$. Here $x \ne 1$ and $x^n = g^{-1} h^n g$. For $g = 1$ there is nothing to prove. Let $g > 1$, and take $n$ with $g < h^n$. Then $1 < g^{-1} h^n$, so $x^n = (g^{-1} h^n) g$ is a product of two elements above $1$. So $x^n > 1$, and $x \le 1$ is impossible. Let $g < 1$, and put $k = g^{-1} > 1$. If $x < 1$, then $x^{-1} = k h^{-1} k^{-1} > 1$. The case $g > 1$, for $x^{-1}$ and $k$, gives $k^{-1} x^{-1} k > 1$. But $k^{-1} x^{-1} k = h^{-1} < 1$, a contradiction. So $x > 1$.

Now let $a \le b$ and $c \in G$. Then $1 \le a^{-1} b$, so $1 \le c^{-1} a^{-1} b c = (ac)^{-1} (bc)$, and $ac \le bc$. Our proof follows the idea of Clay and Rolfsen [@clayrolfsen2015, Lemma 2.2, p. 17].
:::

::: solution exr:ogh-lean
`Real.nonemptyOrderRingHom K` gives a ring homomorphism `f : K →+*o ℝ` that keeps the order, and `f.monotone'` is its monotonicity. For strictness, let $a < b$ with $f(a) = f(b)$. Then $f(b - a) = 0$. A ring homomorphism out of a field has kernel $\{0\}$, which is `map_eq_zero`, so $b - a = 0$, a contradiction. We checked this solution with Lean 4.36.0 and Mathlib fc4f59e on 2026-12-29.

```lean
import Mathlib.Algebra.Order.Archimedean.Real.Hom

example (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] [Archimedean K] :
    ∃ f : K →+*o ℝ, StrictMono f := by
  obtain ⟨f⟩ := Real.nonemptyOrderRingHom K
  refine ⟨f, fun a b hab => lt_of_le_of_ne (f.monotone' hab.le) fun h => ?_⟩
  have h1 : f (b - a) = 0 := by rw [map_sub, h, sub_self]
  exact sub_ne_zero.mpr hab.ne' ((map_eq_zero f).mp h1)
```
:::
