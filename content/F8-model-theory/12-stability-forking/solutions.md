---
title: Solutions
---

## Check yourself

::: answer chk:stbl-opening
1. They have length $1$, with $a_1 = b_1$. In a staircase of length $2$ the zeros on the diagonal say $a_1 = b_1$ and $a_2 = b_2$, and the zero below it says $a_2 = b_1$. So $a_1 = b_2$, but the entry for $a_1$ and $b_2$ should be $1$.
2. The equation is $x_1 y_1 + x_2 y_2 + 1 \cdot (-1) = 0$, with the functions $x_1$, $x_2$ and $1$ of $x$. So $N = 3$, and the bound is $3$.
3. The vertices are $a_1, a_2, a_3$ and $b_1, b_2, b_3$. The edges between the two rows are $a_1 b_2$, $a_1 b_3$ and $a_2 b_3$, and there is no other edge between the rows. Edges inside a row do not matter.
:::

::: answer chk:stbl-order-property
1. The formula $\varphi$ has no staircase of length $1$, since the entry for $a_1$ and $b_1$ must be $0$. The formula $\neg \varphi$ is always false. It has a staircase of length $1$, and none of length $2$, since the entry for $a_1$ and $b_2$ must be $1$.
2. The formula $x = y$ has no staircase of length $3$, so by part 2 the formula $x \neq y$ has none of length $4$. In truth it has none of length $2$, by the first check question of Section 12.1. So the shift by one is only a bound.
3. If $a_i, c_j$ is a staircase for $\varphi(x, f(z))$, then $a_i, f(c_j)$ is one of the same length for $\varphi(x, y)$. So the bound for $\varphi(x, y)$ is a bound for $\varphi(x, f(z))$.
:::

::: answer chk:stbl-local-rank
1. There are $5$, one for each element $b$ of $M$. The set of all $x \neq b$ has no solution in $M$, and it is finite, so it is not a φ-type.
2. There are four. They say $x < 1$; or $1 \leq x < 2$; or $2 \leq x < 3$; or $x \geq 3$. Each is written with the three formulas $x < 1$, $x < 2$, $x < 3$ and their negations.
3. No formula $x < b$ with $b \in \mathbb{Q}$ is in this type. So $\delta(y)$ can be $y \neq y$. Condition 5 of the theorem asks for a definition of each φ-type over each set. For the cut at $\sqrt{2}$ there is none.
:::

::: answer chk:stbl-definable-types
1. For the type of an element $m \in M$ it is $y = m$. For the type of a new element it is $y \neq y$.
2. For countable $A$ the bound is $\aleph_0^{\aleph_0} = 2^{\aleph_0}$. For $\lvert A \rvert = 2^{\aleph_0}$ it is $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$. So the number of types is at most $2^{\aleph_0}$ in both cases.
3. On the line $x_1 = 0$ the product $x_1 x_2$ is always $0$. So the part of $C$ with $x_1 x_2 = c$ is $C$ for $c = 0$ and empty otherwise. The definition is $z = 0$.
:::

::: answer chk:stbl-heirs
1. The definition $d_p(x = y)$ is $y \neq y$. So the heir contains $x \neq c$ for all $c \in M \cup \{b\}$. By elimination of quantifiers these formulas determine it. Each formula in it follows from finitely many formulas $x \neq c$. The infinite set $M$ contains a solution of these, so the heir is a coheir.
2. It is the use of @lem:stbl-harrington. Its proof builds a staircase, and only the stability of $\varphi$ forbids it. The form of the heir needs only that $p$ is definable.
3. Let $\varphi(x, y)$ be an $\mathcal{L}(M)$-formula and $\varphi(x, b) \in q'$ with $b$ in $B$. It is also an $\mathcal{L}(N)$-formula, so $\varphi(x, b') \in q$ for some $b'$ in $N$. Since $q$ is an heir of $p$, there is $b''$ in $M$ with $\varphi(x, b'') \in p$. Also $p \subseteq q \subseteq q'$.
:::

