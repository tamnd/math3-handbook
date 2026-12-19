---
title: Rank and foundation
---

Does each set appear at some stage? The stages are built from the empty set, so a set with an infinite descending chain $x_0 \ni x_1 \ni x_2 \ni \dots$ could never appear. The axiom of foundation (@def:zfc-foundation) rules out such chains, and this section shows that it is exactly what we need. The proof looks at the members of $x$, their members, and so on down.

::: definition def:cum-transitive-closure (Transitive closure)
Let $x$ be a set. Define $x_0 = x$ and $x_{n+1} = \bigcup x_n$ by recursion on $n$. The **transitive closure** of $x$ is the set $\operatorname{TC}(x) = \bigcup_{n \in \omega} x_n$.
:::

::: lean def:cum-transitive-closure
:::

The sets $x_n$ exist by the recursion theorem of Chapter 2 (@thm:zrel-recursion), and the union exists by replacement and union. So $\operatorname{TC}(x)$ holds the members of $x$, the members of the members, and so on. It is transitive: if $z \in y \in x_n$, then $z \in x_{n+1}$. It includes $x$, since $x = x_0$. It is the least such set. If $T$ is transitive and $x \subseteq T$, then by induction each $x_n \subseteq T$, so $\operatorname{TC}(x) \subseteq T$. A transitive set is its own transitive closure. @fig:cum-transitive-closure shows an example.

::: figure fig:cum-transitive-closure {fig=f3-cum-transitive-closure width=0.85}
The set $x = \{\{\{\emptyset\}\}, 2\}$ as a tree, with $2 = \{\emptyset, \{\emptyset\}\}$. The transitive closure $\operatorname{TC}(x)$ is the set of the nodes below the root: $\{\emptyset\}$, $\{\{\emptyset\}\}$, $2$ and $\emptyset$. The nodes below the root are in colour. Equal sets that hang at different places are one member of $\operatorname{TC}(x)$.
:::

::: theorem thm:cum-foundation-hierarchy (Foundation puts each set in a stage)
Under the axioms of ZF, each set is a member of some stage $V_\alpha$. So $V$ is the class of all sets.
:::

::: proof
Suppose that some set $x$ is in no stage. Let $T = \operatorname{TC}(\{x\})$, a transitive set with $x \in T$. By separation, $Y = \{z \in T : z \text{ is in no stage}\}$ is a set, and $x \in Y$. By foundation, $Y$ has a member $z$ with $z \cap Y = \emptyset$. Each $w \in z$ is in $T$, since $T$ is transitive, and $w \notin Y$. So each $w \in z$ is in some stage; let $\alpha_w$ be the least $\alpha$ with $w \in V_\alpha$. By replacement, $\alpha = \sup\{\alpha_w : w \in z\}$ exists. Then $w \in V_{\alpha_w} \subseteq V_\alpha$ for each $w \in z$, by @prop:cum-stage-transitive. So $z \subseteq V_\alpha$, and $z \in V_{\alpha + 1}$. This contradicts $z \in Y$.
:::

::: lean thm:cum-foundation-hierarchy
:::

Each set appears at a first stage, and we measure the set by it.

::: definition def:cum-rank (Rank)
The **rank** of a set $x$, written $\operatorname{rank}(x)$, is the least ordinal $\alpha$ with $x \subseteq V_\alpha$.
:::

::: lean def:cum-rank
:::

The least $\alpha$ exists by @thm:cum-foundation-hierarchy: if $x \in V_\beta$, then $x \subseteq V_\beta$ since $V_\beta$ is transitive. Since $x \subseteq V_\alpha$ means $x \in V_{\alpha + 1}$, the rank of $x$ is also the least $\alpha$ with $x \in V_{\alpha + 1}$. Mathlib uses this definition, as Section 10.7 shows. For example, $\operatorname{rank}(\emptyset) = 0$ and $\operatorname{rank}(\{\emptyset\}) = 1$. @fig:cum-rank marks the ranks in a small set.

::: figure fig:cum-rank {fig=f3-cum-rank width=0.85}
A set and its members at the heights of their ranks. A line joins each set to its members. The rank of each set is one more than the greatest rank of a member, and the set $\{3, \{\{\emptyset\}\}\}$ at the top has rank $4$.
:::

::: proposition prop:cum-rank-properties (Properties of the rank)
For all sets $x$, $y$ and each ordinal $\alpha$:

1. $x \in V_\alpha$ exactly when $\operatorname{rank}(x) < \alpha$; so $V_\alpha = \{x : \operatorname{rank}(x) < \alpha\}$;
2. if $y \in x$, then $\operatorname{rank}(y) < \operatorname{rank}(x)$;
3. $\operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$;
4. $\operatorname{rank}(\alpha) = \alpha$.
:::

