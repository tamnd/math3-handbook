---
title: The separation axioms
---

Chapter 5 defined a Hausdorff space by the separation of two points (@def:tcpt-hausdorff). This section adds weaker and stronger forms. The older names $T_0$ to $T_4$ come from the German word Trennung, separation.

::: definition def:sax-t0 ($T_0$ space)
A space $X$ is a **$T_0$ space** when for any two different points of $X$ some open set holds one of them and not the other.
:::

::: lean def:sax-t0
:::

::: definition def:sax-t1 ($T_1$ space)
A space $X$ is a **$T_1$ space** when for any two different points $x$ and $y$ of $X$ some open set holds $x$ and not $y$.
:::

::: lean def:sax-t1
:::

In a $T_0$ space an open set tells the two points apart, but we cannot choose which point it holds. In a $T_1$ space we can. Hausdorff spaces are $T_1$ spaces. The next form of the axiom is the one we use most.

::: proposition prop:sax-t1-closed (Closed points)
For a space $X$ these statements are equivalent.

1. The space $X$ is a $T_1$ space.
2. Each set $\{ x \}$ is closed.
3. Each finite subset of $X$ is closed.
:::

::: lean prop:sax-t1-closed
:::

The proof is @exr:sax-t1-closed-proof. The stronger axioms separate a point from a closed set, or two closed sets.

::: definition def:sax-regular (Regular space)
A $T_1$ space $X$ is a **regular space** when for each closed set $F$ and each point $x \notin F$ there are disjoint open sets $U \supseteq F$ and $V \ni x$.
:::

::: lean def:sax-regular
:::

::: definition def:sax-normal (Normal space)
A $T_1$ space $X$ is a **normal space** when for any two disjoint closed sets $F$ and $G$ there are disjoint open sets $U \supseteq F$ and $V \supseteq G$.
:::

::: lean def:sax-normal
:::

By @prop:sax-t1-closed the points of a $T_1$ space are closed sets. So each normal space is regular, and each regular space is a Hausdorff space. Some books call regular spaces $T_3$ spaces and normal spaces $T_4$ spaces. Others, and Mathlib, drop the condition $T_1$ from regular and normal, and then $T_3$ and $T_4$ mean regular and normal with $T_1$ added. Without $T_1$ the indiscrete space would be normal, so we keep $T_1$ in both definitions. @fig:sax-ladder shows the implications among the axioms of this chapter.

::: figure fig:sax-ladder {fig=g1-sax-ladder width=0.95}
The implications among the axioms. Left: the separation axioms, from normal down to $T_0$. Right: second countable above the other three countability properties, and compact above Lindelöf. The dashed arrows hold under the conditions on them: a compact Hausdorff space and a regular Lindelöf space are normal.
:::

These spaces of Chapter 1 sit at the steps of the ladder:

- an indiscrete space with two points is not a $T_0$ space;
- the Sierpiński space $\{ 0, 1 \}$ with the open sets $\varnothing$, $\{ 1 \}$ and $\{ 0, 1 \}$ is a $T_0$ space, and not a $T_1$ space, since each open set that holds $0$ also holds $1$;
- an infinite set with the cofinite topology is a $T_1$ space, since its finite sets are closed, and not a Hausdorff space;
- the line with two origins of @prop:spq-two-origins is a $T_1$ space and not a Hausdorff space.

::: example ex:sax-k-line (A Hausdorff space that is not regular)
Let $K = \{ 1/n : n \ge 1 \}$. Give $\mathbb{R}$ the topology with the open intervals and the sets $(a, b) \setminus K$ as a basis. This topology is finer than the usual one, so the space is a Hausdorff space. The set $K$ is closed, since $\mathbb{R} \setminus K$ is the union of $(-1, 2) \setminus K$ and two open rays. Let $U \supseteq K$ and $V \ni 0$ be open. Then $V$ contains a basic set $(-\varepsilon, \varepsilon) \setminus K$, and for $1/n < \varepsilon$ the set $U$ contains an interval $(1/n - \delta, 1/n + \delta)$ inside $(0, \varepsilon)$. This interval holds points outside $K$, and they lie in $U \cap V$. So the space is not regular.
:::

Regularity has a form with closures, which we use often. It says that each neighbourhood of a point contains a closed neighbourhood. @fig:sax-regular shows it.

::: proposition prop:sax-regular-nbhd (Closed neighbourhoods)
Let $X$ be a $T_1$ space.