::: answer chk:stbl-forking
1. Take vectors $b_0 = b, b_1, b_2, \dots$ in $\mathbb{U}$ that are linearly independent modulo $A$. They exist, since $\mathbb{U}$ realizes each type over a small set. By elimination of quantifiers the type of a tuple over $A$ is determined by the linear equations over $A$ that it satisfies. A tuple of different $b_i$ satisfies only the equations with all coefficients $0$. So the sequence is indiscernible over $A$. No $x$ is equal to two of its members.
2. No. Let $(b_i)$ be indiscernible over $\emptyset$. Among $b_0, b_1, b_2$ two lie in one class. So $b_i \mathrel{E} b_j$ is true for some pair $i < j$, and then for each pair. All $b_i$ lie in one class, and $b_0$ is a common solution.
3. A sequence that is indiscernible over $A$ is indiscernible over $A_0$, since each $\mathcal{L}(A_0)$-formula is an $\mathcal{L}(A)$-formula. So the same sequence shows that $\varphi(x, b)$ divides over $A_0$.
:::

::: answer chk:stbl-independence
1. Let first $a$ be one element. The formula $x = a$ is in $\operatorname{tp}(a / Ma)$. This type is a coheir, so the formula has a solution in $M$. So $a \in M$. For a tuple the argument is the same.
2. The field $k(a, b) = k(b, c)$ has transcendence degree $2$ over $k$. The degree of $k(a)$ is $2$ and the degree of $k(b)$ is $1$. Since $2 \neq 2 + 1$, the tuple $a$ is not independent of $b$. For $c$ the numbers are $2 = 1 + 1$, so $c$ is independent of $b$.
3. The formulas $d_p \varphi$ and $d_q \varphi$ agree on the tuples in $N$. They are equivalent in $\mathbb{U}$ since $\mathfrak{N}$ is an elementary substructure. Also $a \mathrel{\perp\!\!\!\perp}_N B$ is defined only for a model $\mathfrak{N}$.
:::

::: answer chk:stbl-map
1. In the region of the ω-stable theories, by @ex:morr-stable-examples.
2. The family consists of the sets with one element. A set $\{a\}$ is shattered: $\{a\}$ cuts out $\{a\}$, and $\{b\}$ with $b \neq a$ cuts out the empty set. A set with two elements is not shattered, since no member of the family contains both.
3. If $\varphi(\mathfrak{M}, b_1) \subsetneq \dots \subsetneq \varphi(\mathfrak{M}, b_n)$, then the complements satisfy $\neg \varphi(\mathfrak{M}, b_n) \subsetneq \dots \subsetneq \neg \varphi(\mathfrak{M}, b_1)$. So $b_n, \dots, b_1$ is a chain for $\neg \varphi$.
:::

::: answer chk:stbl-graphs
1. The set $U$ has $20$ vertices. A vertex $v \in U$ has $9$ neighbors in $U$, and the other $11$ members of $U$ are not neighbors. A vertex outside $U$ has none in $U$. So $U$ is $\varepsilon$-good if and only if $9 < 20 \varepsilon$, so for $\frac{9}{20} < \varepsilon < \frac{1}{2}$.
2. The number $\varepsilon \lvert A \rvert$ is at most $1$, so one of the two numbers in the definition is $0$. Each vertex is joined to all members of $A$ or to none. A member of $A$ is not joined to itself, so it is joined to none. So there are no edges inside $A$.
3. The tree in the proof has the exact height $h$, and each step costs a factor $\varepsilon$. So $h$ gives the size $\varepsilon^{h-1} \lvert A \rvert$. A finite graph never has an infinite tree of this kind, and that fact gives no number.
:::

## Exercises

::: solution exr:stbl-four-integers
Take $b_1, a_1, b_2, a_2, b_3, a_3, b_4, a_4 = 1, 2, 3, 4, 5, 6, 7, 8$. Then $a_i = 2i < 2j - 1 = b_j$ if and only if $i < j$.

In each staircase $a_i < b_i$ is false, so $b_i \leq a_i$. And $a_i < b_{i+1}$ is true. These two statements for all $i$ are the chain.
:::

::: solution exr:stbl-divides
Let $a_i = 2^i$ and $b_j = 2^{j-1}$ for $i, j = 1, \dots, n$. Then $a_i$ divides $b_j$ if and only if $i \leq j - 1$, so if and only if $i < j$. This is a staircase of length $n$ for each $n$.
:::

