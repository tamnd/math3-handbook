---
title: Successors, limits and the Burali-Forti paradox
---

Each natural number has a next one. Each ordinal has one too, so the line of ordinals never stops. But the line also has points such as $\omega$, which no ordinal comes immediately before. This section sorts the ordinals into three kinds, and then shows that the ordinals are too many to form a set.

## Successors

::: definition def:wo-successor (Successor ordinal)
The *successor* of an ordinal $\alpha$ is $\alpha + 1 = \alpha \cup \{\alpha\}$. An ordinal $\beta$ is a **successor ordinal** if $\beta = \alpha + 1$ for some ordinal $\alpha$.
:::

::: lean def:wo-successor
:::

::: proposition prop:wo-successor-least (The successor is the next ordinal)
For each ordinal $\alpha$, the set $\alpha + 1$ is an ordinal, $\alpha < \alpha + 1$, and there is no ordinal $\beta$ with $\alpha < \beta < \alpha + 1$.
:::

::: proof
The set $\alpha \cup \{\alpha\}$ is a set of ordinals. It is transitive: an element of $\alpha$ has its elements in $\alpha$, and the elements of $\alpha$ are in $\alpha \cup \{\alpha\}$. So it is an ordinal by @prop:wo-sup. It contains $\alpha$, so $\alpha < \alpha + 1$. If $\beta \in \alpha + 1$, then $\beta \in \alpha$ or $\beta = \alpha$, that is, $\beta \le \alpha$. So no $\beta$ lies strictly between them.
:::

::: lean prop:wo-successor-least
:::

For a natural number $n$ the successor $n \cup \{n\}$ is $n + 1$, as in Chapter 2. The successor of $\omega$ is $\omega + 1$, the ordinal of @ex:wo-order-types. The map $\alpha \mapsto \alpha + 1$ is injective: $\alpha$ is the greatest element of $\alpha + 1$, so it can be read back from $\alpha + 1$.

## Limits

::: definition def:wo-limit (Limit ordinal)
A **limit ordinal** is an ordinal that is neither $0$ nor a successor ordinal.
:::

::: lean def:wo-limit
:::

::: proposition prop:wo-three-kinds (Zero, successor or limit)
Each ordinal $\alpha$ is exactly one of: $0$, a successor ordinal, a limit ordinal. Moreover:

1. $\alpha$ is a successor ordinal exactly when $\alpha$ has a greatest element $\beta$, and then $\alpha = \beta + 1$;
2. $\alpha$ is a limit ordinal exactly when $\alpha \ne 0$ and $\alpha = \sup \alpha$, that is, for each $\beta < \alpha$ also $\beta + 1 < \alpha$.
:::

::: proof
The three kinds do not overlap: $0$ is not a successor, as $\alpha + 1$ contains $\alpha$, and the limits are defined as the rest.

1. The greatest element of $\beta + 1$ is $\beta$. Conversely, let $\beta$ be the greatest element of $\alpha$. Then each element of $\alpha$ is $\le \beta$, so $\alpha \subseteq \beta + 1$. Also $\beta + 1 \subseteq \alpha$, as $\beta \in \alpha$ and $\beta \subseteq \alpha$. So $\alpha = \beta + 1$.
2. Let $\alpha \ne 0$. The union $\sup \alpha = \bigcup \alpha$ is the least upper bound of the elements of $\alpha$, by @prop:wo-sup. If $\alpha$ has a greatest element $\beta$, then $\sup \alpha = \beta \ne \alpha$. If not, each $\beta < \alpha$ has some $\gamma$ with $\beta < \gamma < \alpha$, so $\beta + 1 \le \gamma < \alpha$; the elements of $\alpha$ have no upper bound below $\alpha$, and $\sup \alpha = \alpha$.
:::

::: lean prop:wo-three-kinds
:::

