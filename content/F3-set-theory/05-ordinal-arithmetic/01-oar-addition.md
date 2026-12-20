---
title: Addition
---

For natural numbers, $m + n$ is the result of counting $n$ more steps after $m$. The same idea works for ordinals, if a limit step takes the supremum of the steps before it. This section gives the definition by recursion, shows that a sum is the order type of one well-order placed after another, and proves the laws of addition.

## The definition

Fix an ordinal $\alpha$. The successor $\beta + 1 = \beta \cup \{\beta\}$ of Chapter 3 is the first step of counting. To add $\beta$ to $\alpha$, take $\beta$ steps after $\alpha$.

::: definition def:oar-addition (Ordinal addition)
For ordinals $\alpha$ and $\beta$, the sum $\alpha + \beta$ is defined by recursion on $\beta$:

1. $\alpha + 0 = \alpha$;
2. $\alpha + (\beta + 1) = (\alpha + \beta) + 1$;
3. $\alpha + \lambda = \sup \{\alpha + \beta : \beta < \lambda\}$ for a limit ordinal $\lambda$.

This operation is **ordinal addition**.
:::

::: lean def:oar-addition
:::

The three cases are the cases of @prop:wo-three-kinds, and the recursion theorem of Chapter 4, @thm:tfr-recursion, gives a unique class function $\beta \mapsto \alpha + \beta$ for each $\alpha$. In case 3 the set $\{\alpha + \beta : \beta < \lambda\}$ exists by replacement, and its supremum is its union, by @prop:wo-sup. Case 2 with $\beta = 0$ gives $\alpha + 1 = \alpha \cup \{\alpha\}$, so the new notation agrees with the old one.

For natural numbers, cases 1 and 2 are the recursion of F1, Chapter 11, so $m + n$ is the usual sum. Case 3 is new. It gives

$$
1 + \omega = \sup \{1 + n : n < \omega\} = \sup \{1, 2, 3, \dots\} = \omega.
$$

But $\omega + 1$ is the successor of $\omega$, and it is larger than $\omega$. So $1 + \omega \ne \omega + 1$, and addition is not commutative.

## Sums as order types

The recursion is good for proofs by induction, but it hides what a sum looks like. The order type gives a picture.

::: definition def:oar-ordered-sum (Ordered sum)
Let $(A, <_A)$ and $(B, <_B)$ be linear orders. Their *ordered sum* $A \oplus B$ is the set $(\{0\} \times A) \cup (\{1\} \times B)$, ordered so that each element of the first part comes before each element of the second part, and each part keeps its own order.
:::

::: lean def:oar-ordered-sum
:::

You can think of $A \oplus B$ as a copy of $A$ followed by a copy of $B$. The labels 0 and 1 make the two copies disjoint, also when $A$ and $B$ share elements. If $A$ and $B$ are well-orders, then so is $A \oplus B$. A nonempty subset meets the first part or not, and its least element is the least element of its part in $A$, or else in $B$.

Two lemmas about types come first. Both use the facts of @sec:wo-segments.

::: lemma lem:oar-embed (Embeddings do not lower the type)
Let $A$ and $B$ be well-orders, and let $f : A \to B$ be increasing. Then $\operatorname{type}(A) \le \operatorname{type}(B)$.
:::

::: proof
If not, then $\operatorname{type}(B) < \operatorname{type}(A)$, and by @thm:wo-comparison there is an isomorphism $g$ of $B$ onto a segment $A_a$. The map $g \circ f : A \to A$ is increasing, so $g(f(a)) \ge a$ by @lem:wo-increasing. But $g(f(a)) \in A_a$, so $g(f(a)) < a$. This is a contradiction.
:::

::: lean lem:oar-embed
:::

::: lemma lem:oar-union (Unions of segments)
Let $W$ be a well-order, and let $S$ be a nonempty set of initial segments of $W$ whose union is $W$. Then $\operatorname{type}(W) = \sup \{\operatorname{type}(I) : I \in S\}$.
:::

::: proof
Let $\gamma$ be the supremum. Each $I \in S$ is a subset of $W$, so $\operatorname{type}(I) \le \operatorname{type}(W)$ by @lem:oar-embed, and $\gamma \le \operatorname{type}(W)$. For the other way, let $f_I$ be the isomorphism of $I$ onto its type. If $I \subseteq J$, then $f_J$ restricted to $I$ is an isomorphism of $I$ onto an initial segment of $\operatorname{type}(J)$, which is an ordinal by @prop:wo-ordinal-elements. So it equals $f_I$, by @prop:wo-iso-unique. The maps $f_I$ thus agree where two of them are defined, and their union is an increasing map $f$ of $W$ into $\gamma$. By @lem:oar-embed, $\operatorname{type}(W) \le \gamma$.
:::

::: lean lem:oar-union
:::

::: proposition prop:oar-add-type (Sum as an order type)
For well-orders $A$ and $B$,

