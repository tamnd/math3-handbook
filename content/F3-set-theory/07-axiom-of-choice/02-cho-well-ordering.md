---
title: The well-ordering theorem
---

Chapter 6 defined the cardinal of a set with a well-order. Which sets have one? With choice, all of them. Zermelo proved this in 1904 [@zermelo1904]. His idea is to list the set: pick a first element, then a next element from the rest, and go on through the ordinals until nothing is left.

::: theorem thm:cho-well-ordering (The well-ordering theorem)
Assume the axiom of choice. Then each set has a well-order.
:::

We call the statement that each set has a well-order the **well-ordering theorem**.

::: proof
Let $A$ be a set, and let $f$ be a choice function for the set $\mathcal{P}(A) \setminus \{\emptyset\}$. The set $A$ is not an element of itself, so we can use it as a mark for the end of the list. By transfinite recursion (@thm:tfr-recursion), define for each ordinal $\alpha$

$$
a_\alpha = \begin{cases} f(A \setminus \{a_\beta : \beta < \alpha\}) & \text{if this set is nonempty,} \\ A & \text{otherwise.} \end{cases}
$$

Suppose that $a_\alpha \ne A$ for each $\alpha < h(A)$, the Hartogs number of @thm:crd-hartogs. Then each $a_\alpha$ with $\alpha < h(A)$ is an element of $A$ that differs from all the $a_\beta$ with $\beta < \alpha$. So $\alpha \mapsto a_\alpha$ is an injection of $h(A)$ into $A$. This contradicts @thm:crd-hartogs. So there is a least $\theta$ with $a_\theta = A$. Then $A = \{a_\beta : \beta < \theta\}$, and the map $\beta \mapsto a_\beta$ is a bijection from $\theta$ onto $A$. The order $a_\beta < a_\gamma$ if and only if $\beta < \gamma$ is a well-order on $A$, as it is a copy of the order of $\theta$.
:::

::: lean thm:cho-well-ordering
:::

@fig:cho-zermelo shows the recursion on a set of seven points. The choice function makes all the choices at once, before the recursion starts. This is the point of the proof: the recursion needs a rule for each step, and $f$ is that rule.

::: figure fig:cho-zermelo {fig=f3-cho-zermelo width=0.7}
The recursion of @thm:cho-well-ordering on a set $A$ of seven points. At step $\alpha$ the choice function $f$ picks $a_\alpha$ from the points not yet listed. The list $a_0, a_1, \dots, a_6$ is a well-order of $A$ of type $7$.
:::

The proof gives more than a well-order. The ordinal $\theta$ is equinumerous to $A$, so each set has a cardinal $|A|$ in the sense of @def:crd-cardinal. With choice, Chapter 6 applies to all sets, and not only to the sets with a given well-order.

::: corollary cor:cho-cardinal (Each set has a cardinal)
Assume the axiom of choice. Then each set $A$ is equinumerous to a unique cardinal $|A|$, and for any sets $A$ and $B$, $|A| \le |B|$ if and only if $A$ injects into $B$.
:::

::: proof
By @thm:cho-well-ordering, $A$ has a well-order, and @prop:crd-compare gives the rest.
:::

::: lean cor:cho-cardinal
:::

No one can write down a well-order of $\mathbb{R}$. The theorem says that one exists, and its proof does not say how to find one.

::: check chk:cho-well-ordering
1. Run the recursion of the proof on $A = \{1, 2, 3\}$ with the choice function $f(X) = \max X$. What is the well-order, and what is $\theta$?
2. Why does the recursion use $A$ as the mark of the end, and not $\emptyset$?
3. With the choice function $f(X) = \min X$ on the nonempty subsets of $\omega$, what is $\theta$ for $A = \omega$?
:::
