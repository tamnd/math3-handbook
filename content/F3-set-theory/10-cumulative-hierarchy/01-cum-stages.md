---
title: The stages V_α
---

Chapter 1 built the hereditarily finite sets in stages $H_0 \subseteq H_1 \subseteq \dots$, each the power set of the one before. We now continue the stages past $\omega$. At a limit we take the union of all the earlier stages.

::: definition def:cum-stage (Stage of the cumulative hierarchy)
The **stages** $V_\alpha$, one for each ordinal $\alpha$, are defined by transfinite recursion:
$$
V_0 = \emptyset, \qquad V_{\alpha + 1} = \mathcal{P}(V_\alpha), \qquad V_\lambda = \bigcup_{\alpha < \lambda} V_\alpha \text{ for a limit ordinal } \lambda .
$$ {#eq:cum-stages}
The **cumulative hierarchy** is the class $V = \bigcup_{\alpha} V_\alpha$ of the sets $x$ with $x \in V_\alpha$ for some ordinal $\alpha$.
:::

::: lean def:cum-stage
:::

The recursion has three cases, as in @prop:tfr-three-cases, and @thm:tfr-recursion gives exactly one sequence of sets that satisfies @eq:cum-stages. Each $V_\alpha$ is a set, but $V$ is a class: Section 10.2 shows that it contains each ordinal, so it is not a set. The first stages are
$$
V_1 = \{\emptyset\}, \qquad V_2 = \{\emptyset, \{\emptyset\}\}, \qquad V_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\} .
$$
@fig:cum-small-stages draws the members of these stages as trees.

::: figure fig:cum-small-stages {fig=f3-cum-small-stages width=0.9}
The members of $V_1$, $V_2$ and $V_3$ as trees. A set is a node, and its members hang below it; the empty set is a single node. Each stage contains the trees of the stage before it, and the new trees are in colour.
:::

::: proposition prop:cum-stage-transitive (The stages are transitive and grow)
For all ordinals $\alpha$ and $\beta$:

1. $V_\alpha$ is transitive;
2. if $\beta \le \alpha$, then $V_\beta \subseteq V_\alpha$;
3. if $\beta < \alpha$, then $V_\beta \in V_\alpha$.
:::

::: proof
We prove parts 1 and 2 together by induction on $\alpha$ (@thm:tfr-induction). For $\alpha = 0$ both hold, since $V_0$ is empty.

Let $\alpha = \gamma + 1$. Let $y \in x \in V_{\gamma + 1}$. Then $x \subseteq V_\gamma$, so $y \in V_\gamma$, and $y \subseteq V_\gamma$ since $V_\gamma$ is transitive. So $y \in \mathcal{P}(V_\gamma) = V_{\gamma + 1}$, and $V_{\gamma + 1}$ is transitive. The same argument shows that each $y \in V_\gamma$ is in $V_{\gamma + 1}$, so $V_\gamma \subseteq V_{\gamma + 1}$. With part 2 for $\gamma$, this gives $V_\beta \subseteq V_\alpha$ for each $\beta \le \alpha$.

Let $\alpha$ be a limit. A union of transitive sets is transitive, so $V_\alpha$ is transitive. Each $V_\beta$ with $\beta < \alpha$ is one of the sets in the union, so $V_\beta \subseteq V_\alpha$.

For part 3, let $\beta < \alpha$. Then $V_\beta \in \mathcal{P}(V_\beta) = V_{\beta + 1}$, and $V_{\beta + 1} \subseteq V_\alpha$ by part 2.
:::

::: lean prop:cum-stage-transitive
:::

The first stages are the sets $H_n$ of Chapter 1: the recursion is the same. So $V_\omega = \bigcup_n H_n$ is the set $\mathrm{HF}$ of the hereditarily finite sets (@def:zfc-hereditarily-finite). @thm:zfc-ackermann codes these sets by natural numbers: the code of $x$ is the sum of $2^{c(y)}$ over the members $y$ of $x$. Under this coding, $V_n$ is the set of the codes below $|V_n|$.