::: solution exr:stbl-class-types
If a φ-type contains $x \mathrel{E} b$ with $b \in A$, then it contains $x \mathrel{E} b'$ for $b' \in A$ exactly if $b' \mathrel{E} b$. So there is one φ-type for each class that meets $A$. One more φ-type contains $\neg \, x \mathrel{E} b$ for all $b \in A$. Any finitely many of these formulas have a common solution, since there are infinitely many classes. So $\lvert S_\varphi(A) \rvert$ is the number of the classes that meet $A$, plus one. It is finite if and only if $A$ meets only finitely many classes, for example if $A$ is one class.
:::

::: solution exr:stbl-half-graph

| | $b_1$ | $b_2$ | $b_3$ |
|---|---|---|---|
| $a_1$ | $0$ | $1$ | $1$ |
| $a_2$ | $0$ | $0$ | $1$ |
| $a_3$ | $0$ | $0$ | $0$ |

Take the lines $b_1 \colon x_2 = 2$, $b_2 \colon x_2 = x_1$ and $b_3 \colon x_2 = 0$, and the points $a_1 = (0, 0)$, $a_2 = (1, 0)$ and $a_3 = (0, 1)$. The point $a_1$ lies on $b_2$ and $b_3$, the point $a_2$ lies on $b_3$ only, and $a_3$ lies on none of the lines.
:::

::: solution exr:stbl-two-equations
A staircase uses finitely many elements. Replace them by different rational numbers. The formula says
$$ (x_1 - y_1)(x_2 - y_2) = x_1 x_2 - y_2 x_1 - y_1 x_2 + y_1 y_2 = 0 . $$
The functions of $x$ are $x_1 x_2$, $x_1$, $x_2$ and $1$. By @prop:stbl-polynomial a staircase has length at most $4$. This length occurs:

| | $b_1 = (8, 8)$ | $b_2 = (7, 1)$ | $b_3 = (1, 1)$ | $b_4 = (0, 0)$ |
|---|---|---|---|---|
| $a_1 = (0, 1)$ | $0$ | $1$ | $1$ | $1$ |
| $a_2 = (1, 0)$ | $0$ | $0$ | $1$ | $1$ |
| $a_3 = (0, 5)$ | $0$ | $0$ | $0$ | $1$ |
| $a_4 = (9, 9)$ | $0$ | $0$ | $0$ | $0$ |

The six numbers $0, 1, 5, 7, 8, 9$ occur. In any infinite set take six different elements in their place.
:::

::: solution exr:stbl-parameters
1. Take the object $x$ and the parameter $(y, z)$, and suppose that $a_i$ and $(b_j, c_j)$ form a staircase of length $3$. Then $a_1 = b_2$, $a_1 = b_3$ and $a_2 = b_3$, so $a_2 = b_2$. Also $b_2 < c_2$, since the entry for $a_1$ and $(b_2, c_2)$ is $1$. So the entry for $a_2$ and $(b_2, c_2)$ is $1$ too, a contradiction. So $\varphi$ is stable. Now take the object $(x, y)$ and the parameter $z$. Then $(i, i)$ for $i = 1, \dots, n$ and $1, \dots, n$ form a staircase, since $\varphi(i, i, j)$ says $i < j$.
2. Let $\psi(x, (y, z))$ be $x < z$. It has the order property. For a fixed $c$ the formula $\psi(x, y, c)$ is the condition $x < c$ on the object only, so it has no staircase of length $2$. The bounds for the single $c$ do not see that $c$ can change.
:::

::: solution exr:stbl-omega-stable
Let $\varphi(x, y)$ have the order property. By @lem:stbl-staircases there are tuples $a_r, b_r$ for $r \in \mathbb{R}$ in some model of $T$, such that $\varphi(a_r, b_s)$ is true if and only if $r < s$. Let $A$ be the set of the entries of the $b_q$ with $q \in \mathbb{Q}$. It is countable. For $r < s$ choose $q \in \mathbb{Q}$ with $r < q < s$. Then $\varphi(a_r, b_q)$ is true and $\varphi(a_s, b_q)$ is false. So the $a_r$ have $2^{\aleph_0}$ different types over $A$. By @lem:morr-stable-tuples, for $\kappa = \aleph_0$, the theory $T$ is not ω-stable.
:::