::: example ex:wo-limits (Limit ordinals)
1. The least limit ordinal is $\omega$. Each natural number is $0$ or a successor, and $\omega$ has no greatest element. This is the reason the axiom of infinity is needed: without it, no limit ordinal need exist.
2. The ordinal $\omega \cdot 2$ of @ex:wo-order-types is a limit, and it is the next limit after $\omega$. Between them lie the successors $\omega + 1, \omega + 2, \dots$
3. The ordinal $\omega^2$ is a limit, and so are the ordinals $\omega \cdot m$ for $m \ge 1$ below it. They are the points $(m, 0)$ of @fig:wo-lex-plane.
:::

@fig:wo-successor-limit draws the three kinds. The three cases come back in Chapter 4: an induction or a recursion over the ordinals treats $0$, successors and limits as separate cases. At a limit $\lambda$, the value is built from all the values below $\lambda$, often as a supremum.

::: figure fig:wo-successor-limit {fig=f3-wo-successor-limit width=0.95}
The ordinals up to $\omega \cdot 2 + 3$. The small points are $0$ and the successor ordinals. The rings are the limit ordinals $\omega$ and $\omega \cdot 2$: each copy of $\omega$ crowds toward a ring, and no point comes immediately before the ring.
:::

## The Burali-Forti paradox

Each set $S$ of ordinals has a supremum $\sup S$ by @prop:wo-sup, and then $\sup S + 1$ is an ordinal above each element of $S$. So no set of ordinals has all the ordinals as elements.

::: theorem thm:wo-burali-forti (Burali-Forti)
There is no set whose elements are exactly the ordinals. More strongly, no set contains all the ordinals.
:::

::: proof
Suppose $\Omega$ is a set that contains all the ordinals. By separation the set $\mathrm{On} = \{x \in \Omega : x \text{ is an ordinal}\}$ exists, and it is the set of all ordinals. It is transitive, as each element of an ordinal is an ordinal (@prop:wo-ordinal-elements). By @prop:wo-sup it is an ordinal itself. So $\mathrm{On} \in \mathrm{On}$, and no ordinal is an element of itself.
:::

::: lean thm:wo-burali-forti
:::

The argument that leads to this contradiction is the **Burali-Forti paradox**: the ordinals are well-ordered, so they have an order type, which is an ordinal. This ordinal is the greatest one, yet it has a successor. In naive set theory, where each property defines a set, the argument is a contradiction. In ZFC it is a theorem: the property "$x$ is an ordinal" does not define a set. It defines a class (@def:zfc-class), the class of all ordinals. We write it $\mathbf{Ord}$, and @fig:wo-burali-forti draws it.

::: figure fig:wo-burali-forti {fig=f3-wo-burali-forti width=0.95}
The class $\mathbf{Ord}$ of all ordinals as a line with no right end. A set $S$ of ordinals, in colour, has a supremum $\sup S$, and the ordinal $\sup S + 1$ lies above each element of $S$. The line goes on past each set.
:::

The paradox carries the name of Cesare Burali-Forti, whose paper of 1897 contains an argument of this kind. The notes at the end of the chapter tell what that paper proved and how the argument got its present form.

::: proposition prop:wo-bounded (Sets of ordinals are bounded)
A class of ordinals is a set exactly when it has an upper bound among the ordinals.
:::

::: proof
If a class $C$ of ordinals is a set, then $\sup C$ is an upper bound by @prop:wo-sup. If $C$ has an upper bound $\beta$, then each element of $C$ is in $\beta + 1$, and $C = \{x \in \beta + 1 : x \in C\}$ is a set by separation.
:::

::: lean prop:wo-bounded
:::

In @sec:wo-countable we use the proposition to show that the countable ordinals form a set. Chapter 6 builds from them the first ordinal that is not countable.

::: check chk:wo-burali-forti
1. Is $\omega + 3$ a successor or a limit? What about $\omega \cdot 2$ and $0$?
2. Give an ordinal that is above each element of $S = \{\omega + n : n \in \omega\}$. Is $\sup S$ in $S$?
3. Where does the proof of @thm:wo-burali-forti use separation?
:::
