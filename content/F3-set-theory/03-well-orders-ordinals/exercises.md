---
title: Exercises
---

::: exercise exr:wo-which-orders {level=1}
Which of these are well-orders? For each one that is not, give a nonempty subset with no least element.

1. The set $\{n^2 : n \in \mathbb{N}\}$ with the usual order.
2. The set $\{-\tfrac{1}{n} : n \ge 1\}$ with the usual order of $\mathbb{Q}$.
3. The set $\mathbb{N}$, ordered so that the even numbers come first, in the usual order, and then the odd numbers, in the usual order.
4. The set $\mathbb{N} \times \mathbb{N}$ with $(m, n) < (m', n')$ when $m + n < m' + n'$, or $m + n = m' + n'$ and $m < m'$.
5. The set $\mathbb{Z}$, ordered as $0, -1, 1, -2, 2, -3, 3, \dots$
6. The set of finite strings of the letters a and b in dictionary order, where a string comes before each longer string that starts with it.
:::

::: exercise exr:wo-finite-types {level=1}
1. Give the order type of each finite well-order: $\{3, 7, 11\}$ with the usual order; the set of the subsets of $\{1, 2\}$ ordered by size and then in dictionary order; the empty order.
2. Show that $\mathbb{N}$ with the order $1 < 2 < 3 < \dots < 0$ has type $\omega + 1$. Give the isomorphism with $\omega + 1 = \omega \cup \{\omega\}$.
3. Show that the order of part 2 is not isomorphic to $\mathbb{N}$ with the usual order, though the two sets are the same.
:::

::: exercise exr:wo-successor-limit {level=1}
For each ordinal, say whether it is $0$, a successor or a limit. For each successor $\beta + 1$, give $\beta$.

1. $5$
2. $\omega$
3. $\omega + 1$
4. $\omega \cdot 2$, the type of $\{0, 1\} \times \mathbb{N}$
5. the type of $\{0, 1\} \times \mathbb{N}$ with one more point after all of it
6. $\omega^2$, the type of $\mathbb{N} \times \mathbb{N}$ in lexicographic order
7. $\sup \{2, 4, 6\}$ and $\sup \{2n : n \in \omega\}$
:::

::: exercise exr:wo-segments-small {level=1}
1. List the initial segments of $\omega + 1$. Which of them are proper, and which are of the form $(\omega + 1)_a$?
2. In $\{0, 1\} \times \mathbb{N}$, show that the set $\{0\} \times \mathbb{N}$ is an initial segment, and write it as a segment below a point.
3. Show that a union of initial segments of a linear order is an initial segment, and so is an intersection.
:::

::: exercise exr:wo-increasing {level=2}
Prove @lem:wo-increasing in a second way. Suppose $f : W \to W$ is increasing and $f(x) < x$ for some $x$. Show that $x > f(x) > f(f(x)) > \dots$, and get a contradiction from part 4 of @prop:wo-basic-facts. Then show by an example that the lemma fails for the rationals in $[0, 1]$, an order with a least element.
:::

::: exercise exr:wo-iso-unique {level=2}
Prove @prop:wo-iso-unique with no use of @lem:wo-increasing. Let $f, g : A \to B$ be isomorphisms, and suppose they differ. Let $a$ be the least element of $A$ with $f(a) \ne g(a)$, and say $f(a) < g(a)$. Show that $f(a)$ is not in the image of $g$, and conclude.
:::

::: exercise exr:wo-lex-not-iso {level=2}
Let $2 = \{0, 1\}$ with $0 < 1$. Consider the lexicographic orders on $\omega \times 2$ and $2 \times \omega$.

1. Show that $\omega \times 2$ is isomorphic to $\omega$, and give the isomorphism.
2. Show that $2 \times \omega$ is not isomorphic to $\omega$.
3. Draw both orders as rows of points, as in @fig:wo-opening.
:::

::: exercise exr:wo-transitive-ordinals {level=2}
1. Which of these sets are transitive sets of ordinals, and so ordinals by @prop:wo-sup: $\{0, 1, 2, \omega\}$, $\omega \cup \{\omega, \omega + 1\}$, $\{\alpha \in \omega + 1 : \alpha \ne 3\}$?
2. Show that $\alpha \cap \beta$ is an ordinal for ordinals $\alpha$ and $\beta$, and that $\alpha \cup \beta$ is one too.
3. Give a transitive set that is not an ordinal.
:::

::: exercise exr:wo-descending {level=2}
Let $(L, <)$ be a linear order with no infinite descending sequence $x_0 > x_1 > x_2 > \dots$ Show that $L$ is a well-order. Use this form of choice: if $S \subseteq L$ is nonempty and each element of $S$ has an element of $S$ below it, then there is a function $g : S \to S$ with $g(x) < x$ for each $x \in S$. Chapter 7 states this principle, dependent choice, and shows how it follows from the axiom of choice.
:::