::: solution exr:stbl-dense-types
By @prop:mtyp-cuts a type in $S_1(\mathbb{Q})$ is the type of a rational number $q$, or it is given by a cut. The cut can lie directly above or below a rational number $q$, above all rational numbers, below all of them, or at an irrational number.

| The type $p$ | $d_p(x < y)$ |
|---|---|
| $x = q$ | $q < y$ |
| $x$ directly above $q$ | $q < y$ |
| $x$ directly below $q$ | $q < y \vee q = y$ |
| $x$ above $\mathbb{Q}$ | $y \neq y$ |
| $x$ below $\mathbb{Q}$ | $y = y$ |

For $x = q$ the definition $d_p(x = y)$ is $y = q$, and in the other cases it is $y \neq y$. Now let $\varphi(x, y_1, \dots, y_m)$ be any formula. By @thm:dfn-dlo-qe it is a Boolean combination of formulas $x < y_i$, $x = y_i$ and conditions on the $y_i$. The same combination of the definitions defines $p$ for $\varphi$, since $p$ is complete. So all these types are definable.

Let $p$ be the type of a cut at an irrational number $\alpha$. A formula $d_p(x < y)$ would define $\{b \in \mathbb{Q} : b > \alpha\}$. By elimination a definable subset of $\mathbb{Q}$ is a finite union of points and of intervals with ends in $\mathbb{Q} \cup \{-\infty, \infty\}$. The set is not of this form. So $p$ is not definable.
:::

::: solution exr:stbl-each-order
Let $\chi(x_1, \dots, x_n)$ be an $\mathcal{L}(A)$-formula and $1 \leq k < n$. Let $\chi'$ be the formula $\chi$ with $x_k$ and $x_{k+1}$ exchanged.

*Claim.* If $\chi$ is true for the members of the sequence in increasing order, then so is $\chi'$. Suppose not. Then $\chi$ is true for increasing members, and it is false if the members at the places $k$ and $k + 1$ are exchanged. Let $N \geq 1$. The order $I$ is infinite, so we can choose indices
$$ l_1 < \dots < l_{k-1} < m_1 < m_2 < \dots < m_{2N} < r_1 < \dots < r_{n-k-1} . $$
Let $\psi(u, v)$ be $\chi$ with $c_{l_1}, \dots, c_{l_{k-1}}$ at the first places, $u$ and $v$ at the places $k$ and $k+1$, and $c_{r_1}, \dots, c_{r_{n-k-1}}$ at the last places. For different indices $m, m'$ from the list $m_1, \dots, m_{2N}$ the formula $\psi(c_m, c_{m'})$ is true if and only if $m < m'$. Put $a_i = c_{m_{2i}}$ and $b_j = c_{m_{2j-1}}$ for $i, j \leq N$. Then $\psi(a_i, b_j)$ is true if and only if $2i < 2j - 1$, so if and only if $i < j$. This is a staircase of length $N$ for a formula whose other variables are filled with parameters. So $\chi$ with the object $x_k$ and all other variables as parameters has staircases of each length. This contradicts the stability of $T$.

By the claim for $\chi$ and for $\neg \chi$, the formulas $\chi$ and $\chi'$ have the same truth value on increasing members. Any order of $n$ different members comes from the increasing one by exchanges of neighbors. So the truth of $\chi$ does not depend on the order, and the sequence is indiscernible over $A$ in each order.
:::

::: solution exr:stbl-interval
1. Let $(b_i)$ be any sequence. Finitely many conditions $x < b_i$ have a common solution, since there is no least element. The model $\mathbb{U}$ is saturated, so all conditions together have one. So $x < b$ never divides.
2. Let $e \in A$ with $c \leq e \leq b$, and let $(c_i, b_i)$ be indiscernible over $A$ with $(c_0, b_0) = (c, b)$. All pairs have the same type over $A$. If $c < e < b$, then $c_i < e < b_i$ for all $i$, and $e$ is a common solution. If $e = c$, then $c_i = c$ for all $i$ and $c < b_i$. Finitely many $b_i$ have a least one, so finitely many of the intervals have a common point. By saturation all have one. The case $e = b$ is similar. So the formula does not divide over $A$.

   Now let no element of $A$ lie between $c$ and $b$ or be equal to one of them. So each $e \in A$ is less than $c$ or greater than $b$. By saturation we can choose $c_0 = c < b_0 = b < c_1 < b_1 < c_2 < \cdots$, all less than each $e \in A$ with $e > b$. By @thm:dfn-dlo-qe the type of a tuple over $A$ depends only on the order of its entries and on their places relative to $A$. So the sequence $(c_i, b_i)$ is indiscernible over $A$. The intervals are disjoint, so there is no common solution, and the formula divides over $A$.
