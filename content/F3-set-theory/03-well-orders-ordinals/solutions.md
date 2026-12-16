---
title: Solutions
---

## Check yourself

::: answer chk:wo-well-orders
1. The set $\{1 - \tfrac{1}{n} : n \ge 1\} = \{0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots\}$ is a well-order: $n \mapsto 1 - \tfrac{1}{n}$ is increasing, so the set is a copy of $\mathbb{N} \setminus \{0\}$. The set $\{\tfrac{1}{n} : n \ge 1\} = \{1, \tfrac{1}{2}, \tfrac{1}{3}, \dots\}$ is not: the whole set has no least element.
2. The immediate successor of $(0, 5)$ is $(0, 6)$. The elements with no immediate predecessor are $(0, 0)$, the least element, and $(1, 0)$, which has the whole first copy below it.
3. In round 1 the element $2$ is least: $2 \mathrel{R} 0$ and $2 \mathrel{R} 1$, and no element is related to 2. Then $0$ is least among $\{0, 1\}$, and then $1$. The list is $2, 0, 1$, so $R$ is a well-order.
:::

::: answer chk:wo-segments
1. There are four: $\varnothing$, $\{0\}$, $\{0, 1\}$ and $\{0, 1, 2\}$. The first three are $W_0$, $W_1$ and $W_2$. The last is the whole order, which is not proper.
2. No. The map is an isomorphism of $\mathbb{N}$ onto $\{1, 2, 3, \dots\}$, which is not an initial segment, since it leaves out $0$. This agrees with the proposition, whose general form forbids only maps into a segment $W_a$.
3. The segment below $\infty$ is $\mathbb{N}$. It is not isomorphic to the whole order, as the whole order has a greatest element and $\mathbb{N}$ has none.
:::

::: answer chk:wo-comparison
1. Case 2. The matching is $n \mapsto (0, n)$ and $\infty \mapsto (1, 0)$, and $A$ is isomorphic to the segment of $B$ below $b = (1, 1)$.
2. By step 2: if $a \in D$ and $a' < a$, then the isomorphism of $A_a$ onto $B_{f(a)}$ restricts to an isomorphism of $A_{a'}$ onto a segment of $B$, so $a' \in D$.
3. The lists are $2, 0, 1$ and $1, 3, 0, 2$. The matching is $f(2) = 1$, $f(0) = 3$, $f(1) = 0$. As $3 < 4$, the answer is $A \cong B_2$, the segment $\{1, 3, 0\}$ of $B$.
:::

::: answer chk:wo-ordinals
1. $\{0, 1, 3\}$ is not, since $2 \in 3$ and $2$ is missing. $\{0, 1, 2, 3\} = 4$ is an ordinal. $\{0, \{0\}, \{\{0\}\}\}$ is a transitive set, but $0$ and $\{\{0\}\}$ are not comparable by $\in$, so it is not an ordinal. $\omega \setminus \{0\}$ is not transitive, as $0 \in 1$.
2. $\sup \{1, 4\} = 4$, $\sup \omega = \bigcup \omega = \omega$ and $\sup(\omega + 1) = \omega$.
3. The set $\alpha \cap \beta$ is a set of ordinals, and it is transitive, as an intersection of transitive sets. So it is an ordinal by @prop:wo-sup. By @prop:wo-ordinal-trichotomy, $\alpha \subseteq \beta$ or $\beta \subseteq \alpha$, so $\alpha \cap \beta$ is the smaller of the two.
:::

::: answer chk:wo-order-types
1. The types are $4$ and $\omega + 1$. The set $\{-n : n \in \mathbb{N}\}$ is not well-ordered, so it has no order type.
2. The segment is $\{0\} \times \mathbb{N}$ followed by $(1, 0)$, $(1, 1)$ and $(1, 2)$. Its type is $\omega + 3$.
3. The values $F(a)$ are ordinals, and they do not lie in a set given in advance: there is no set of all ordinals to cut them out of. Replacement collects the values of $F$ on the set $D$ into a set.
:::

::: answer chk:wo-burali-forti
1. $\omega + 3$ is the successor of $\omega + 2$. $\omega \cdot 2$ is a limit. $0$ is neither.
2. $\sup S = \bigcup S = \omega \cdot 2$, which is above each $\omega + n$ and is not in $S$. Any ordinal $\ge \omega \cdot 2$ also works.
3. In the step that forms $\mathrm{On} = \{x \in \Omega : x \text{ is an ordinal}\}$ from the set $\Omega$.
:::

