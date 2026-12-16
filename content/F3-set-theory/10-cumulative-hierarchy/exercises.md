---
title: Exercises
---

::: exercise exr:cum-list-stages {level=1}
List the members of $V_2$ and of $V_3$, and give the Ackermann code of each. Draw the members of $V_3$ as trees.
:::

::: exercise exr:cum-small-ranks {level=1}
Find the rank of each set.

1. $\{\{\{\emptyset\}\}\}$.
2. $\{\emptyset, \{\emptyset, \{\emptyset\}\}\}$.
3. $\{5, \{3\}\}$, where $3$ and $5$ are von Neumann numbers.
4. $\{\omega\}$ and $\omega + 1$.
5. $\omega \times \omega$.
:::

::: exercise exr:cum-v4-size {level=1}
How many members does $V_4$ have? How many of them have rank exactly $3$? How many members of $V_5$ have exactly two members?
:::

::: exercise exr:cum-stage-transitive {level=2}
Prove that a set $x$ is transitive exactly when $\mathcal{P}(x)$ is transitive. Use this to give a second proof of part 1 of @prop:cum-stage-transitive.
:::

::: exercise exr:cum-rank-powerset {level=2}
Prove that $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1$, that $\operatorname{rank}(\bigcup x) \le \operatorname{rank}(x)$, and that $\operatorname{rank}(\{x\}) = \operatorname{rank}(x) + 1$. Give a set $x$ with $\operatorname{rank}(\bigcup x) = \operatorname{rank}(x)$.
:::

::: exercise exr:cum-subset-rank {level=2}
Prove that $x \subseteq V_\alpha$ exactly when $\operatorname{rank}(x) \le \alpha$. Deduce that $x \subseteq y$ implies $\operatorname{rank}(x) \le \operatorname{rank}(y)$, and that $\operatorname{rank}(V_\alpha) = \alpha$.
:::

::: exercise exr:cum-v-omega-countable {level=2}
Prove that $V_\omega$ is countable, with no use of the axiom of choice. Then prove that $|V_{\omega + \alpha}| = \beth_\alpha$ for each ordinal $\alpha$. At which step do you need choice?
:::

::: exercise exr:cum-compute-sizes {level=2 compute=true}
Use @alg:cum-stage to compute $|V_n|$ for $n \le 5$. For each $n \le 5$, count the members of $V_n$ of each rank, and compare with $|V_{r+1}| - |V_r|$.
:::

::: exercise exr:cum-compute-rank {level=2 compute=true}
Use @alg:cum-rank to compute the ranks of the sets with the codes $0$ to $20$, and of the codes $1000$, $65535$ and $2^{40}$. For which codes $c$ is $\operatorname{rank}(c)$ equal to the bit length of $c$?
:::

::: exercise exr:cum-compute-closure {level=2 compute=true}
Use @alg:cum-transitive-closure to compute $\operatorname{TC}(x)$ for the codes $x = 4, 16, 100, 1000$. Which codes below $64$ are transitive? Compare them with the codes of the von Neumann numbers $0, 1, 2, 3, 4$.
:::

::: exercise exr:cum-foundation-converse {level=3}
Work in ZF without the axiom of foundation, and let $\mathrm{WF} = \bigcup_\alpha V_\alpha$. Prove that foundation holds exactly when each set is in $\mathrm{WF}$. One direction is @thm:cum-foundation-hierarchy; for the other, show that each nonempty set of members of $\mathrm{WF}$ has a member of least rank.
:::

::: exercise exr:cum-omega-one {level=3}
Prove that $V_{\omega_1}$ is not a model of replacement. Use the relations on $\omega$ that well-order it: each is a member of $V_{\omega + 2}$, and its order type is a countable ordinal.
:::

::: exercise exr:cum-inaccessible-model {level=3}
Let $\kappa$ be inaccessible.

1. Write out the proofs of the power set axiom and the replacement schema in $V_\kappa$, and say where each property of $\kappa$ is used.
2. Let $\kappa$ be an uncountable cardinal such that $V_\kappa$ is a model of ZFC. Prove that $\kappa$ is a strong limit.
:::

::: exercise exr:cum-reflection-one {level=3}
Let $\psi(x, y)$ be a formula whose quantifiers are all bounded, and let $\varphi(x) = \exists y\, \psi(x, y)$. Prove @thm:cum-reflection for $\varphi$ only, with the closing-off argument but with no induction on formulas. Then show that the limit ordinals $\alpha$ with the closing-off property for $\varphi$ form a closed class: a limit of such ordinals has the property too.
:::

::: exercise exr:cum-zermelo-paper {level=4 source=zermelo1930}
Zermelo's paper of 1930 builds the cumulative hierarchy on a set of urelements, objects that are not sets, and its title names "boundary numbers" (Grenzzahlen). Read the paper and explain how its boundary numbers relate to the inaccessible cardinals of @def:cum-inaccessible and to @thm:cum-inaccessible-model.
:::

::: exercise exr:cum-levy-paper {level=4 source=levy1960}
Lévy's paper of 1960 studies reflection principles and axiom schemata of strong infinity. State one of its principles, and compare it with @thm:cum-reflection: which of the two is a theorem of ZF, and which is a new axiom?
:::
