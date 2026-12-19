---
title: Initial ordinals and cardinals
---

F1, Chapter 10 compares the sizes of sets without naming the sizes. Two sets are equinumerous when a bijection joins them (@def:equinumerous), and $A \preceq B$ when $A$ injects into $B$ (@def:card-at-most). This section picks one set in each class of equinumerous well-orderable sets, an ordinal, and calls it the cardinal of the class.

## What F1 proved

Three facts of F1 carry over to ZF without change, as their proofs build the maps from given maps.

1. Equinumerosity is reflexive, symmetric and transitive.
2. If $A \preceq B$ and $B \preceq A$, then $A$ and $B$ are equinumerous. This is the Schröder-Bernstein theorem, @thm:schroeder-bernstein.
3. No set is equinumerous to its power set, and $A \preceq \mathcal{P}(A)$. So $A \prec \mathcal{P}(A)$. This is Cantor's theorem, @thm:cantor-power-set.

The relation $A \approx B$ is not a relation on a set, as each class of equinumerous nonempty sets is a proper class. To give a size a name, we want one set in each class. The ordinals of Chapter 3 give it for each set that has a well-order.

## Initial ordinals

Each infinite ordinal is equinumerous to many larger ordinals. The map that sends $\omega$ to $0$ and each $n < \omega$ to $n + 1$ is a bijection from $\omega + 1$ to $\omega$. In the same way, $\omega \cdot 2$ and $\omega^2$ are countable. The ordinals that are not equinumerous to a smaller one are the ones we want.

::: definition def:crd-initial-ordinal (Initial ordinal)
An ordinal $\kappa$ is an **initial ordinal** when no ordinal $\alpha < \kappa$ is equinumerous to $\kappa$.
:::

::: lean def:crd-initial-ordinal
:::

Each natural number $n$ is an initial ordinal, since a finite set is not equinumerous to a proper subset of itself, by the pigeonhole principle of F1. The ordinal $\omega$ is an initial ordinal, since each $n < \omega$ is finite and $\omega$ is not. The ordinal $\omega + 1$ is not, by the bijection above.

::: proposition prop:crd-initial-limit (Infinite initial ordinals are limits)
Each infinite initial ordinal is a limit ordinal.
:::

::: proof
Let $\alpha$ be an infinite ordinal. Then $\omega \subseteq \alpha$. The map $f$ on $\alpha + 1$ with $f(\alpha) = 0$, $f(n) = n + 1$ for $n < \omega$, and $f(\beta) = \beta$ for $\omega \le \beta < \alpha$ is a bijection from $\alpha + 1$ to $\alpha$. So the successor $\alpha + 1$ is equinumerous to the smaller ordinal $\alpha$, and it is not initial. An infinite ordinal is not $0$, so by @prop:wo-three-kinds an infinite initial ordinal is a limit.
:::

::: lean prop:crd-initial-limit
:::

The converse fails: $\omega \cdot 2$ is a limit ordinal, and it is countable.

## The cardinal of a set

::: proposition prop:crd-unique-initial (One initial ordinal for each size)
Let $A$ be a set that has a well-order. Then exactly one initial ordinal is equinumerous to $A$. It is the least ordinal equinumerous to $A$.
:::

::: proof
A well-order on $A$ has an order type $\alpha$, by @thm:wo-ordinal-type, and the isomorphism is a bijection from $A$ to $\alpha$. So the class of ordinals equinumerous to $A$ is not empty, and it has a least element $\kappa$, as the ordinals are well-ordered. If $\beta < \kappa$ were equinumerous to $\kappa$, it would be equinumerous to $A$, against the choice of $\kappa$. So $\kappa$ is an initial ordinal.

Let $\kappa < \kappa'$ be two initial ordinals equinumerous to $A$. Then $\kappa$ and $\kappa'$ are equinumerous, and $\kappa'$ is not initial. So there is only one.
:::

::: lean prop:crd-unique-initial
:::

::: definition def:crd-cardinal (Cardinal)
A **cardinal number**, or cardinal, is an initial ordinal. For a set $A$ with a well-order, the cardinal of $A$, written $|A|$, is the least ordinal equinumerous to $A$.
:::

::: lean def:crd-cardinal
:::

In ZF without choice, some sets may have no well-order, and then $|A|$ has no meaning in our sense. Chapter 7 proves that the axiom of choice gives each set a well-order. From @sec:crd-exponentiation on we use the axiom of choice, so that each set has a cardinal. Until then, each set that gets a cardinal is one with a well-order that we can name.

For finite sets, $|A|$ is the number of elements of F1, as $|A| = n$ exactly when $A$ is equinumerous to $n = \{0, 1, \dots, n - 1\}$. As a cardinal, $\omega$ is written $\aleph_0$, the size of each countably infinite set. In this chapter $\kappa$, $\lambda$ and $\mu$ stand for cardinals. When a cardinal is infinite, $\kappa$ and $\aleph_\alpha$ name the same set as $\omega_\alpha$, and the choice of letter says how we look at it.

::: proposition prop:crd-compare (Cardinals compare sizes)
Let $A$ and $B$ be sets with well-orders.

1. $|A| = |B|$ if and only if $A$ and $B$ are equinumerous.
2. $|A| \le |B|$ if and only if $A \preceq B$.
3. For any two such sets, $A \preceq B$ or $B \preceq A$.
:::

::: proof
1. If $A \approx B$, then $|A|$ and $|B|$ are initial ordinals equinumerous to $A$, and they are equal by @prop:crd-unique-initial. If $|A| = |B|$, then $A \approx |A| = |B| \approx B$.

2. If $|A| \le |B|$, then $|A| \subseteq |B|$, and $A \approx |A| \subseteq |B| \approx B$ gives an injection from $A$ into $B$. Let $A \preceq B$, and suppose that $|B| < |A|$. Then $|B| \subseteq |A|$, so $|B| \preceq |A|$. Also $|A| \preceq |B|$, from $A \preceq B$. By @thm:schroeder-bernstein, $|A|$ is equinumerous to the smaller ordinal $|B|$, and it is not initial. This is false, so $|A| \le |B|$.

3. Any two ordinals compare, by @thm:wo-comparison, so $|A| \le |B|$ or $|B| \le |A|$. Part 2 ends the proof.
:::

::: lean prop:crd-compare
:::

Part 3 needs well-orders. Without them, the comparison of any two sets is equivalent to the axiom of choice. Hartogs proved this in 1915, with the theorem of the next section. F1 stated it in @rem:card-axiom-of-choice.

::: pitfall
The ordinal $\omega + 1$ and the cardinal $|\omega + 1|$ are different sets. The ordinal $\omega + 1$ is $\omega \cup \{\omega\}$, while $|\omega + 1| = \omega = \aleph_0$. An ordinal is a cardinal only when it is initial, and most infinite ordinals are not.
:::

::: check chk:crd-cardinals
1. Which of these ordinals are cardinals: $7$, $\omega$, $\omega + 7$, $\omega \cdot 2$, $\omega^\omega$?
2. Give $|\omega^2 + 3|$ and $|\{0, 2, 4, 6\}|$.
3. Write a bijection from $\omega \cdot 2$ to $\omega$.
:::