::: answer chk:wo-countable
1. $f(3) = 0$. For $a_1 = 0$, only $U = \{0\}$ is nonempty, so $f(0) = -1$. For $a_2 = 1$, $L = \{-1\}$ and $U = \{0\}$, so $f(1) = -\tfrac{1}{2}$. For $a_3 = 4$, $L = \{0, -1, -\tfrac{1}{2}\}$ and $U$ is empty, so $f(4) = 1$. For $a_4 = 2$, $L = \{-1, -\tfrac{1}{2}\}$ and $U = \{0, 1\}$, so $f(2) = -\tfrac{1}{4}$.
2. The point $(2, 1)$ is point 1 of the copy in $I_2 = [\tfrac{3}{4}, \tfrac{7}{8})$, at $\tfrac{3}{4} + (1 - 2^{-1}) \cdot \tfrac{1}{8} = \tfrac{13}{16}$.
3. Yes: $\omega + 5$ is countable, so it is in $\omega_1$. Yes: $\omega_1 + 1 = \omega_1 \cup \{\omega_1\}$.
:::

## Exercises

::: solution exr:wo-which-orders
1. Yes, a subset of $\mathbb{N}$; its type is $\omega$.
2. Yes: $-1 < -\tfrac{1}{2} < -\tfrac{1}{3} < \dots$, a copy of $\omega$.
3. Yes, of type $\omega \cdot 2$. A nonempty subset has a least even element or, if it has no even element, a least odd one.
4. Yes. Each pair has only finitely many pairs below it, so each nonempty subset has a least element: take one element and look at the finitely many below it. Its type is $\omega$.
5. Yes. This is $\mathbb{N}$ listed in a new way, of type $\omega$: each element has finitely many before it.
6. No. The set $\{\mathrm{b}, \mathrm{ab}, \mathrm{aab}, \dots\}$ has no least element, since $\mathrm{a}^{k+1}\mathrm{b}$ comes before $\mathrm{a}^k\mathrm{b}$.
:::

::: solution exr:wo-finite-types
1. The types are $3$, $4$ (the order is $\varnothing, \{1\}, \{2\}, \{1, 2\}$) and $0$.
2. Map $n \mapsto n - 1$ for $n \ge 1$, and $0 \mapsto \omega$. This is a bijection onto $\omega \cup \{\omega\}$, and it is increasing: it keeps the order of the positive numbers, and it sends $0$, the greatest element, to the greatest element $\omega$.
3. The order of part 2 has a greatest element and the usual order has none.
:::

::: solution exr:wo-successor-limit
1. Successor of $4$.
2. Limit.
3. Successor of $\omega$.
4. Limit.
5. Successor of $\omega \cdot 2$.
6. Limit.
7. $\sup \{2, 4, 6\} = 6$, the successor of $5$. $\sup \{2n : n \in \omega\} = \omega$, a limit.
:::

::: solution exr:wo-segments-small
1. The initial segments are $\varnothing$, each $n = \{0, \dots, n - 1\}$, $\omega$ and $\omega + 1$. All but $\omega + 1$ are proper. By @prop:wo-segments-are-wa each proper one is a segment below a point: $n = (\omega + 1)_n$ and $\omega = (\omega + 1)_\omega$.
2. If $(i, m) < (0, n)$, then $i = 0$, so the set is closed downward. It is the segment below $(1, 0)$.
3. If $y$ is in the union and $x < y$, then $y$ is in one of the segments, so $x$ is too. If $y$ is in the intersection and $x < y$, then $x$ is in each of the segments.
:::

::: solution exr:wo-increasing
If $f(x) < x$, then $f(f(x)) < f(x)$, as $f$ is increasing, and by induction $f^{n+1}(x) < f^n(x)$ for each $n$. So $x > f(x) > f(f(x)) > \dots$ is an infinite descending sequence, which part 4 of @prop:wo-basic-facts forbids. On the rationals in $[0, 1]$ the map $f(x) = x / 2$ is increasing and $f(\tfrac{1}{2}) = \tfrac{1}{4} < \tfrac{1}{2}$.
:::

::: solution exr:wo-iso-unique
Let $a$ be the least element with $f(a) \ne g(a)$, and say $f(a) < g(a)$. Suppose $f(a) = g(c)$. If $c < a$, then $g(c) = f(c)$, so $f(c) = f(a)$ and $c = a$, which is false. If $c = a$, then $f(a) = g(a)$, which is false. If $c > a$, then $g(c) > g(a) > f(a)$, which is false. So $f(a)$ is not in the image of $g$, but $g$ is onto $B$. So $f = g$.
:::

