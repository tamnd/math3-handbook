---
title: Closed sets, closure and interior
---

In this section $X$ is a topological space.

::: definition def:tsp-closed (Closed set)
A set $F \subseteq X$ is a **closed set** of $X$ when $X \setminus F$ is open. We then say that $F$ is **closed**.
:::

::: lean def:tsp-closed
:::

By De Morgan, the empty set and $X$ are closed, each intersection of closed sets is closed, and each finite union of closed sets is closed. A set can be both open and closed, as each set in a discrete space, or neither, as $[0, 1)$ in $\mathbb{R}$. In the cofinite topology the closed sets are $X$ and the finite sets.

::: definition def:tsp-closure (Closure)
The **closure** $\overline{A}$ of a set $A \subseteq X$ is the intersection of all closed sets that contain $A$.
:::

::: lean def:tsp-closure
:::

::: definition def:tsp-interior (Interior)
The **interior** $\operatorname{int} A$ of $A$ is the union of all open sets inside $A$.
:::

::: lean def:tsp-interior
:::

::: definition def:tsp-boundary (Boundary)
The **boundary** of $A$ is $\partial A = \overline{A} \setminus \operatorname{int} A$.
:::

::: lean def:tsp-boundary
:::

So $\overline{A}$ is the smallest closed set that contains $A$, and $\operatorname{int} A$ is the largest open set inside $A$. A set $F$ is closed exactly when $\overline{F} = F$, and $U$ is open exactly when $\operatorname{int} U = U$. The complement turns one into the other: $X \setminus \overline{A} = \operatorname{int}(X \setminus A)$, since the complement of a closed set $F \supseteq A$ is an open set inside $X \setminus A$. @fig:tsp-closure-interior shows the three sets for a set of the plane.

::: figure fig:tsp-closure-interior {fig=g1-tsp-closure-interior width=1.0}
The set $A$ is the open disc without a slit from its centre to its edge, with a whisker on top and a point $q$. Its interior is the slit disc. Its closure fills in the slit and the circle. Its boundary is the circle, the slit, the whisker and $q$.
:::

::: definition def:tsp-limit-point (Limit point)
A point $x \in X$ is a **limit point** of $A$ when each open set that contains $x$ contains a point of $A$ other than $x$.
:::

::: lean def:tsp-limit-point
:::

::: proposition prop:tsp-closure-limit-points (Closure and limit points)
A point $x$ lies in $\overline{A}$ exactly when each open set that contains $x$ meets $A$. So $\overline{A}$ is the union of $A$ and the set of its limit points.
:::

::: proof
The point $x$ is not in $\overline{A}$ exactly when some closed $F \supseteq A$ misses $x$, that is, when the open set $U = X \setminus F$ contains $x$ and misses $A$. This proves the first claim. If $x \in A$ or $x$ is a limit point, each open set about $x$ meets $A$. Conversely, if $x \in \overline{A}$ and $x \notin A$, each open set about $x$ meets $A$ in a point other than $x$.
:::

::: lean prop:tsp-closure-limit-points
:::

In a metric space this is @thm:mtop-closure-limits. In the indiscrete topology the closure of each nonempty set is $X$. In the Sierpiński space $\overline{\{1\}} = \{0, 1\}$, since the only open set that contains $0$ is the whole space, and $\overline{\{0\}} = \{0\}$.

## The closure operator

::: definition def:tsp-kuratowski (Kuratowski closure operator)
A **Kuratowski closure operator** on a set $X$ is a map $c$ that sends each set $A \subseteq X$ to a set $c(A) \subseteq X$, with four properties for all $A, B \subseteq X$.

1. $c(\varnothing) = \varnothing$.
2. $A \subseteq c(A)$.
3. $c(c(A)) = c(A)$.
4. $c(A \cup B) = c(A) \cup c(B)$.
:::

::: lean def:tsp-kuratowski
:::

::: theorem thm:tsp-closure-axioms (Closure operators and topologies) {lean="none: this library has only that the closure is a Kuratowski operator, not that such an operator gives a topology"}
1. In each topological space, the map $A \mapsto \overline{A}$ is a Kuratowski closure operator.
2. Let $c$ be a Kuratowski closure operator on $X$. Then the sets $F$ with $c(F) = F$ are the closed sets of exactly one topology on $X$, and the closure in this topology is $c$.
:::

::: proof
For part 1, the empty set is closed, so it is its own closure. Property 2 holds by the definition, and property 3 holds since $\overline{A}$ is closed. If $A \subseteq B$, then each closed set that contains $B$ contains $A$, so $\overline{A} \subseteq \overline{B}$. This gives $\overline{A} \cup \overline{B} \subseteq \overline{A \cup B}$. The set $\overline{A} \cup \overline{B}$ is closed and contains $A \cup B$, which gives the other inclusion.