1. The space $X$ is regular exactly when for each point $x$ and each open $U \ni x$ there is an open $V$ with $x \in V \subseteq \overline{V} \subseteq U$.
2. The space $X$ is normal exactly when for each closed $F$ and each open $U \supseteq F$ there is an open $V$ with $F \subseteq V \subseteq \overline{V} \subseteq U$.
:::

::: proof
We prove part 1; the proof of part 2 is the same with $F$ in place of $x$. Let $X$ be regular, and let $x \in U$ with $U$ open. The set $X \setminus U$ is closed and misses $x$, so there are disjoint open sets $W \supseteq X \setminus U$ and $V \ni x$. Then $V \subseteq X \setminus W$, which is closed, so $\overline{V} \subseteq X \setminus W \subseteq U$. Conversely, let $F$ be closed with $x \notin F$. Apply the condition to $U = X \setminus F$. Then $V$ and $X \setminus \overline{V}$ are disjoint open sets, with $x \in V$ and $F \subseteq X \setminus \overline{V}$.
:::

::: lean prop:sax-regular-nbhd
:::

::: figure fig:sax-regular {fig=g1-sax-regular width=0.8}
Left: a point $x$ and a closed set $F$ in disjoint open sets $V$ and $W$. Right: the same space with $U = X \setminus F$. The closure of $V$ misses $W$, so it lies inside $U$.
:::

## Finite spaces

On a finite set the axioms of this section are easy to test. Recall from Chapter 1 that each point $x$ of a finite space has a smallest open set $U_x$. By @prop:sax-t1-closed a finite $T_1$ space is discrete, since all its subsets are finite. So on $n$ points one topology is a $T_1$ space, and the same one is regular and normal. The conditions of @def:sax-regular and @def:sax-normal without $T_1$ are more interesting. Each open set about $x$ contains $U_x$, and each open set that contains a set $C$ contains the union $H(C)$ of the sets $U_y$ with $y \in C$. So a point $x$ and a closed set $C$ lie in disjoint open sets exactly when $U_x$ does not meet $H(C)$.

::: algorithm alg:sax-classify (Test the separation of points and closed sets)
1. given a finite space by its sets $U_x$
2. for each closed set $C$, that is, each set whose complement is open
3. | compute $H(C)$, the union of the sets $U_y$ with $y \in C$
4. | for each $x \notin C$: if $U_x$ meets $H(C)$, return false
5. return true
:::

The Go package of @sec:tsp-bases stores sets as bits, so $H(C)$ is a bitwise or. The loop is:

```go file=examples/G1/finitetop/finitetop.go region=classify
for c := uint32(0); c <= s.Full(); c++ {
    if !s.IsOpen(s.Complement(c)) {
        continue
    }
    h := s.Hull(c)
    for x := 0; x < s.N; x++ {
        if c>>x&1 == 0 && s.U[x]&h != 0 {
            return false
        }
    }
}
```

The test for two closed sets is the same, with $H(C) \cap H(D) = \varnothing$ for disjoint closed sets $C$ and $D$. @fig:sax-finite shows the counts that the program finds for $n \le 5$. The $T_0$ topologies on $n$ points are the partial orders on $n$ points, with $x \le y$ when $x \in U_y$, and their numbers are $1, 3, 19, 219, 4231$. The topologies that separate points from closed sets number $1, 2, 5, 15, 52$. These are the numbers of partitions of a set of $n$ points, and @exr:sax-classify-compute asks you to see why.

::: figure fig:sax-finite {fig=g1-sax-finite width=0.95}
The topologies on $n$ points for $n = 1$ to $5$, on a log scale. For each $n$ the bars count all topologies, those that separate disjoint closed sets, the $T_0$ topologies, those that separate points from closed sets, and the $T_1$ topologies. The last count is always $1$.
:::

::: check chk:sax-t-axioms
1. Which of the separation axioms of this section hold in $\mathbb{R}$ with the cofinite topology, and which in $\mathbb{R}$ with the cocountable topology?
2. Let $X = \{ a, b, c \}$ with the open sets $\varnothing$, $\{ a \}$, $\{ b, c \}$ and $X$. Do points and closed sets lie in disjoint open sets? Is $X$ regular?
3. Show that in a Hausdorff space each set $\{ x \}$ is the intersection of the closed neighbourhoods of $x$.
:::
