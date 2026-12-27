---
title: The definition
---

In this chapter $\mathfrak{M}$ is a structure with universe $M$. Its language contains the symbol $<$, and $<$ is a dense linear order without endpoints on $M$ (@def:dfn-dlo). The structure can have more relations and functions. **Definable** always means definable in $\mathfrak{M}$ with parameters from $M$. A function $f \colon X \to M^k$ with $X \subseteq M^n$ is definable if its graph is a definable subset of $M^{n+k}$.

We add two ends to the line and write $M_\infty = M \cup \{-\infty, \infty\}$. An *interval* is a set $(a, b) = \{x \in M : a < x < b\}$ with $a < b$ in $M_\infty$. So intervals are open and never empty, and $M = (-\infty, \infty)$ is one. A *box* in $M^n$ is a product of $n$ intervals. The boxes are a basis of a topology on $M^n$. Words such as open, closed, closure and continuous refer to it. For the real numbers it is the usual topology.

::: definition def:omin-structure (O-minimal structure)
The structure $\mathfrak{M}$ is an **o-minimal structure** if each definable subset of $M$ is a finite union of points and intervals.
:::

Points and intervals are definable in every ordered structure. So an o-minimal structure has as few definable subsets of the line as possible, and the letter o stands for "order". The definition speaks about one structure and not about its theory. That the property passes to all structures with the same sentences is a theorem (@cor:omin-elementary), and no proof before it uses this. @fig:omin-definition shows which sets are allowed.

::: figure fig:omin-definition {fig=f8-omin-definition width=0.85}
Four subsets of a line. The first three are finite unions of points and intervals. The last one has infinitely many separate points near one place, and it is not allowed. The picture leaves out most of these points.
:::

::: example ex:omin-examples (Structures that are o-minimal)

1. Each dense linear order without endpoints is o-minimal. By elimination of quantifiers (@thm:dfn-dlo-qe) a definable subset of $M$ is a Boolean combination of sets $\{x : x < c\}$, $\{x : x = c\}$ and $\{x : c < x\}$. For $(\mathbb{Q}, <)$ this is @prop:dfn-dlo-definable.
2. Each ordered divisible abelian group is o-minimal, by @cor:qelm-doag-line. An ordered vector space over $\mathbb{Q}$ is such a group. The map $v \mapsto \frac{m}{n} v$ is already definable in the group, since $w = \frac{m}{n} v$ means $nw = mv$. So these maps add no definable sets.
3. Each real closed field with its order is o-minimal, by @cor:rcfm-line.
:::

::: example ex:omin-not (Structures that are not o-minimal)

1. The ordered field $\mathbb{Q}$ is not o-minimal. The set of the positive squares has no upper bound. If $0 < a < b$ are rational, some rational $r$ satisfies $a < 2r^2 < b$, and $2r^2$ is not a square. So the set is infinite and contains no interval.
2. The order $(\mathbb{R}, <)$ with a name for the subset $\mathbb{Z}$ is not o-minimal, since $\mathbb{Z}$ is infinite and contains no interval. The field $\mathbb{R}$ with the function $\sin$ is not o-minimal, by its zeros.
:::

## What the condition gives on the line

::: lemma lem:omin-germs (Near a point)
Let $\mathfrak{M}$ be o-minimal, and let $A \subseteq M$ be definable.

1. If $A$ is infinite, then $A$ contains an interval.
2. For each $p \in M \cup \{-\infty\}$ there is $q > p$ in $M$ such that $(p, q) \subseteq A$ or $(p, q) \cap A = \emptyset$. For each $p \in M \cup \{\infty\}$ there is $q < p$ in $M$ such that $(q, p) \subseteq A$ or $(q, p) \cap A = \emptyset$.
:::

::: proof
Write $A$ as a finite union of points and intervals. If there is no interval in the union, then $A$ is finite. This proves 1. For 2 let $F$ be the finite set of the points and of the ends of the intervals that lie in $M$. Choose $q > p$ in $M$ such that no element of $F$ lies in $(p, q)$. Then each interval of the union contains $(p, q)$ or misses it. The other side is the same.
:::

We often use part 2 for a partition: if $M$, or an interval, is the union of finitely many definable sets, then one of them contains an interval $(p, q)$ to the right of a given $p$. We say that a property holds *for all $x$ near $p$ on the right* if it holds on some $(p, q)$.

Unlike the real numbers, $M$ can have sets with an upper bound and no supremum. In $(\mathbb{Q}, <)$ the set of all $x$ with $x < \sqrt{2}$ is one. But such a set is not definable. For definable sets the [[supremum]] exists, and with it come the usual theorems on continuous functions, in a weak form that is sufficient here.

::: definition def:omin-connected (Definably connected set)
A definable set $X \subseteq M^n$ is a **definably connected set** if it is not the union of two disjoint nonempty definable subsets that are both open in $X$.
:::

In other words, a definable subset of $X$ that is open and closed in $X$ is $\emptyset$ or $X$. The empty set is definably connected.

::: proposition prop:omin-supremum (Suprema and intermediate values)
Let $\mathfrak{M}$ be o-minimal.

1. A nonempty definable subset of $M$ with an upper bound has a supremum in $M$. One with a lower bound has an infimum in $M$.
2. Each interval is definably connected.
3. Let $f \colon I \to M$ be definable and continuous on an interval $I$. If $a < b$ in $I$ and $d$ lies between $f(a)$ and $f(b)$, then $f(c) = d$ for some $c \in [a, b]$.
:::

::: proof
1. A finite union of points and intervals with an upper bound has a largest point or right end. This is the supremum. The other case is the same.