:::

::: solution exr:stbl-vectors
Let $W = M + \langle b \rangle$, and let $a'$ be a part of the tuple $a$ that is a basis of $M + \langle a \rangle$ modulo $M$. For a tuple $\lambda$ in $K$ write $\lambda \cdot x$ for the combination $\sum \lambda_i x_i$. The equation $\dim(a / W) = \dim(a / M)$ says that $a'$ is independent modulo $W$.

Let $a \mathrel{\perp\!\!\!\perp}_M b$, and suppose that $a'$ is dependent modulo $W$. Then $\lambda \cdot a' = m + \mu \cdot b$ with $\lambda \neq 0$ and $m \in M$. The formula $\lambda \cdot x' = m + \mu \cdot b$ is in $\operatorname{tp}(a / Mb)$. This type is a coheir, so there is a solution in $M$. So $m + \mu \cdot b \in M$, and $\lambda \cdot a' \in M$. But $a'$ is independent modulo $M$, a contradiction.

Conversely let $a'$ be independent modulo $W$. Let $e$ realize the heir of $\operatorname{tp}(a / M)$ over $Mb$, and let $e'$ be the part of $e$ that belongs to $a'$. By the first part $e'$ is independent modulo $W$. We show that $a$ and $e$ have the same type over $W$. By elimination it is enough to compare the equations $\lambda \cdot x = w$ with $w \in W$. Each entry of $a$ is a combination of $a'$ plus an element of $M$. The same is true for $e$ and $e'$ with the same coefficients and elements of $M$, since $a$ and $e$ have the same type over $M$. So the equation becomes $\lambda' \cdot x' = w'$ with $w' \in W$, for both tuples. If $\lambda' \neq 0$, it is false for $a'$ and for $e'$. If $\lambda' = 0$, it is a condition on $w'$ only. So $\operatorname{tp}(a / Mb) = \operatorname{tp}(e / Mb)$ is the heir.
:::

::: solution exr:stbl-integers
1. The following is true in $\mathbb{Z}$, and so in each model of $T'$. The group has no torsion. $D_m(x)$ is true if and only if $m y = x$ for some $y$. For each $m \geq 1$ each element is of the form $r \cdot 1 + m y$ with exactly one $r \in \{0, \dots, m - 1\}$. We write $r$ for $r \cdot 1$.

   Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T'$ with a common substructure $\mathfrak{A}$. So $A$ is a subgroup that contains $1$, and $D_m$ has the same meaning on $A$ in both models. Let $\varphi(x)$ be a conjunction of literals with parameters in $A$ and a solution $d$ in $\mathfrak{M}$. The atomic formulas are $k x = a$ and $D_m(k x + a)$ with $k \in \mathbb{Z}$ and $a \in A$. If $k = 0$, they have the same truth value in both models. So let $k \neq 0$ in all of them.

   *Case 1: the formula contains an equation $k x = a$.* Then $D_{\lvert k \rvert}(a)$ is true in $\mathfrak{M}$ and so in $\mathfrak{N}$. So there is $e$ in $\mathfrak{N}$ with $k e = a$. There is no torsion, so for $l \in \mathbb{Z}$ and $a' \in A$
   $$ l d = a' \iff l a = k a', \qquad D_m(l d + a') \iff D_{\lvert k \rvert m}(l a + k a') . $$
   The same holds for $e$ in $\mathfrak{N}$. The right sides speak about elements of $A$. So $e$ satisfies the same literals as $d$.

   *Case 2: there is no equation.* Let $m_0$ be the product of all $m$ for which $D_m$ occurs, and $1$ if there are none. Let $d = r + m_0 y$ with an integer $r$. For each $D_m$ in $\varphi$ and each $z$ in $\mathfrak{N}$, both $D_m(k d + a)$ in $\mathfrak{M}$ and $D_m(k (r + m_0 z) + a)$ in $\mathfrak{N}$ are equivalent to $D_m(k r + a)$. So all elements $r + m_0 z$ satisfy these literals. The other literals are inequations $k x \neq a$, and each excludes at most one element. There are infinitely many elements $r + m_0 z$ in $\mathfrak{N}$, so one of them is a solution.

   By @thm:qelm-test, $T'$ eliminates quantifiers.