::: proposition prop:cum-stage-sizes (The sizes of the stages)
Let $t(0) = 0$ and $t(n + 1) = 2^{t(n)}$. Then $|V_n| = t(n)$ for each $n \in \omega$, and the members of $V_n$ have the codes $0, 1, \dots, t(n) - 1$. So $|V_n|$ is $0, 1, 2, 4, 16, 65536$ for $n \le 5$. The stage $V_\omega$ is countable, and $|V_{\omega + \alpha}| = \beth_\alpha$ for each ordinal $\alpha$.
:::

::: proof
A set with $m$ members has $2^m$ subsets, so $|V_{n+1}| = 2^{|V_n|}$, and $|V_n| = t(n)$ by induction. For the codes, also use induction. The members of $V_{n+1}$ are the subsets of $V_n$. Their codes are the sums of distinct powers $2^c$ with $c < t(n)$, which are the numbers below $2^{t(n)} = t(n + 1)$. The stage $V_\omega$ is a countable union of finite sets, and the Ackermann codes list its members as the sets with codes $0, 1, 2, \dots$. So $V_\omega$ is countable, and the proof uses no choice. Then $|V_{\omega + 1}| = 2^{\aleph_0} = \beth_1$, and the last claim follows by induction on $\alpha$ with @def:crd-beth; @exr:cum-v-omega-countable asks for the details.
:::

::: lean prop:cum-stage-sizes
:::

The sizes grow as a tower of powers of $2$. @fig:cum-stage-sizes plots $\log_2 \log_2 |V_n|$, because the sizes themselves are too far apart for one picture. The stage $V_6$ has $2^{65536}$ members, a number with 19729 decimal digits.

::: figure fig:cum-stage-sizes {fig=f3-cum-stage-sizes width=0.7}
The sizes $|V_n|$ for $2 \le n \le 5$, plotted as $\log_2 \log_2 |V_n|$. After the first value $0$, the values $1, 2, 4$ double at each step, so on this scale the tower $4, 16, 65536$ grows by a factor of $2$ at each step.
:::

The proof of @prop:cum-stage-sizes is also an algorithm. It lists the codes of the members of $V_{n+1}$ from those of $V_n$: each subset of $V_n$ gives one code.

::: algorithm alg:cum-stage (The codes of the stage $V_n$)
1. input: a number $n \le 5$
2. $v \gets$ the empty list
3. repeat $n$ times:
4. | $w \gets$ the empty list
5. | for each subset $s$ of the list $v$:
6. | | append $\sum_{m \in s} 2^m$ to $w$
7. | $v \gets w$, in increasing order
8. output $v$
:::

The package `examples/F3/hfset` holds the Ackermann codes of Chapter 1, and this chapter adds a file to it. A subset of $v$ is a bit mask over the positions in $v$.

```go file=examples/F3/hfset/cum.go region=stage
v := []uint64{} // V_0 is the empty set
for k := 0; k < n; k++ {
    next := make([]uint64, 0, 1<<len(v))
    for mask := uint64(0); mask < 1<<len(v); mask++ { // each subset of V_k
        var c uint64
        for i, m := range v {
            if mask>>i&1 == 1 {
                c |= 1 << m // the member with code m is in the subset: add 2^m
            }
        }
        next = append(next, c)
    }
    sort.Slice(next, func(i, j int) bool { return next[i] < next[j] })
    v = next // V_(k+1) = P(V_k)
}
```

The tests check that $V_n$ has the codes $0, 1, \dots, t(n) - 1$ for $n \le 5$, so $|V_5| = 65536$. For $n = 6$ the codes do not fit in a machine word.

::: check chk:cum-stages
1. Is $\{\{\{\emptyset\}\}\}$ in $V_3$? In $V_4$? What is its Ackermann code?
2. Which members of $V_3$ are not in $V_2$?
3. Why is $V_\omega$ not a member of $V_\omega$?
:::