$$
\operatorname{type}(A \oplus B) = \operatorname{type}(A) + \operatorname{type}(B).
$$ {#eq:oar-add-type}
:::

::: proof
The type of a well-order does not change under isomorphism, and $A \oplus B$ changes only up to isomorphism if $A$ and $B$ do. So it is enough to prove that $\operatorname{type}(\alpha \oplus \beta) = \alpha + \beta$ for ordinals $\alpha$ and $\beta$. We use induction on $\beta$, @thm:tfr-induction.

1. For $\beta = 0$, the order $\alpha \oplus 0$ is a copy of $\alpha$, of type $\alpha = \alpha + 0$.
2. The order $\alpha \oplus (\beta + 1)$ is $\alpha \oplus \beta$ with one more point, $(1, \beta)$, after all of it. If $\alpha \oplus \beta$ has type $\alpha + \beta$, then the new order has type $(\alpha + \beta) + 1$, which is $\alpha + (\beta + 1)$.
3. Let $\lambda$ be a limit. For each $\beta < \lambda$, the set $\alpha \oplus \beta$ is an initial segment of $\alpha \oplus \lambda$, and the union of these segments is $\alpha \oplus \lambda$, since each element of $\lambda$ lies in some $\beta < \lambda$. By @lem:oar-union and the hypothesis, $\operatorname{type}(\alpha \oplus \lambda) = \sup \{\alpha + \beta : \beta < \lambda\} = \alpha + \lambda$.
:::

::: lean prop:oar-add-type
:::

Now $1 + \omega = \omega$ has a picture. The order $1 \oplus \omega$ is one point followed by a copy of $\omega$. That is again a row of points with a first point and no last point, in which each point has a next one, and it is a copy of $\omega$. The order $\omega \oplus 1$ is a copy of $\omega$ with one point after all of it. That point has infinitely many points below it, so the order is not a copy of $\omega$. @fig:oar-one-plus-omega shows both.

::: figure fig:oar-one-plus-omega {fig=f3-oar-one-plus-omega width=0.9}
The sums $1 + \omega$ and $\omega + 1$. On the first row, the new point (filled) stands before a copy of $\omega$, and the whole row is again a copy of $\omega$. On the second row, the new point stands after all of $\omega$, at a place that no natural number reaches.
:::

::: example ex:oar-sums (Small sums)
1. For natural numbers $n$, the sum $n + \omega$ is $\omega$, by the same picture: $n$ points before a copy of $\omega$ give a copy of $\omega$.
2. The ordinal $\omega + \omega$ is the type of two copies of $\omega$, one after the other. This is the order $\{0, 1\} \times \mathbb{N}$ of part 3 of @ex:wo-order-types, whose type Chapter 3 named $\omega \cdot 2$. @sec:oar-multiplication shows that $\omega \cdot 2 = \omega + \omega$ is a true equation.
3. The sum $(\omega + 1) + \omega$ is a copy of $\omega$, one point, and a second copy of $\omega$. The single point and the second copy together form $1 + \omega = \omega$, so the sum is $\omega + \omega$. This also follows from associativity, proved next: $(\omega + 1) + \omega = \omega + (1 + \omega) = \omega + \omega$.
:::

## The laws of addition

::: proposition prop:oar-add-laws (Laws of addition)
For all ordinals $\alpha$, $\beta$ and $\gamma$:

1. $0 + \alpha = \alpha$;
2. $(\alpha + \beta) + \gamma = \alpha + (\beta + \gamma)$;
3. if $\beta < \gamma$, then $\alpha + \beta < \alpha + \gamma$;
4. if $\alpha + \beta = \alpha + \gamma$, then $\beta = \gamma$ (left cancellation);
5. if $\beta \le \gamma$, then $\beta + \alpha \le \gamma + \alpha$;
6. $\alpha \le \alpha + \beta$ and $\beta \le \alpha + \beta$;
7. for a nonempty set $S$ of ordinals, $\alpha + \sup S = \sup \{\alpha + \beta : \beta \in S\}$.
:::

::: proof
We use @prop:oar-add-type throughout.

1. The order $0 \oplus \alpha$ is a copy of $\alpha$.
2. Both sides are the type of a copy of $\alpha$, then a copy of $\beta$, then a copy of $\gamma$. The map that matches the three copies, each with itself, is an isomorphism of $(\alpha \oplus \beta) \oplus \gamma$ onto $\alpha \oplus (\beta \oplus \gamma)$.
3. If $\beta < \gamma$, then $\beta = \gamma_\beta$ is a proper segment of $\gamma$, so $\alpha \oplus \beta$ is the proper segment of $\alpha \oplus \gamma$ below $(1, \beta)$. By @prop:wo-no-segment-iso, a well-order is not isomorphic to one of its proper segments, so the two types differ, and the smaller order has the smaller type by @lem:oar-embed.
4. If $\beta \ne \gamma$, then one is smaller, and part 3 gives $\alpha + \beta \ne \alpha + \gamma$.
5. The map that is the inclusion $\beta \subseteq \gamma$ on the first copy and the identity on the second copy is an increasing map of $\beta \oplus \alpha$ into $\gamma \oplus \alpha$. Apply @lem:oar-embed.
6. The first copy is a segment of $\alpha \oplus \beta$, and the second copy is a subset. Apply @lem:oar-embed to each.
7. If $S$ has a greatest element $\delta$, both sides are $\alpha + \delta$, by part 3. If not, then $\lambda = \sup S$ is a limit ordinal and not in $S$, and each $\beta < \lambda$ is below some element of $S$. By part 3 the sets $\{\alpha + \beta : \beta < \lambda\}$ and $\{\alpha + \beta : \beta \in S\}$ have the same upper bounds, so they have the same supremum, which is $\alpha + \lambda$ by the definition.
:::

::: lean prop:oar-add-laws
:::

Part 3 says that $\beta \mapsto \alpha + \beta$ is strictly increasing, and part 7 says that it is continuous. In the words of Chapter 4, it is a normal function (@def:tfr-normal). Part 5 is weaker than part 3. It cannot be strict: $0 < 1$, but $0 + \omega = 1 + \omega$. So there is no right cancellation either.

::: check chk:oar-addition
1. Compute $2 + \omega$, $\omega + 2$ and $(\omega + 2) + \omega$.
2. Find ordinals $\alpha \ne \beta$ with $\alpha + \omega = \beta + \omega$, both different from natural numbers.
3. Draw the order $\omega \oplus \omega$ as points in $[0, 1]$, as in @fig:oar-one-plus-omega. Which point has no point immediately below it, other than the first?
:::