2. By part 1 and @prop:stbl-boolean it is enough that each atomic formula in the variables of $x$ and $y$ is stable in $T'$. An equation has the form $g(x) = h(y)$. The formula $D_m(g(x) - h(y))$ says that $g(x)$ and $h(y)$ have the same remainder modulo $m$. So both say that a function of $x$ and a function of $y$ have the same value, and they have no staircase of length $3$, as in the proof of @cor:stbl-first-stable. So $T'$ is stable. A formula in the language with $+$ only is also an $\mathcal{L}'$-formula, and its staircases in $\mathbb{Z}$ are the same. So the theory of $(\mathbb{Z}, +)$ is stable.
3. For a set $P$ of primes consider the formulas "$p$ divides $x$" for the primes $p \in P$ and "$p$ does not divide $x$" for the other primes. Any finitely many of them have a common solution in $\mathbb{Z}$: the product of the finitely many $p \in P$ that occur. So they lie in a type $q_P \in S_1(\emptyset)$, and different sets $P$ give different types. There are $2^{\aleph_0}$ sets of primes. Over a countable set $A$ there are countably many formulas, so there are at most $2^{\aleph_0}$ types. Each type over $\emptyset$ extends to one over $A$. So $\lvert S_1(A) \rvert = 2^{\aleph_0}$ for each countable $A$, and the theory is not ω-stable.
:::

::: solution exr:stbl-half-lines
*Half lines.* The set $\{0\}$ is shattered, by $b = 1$ and $b = 0$. For $a < a'$ no half line contains $a'$ and not $a$. So the dimension is $1$.

*Intervals.* The set $\{1, 2\}$ is shattered. The interval from $0$ to $3$ cuts out both points, and the one from $3$ to $4$ the empty set. The intervals from $0$ to $2$ and from $1$ to $3$ cut out one point each. For $a < a' < a''$ an interval that contains $a$ and $a''$ contains $a'$. So the dimension is $2$.

The half lines have dimension $1$ and staircases of each length. So a finite VC dimension gives no bound on the staircases.
:::

::: solution exr:stbl-saturated
1. The cardinal $\kappa$ is regular by @thm:cof-successor-regular, and $\kappa > \aleph_0$. So the values of a function $f \colon \mathbb{N} \to \kappa$ are bounded by some $\alpha < \kappa$ (@lem:cof-bounded). For each $\alpha < \kappa$ we have $\lvert \alpha \rvert \leq 2^{\aleph_0}$, so there are at most $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} \leq \kappa$ functions from $\mathbb{N}$ to $\alpha$. So $\kappa^{\aleph_0} \leq \kappa \cdot \kappa = \kappa$ by @thm:crd-union-bound.
2. If $\mathfrak{M} \models T$ has size $\kappa$, then $\lvert S_1(M) \rvert \leq \kappa^{\aleph_0} = \kappa$, by part 3 of @thm:stbl-stable-theories. We define an elementary chain of models $\mathfrak{M}_\alpha$ of size $\kappa$ for $\alpha < \kappa$. Let $\mathfrak{M}_0$ be any model of size $\kappa$ (@cor:mstr-each-size). By part 2 of @prop:mtyp-realize there is an elementary extension $\mathfrak{M}_{\alpha+1}$ of $\mathfrak{M}_\alpha$ of size $\kappa$ that realizes all types in $S_1(M_\alpha)$. At a limit take the union (@thm:mstr-elementary-chain). It has size $\kappa$, since it is a union of at most $\kappa$ sets of size $\kappa$. Let $\mathfrak{M}$ be the union of the whole chain. It has size $\kappa$ too.

   Let $A \subseteq M$ with $\lvert A \rvert < \kappa$, and let $p \in S_1(A)$. For each element of $A$ choose an index $\alpha$ such that it lies in $M_\alpha$. These are fewer than $\kappa$ indices, so they are bounded by some $\beta < \kappa$, and $A \subseteq M_\beta$. Some elementary extension of $\mathfrak{M}$ contains a realization $e$ of $p$. The type $\operatorname{tp}(e / M_\beta)$ is realized in $\mathfrak{M}_{\beta+1} \preccurlyeq \mathfrak{M}$ by some $e'$. Then $e'$ realizes $p$ in $\mathfrak{M}$. So $\mathfrak{M}$ is saturated.
