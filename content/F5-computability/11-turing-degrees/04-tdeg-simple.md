---
title: Simple sets
---

Every creative set is a copy of $K$. Post looked for an undecidable c.e. set that is not creative. Its complement must be infinite but too thin to hold an infinite c.e. set.

::: definition def:tdeg-simple (Simple set)
A c.e. set $S$ is **simple** if $\overline{S}$ is infinite and $\overline{S}$ contains no infinite c.e. set. Equivalently, $\overline{S}$ is infinite and $S$ meets every infinite $W_e$.
:::

::: lean def:tdeg-simple
:::

A simple set is not decidable: if it were, $\overline{S}$ would be an infinite c.e. set inside $\overline{S}$. Let $W_{e, s}$ be the set of $x < s$ such that $P_e$ halts on $x$ within $s$ steps. For each $x$, "$x \in W_{e, s}$" is decidable in $e$, $x$ and $s$. Also $W_{e, s} \subseteq W_{e, s + 1}$, and $W_e$ is the union of the $W_{e, s}$.

::: algorithm alg:tdeg-simple (Post's simple set)
Input: the count of stages to run. At the start $S = \emptyset$, and no $e$ has acted.

1. At stage $s = 1, 2, \dots$, for each $e < s$ that has not acted: if some $x$ with $2e < x$ lies in $W_{e, s}$, put the least such $x$ into $S$. Then $e$ has acted.
:::

```go file=examples/F5/priority/simple.go region=pick
for x := 2*e + 1; x < s; x++ {
    if InW(progs[e], x, s) {
        picks = append(picks, Pick{E: e, X: x, Stage: s})
        done[e] = true
        break
    }
}
```

::: theorem thm:tdeg-post-simple (Post) {lean="none: the proof is long and is left to a later pass"}
The set $S$ built by @alg:tdeg-simple, run for all stages, is simple.
:::

::: proof
$S$ is c.e.: the stages are a computation, and $S$ is the set of numbers that they put in (@thm:cenum-equivalent-forms). Each $e$ puts at most one number into $S$, and that number is larger than $2e$. So the numbers in $S \cap \{ 0, \dots, 2e \}$ come from $e' < e$, and there are at most $e$ of them. Hence at least $e + 1$ of the $2e + 1$ numbers $0, \dots, 2e$ lie in $\overline{S}$, for every $e$, and $\overline{S}$ is infinite. Let $W_e$ be infinite. It has a member $x > 2e$, and $x \in W_{e, s}$ for some $s$. So $e$ acts at stage $s$ or before, and puts a member of $W_e$ into $S$. Thus $S$ meets $W_e$.
:::

@fig:tdeg-simple shows a run of `Simple` for $40$ stages, with five programs of `PostList` in place of $P_0, \dots, P_4$. $W_0 = \mathbb{N}$ gives up $1$ at stage $2$. $W_2$, the even numbers, gives up $6$ at stage $10$, since `HaltsIfEven` halts on $6$ after $10$ steps. $W_4$, the odd numbers, gives up $9$ at stage $14$. $W_1 = \emptyset$ and $W_3 = \{ 0, 1, 2, 3 \}$ have no member above $2e$, and they give up nothing.

::: figure fig:tdeg-simple {fig=f5-tdeg-simple width=1.0}
A run of `Simple` for $40$ stages. Row $e$ marks the members of $W_e$ below $16$, and the bar marks $2e$. The circled number is the member that $e$ puts into $S$, with the stage. Here $S = \{ 1, 6, 9 \}$.
:::

::: proposition prop:tdeg-simple-not-creative (Simple sets are not creative) {lean="none: the proof is long and is left to a later pass"}
A productive set has an infinite c.e. subset. So a simple set is not creative, and by @thm:tdeg-myhill-creative it is not m-complete: $K \not\le_m S$.
:::

::: proof
Let $p$ be productive for $Y$, take $g$ with $W_{g(e)} = W_e \cup \{ p(e) \}$ as before @lem:tdeg-injective, and let $e_0$ be an index of the empty set. Then $W_{e_0} \subseteq Y$, so the values $p(g^k(e_0))$ for $k \in \mathbb{N}$ are distinct and lie in $Y$. They form an infinite c.e. set (@thm:cenum-equivalent-forms). If $S$ is simple, $\overline{S}$ has no such subset, so $\overline{S}$ is not productive.
:::

So a simple set $S$ is undecidable and $\deg_m(S) < \deg_m(K)$. This leaves Post's question about Turing reductions open.

::: remark rem:tdeg-post-problem (Post's problem)
Is there a c.e. set $A$ with $\emptyset <_T A <_T K$? Simplicity does not decide it: every undecidable c.e. set has the Turing degree of some simple set [@soare1987], and so $K \equiv_T S$ for some simple $S$. Post defined thinner kinds of complements for the same purpose [@post1944]. The answer came in 1956 and 1957, by a new method (@sec:tdeg-friedberg-muchnik).
:::

::: check chk:tdeg-simple
1. Is a cofinite set simple?
2. In @fig:tdeg-simple, why does $W_2$ not give up $2$ or $4$?
3. Is the union of a simple set and a finite set simple?
:::
