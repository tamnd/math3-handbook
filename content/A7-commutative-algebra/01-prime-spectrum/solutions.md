---
title: Solutions
---

## Check yourself

::: answer chk:prsp-opening
1. Since $60 = 2^2 \cdot 3 \cdot 5$, it vanishes at $(2)$, $(3)$ and $(5)$. Its value at $(7)$ is $60 \bmod 7 = 4 \in \mathbb{F}_7$.
2. Modulo $13$, $x^2 + 1$ has the roots $5$ and $8$, since $25 = 26 - 1$ and $64 = 65 - 1$. The points are $(13, x - 5)$ and $(13, x - 8)$.
3. Yes. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ is a field, so $(x^2 + 1)$ is a closed point with residue field $\mathbb{C}$. In $\mathbb{C}[x]$, $x^2 + 1 = (x - i)(x + i)$, so the ideal is not prime and not a point.
:::

::: answer chk:prsp-radical
1. Since $100 = 2^2 \cdot 5^2$, the primes are $(2)$ and $(5)$, and the nilradical is $(10)$. The element $10$ is nonzero and $10^2 = 0$.
2. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ is a field, so $(x^2 + 1)$ is prime and hence radical. The ideal $(x^2 - 2x + 1) = ((x - 1)^2)$ is not radical: it contains $(x - 1)^2$ but not $x - 1$. Its radical is $(x - 1)$.
3. If $f^n = 0$, then $f^n \in \mathfrak{p}$, so $f \in \mathfrak{p}$ because $\mathfrak{p}$ is prime.
:::

::: answer chk:prsp-zariski
1. $V(x^2 - 1) = \{(x - 1), (x + 1)\}$, and $D(x^2 - 1)$ is $\operatorname{Spec}\mathbb{C}[x]$ minus these two points.
2. No to both. A nonempty open set is infinite, so $\{(0)\}$ is not open. The complement of the nonzero primes is $\{(0)\}$, which is not closed.
3. A prime contains $f^2$ exactly when it contains $f$.
4. $(5, x - 2) \cap \mathbb{Z} = (5)$ and $(x^2 + 1) \cap \mathbb{Z} = (0)$.
:::

::: answer chk:prsp-correspondence
1. By @thm:prsp-correspondence the closure is $V(x - y)$, the set of the primes that contain $x - y$. It contains $(x - 1, y - 1)$, since $x - y = (x - 1) - (y - 1)$.
2. The ideal $I(\{(2), (5)\}) = (2) \cap (5) = (10)$.
3. Since $30 = 2 \cdot 3 \cdot 5$, the ring is $\mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$, with $2^3 = 8$ idempotents: $0, 1, 6, 10, 15, 16, 21, 25$. The spectrum has three closed points and is discrete, so all $8$ subsets are open and closed.
:::

::: answer chk:prsp-irreducible
1. No. It is the union of the closed points $\{(2)\}$ and $\{(3)\}$, and these are its components.
2. The radical of $(x^2 y, x y^3)$ is $(xy)$, so the minimal primes are $(x)$ and $(y)$.
3. The generic point is $(y - x^2)$, which is prime since $\mathbb{C}[x, y]/(y - x^2) \cong \mathbb{C}[x]$. A closed point on it is $(x - 1, y - 1)$.
:::

::: answer chk:prsp-noetherian
1. Since $x^2 y - y = y(x - 1)(x + 1)$, the components are $V(y)$, $V(x - 1)$ and $V(x + 1)$. In characteristic $2$, $x - 1 = x + 1$, and there are only two.
2. Since $360 = 2^3 \cdot 3^2 \cdot 5$, the minimal primes are $(2)$, $(3)$ and $(5)$. Their intersection is $(30)$, and $30^3 = 0$ in $\mathbb{Z}/360$, so it is the nilradical.
3. Yes. A finite space has finitely many closed sets, so every descending chain of closed sets stops.
:::

::: answer chk:prsp-dimension
1. Every prime of $\mathbb{Z}/n$ is maximal, so $\dim\mathbb{Z}/n = 0$. The spectrum of $\mathbb{Z} \times \mathbb{Z}$ is two copies of $\operatorname{Spec}\mathbb{Z}$ side by side, so $\dim(\mathbb{Z} \times \mathbb{Z}) = 1$.
2. The chain $(0) \subsetneq (3) \subsetneq (3, x^2 + 1)$ ends there, so the height is at least $2$. By @prop:prsp-dim-zx it is at most $2$, so it is $2$.
3. $(0) \subsetneq (xy - z) \subsetneq (x, z) \subsetneq (x, y, z)$. Here $(xy - z)$ is prime because the quotient is $k[x, y]$, and $xy - z \in (x, z)$.
:::