::: proof
Part 1. If $\operatorname{rank}(x) = \beta < \alpha$, then $x \in V_{\beta + 1} \subseteq V_\alpha$. Conversely, let $x \in V_\alpha$, and let $\beta$ be the least ordinal with $x \in V_\beta$. Then $\beta$ is not $0$, and it is not a limit, since a member of a union $\bigcup_{\gamma < \beta} V_\gamma$ is in an earlier stage. So $\beta = \gamma + 1$, with $x \subseteq V_\gamma$, and $\operatorname{rank}(x) \le \gamma < \beta \le \alpha$.

Part 2. Let $\alpha = \operatorname{rank}(x)$. Then $y \in x \subseteq V_\alpha$, so $\operatorname{rank}(y) < \alpha$ by part 1.

Part 3. Let $\alpha$ be the supremum. By part 2, $\operatorname{rank}(y) + 1 \le \operatorname{rank}(x)$ for each $y \in x$, so $\alpha \le \operatorname{rank}(x)$. Conversely, each $y \in x$ has $\operatorname{rank}(y) < \alpha$, so $y \in V_\alpha$ by part 1, and $x \subseteq V_\alpha$. So $\operatorname{rank}(x) \le \alpha$.

Part 4. By induction on $\alpha$ and part 3, $\operatorname{rank}(\alpha) = \sup\{\beta + 1 : \beta < \alpha\} = \alpha$.
:::

::: lean prop:cum-rank-properties
:::

Part 4 shows that $V$ contains each ordinal. So $V$ is not a set, by the Burali-Forti paradox of Chapter 3. Part 3 computes the rank from the ranks of the members, with no reference to the stages. For a hereditarily finite set, given by its Ackermann code, this is a short recursion.

::: algorithm alg:cum-rank (The rank of a coded set)
1. input: the Ackermann code $x$ of a hereditarily finite set
2. $r \gets 0$
3. for each bit $y$ that is set in $x$:
4. | $r \gets \max(r, \operatorname{rank}(y) + 1)$
5. output $r$
:::

```go file=examples/F3/hfset/cum.go region=rank
r := 0 // the supremum of the empty set
for _, y := range Members(x) {
    if s := Rank(y) + 1; s > r {
        r = s // rank(x) = sup{rank(y) + 1 : y ∈ x}
    }
}
return r
```

Each member of $x$ has a smaller code than $x$, so the recursion stops. A member $y$ of $x$ has a code below the bit length of $x$, and by induction $\operatorname{rank}(x)$ is at most the bit length of $x$. The tests check this bound for all codes below $65536$. They also check @prop:cum-rank-properties, part 1: the code $x$ is a subset of $V_{\operatorname{rank}(x)}$ and of no smaller stage. The transitive closure of a coded set comes from a search that collects the members of the members.

::: algorithm alg:cum-transitive-closure (The transitive closure of a coded set)
1. input: the code $x$ of a hereditarily finite set
2. $t \gets x$; $s \gets$ the list of the members of $x$
3. while $s$ is not empty:
4. | remove a code $y$ from $s$
5. | for each member $z$ of $y$ with $z \notin t$:
6. | | add $z$ to $t$ and to $s$
7. output $t$
:::

```go file=examples/F3/hfset/cum.go region=closure
tc := x
todo := Members(x)
for len(todo) > 0 {
    y := todo[len(todo)-1]
    todo = todo[:len(todo)-1]
    for _, z := range Members(y) {
        if !In(z, tc) { // z is a member of a member: put it in
            tc |= 1 << z
            todo = append(todo, z)
        }
    }
}
return tc
```

Chapter 4 computed the ranks of a finite well-founded relation with @alg:tfr-rank. The membership relation on a transitive set is such a relation, and its ranks are the ranks of this section. The tests check that the two programs agree: for each code $x$ below $4096$, they apply @alg:tfr-rank to $\in$ on $\operatorname{TC}(x)$.

*Without foundation.* The proof of @thm:cum-foundation-hierarchy is the only place where we use foundation. Without it, the class $\mathrm{WF} = \bigcup_\alpha V_\alpha$ of the well-founded sets can be smaller than the universe. Each axiom of ZF is still true when we read its quantifiers over $\mathrm{WF}$ only, foundation included. So if ZF without foundation is consistent, then so is ZF [@kunen2011]. Foundation thus adds no risk of a contradiction.

::: check chk:cum-rank
1. Find the ranks of $\{\{\emptyset\}\}$, $\{\emptyset, \{\{\emptyset\}\}\}$ and $\omega$.
2. Find $\operatorname{TC}(\{\{\{\emptyset\}\}\})$.
3. If $\operatorname{rank}(x) = 5$, which stages contain $x$?
:::