:::

::: solution exr:stbl-tree-height
1. We use induction on $p + q$. If $p = 1$, then some node is red and is a red tree of height $1$, or all nodes are blue and the whole tree of height $q$ is blue. The case $q = 1$ is similar. Let $p, q \geq 2$ and let the root be red. The two halves under the root have height $p + q - 2 = (p - 1) + q - 1$. If one of them has a blue subtree of height $q$, we are done. Otherwise both have a red subtree of height $p - 1$, and these two with the root form a red subtree of height $p$. If the root is blue, exchange the colors.
2. A subtree of a φ-tree, in the sense of part 1, is a φ-tree. For each path of the subtree is part of a path of the large tree, and a solution of the large path is one of the small path. Fix a φ-tree with a solution for each path. We show that a tree of height $h_n = 2^n - 1$ gives a staircase of length $n$ whose $a_i$ are among the solutions and whose $b_i$ are among the nodes.

   For $n = 1$ the tree has one node $b$. Let $a$ be the solution with the answer "no". Then $\varphi(a, b)$ is false, and this is a staircase of length $1$.

   Let the claim hold for $n$, and take a φ-tree of height $h_{n+1} = 2 h_n + 1$ with the root $b$. Let $R$ be the half under the answer "no". Its height is $2 h_n = h_n + (h_n + 1) - 1$. Let $a$ be the solution of a path through $R$. Color a node $b_s$ in $R$ red if $\varphi(a, b_s)$ is true, and blue otherwise. By part 1 there are two cases.

   *There is a red subtree of height $h_n$.* It gives a staircase $a_1, \dots, a_n$ and $b_1, \dots, b_n$. Put $a$ and $b$ in front. Then $\varphi(a, b_j)$ is true for all $j$, since the $b_j$ are red. And $\varphi(a, b)$ and $\varphi(a_i, b)$ are false, since all these solutions belong to paths through $R$. This is a staircase of length $n + 1$.

   *There is a blue subtree of height $h_n + 1$.* Let $b'$ be its root. The half of this subtree under the answer "yes" to $b'$ has height $h_n$ and gives a staircase $a_1, \dots, a_n$ and $b_1, \dots, b_n$. Put $a$ and $b'$ at the end. Then $\varphi(a_i, b')$ is true for all $i$. And $\varphi(a, b_j)$ and $\varphi(a, b')$ are false, since these nodes are blue. This is again a staircase of length $n + 1$.
:::

::: solution exr:stbl-ordered-tuples
For each $n$ choose $c_1, \dots, c_n$ in $X$ that are increasing in the given order. Put $a_i = c_i$ and $b_j = (c_j, e)$. Then $\rho(a_i, b_j)$ is true if and only if $i < j$. So $\rho$ with the object $x$ and the parameter $(x', z)$, where $z$ is the place of $e$, has the order property, and $T$ is not stable.

Conversely let $\varphi(x, y)$ have the order property. By @lem:stbl-staircases there are tuples $a_i, b_i$ for $i \in \mathbb{N}$ in some model, with $\varphi(a_i, b_j)$ true if and only if $i < j$. Let $c_i = (a_i, b_i)$, and let $\rho((x, y), (x', y'))$ be the formula $\varphi(x, y')$. Then $\rho(c_i, c_j)$ is true if and only if $i < j$. The $c_i$ are different, since for $i < j$ the formula $\rho(c_i, c_j)$ is true and $\rho(c_i, c_i)$ is false. So $\rho$ defines a strict linear order on the infinite set of the $c_i$.
:::

::: solution exr:stbl-dividing-line
1. The sequence exists by @lem:stbl-staircases. The formula $\varphi$ does not have the independence property. So there is an $n$ such that no $n$ tuples in a model have, for each $S \subseteq \{1, \dots, n\}$, a solution of the formula that corresponds to $\Psi_S$. In particular the tuples $a_1, \dots, a_n$ do not have this property, so $\Psi_S$ has no solution for some $S$. If $S = \{1, \dots, m\}$, then $b_q$ with $q = m + \frac{1}{2}$ is a solution, since $\varphi(a_i, b_q)$ is true if and only if $i < m + \frac{1}{2}$.
2. Start with a set $S_0$ such that $\Psi_{S_0}$ has no solution. As long as the current set is not of the form $\{1, \dots, m\}$, there is an $r$ that is not in it, with $r + 1$ in it. Replace $r + 1$ by $r$. The sum of the elements goes down by one, so this ends, and it ends with a set $\{1, \dots, m\}$, whose formula has a solution. So at some step a set $S$ without a solution is followed by a set $S'$ with one.
3. By part 2 the formula $\theta(y) \wedge \neg \varphi(a_r, y) \wedge \varphi(a_{r+1}, y)$ has no solution, and $\theta(y) \wedge \varphi(a_r, y) \wedge \neg \varphi(a_{r+1}, y)$ has one. The parameters in $\theta$ are the $a_i$ with $i \leq n$ and $i \neq r, r + 1$. Let $r \leq s < t \leq r + 1$. The indices $1, \dots, r - 1, s, t, r + 2, \dots, n$ are increasing. The sequence is indiscernible, so both statements remain true with $a_s$ and $a_t$ in place of $a_r$ and $a_{r+1}$. The first one says $D_t \subseteq D_s$. The second one says that some element of $D_s$ is not in $D_t$.
4. Write $\theta(y)$ as $\theta(y, w)$ with variables $w$ for the tuples $a_i$ in it. Let $\chi(y, (z, w))$ be $\theta(y, w) \wedge \varphi(z, y)$, with the object $y$ and the parameter $(z, w)$. For each $N$ choose rational numbers $s_1 > s_2 > \dots > s_N$ between $r$ and $r + 1$. Then $D_{s_1} \subsetneq D_{s_2} \subsetneq \dots \subsetneq D_{s_N}$ is a chain of sets that $\chi$ defines. So $\chi$ has the strict order property.

If $T$ is not stable, some formula $\varphi$ has the order property. It has the independence property, or $T$ has the strict order property by these steps. The other direction of @thm:stbl-dividing-line is @lem:stbl-two-reasons.
:::

::: solution exr:stbl-lean
The proof was checked with Lean and Mathlib on our test machine. The statements need no finite sets.

```lean
import Mathlib.Data.Fin.Rev

namespace F8

def Staircase {α β : Type*} (r : α → β → Prop) (n : ℕ) : Prop :=
  ∃ (a : Fin n → α) (b : Fin n → β), ∀ i j, r (a i) (b j) ↔ i < j

theorem Staircase.opposite {α β : Type*} {r : α → β → Prop} {n : ℕ}
    (h : Staircase r n) : Staircase (fun y x => r x y) n := by
  obtain ⟨a, b, h⟩ := h
  exact ⟨fun i => b i.rev, fun j => a j.rev, fun i j =>
    (h j.rev i.rev).trans Fin.rev_lt_rev⟩

theorem Staircase.of_not {α β : Type*} {r : α → β → Prop} {n : ℕ}
    (h : Staircase (fun x y => ¬ r x y) (n + 1)) : Staircase r n := by
  obtain ⟨a, b, h⟩ := h
  refine ⟨fun i => a i.rev.castSucc, fun j => b j.rev.succ, fun i j => ?_⟩
  have h₁ := h i.rev.castSucc j.rev.succ
  have h₂ : i.rev.castSucc < j.rev.succ ↔ ¬ i < j := by
    simp only [Fin.lt_def, Fin.val_castSucc, Fin.val_succ, Fin.val_rev]
    omega
  exact not_iff_not.mp (h₁.trans h₂)

end F8
```

The staircase for the opposite relation reads both rows from the end. In the second theorem `castSucc` leaves out the last $a_i$ and `succ` leaves out the first $b_j$.
:::