::: solution exr:prsp-primes-zn
The primes of $\mathbb{Z}/12$ are $(2)$ and $(3)$, and those of $\mathbb{Z}/30$ are $(2)$, $(3)$ and $(5)$, by @alg:prsp-primes-zn. Each quotient is a field, so all of them are maximal. In $\mathbb{Z}/12$ the element $7$ has the value $1 \in \mathbb{F}_2$ and $1 \in \mathbb{F}_3$. In $\mathbb{Z}/30$ it has the values $1 \in \mathbb{F}_2$, $1 \in \mathbb{F}_3$ and $2 \in \mathbb{F}_5$.
:::

::: solution exr:prsp-nilradical-examples
Since $72 = 2^3 \cdot 3^2$, the nilradical of $\mathbb{Z}/72$ is $(6)$, with the $12$ elements $0, 6, 12, \dots, 66$. Indeed $6^3 = 216 = 3 \cdot 72$.

In $k[x]$, $x^3 - x^2 = x^2(x - 1)$. The primes of $k[x]$ that contain it are $(x)$ and $(x - 1)$, so the quotient has the two primes $(\bar{x})$ and $(\bar{x} - 1)$. The nilradical is their intersection, the image of $(x^2 - x)$. Indeed $(x^2 - x)^2$ is a multiple of $x^2(x - 1)$.
:::

::: solution exr:prsp-field-product
The only prime of a field is $(0)$, so $\operatorname{Spec} k$ is one point, which is closed. By @eq:prsp-spec-product the primes of $k \times k$ are $k \times 0$ and $0 \times k$. Both are maximal, so both points are closed. The complement of each point is the other point, so each point is open too, and the topology is discrete.
:::

::: solution exr:prsp-spec-z-topology
The closed sets of $\operatorname{Spec}\mathbb{Z}$ are $V(0)$, the whole space, and the finite sets $V(n)$ of the prime divisors of $n \neq 0$.

1. $(0) \in V(I)$ exactly when $I = 0$. So every nonempty open set contains $(0)$, and two of them meet there.
2. If $V(n)$ contains infinitely many primes, then $n$ has infinitely many prime divisors, so $n = 0$. So the only closed set that contains the given set is the whole space.
3. The closed sets of the subset are its finite subsets and the subset itself, the cofinite topology. It is quasi-compact: in an open cover, one nonempty member misses finitely many points, and finitely many more members cover them. Two nonempty open sets are cofinite in an infinite set, so they meet, and no two points have disjoint open sets around them.
:::

::: solution exr:prsp-closed-sets
1. Every prime contains $0$, and no prime contains $1$.
2. A prime $\mathfrak{p}$ contains $\sum_j I_j$ exactly when it contains every $I_j$, since the sum is the smallest ideal that contains all of them.
3. Since $II' \subseteq I \cap I' \subseteq I$ and the same for $I'$, rule 4 gives $V(I) \cup V(I') \subseteq V(I \cap I') \subseteq V(II')$. The reverse is the argument after @prop:prsp-closed-sets.
4. If $I \subseteq I' \subseteq \mathfrak{p}$, then $I \subseteq \mathfrak{p}$.
:::

::: solution exr:prsp-idempotents
Since $e(1 - e) = 0$, every prime contains exactly one of $e$ and $1 - e$, so $V(1 - e) = D(e)$ is open and closed.