::: exercise exr:wo-compute-type {level=2 compute=true}
Use the package `examples/F3/wellorder` or your own program.

1. Run @alg:wo-check on the relation on $\{0, 1, 2, 3, 4\}$ in which $x \mathrel{R} y$ when $(3x \bmod 5) < (3y \bmod 5)$. Give the list it returns and the order type of each segment.
2. Make the relation of part 1 fail by adding the pair $(4, 0)$. Which round of the algorithm finds no least element?
3. Compare, with @alg:wo-compare, the order of part 1 with the order $2 < 0 < 1$ on $\{0, 1, 2\}$. Which case holds, and what is the matching?
:::

::: exercise exr:wo-comparison {level=3}
This exercise gives a second proof of @thm:wo-comparison, by way of the ordinals.

1. Prove @prop:wo-ordinal-trichotomy directly. Show that $\gamma = \alpha \cap \beta$ is an ordinal. If $\gamma \ne \alpha$, show that $\gamma$ is the least element of $\alpha \setminus \gamma$, so $\gamma \in \alpha$. Conclude that $\gamma = \alpha$ or $\gamma = \beta$, for else $\gamma \in \alpha \cap \beta = \gamma$.
2. Check that the proofs of @prop:wo-ordinal-elements, @prop:wo-sup and @thm:wo-ordinal-type use @thm:wo-comparison only through @prop:wo-ordinal-trichotomy.
3. Deduce @thm:wo-comparison from @thm:wo-ordinal-type and part 1.
:::

::: exercise exr:wo-embed-in-q {level=3}
A linear order is *dense* if between two elements there is a third, and it has *no end points* if it has no least and no greatest element. Let $A$ and $B$ be nonempty countable dense linear orders with no end points. Prove that $A \cong B$. List $A$ as $a_0, a_1, \dots$ and $B$ as $b_0, b_1, \dots$, and build an isomorphism in steps, as in the proof of @thm:wo-countable-in-q. At even steps give the first $a_i$ not yet matched a partner in $B$; at odd steps give the first $b_j$ not yet matched a partner in $A$. Conclude that $\mathbb{Q} \cong \mathbb{Q} \cap (0, 1)$.
:::

::: exercise exr:wo-bounded {level=3}
1. Let $S$ be a set of ordinals. Show that there is a least ordinal that is not in $S$.
2. Show that a set $S$ of ordinals that is closed downward, in the sense that $\beta < \alpha \in S$ gives $\beta \in S$, is an ordinal.
3. Show that the class of all limit ordinals is not a set. Hint: for each ordinal $\alpha$, the order $\alpha + 1$ followed by a copy of $\mathbb{N}$ has an order type by @thm:wo-ordinal-type. Show that this type is a limit ordinal above $\alpha$.
4. Show that the class of all successor ordinals is not a set.
:::

::: exercise exr:wo-real-countable {level=3}
Let $W \subseteq \mathbb{R}$ be well-ordered by the usual order of $\mathbb{R}$. For each $x \in W$ that is not the greatest element, let $x'$ be its immediate successor in $W$ (@prop:wo-basic-facts). Pick a rational $q_x$ with $x < q_x < x'$, by a rule that makes no choice. Show that $x \mapsto q_x$ is injective, and conclude that $W$ is countable. Deduce that $\omega_1$ is not the type of any subset of $\mathbb{R}$.
:::

::: exercise exr:wo-order-preserving-type {level=3}
Let $A$ and $B$ be well-ordered, and let $f : A \to B$ be increasing, though not necessarily onto an initial segment. Show that $\operatorname{type}(A) \le \operatorname{type}(B)$. Hint: if not, then $B \cong A_a$ for some $a$, and you get an increasing map of $A$ into $A_a$. Conclude that each subset of an ordinal $\alpha$ has order type at most $\alpha$.
:::

::: exercise exr:wo-burali-forti-paper {level=4 source=buraliforti1897}
Read Burali-Forti's paper of 1897 in the English translation of van Heijenoort's source book [@vanheijenoort1967], with its introduction. What order did Burali-Forti call a perfectly ordered class, and how does it differ from Cantor's well-order? What did he conclude from his argument? Compare his conclusion with @thm:wo-burali-forti, and use the paper of Moore and Garciadiego [@moore1981] to say how the argument became known as a paradox.
:::

::: exercise exr:wo-von-neumann-paper {level=4 source=vonneumann1923}
Read von Neumann's paper of 1923 on the transfinite numbers, in German or in the English translation of van Heijenoort's source book [@vanheijenoort1967]. State his definition of an ordinal, and compare it with @def:wo-ordinal and with part 1 of @prop:wo-ordinal-elements. Which theorem of this chapter says that each well-ordered set has an ordinal, and why does its proof need the axiom of replacement?
:::