::: solution exr:wo-lex-not-iso
1. In $\omega \times 2$ the order is $(0, 0) < (0, 1) < (1, 0) < (1, 1) < \dots$, and $(n, i) \mapsto 2n + i$ is an isomorphism onto $\omega$.
2. In $2 \times \omega$ the element $(1, 0)$ has infinitely many elements below it. In $\omega$ each element has finitely many below it, and an isomorphism maps the set below $x$ onto the set below its image. So the orders are not isomorphic. The type of $2 \times \omega$ is $\omega \cdot 2$.
3. The first is one row of type $\omega$; the second is two such rows, one after the other, as the third row of @fig:wo-opening.
:::

::: solution exr:wo-transitive-ordinals
1. $\{0, 1, 2, \omega\}$ is not transitive, as $3 \in \omega$. The set $\omega \cup \{\omega, \omega + 1\}$ is transitive, since $\omega + 1 = \omega \cup \{\omega\}$ is a subset of it, and so it is an ordinal, namely $\omega + 2$. The third set is not transitive: $3 \in 4$ and $3$ is missing.
2. Both are sets of ordinals. If $y \in x \in \alpha \cap \beta$, then $y \in \alpha$ and $y \in \beta$. If $y \in x \in \alpha \cup \beta$, then $y$ is in $\alpha$ or in $\beta$. So both sets are transitive, and both are ordinals by @prop:wo-sup.
3. The set $\{0, 1, \{1\}\}$ is transitive, and $0$ and $\{1\}$ are not comparable by $\in$.
:::

::: solution exr:wo-descending
Suppose $S \subseteq L$ is nonempty with no least element. Then each $x \in S$ has some $y \in S$ with $y < x$: by comparability, an element with nothing of $S$ below it would be least. Take $g$ as in the principle, and $x_0 \in S$, and put $x_{n+1} = g(x_n)$, by recursion on $n$. Then $x_0 > x_1 > x_2 > \dots$, which is excluded. So $L$ is a well-order.
:::

::: solution exr:wo-compute-type
1. The values $3x \bmod 5$ for $x = 0, \dots, 4$ are $0, 3, 1, 4, 2$. The list is $0, 2, 4, 1, 3$, and the segments below these elements have types $0, 1, 2, 3, 4$.
2. Now $4 \mathrel{R} 0$ and $0 \mathrel{R} 4$. In round 1 no element is least: $0$ fails because $4 \mathrel{R} 0$, and each other element fails because it is not related to $0$, except $4$, which is not related to $2$.
3. The lists are $0, 2, 4, 1, 3$ and $2, 0, 1$. The matching is $0 \mapsto 2$, $2 \mapsto 0$, $4 \mapsto 1$, and the second order runs out first. So the case is $+1$: the second order is isomorphic to the segment $\{0, 2, 4\}$ of the first, the segment below $1$.
:::

::: solution exr:wo-comparison
1. The set $\gamma = \alpha \cap \beta$ is an ordinal by @exr:wo-transitive-ordinals. Suppose $\gamma \ne \alpha$, and let $\delta$ be the least element of $\alpha \setminus \gamma$. If $\varepsilon \in \delta$, then $\varepsilon \in \alpha$, and $\varepsilon \in \gamma$ by the choice of $\delta$. If $\varepsilon \in \gamma$, then $\varepsilon$ and $\delta$ are elements of $\alpha$, so they are comparable; $\varepsilon = \delta$ and $\delta \in \varepsilon$ would put $\delta$ in $\gamma$, as $\gamma$ is transitive. So $\varepsilon \in \delta$. Hence $\gamma = \delta \in \alpha$. In the same way $\gamma \ne \beta$ gives $\gamma \in \beta$. If both held, then $\gamma \in \alpha \cap \beta = \gamma$, which is false. So $\gamma = \alpha$, that is $\alpha \subseteq \beta$, or $\gamma = \beta$. With the second part of the proof of @prop:wo-ordinal-trichotomy, this gives trichotomy.
2. @prop:wo-ordinal-elements uses only the definitions. @prop:wo-sup and @thm:wo-ordinal-type use the comparability of ordinals, which is @prop:wo-ordinal-trichotomy, and the facts of @sec:wo-segments.
3. Let $A \cong \alpha$ and $B \cong \beta$ by @thm:wo-ordinal-type. If $\alpha = \beta$, then $A \cong B$. If $\alpha \in \beta$, then $\alpha = \beta_\alpha$, and the isomorphism of $\beta$ onto $B$ maps it onto a segment $B_b$, so $A \cong B_b$. The case $\beta \in \alpha$ is the same.
:::