1. The element $u = e(1 - e')$ satisfies $u^2 = e^2(1 - e')^2 = u$. Let $\mathfrak{p}$ be a prime. If $\mathfrak{p} \in D(e) = D(e')$, then $e' \notin \mathfrak{p}$, so $1 - e' \in \mathfrak{p}$ and $u \in \mathfrak{p}$. Otherwise $e \in \mathfrak{p}$ and again $u \in \mathfrak{p}$. By @thm:prsp-nilradical $u$ is nilpotent, and $u = u^n = 0$. So $e = ee'$. By symmetry $e' = e'e$, so $e = e'$.
2. Let $W = V(J)$ be open and closed, with complement $V(I)$. Then $V(I + J) = V(I) \cap V(J) = \emptyset$, so $I + J$ lies in no maximal ideal, and $I + J = A$ (A4, @prop:rquo-maximal-exists). Also $V(IJ) = V(I) \cup V(J)$ is the whole space, so $IJ$ lies in every prime, and $IJ \subseteq \operatorname{nil}(A)$.
3. Since $ab \in IJ$, it is nilpotent. A prime that contains $a^n$ and $b^n$ contains $a$ and $b$, hence $a + b = 1$. So $(a^n) + (b^n) = A$. Their product is $((ab)^n) = 0$, so by the Chinese remainder theorem (A4, @thm:rcrt-crt) the map $A \to A/(a^n) \times A/(b^n)$ is an isomorphism. Let $e$ map to $(0, 1)$. Then $e^2 = e$, $e \in (a^n) \subseteq I$ and $1 - e \in (b^n) \subseteq J$. If $\mathfrak{p} \in V(J)$, then $1 - e \in J \subseteq \mathfrak{p}$. If $1 - e \in \mathfrak{p}$, then $e \notin \mathfrak{p}$, so $I \not\subseteq \mathfrak{p}$ and $\mathfrak{p} \in V(J)$. So $V(1 - e) = W$.

Steps 1 and 3 give injectivity and surjectivity. The sets $\emptyset$ and $\operatorname{Spec} A$ come from $e = 0$ and $e = 1$, which differ when $A \neq 0$. So these are the only open and closed sets exactly when $0$ and $1$ are the only idempotents.
:::

::: solution exr:prsp-dual-numbers
The primes of $k[x]$ that contain $x^2$ are those that contain $x$, so $\operatorname{Spec} k[x]/(x^2)$ is the one point $(\bar{x})$. So is $\operatorname{Spec} k$, and two spaces with one point are homeomorphic. The rings differ, since only one has a nonzero nilpotent.

For a ring $A$, @prop:prsp-functorial maps $\operatorname{Spec} A/\operatorname{nil}(A)$ homeomorphically onto $V(\operatorname{nil}(A))$. By @thm:prsp-nilradical every prime contains $\operatorname{nil}(A)$, so this closed set is all of $\operatorname{Spec} A$.
:::

::: solution exr:prsp-real-line
1. The image of $\operatorname{ev}_z$ is $\mathbb{R}$ if $z$ is real, and $\mathbb{C}$ otherwise, since $1$ and $z$ span $\mathbb{C}$. Either way it is a field, so the kernel is maximal. For real $z$ the kernel is $(x - z)$. For $z \notin \mathbb{R}$ the polynomial $(x - z)(x - \bar{z}) = x^2 - 2\operatorname{Re}(z)\,x + \lvert z \rvert^2$ has real coefficients and lies in the kernel. It has no real root, so it is irreducible and generates a maximal ideal, which is the kernel.
2. A closed point is a maximal ideal $(p)$ with $p$ irreducible, since $\mathbb{R}[x]$ is a principal ideal domain. By the fundamental theorem of algebra $p$ has a root $z \in \mathbb{C}$. Then $(p) \subseteq \ker\operatorname{ev}_z$, and the kernel is proper, so they are equal.
3. For $f \in \mathbb{R}[x]$, $f(\bar{z}) = \overline{f(z)}$, so $\operatorname{ev}_z$ and $\operatorname{ev}_{\bar{z}}$ have the same kernel. Conversely, if the kernels agree, the generator from part 1 vanishes at $w$. Its only roots are $z$ and $\bar{z}$.
:::

::: solution exr:prsp-nil-polynomial
The nilradical of $A[x]$ is an ideal, and each term $a_i x^i$ with $a_i$ nilpotent is nilpotent. So every polynomial with nilpotent coefficients is nilpotent.

Conversely let $f \in A[x]$ be nilpotent, and let $\mathfrak{p}$ be a prime of $A$. The image of $f$ in $(A/\mathfrak{p})[x]$ is nilpotent. This ring is a domain, so the image is $0$, and every coefficient of $f$ lies in $\mathfrak{p}$. This holds for every $\mathfrak{p}$, so by @thm:prsp-nilradical every coefficient is nilpotent.
:::

::: solution exr:prsp-basic-open
1. $D(f) \subseteq D(g)$ exactly when $V(g) \subseteq V(f)$, that is, when every prime that contains $g$ contains $f$. By @cor:prsp-radical-primes this says $f \in \operatorname{rad}((g))$.
2. The basic open sets form a basis, so it is enough to treat a cover $D(f) \subseteq \bigcup_j D(g_j)$ by basic open sets. Let $J$ be the ideal generated by the $g_j$. Then $V(J) \subseteq V(f)$, so $f \in \operatorname{rad}(J)$ by @cor:prsp-radical-primes. So $f^n = \sum_{j \in F} a_j g_j$ for a finite set $F$. As in part 1, $D(f) \subseteq \bigcup_{j \in F} D(g_j)$.
:::

::: solution exr:prsp-correspondence
Part 2. The set $V(I(Y))$ is closed. It contains $Y$, since each $\mathfrak{p} \in Y$ contains $I(Y)$. Let $V(J)$ be a closed set that contains $Y$. Then $J \subseteq \mathfrak{p}$ for every $\mathfrak{p} \in Y$, so $J \subseteq I(Y)$ and $V(I(Y)) \subseteq V(J)$. So $V(I(Y))$ is the smallest closed set that contains $Y$.

Part 3. The ideal $I(Y)$ is radical, by the remark after @eq:prsp-ideal-of-set. For a radical ideal $I$, part 1 gives $I(V(I)) = \operatorname{rad}(I) = I$. For a closed set $Y$, part 2 gives $V(I(Y)) = \overline{Y} = Y$. So the two maps are inverse to each other. Both reverse inclusions, by rule 4 of @prop:prsp-closed-sets and the remark after @eq:prsp-ideal-of-set.
:::

::: solution exr:prsp-dim-zx
1. Every nonzero element of $P$ has positive degree, since $P \cap \mathbb{Z} = 0$. Let $f \in P$ be nonzero of the least degree $d \ge 1$. Write $f = c f_0$ with $c$ the content and $f_0$ primitive (A4, @def:pring-primitive). Since $c \notin P$, $f_0 \in P$, so we may take $f$ primitive. If $f = gh$, one factor lies in $P$, say $g$. Then $\deg g \ge d$, so $h$ is a constant that divides the content $1$, and $h = \pm 1$. So $f$ is irreducible. Now let $g \in P$. Divide in $\mathbb{Q}[x]$: $g = qf + r$ with $\deg r < d$. For a nonzero integer $m$ with $mq, mr \in \mathbb{Z}[x]$, $mr = mg - (mq)f \in P$ has degree less than $d$, so $r = 0$. Write $q = (a/b)q_0$ with $q_0$ primitive, $b > 0$ and $\gcd(a, b) = 1$. Then $bg = a q_0 f$. By Gauss's lemma (A4, @thm:pring-gauss-lemma) $q_0 f$ is primitive. The right side has content $\lvert a \rvert$, and $b$ divides it, so $b = 1$ and $P = (f)$.
2. Let $P' \supsetneq (f)$ be prime, and take $g \in P'$ with $g \notin (f)$. The argument of part 1 shows that $f$ does not divide $g$ in $\mathbb{Q}[x]$. Since $f$ is irreducible in $\mathbb{Q}[x]$ (A4, @prop:pring-irreducible-over-fraction-field), $f$ and $g$ have no common factor there. So $uf + vg = 1$ for some $u, v \in \mathbb{Q}[x]$. Multiply by a nonzero integer $d$ that clears the denominators of $u$ and $v$. Then $d \in P'$, so $P' \cap \mathbb{Z}$ is a nonzero prime $(p)$.
3. The primes that contain $p$ match the primes of $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. These are $(0)$ and the ideals $(\bar{g})$ with $\bar{g}$ monic and irreducible. Their preimages are $(p)$ and $(p, g)$ for a monic lift $g$.
4. For a prime $P$, $P \cap \mathbb{Z}$ is $0$ or $(p)$. Parts 1 and 3 give the four kinds. With parts 1 and 2, the proof of @prop:prsp-dim-zx shows that $\dim\mathbb{Z}[x] = 2$.
:::

::: solution exr:prsp-reduced-dim-zero
1. The set $S = \{s f^n : s \notin \mathfrak{p}, n \ge 0\}$ is closed under products and contains $1$. Suppose $0 \notin S$. The proof of @thm:prsp-nilradical, with $S$ in place of the powers of $f$, gives a prime $\mathfrak{q}$ with $\mathfrak{q} \cap S = \emptyset$. Since $A \setminus \mathfrak{p} \subseteq S$, $\mathfrak{q} \subseteq \mathfrak{p}$, and $f \in \mathfrak{p} \setminus \mathfrak{q}$. This chain of length $1$ contradicts $\dim A = 0$. So $s f^n = 0$ for some $s \notin \mathfrak{p}$, and $n \ge 1$ since $s \neq 0$. Then $(sf)^n = s^{n - 1} \cdot s f^n = 0$. Since $A$ is reduced, $sf = 0$.
2. Let $\mathfrak{p} \in V(f)$, and take $s$ as in part 1. Then $\mathfrak{p} \in D(s)$. For every $\mathfrak{q} \in D(s)$, $sf = 0 \in \mathfrak{q}$ and $s \notin \mathfrak{q}$, so $f \in \mathfrak{q}$. So $D(s) \subseteq V(f)$, and $V(f)$ is open. So $D(f)$ is closed.
3. By @prop:prsp-idempotents, $D(f) = V(1 - e) = D(e)$ for an idempotent $e$. By @exr:prsp-basic-open, $e = e^n \in (f)$ for some $n$, and $f^m = ae$ for some $m$ and $a$. Then $(f(1 - e))^m = ae(1 - e)^m = 0$, so $f(1 - e) = 0$ and $f = fe \in (e)$. So $(f) = (e)$.
:::

::: solution exr:prsp-localization-image
1. Let $Q$ be a prime of $\mathbb{Z}_{(p)}$. Each denominator $b$ is a unit, so $a/b \in Q$ exactly when $a \in Q$. So $Q$ is generated by $Q \cap \mathbb{Z}$, a prime of $\mathbb{Z}$. A prime $q \neq p$ is a unit in $\mathbb{Z}_{(p)}$, so $Q \cap \mathbb{Z}$ is $0$ or $(p)$, and $Q$ is $(0)$ or $p\mathbb{Z}_{(p)}$. Both are prime, since $\mathbb{Z}_{(p)} \subseteq \mathbb{Q}$ is a domain and every element outside $p\mathbb{Z}_{(p)}$ is a unit.
2. The map sends $Q$ to $Q \cap \mathbb{Z}$. So $(0) \mapsto (0)$, and $p\mathbb{Z}_{(p)} \mapsto (p)$, since $p \mid ab$ and $p \nmid b$ give $p \mid a$.
3. The set contains $(0)$, whose closure is the whole space, so it is not closed. Its complement is infinite and misses $(0)$, so it is not closed either, and the set is not open.
:::

::: solution exr:prsp-hochster
The space is quasi-compact by @prop:prsp-quasi-compact, and $T_0$ by Section 1.8.

Each $D(f)$ is quasi-compact by @exr:prsp-basic-open, and these sets form a basis. A quasi-compact open set is a union of basic open sets, so it is a finite union $D(f_1) \cup \dots \cup D(f_m)$. For two such sets, by @eq:prsp-basic-meet,
$$ \Bigl(\bigcup_i D(f_i)\Bigr) \cap \Bigl(\bigcup_j D(g_j)\Bigr) = \bigcup_{i, j} D(f_i g_j) , $$
a finite union of quasi-compact sets, hence quasi-compact. The generic points exist and are unique by @thm:prsp-irreducible.
:::

::: solution exr:prsp-krull-transfinite
Well-order $A$ as $(a_\alpha)_{\alpha < \kappa}$ for an ordinal $\kappa$. Put $I_0 = I$. Put $I_{\alpha + 1} = I_\alpha + (a_\alpha)$ if this ideal is proper, and $I_{\alpha + 1} = I_\alpha$ otherwise. For a limit ordinal $\lambda$, put $I_\lambda = \bigcup_{\alpha < \lambda} I_\alpha$. By induction each $I_\alpha$ is a proper ideal. At a limit it is the union of a chain of ideals that do not contain $1$. So $M = I_\kappa$ is a proper ideal that contains $I$.

Let $a \notin M$, say $a = a_\alpha$. Then $a_\alpha \notin I_{\alpha + 1}$, so $I_\alpha + (a_\alpha) = A$ by the construction. Since $I_\alpha \subseteq M$, $M + (a) = A$. So no proper ideal is strictly larger than $M$, and $M$ is maximal.
:::

::: solution exr:prsp-compute-65
A prime $P$ that contains $65$ meets $\mathbb{Z}$ in $(5)$ or $(13)$. So $P$ lies in the fibre over $5$ or over $13$ and contains $x^2 + 1$. The program calls `PrimesZn(65)`, then runs `FibreZx` (@alg:prsp-fibre-zx) on $x^2 + 1$ for each prime, as the test `TestCompute65` does. It prints the factors $x + 2$ and $x + 3$ for $p = 5$, and $x + 5$ and $x + 8$ for $p = 13$. So the points are $(5, x + 2)$, $(5, x + 3)$, $(13, x + 5)$ and $(13, x + 8)$. Each quotient is $\mathbb{F}_5$ or $\mathbb{F}_{13}$, so all four are maximal. By the Chinese remainder theorem $\mathbb{Z}[x]/(65, x^2 + 1) \cong \mathbb{F}_5 \times \mathbb{F}_5 \times \mathbb{F}_{13} \times \mathbb{F}_{13}$.
:::

::: solution exr:prsp-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] :
    nilradical R = sInf {J : Ideal R | J.IsPrime} := by
  exact nilradical_eq_sInf R
```

The term `nilradical_eq_sInf R` is @thm:prsp-nilradical in Mathlib.
:::
