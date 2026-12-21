---
title: Where sequences fail
---

In a metric space a point lies in the closure of a set $A$ exactly when a sequence of points of $A$ converges to it. In a first countable space this is still true (@thm:sax-sequence-lemma). Two spaces of the earlier chapters show that it fails in general.

The first is the cocountable line $\mathbb{R}_c$. By @prop:tsp-cocountable-sequences a sequence converges in $\mathbb{R}_c$ only when it is constant from some point on. So a sequence of points of $[0, 1]$ can converge only to a point of $[0, 1]$. But the closure of $[0, 1]$ is $\mathbb{R}$, since each nonempty open set has a countable complement and so meets $[0, 1]$. In @ex:tmap-cocountable the same fact gave a map that keeps the limits of all sequences and is not continuous.

The second space is $[0, \omega_1]$, the ordinals up to and including the first uncountable ordinal, with the order topology (@def:tsp-order-topology). Its points below $\omega_1$ form the space $[0, \omega_1)$ of @ex:tsp-omega-one.

::: proposition prop:fil-omega-one (The point $\omega_1$)
In $[0, \omega_1]$ the point $\omega_1$ lies in the closure of $[0, \omega_1)$, and no sequence of points of $[0, \omega_1)$ converges to $\omega_1$.
:::

::: proof
An open set that contains $\omega_1$ contains an interval $(\alpha, \omega_1]$ with $\alpha < \omega_1$. This interval holds the countable ordinal $\alpha + 1$. So each open set about $\omega_1$ meets $[0, \omega_1)$, and $\omega_1$ is in the closure by @prop:tsp-closure-limit-points.

Let $(\alpha_n)$ be a sequence of countable ordinals. The cardinal $\omega_1 = \aleph_0^+$ is regular by @thm:cof-successor-regular, and the set $\{ \alpha_n : n \in \mathbb{N} \}$ is countable. So @lem:cof-bounded gives a $\gamma < \omega_1$ with $\alpha_n < \gamma$ for each $n$. The open set $(\gamma, \omega_1]$ contains $\omega_1$ and no term of the sequence. So the sequence does not converge to $\omega_1$.
:::

@fig:fil-omega-one shows the proof. A sequence of countable ordinals stays below a countable bound, and the interval above the bound is a neighbourhood of $\omega_1$ that the sequence never enters. The same bound shows that $[0, \omega_1]$ is not first countable at $\omega_1$ (@exr:sax-well-ordered-1c).

::: figure fig:fil-omega-one {fig=g1-fil-omega-one width=0.9}
The ordinals up to $\omega_1$, drawn on a line that is not to scale. A sequence $(\alpha_n)$ of countable ordinals has a bound $\gamma < \omega_1$. The neighbourhood $(\gamma, \omega_1]$ of $\omega_1$, in colour, holds no term of the sequence, although it holds uncountably many countable ordinals.
:::

The spaces where sequences are enough to find the closed sets have a name.

::: definition def:fil-sequential-space (Sequential space)
A set $A$ of a space $X$ is *sequentially closed* when it contains each limit of each convergent sequence of points of $A$. The space $X$ is a **sequential space** when each sequentially closed set of $X$ is closed.
:::

::: lean def:fil-sequential-space
:::

A closed set $A$ is sequentially closed. If $x_n \to x$ with each $x_n \in A$ and $x \notin A$, then the open set $X \setminus A$ is a neighbourhood of $x$, and it holds no $x_n$. So in a sequential space the closed sets are exactly the sequentially closed sets.

::: proposition prop:fil-first-countable-sequential (First countable spaces are sequential)
Each first countable space is a sequential space.
:::

::: proof
Let $A$ be a sequentially closed set, and let $x \in \overline{A}$. By part 1 of @thm:sax-sequence-lemma some sequence of points of $A$ converges to $x$. So $x \in A$, and $A = \overline{A}$ is closed.
:::

::: lean prop:fil-first-countable-sequential
:::

So each metric space is a sequential space, and so is the Sorgenfrey line. The two spaces above are not sequential. In $\mathbb{R}_c$ the set $[0, 1]$ is sequentially closed and not closed. In $[0, \omega_1]$ the set $[0, \omega_1)$ is sequentially closed, since by @prop:fil-omega-one no sequence of its points has the limit $\omega_1$, and it is not closed.

In a sequential space, sequences also test continuity. Let $f \colon X \to Y$ be a map such that $x_n \to x$ gives $f(x_n) \to f(x)$, and let $C$ be closed in $Y$. If $x_n \to x$ with $f(x_n) \in C$, then $f(x_n) \to f(x)$, and $f(x) \in C$ since $C$ is sequentially closed. So $f^{-1}(C)$ is sequentially closed, hence closed, and $f$ is continuous.

A sequential space need not be first countable. The Arens space of @exr:fil-arens is sequential, and one of its points has no countable neighbourhood basis. Sequential spaces are thus a larger class, but not all spaces are in it. To reach $\omega_1$ from below we need an index set as long as $[0, \omega_1)$, and in general one as large as the family of the neighbourhoods of a point. The next section takes such index sets.

::: check chk:fil-sequences
1. In $[0, \omega_1]$, does the sequence $\alpha_n = n$ converge? If so, what is its limit?
2. Is $[0, \omega_1)$ a sequential space?
3. Let $X$ be an indiscrete space with two points or more. Which sets of $X$ are sequentially closed? Is $X$ a sequential space?
:::
