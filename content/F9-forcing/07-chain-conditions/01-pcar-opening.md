---
title: Which cardinals survive?
---

Let $M$ be a countable transitive model of ZFC. An ordinal of $M$ that is a cardinal in $M$ can lose this property in an extension $M[G]$, since $M[G]$ can have a new map from a smaller ordinal onto it. It can never win the property: a map in $M$ is also a map in $M[G]$. So the cardinals of $M[G]$ are some of the cardinals of $M$. Which ones? We look at two posets that both work with $\omega_1^M$.

**A map onto $\omega_1$.** Let $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$. A condition is a finite partial function from $\omega$ to $\omega_1^M$. As always, $p \le q$ says that $p$ is the *stronger* condition, here that $p \supseteq q$. By @prop:fpos-generic-function the union $g = \bigcup G$ is a function from $\omega$ onto $\omega_1^M$. So $\omega_1^M$ is a countable ordinal in $M[G]$. It is not a cardinal there.

**A new subset of $\omega_1$.** Let $\mathbb{Q} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$. A condition is a countable partial function from $\omega_1^M$ to $2$. Again $g = \bigcup G$ is new, and the set $\{\alpha : g(\alpha) = 1\}$ is a new subset of $\omega_1^M$. But by @thm:cnch-force-ch there is no new function from $\omega$ into a set of $M$. So $M[G]$ has no new real, and $\omega_1^M$ is still uncountable.

::: figure fig:pcar-opening {fig=f9-pcar-opening width=0.95}
Two posets and the ordinal $\omega_1^M$. Left: finite conditions from $\omega$ to $\omega_1$ give a function whose values are cofinal in $\omega_1^M$, so $\omega_1^M$ becomes countable. Right: countable conditions from $\omega_1$ to $2$ fill the line below $\omega_1^M$ with zeros and ones, and $\omega_1^M$ remains a cardinal.
:::

The two posets of @fig:pcar-opening differ in two sizes.

*The size of antichains.* An antichain is a set of pairwise incompatible conditions. It is a list of possible answers to one question. In $\mathbb{P}$ the question "What is $g(0)$?" has $\aleph_1$ possible answers, and the conditions $\{(0, \alpha)\}$ with $\alpha < \omega_1$ form an antichain. If each question had only countably many possible answers, then $M$ could guess a countable set that contains $g(0)$, one that contains $g(1)$, and so on. Then $g$ would not be onto $\omega_1^M$. This is how the countable chain condition works in Chapter 6.

*The length of decreasing sequences with a lower bound.* In $\mathbb{Q}$ each sequence $p_0 \ge p_1 \ge p_2 \ge \dots$ in $M$ has the lower bound $\bigcup_n p_n$. So one condition can answer countably many questions. In $\mathbb{P}$ this is false: the union of infinitely many conditions can be infinite.

Neither size alone tells everything. $\mathbb{Q}$ protects $\omega_1$ by its lower bounds, and it has antichains of size $2^{\aleph_0}$. Does it protect $\omega_2$? This depends on the value of $2^{\aleph_0}$ in $M$, and Section 7.4 gives the answer.

| | $\operatorname{Fn}(\omega, \omega_1)$ | $\operatorname{Fn}(\omega_1, 2, \omega_1)$ |
| --- | --- | --- |
| large antichains | size $\aleph_1$ | size $2^{\aleph_0}$ |
| sequences with a lower bound | finite ones | countable ones |
| new reals | yes | no |
| $\omega_1^M$ in $M[G]$ | a countable ordinal | the first uncountable cardinal |

This chapter studies both sizes for all cardinals. The first one protects the cardinals from some point *on*, the second one the cardinals up to some point. If the two parts meet, all cardinals survive. If they do not meet, the cardinals between them are in danger, and we can choose the poset such that they disappear. Both are useful. In Chapter 8 the parts must meet at many places at the same time. In Section 7.7 we make a gap on purpose.

All statements about cardinals, sizes and antichains depend on the model. We say "in $M$" when it matters. We write $\omega_\alpha^M$ for the ordinal that is $\omega_\alpha$ in $M$. If $M$ and $M[G]$ have the same $\omega_\alpha$, we leave the $M$ out.

::: check chk:pcar-opening
1. Give a condition of $\operatorname{Fn}(\omega, \omega_1)^M$ that forces $\dot{g}(3) > \dot{g}(5)$, where $\dot{g}$ is a name for $\bigcup G$.
2. Find an antichain of size $2^{\aleph_0}$ in $\operatorname{Fn}(\omega_1, 2, \omega_1)$.
3. Why can an ordinal that is not a cardinal in $M$ not become a cardinal in $M[G]$?
:::