2. Let $I = U \cup V$ with $U$, $V$ definable, disjoint, nonempty and open in $I$. Choose $u \in U$ and $v \in V$. We may assume that $u < v$. Let $s$ be the supremum of $U \cap [u, v]$. It lies in $[u, v] \subseteq I$. If $s \in U$, then $s < v$, and $U$ contains some $(s, q)$ with $q < v$, against the choice of $s$. If $s \in V$, then $s > u$, and $V$ contains some $(q, s)$ with $q > u$, so $q$ is already an upper bound, a contradiction.

3. If no such $c$ exists, take an interval $J \subseteq I$ with $a, b \in J$. If $f$ took the value $d$ at no point of $[a, b]$, the sets $\{x \in (a, b) : f(x) < d\}$ and $\{x \in (a, b) : f(x) > d\}$ would be definable, open and disjoint with union $(a, b)$. By continuity at $a$ and at $b$ both are nonempty, against 2.
:::

::: lemma lem:omin-connected (Rules for definably connected sets)
Let $\mathfrak{M}$ be any structure as above, and let $X, Y \subseteq M^n$ be definably connected.

1. If $f \colon X \to M^k$ is definable and continuous, then $f(X)$ is definably connected.
2. If $X \cap Y \neq \emptyset$, then $X \cup Y$ is definably connected.
3. If $X \neq \emptyset$ and $a$ lies in the closure of $X$, then $X \cup \{a\}$ is definably connected.
4. If $\mathfrak{M}$ is o-minimal and $f \colon X \to M$ is definable and continuous without the value $d$, then $f < d$ on $X$ or $f > d$ on $X$.
:::

::: proof
1. If $U$ is definable, open and closed in $f(X)$, then $f^{-1}(U)$ has these properties in $X$. 2. Let $U$ be definable, open and closed in $X \cup Y$. Then $U \cap X$ is $\emptyset$ or $X$, and $U \cap Y$ is $\emptyset$ or $Y$. The common point decides both in the same way. 3. Let $U$ be open and closed in $X \cup \{a\}$ and definable. Then $U \cap X$ is $\emptyset$ or $X$. If it is $X$, then $a \in U$, since $U$ is closed. If it is $\emptyset$, use this for the complement of $U$. 4. The sets $\{x \in X : f(x) < d\}$ and $\{x \in X : f(x) > d\}$ are definable, open in $X$ and disjoint, and $X$ is their union. So one of them is empty.
:::

Definably connected is weaker than connected. The line of $(\mathbb{Q}, <)$ is definably connected, but the set of all $x < \sqrt{2}$ and its complement show that it is not connected.

## Ordered groups and ordered fields

An ordered group is a group with a linear order such that $a < b$ implies $ca < cb$ and $ac < bc$ for all $c$. Commutativity is not assumed.

::: theorem thm:omin-groups-fields (O-minimal groups and fields)
Let $\mathfrak{M}$ be o-minimal.

1. If a definable operation makes $(M, <)$ an ordered group, then the group is abelian and divisible.
2. If two definable operations make $(M, <)$ an ordered field, then the field is real closed.
:::

::: proof
1. Write the group as a product with unit $e$. We first show that a definable subgroup $H$ is $\{e\}$ or $M$.

Let $e < a < b$ with $b \in H$. We claim that $a \in H$. Suppose not. For $n \geq 0$ the invariance of the order gives $b^n < b^n a < b^{n+1}$. Here $b^n \in H$ and $b^n a \notin H$. So there are infinitely many changes between $H$ and its complement along the line, and $H$ is not a finite union of points and intervals. This is a contradiction.

Suppose that $H \neq \{e\}$ and $H \neq M$. With inverses we find $h \in H$ with $h > e$ and $a \notin H$ with $a > e$. By the claim no element of $H$ is above $a$. So $H$ has a supremum $s$ in $M$. Since $s h^{-1} < s$, there is $h' \in H$ with $s h^{-1} < h'$. Then $s < h' h$ and $h' h \in H$, a contradiction.

Let $g \neq e$. The [[centralizer]] of $g$ (@def:act-centralizer) is a definable subgroup, and it contains $g$. So it is $M$. Thus the group is abelian. Then for $n \geq 1$ the set $\{x^n : x \in M\}$ is a definable subgroup. It contains $g^n$ for some $g > e$, and $g^n > e$. So it is $M$, and each element has an $n$-th root.

2. In an ordered field addition and multiplication are continuous for the topology of the order. The proof is the one for $\mathbb{R}$. So each polynomial $p$ with coefficients in $M$ gives a definable continuous function $M \to M$. By part 3 of @prop:omin-supremum it has the intermediate value property. By the equivalence of conditions 1 and 4 in @thm:rcfm-equivalents the field is real closed.
:::

With @ex:omin-examples we get two exact descriptions. An ordered group with no further structure and more than one element is o-minimal if and only if it is abelian and divisible. An ordered field is o-minimal if and only if it is real closed. For the group note that a divisible ordered abelian group $\neq 0$ is dense, since $a < \frac{a + b}{2} < b$ for $a < b$.

::: pitfall
The condition is about subsets of $M$, not of $M^2$. The set $\{(x, y) : x < y\}$ is definable in every ordered structure, and it is not a finite union of points and boxes. In dimension $2$ boxes are not sufficient, and Section 13.5 finds the right pieces.
:::

::: check chk:omin-definition

1. Why does the definition ask for points and intervals and not only for intervals?
2. Let $\mathfrak{M}$ be o-minimal, and let $f \colon M \to M$ be definable. Show that the set of the zeros of $f$ has only finitely many points that are not inside an interval of zeros.
3. Is the ordered field $\mathbb{Q}(\sqrt{2}) \subseteq \mathbb{R}$ o-minimal?
:::