For part 2, first $c$ keeps inclusions: if $A \subseteq B$, then $c(B) = c(A \cup B) = c(A) \cup c(B) \supseteq c(A)$. Let $\mathcal{F}$ be the family of the sets $F$ with $c(F) = F$. It contains $\varnothing$ by property 1, and $X$ since $X \subseteq c(X) \subseteq X$. It is closed under finite unions by property 4. Let $F$ be the intersection of a family of members $F_i$ of $\mathcal{F}$. For each $i$, $c(F) \subseteq c(F_i) = F_i$, so $c(F) \subseteq F$, and $F \subseteq c(F)$ by property 2. By De Morgan the complements of the members of $\mathcal{F}$ form a topology, and $\mathcal{F}$ is its family of closed sets.

In this topology $c(A)$ is closed by property 3 and contains $A$, so $\overline{A} \subseteq c(A)$. Each closed $F \supseteq A$ has $c(A) \subseteq c(F) = F$, so $c(A) \subseteq \overline{A}$. A topology with closure $c$ has the sets with $c(F) = F$ as its closed sets, so it is this topology.
:::

So a topology can be given by its open sets, by its closed sets or by its closure operator.

## Fourteen sets

Write $c(A) = \overline{A}$ and $k(A) = X \setminus A$, and write the maps as words, so that $ck A = \overline{X \setminus A}$. Then $\operatorname{int} A = kck A$, since $X \setminus \overline{X \setminus A} = \operatorname{int} A$.

::: theorem thm:tsp-fourteen (Kuratowski's fourteen-set theorem)
Closure and complement, applied to a set $A$ of a topological space in any order and any number of times, give at most 14 different sets. In $\mathbb{R}$ the set $A = (0, 1) \cup (1, 2) \cup \{3\} \cup ([4, 5] \cap \mathbb{Q})$ gives exactly 14 sets.
:::

::: proof
Write $i = kck$ for the interior. First, $cicU = cU$ for each open $U$. Indeed $icU \subseteq cU$ gives $cicU \subseteq ccU = cU$. Also $U = iU \subseteq icU$, since $U \subseteq cU$ and $i$ keeps inclusions, so $cU \subseteq cicU$. For any $B$ the set $iB$ is open, so $ciciB = ciB$. In terms of $c$ and $k$ this says $ckckckck = ckck$. Apply both sides to $kB$ and use $kk B = B$: this gives $ckckckc = ckc$.

Each set that arises is $wA$ for a word $w$ in $c$ and $k$. Since $kk$ is the identity and $cc = c$, we can shorten $w$ until its letters alternate. An alternating word with eight or more letters contains the seven letters $ckckckc$, which we replace by $ckc$. What remains is the empty word, the two alternating words of each length from 1 to 6, and $kckckck$. These are 14 words.
:::

@fig:tsp-fourteen shows the 14 sets for the set $A$ of the theorem, and @exr:tsp-fourteen-distinct proves that they are different.

::: figure fig:tsp-fourteen {fig=g1-tsp-fourteen width=1.0}
The fourteen sets made from Kuratowski's set $A$ by closure $c$ and complement $k$. The left column starts from $A$ and the right column from $kA$. A dotted bar marks the rational points of $(4, 5)$, a dashed bar its irrational points, and a hollow dot a point that is missing.
:::

## Orbits in finite spaces

In a finite space each point $x$ has a smallest open set $U_x$, the intersection of the finitely many open sets that contain $x$. By @prop:tsp-closure-limit-points, $x \in \overline{A}$ exactly when $U_x$ meets $A$. So the closure is easy to compute, and so is the orbit of a set: the family of all sets that closure and complement make from it.

::: algorithm alg:tsp-orbit (The orbit of a set under closure and complement)
1. given a finite space by its sets $U_x$, and a set $A$
2. put $A$ in a list $L$
3. for each set $B$ of $L$, in order
4. | compute $\overline{B} = \{ x : U_x \cap B \ne \varnothing \}$ and $X \setminus B$, and add each to the end of $L$ if it is not in $L$
5. return $L$
:::

By @thm:tsp-fourteen the list has at most 14 members. The Go package stores a set of points $0, \dots, n - 1$ as the bits of a number, so that a union is a bitwise or. The loop is:

```go file=examples/G1/finitetop/finitetop.go region=orbit
for i := 0; i < len(queue); i++ {
    for _, b := range [2]uint32{s.Closure(queue[i]), s.Complement(queue[i])} {
        if !contains(queue, b) {
            queue = append(queue, b)
        }
    }
}
```

With the count of @sec:tsp-bases, the program runs through all 209 527 topologies on six points and each set of each. On $n \le 6$ points the largest orbit has $2n$ members. The first space with an orbit of 14 sets has seven points (@exr:tsp-count-compute).

::: check chk:tsp-closed
1. Find the closure, the interior and the boundary of $\{1\}$ and of $\{0\}$ in the Sierpiński space.
2. Show that $\partial A$ is closed, and that $\partial A = \overline{A} \cap \overline{X \setminus A}$.
3. In $\mathbb{R}$, find a set $A$ with $\overline{\operatorname{int} A} \ne \overline{A}$.
:::