::: solution exr:wo-embed-in-q
Build finite increasing bijections $f_0 \subseteq f_1 \subseteq \dots$ between finite subsets of $A$ and $B$, with $f_0 = \varnothing$. At step $2k + 1$, let $a$ be the first element of the list of $A$ that is not in the domain of $f_{2k}$. The elements of the domain below $a$ go to a finite set $L \subseteq B$, and those above $a$ go to a finite set $U$, with $L$ below $U$. As $B$ is dense with no end points, there is $b \in B$ above $L$ and below $U$; take the first such $b$ in the list of $B$, and add $(a, b)$. Step $2k + 2$ does the same from $B$ to $A$. The union of the $f_n$ is increasing, it is defined on all of $A$ by the odd steps, and it is onto $B$ by the even steps. The orders $\mathbb{Q}$ and $\mathbb{Q} \cap (0, 1)$ are both countable, dense and with no end points, so they are isomorphic.
:::

::: solution exr:wo-bounded
1. The ordinal $\sup S + 1$ is not in $S$, so the set $(\sup S + 2) \setminus S$ is nonempty. Its least element $\mu$ is not in $S$. An ordinal $\gamma < \mu$ is in $\sup S + 2$, and so it is in $S$. So $\mu$ is the least ordinal not in $S$.
2. The set is transitive: if $\beta \in \alpha \in S$, then $\beta < \alpha$, so $\beta \in S$. It is an ordinal by @prop:wo-sup.
3. Let $\gamma$ be the type of $\alpha + 1$ followed by a copy of $\mathbb{N}$. The order has no greatest element, so $\gamma$ is a limit by @prop:wo-three-kinds. The order $\alpha + 1$ is a proper initial segment, so $\alpha + 1 < \gamma$ by @thm:wo-comparison. If the limits formed a set $L$, then the limit above $\sup L$ would be in $L$ and above $\sup L$.
4. If the successors formed a set, it would contain $\alpha + 1 > \alpha$ for each $\alpha$, so it would have no upper bound, against @prop:wo-bounded.
:::

::: solution exr:wo-real-countable
Fix a list $r_0, r_1, \dots$ of $\mathbb{Q}$, and let $q_x$ be the first rational of the list between $x$ and $x'$. If $x < y$ in $W$, then $x' \le y$, so $q_x < x' \le y < q_y$. So $x \mapsto q_x$ is injective on $W$ minus its greatest element, if any, and $W$ is countable. The ordinal $\omega_1$ is not countable, so it is not the type of a subset of $\mathbb{R}$.
:::

::: solution exr:wo-order-preserving-type
If $\operatorname{type}(A) > \operatorname{type}(B)$, then by @thm:wo-comparison there is an isomorphism $h : B \to A_a$ for some $a \in A$. Then $h \circ f : A \to A$ is increasing with values in $A_a$, against @prop:wo-no-segment-iso. For a subset $X$ of $\alpha$, the inclusion map is increasing, so $\operatorname{type}(X) \le \alpha$.
:::

::: solution exr:wo-burali-forti-paper
An outline. Burali-Forti worked with what he called perfectly ordered classes, a notion that he took to be Cantor's well-ordered sets and that is in fact different [@moore1981]. He argued that the order types of these classes are not all comparable, so that the analogue of @prop:wo-ordinal-trichotomy fails. His aim was a theorem about types, not a paradox. Later readers applied his argument to Cantor's well-orders, where comparability holds, and then it gives a contradiction in naive set theory. Moore and Garciadiego trace this change of meaning. In ZFC the argument proves @thm:wo-burali-forti: the ordinals do not form a set.
:::

::: solution exr:wo-von-neumann-paper
An outline. Von Neumann's ordinals are well-ordered sets in which each element is the set of the elements before it [@vonneumann1923]. This is part 1 of @prop:wo-ordinal-elements, and with it each ordinal is the set of the smaller ordinals. The theorem that each well-ordered set is isomorphic to an ordinal is @thm:wo-ordinal-type. Its proof must collect the ordinals of the segments $W_a$ into one set, and there is no set given in advance that contains them all. So separation does not suffice, and a form of replacement is needed, as @sec:wo-order-types explains.
:::
