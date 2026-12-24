---
title: Singular cardinals
---

Easton's theorem says nothing about $2^\kappa$ for a singular $\kappa$. There is no coordinate for $\kappa$ in the product. The value must come from the values below. How much freedom is left?

## The power of a singular cardinal

Let $\kappa$ be a singular cardinal. As before, $2^{<\kappa}$ is the supremum of $2^\mu$ for $\mu < \kappa$. In ZFC we have
$$ 2^\kappa = (2^{<\kappa})^{\operatorname{cf}(\kappa)} . $$ {#eq:east-singular-power}
To see this, let $\theta = \operatorname{cf}(\kappa)$, and let $\kappa$ be the supremum of cardinals $\kappa_\alpha < \kappa$ for $\alpha < \theta$. A set $X \subseteq \kappa$ is determined by the sequence $(X \cap \kappa_\alpha)_{\alpha < \theta}$. There are at most $(2^{<\kappa})^\theta$ such sequences. In the other direction, $(2^{<\kappa})^\theta \le (2^\kappa)^\theta = 2^\kappa$.

So we have to count functions from $\operatorname{cf}(\kappa)$ to $2^{<\kappa}$. In a model of Easton these functions come from a small lower part.

::: proposition prop:east-singular (Singular cardinals in the models of Easton)
Let $M[G]$ be as in @thm:east-easton, let $\kappa$ be a singular cardinal, and let $\rho = 2^{<\kappa}$, computed in $M[G]$. Then in $M[G]$
$$ 2^\kappa = \begin{cases} \rho & \text{if } \operatorname{cf}(\rho) > \kappa, \\ \rho^+ & \text{if } \operatorname{cf}(\rho) \le \kappa . \end{cases} $$
The first case occurs if and only if the values $2^\mu$ for $\mu < \kappa$ are constant from some $\mu$ on.
:::

::: proof
Let $\theta = \operatorname{cf}(\kappa)$. This is a regular cardinal below $\kappa$, and it is the same in $M$ and in $M[G]$. We first count the functions from $\theta$ to $\rho$ in $M[G]$. By @cor:east-low they are all in $M[G^{\le \theta}]$. The proof of @thm:east-easton shows that $|\mathbb{P}^{\le \theta}|$ is in $M$ at most the cardinal $\nu$ that is $2^\theta$ in $M[G]$. So it is at most $\rho$.

*Names.* We work in $M$. A function from $\theta$ to $\rho$ in $M[G^{\le \theta}]$ has a name of a simple form. For each $\xi < \theta$ we need an antichain of size at most $\theta$, and for each of its elements a value below $\rho$. This is a function from $\theta \times \theta$ to $\mathbb{P}^{\le \theta} \times \rho$ (the antichains can be listed with repetitions). There are at most $\rho^\theta$ of them. Hence $\rho^\theta$ in $M[G]$ is at most the cardinal $\rho^\theta$ of $M$. By GCH in $M$ and @prop:cof-gch-powers this is $\rho$ if $\theta < \operatorname{cf}(\rho)$, and $\rho^+$ if $\operatorname{cf}(\rho) \le \theta$. Note that $\theta < \kappa \le \rho$.

*The two cases.* We work in $M[G]$. By @eq:east-singular-power we have $\rho \le 2^\kappa = \rho^\theta \le \rho^+$. The law of cofinality says $\operatorname{cf}(2^\kappa) > \kappa$. If $\operatorname{cf}(\rho) \le \kappa$, then $2^\kappa \ne \rho$, and so $2^\kappa = \rho^+$. If $\operatorname{cf}(\rho) > \kappa$, then $\theta < \operatorname{cf}(\rho)$, and the count gives $2^\kappa \le \rho$.

*When is $\operatorname{cf}(\rho) > \kappa$?* If $2^\mu = \rho$ for all $\mu$ with $\mu_0 \le \mu < \kappa$, then $\operatorname{cf}(\rho) > \mu$ for all these $\mu$. So $\operatorname{cf}(\rho) \ge \kappa$. The cardinal $\operatorname{cf}(\rho)$ is regular and $\kappa$ is not, so $\operatorname{cf}(\rho) > \kappa$. If the values are not constant from some place on, then $\rho$ is the supremum of the values $2^{\kappa_\alpha}$ for $\alpha < \theta$, and it is none of them. So $\operatorname{cf}(\rho) = \theta \le \kappa$.
:::

So $2^\kappa$ is again the least value that the two laws allow, given the values below $\kappa$.

::: example ex:east-aleph-omega (Two values at ℵ_ω)
*First model.* Let $E(\aleph_n) = \aleph_{n + 2}$ for all $n \in \omega$. Then $\rho = 2^{<\aleph_\omega} = \sup_n \aleph_{n + 2} = \aleph_\omega$. Its cofinality is $\aleph_0$. So $2^{\aleph_\omega} = \aleph_{\omega + 1}$. GCH fails at each $\aleph_n$, and it holds at $\aleph_\omega$.

*Second model.* Let $E(\aleph_n) = \aleph_{\omega + 1}$ for all $n \in \omega$. Then $\rho = \aleph_{\omega + 1}$. Its cofinality is greater than $\aleph_\omega$, so $2^{\aleph_\omega} = \aleph_{\omega + 1}$. The result is the same, but for another reason. With $E(\aleph_n) = \aleph_{\omega + 5}$ in place of $\aleph_{\omega + 1}$ we get $2^{\aleph_\omega} = \aleph_{\omega + 5}$.
:::

::: figure fig:east-singular {fig=f9-east-singular width=0.92}
The value at $\aleph_\omega$. Left: the values $2^{\aleph_n} = \aleph_{n + 2}$ go up to $\aleph_\omega$, whose cofinality is too small. So $2^{\aleph_\omega}$ is one step higher. Right: the values are constant, $2^{\aleph_n} = \aleph_{\omega + 5}$, and $2^{\aleph_\omega}$ is the same cardinal.
:::

## The singular cardinals hypothesis

We isolate the property that decides these values. For a singular $\kappa$ we have $\kappa^{\operatorname{cf}(\kappa)} > \kappa$ by @thm:cof-power-cof, and also $\kappa^{\operatorname{cf}(\kappa)} \ge 2^{\operatorname{cf}(\kappa)}$. If the second bound is small, then $\kappa^+$ is the least possible value.

::: definition def:east-sch (Singular cardinals hypothesis)
The **singular cardinals hypothesis**, in short **SCH**, says: if $\kappa$ is a singular cardinal with $2^{\operatorname{cf}(\kappa)} < \kappa$, then $\kappa^{\operatorname{cf}(\kappa)} = \kappa^+$.
:::

Some books use another form: if $\kappa$ is a singular strong limit cardinal, then $2^\kappa = \kappa^+$. SCH implies this form. If $\kappa$ is a strong limit cardinal, then $2^{\operatorname{cf}(\kappa)} < \kappa$ and $2^{<\kappa} = \kappa$. So @eq:east-singular-power gives $2^\kappa = \kappa^{\operatorname{cf}(\kappa)} = \kappa^+$. The second form speaks only about strong limit cardinals, and we do not claim that it implies the first one.

::: proposition prop:east-sch-models (SCH in the models of Easton)
GCH implies SCH. If $M[G]$ is as in @thm:east-easton, then SCH is true in $M[G]$.
:::

::: proof
The first claim is part 2 of @prop:cof-gch-powers. For the second one, let $\kappa$ be singular in $M[G]$ with $\theta = \operatorname{cf}(\kappa)$ and $2^\theta < \kappa$ in $M[G]$. As in the last proof, all functions from $\theta$ to $\kappa$ in $M[G]$ are in $M[G^{\le \theta}]$, and $|\mathbb{P}^{\le \theta}| \le 2^\theta < \kappa$. So their number is at most the cardinal $\kappa^\theta$ of $M$. By GCH in $M$ this is $\kappa^+$. By @thm:cof-power-cof it is not less.
:::

So we cannot make SCH false with an Easton product over a model of GCH. Is SCH a theorem of ZFC? If the answer is no, a proof needs other tools. For cardinals of uncountable cofinality there is a surprise.

## Silver's theorem

After Easton's theorem one could expect that singular cardinals are as free as regular ones, and that only the posets were missing. In 1974 Jack Silver presented a theorem of ZFC that says no.

::: theorem thm:east-silver (Silver)
Let $\kappa$ be a singular cardinal of uncountable cofinality. If $2^\mu = \mu^+$ for each infinite cardinal $\mu < \kappa$, then $2^\kappa = \kappa^+$.
:::

So a singular cardinal of uncountable cofinality is never the first place where GCH fails. For example, if $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$ for all $\alpha < \omega_1$, then $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.

The first proof of Silver used a generic ultrapower [@silver1975]. We give the proof of Baumgartner and Prikry, which uses only stationary sets [@baumgartnerprikry1976]. The idea is this. A subset $X \subseteq \kappa$ is described by its initial parts $X \cap \kappa_\alpha$. By GCH below $\kappa$ there are only $\kappa_\alpha^+$ possible parts at $\alpha$. So $X$ becomes a function on $\operatorname{cf}(\kappa)$ with small values. Two different sets give two functions that differ from some place on. How many functions with this property can there be?

For the rest of the section we fix the following.

- $\kappa$ is a singular cardinal with $\theta = \operatorname{cf}(\kappa) > \omega$, and $2^\mu < \kappa$ for each $\mu < \kappa$.
- $(\kappa_\alpha)_{\alpha < \theta}$ is an increasing sequence of infinite cardinals with supremum $\kappa$. It is *continuous*: $\kappa_\alpha = \sup_{\beta < \alpha} \kappa_\beta$ for each limit $\alpha < \theta$. We get it from a cofinal sequence, if we take suprema at the limit steps. These suprema are below $\kappa$ because $\alpha < \theta = \operatorname{cf}(\kappa)$.

Two functions $f$ and $g$ with domain $\theta$ are *almost disjoint* if the set $\{\alpha < \theta : f(\alpha) = g(\alpha)\}$ is bounded in $\theta$. A family is almost disjoint if any two different members are.

::: figure fig:east-silver {fig=f9-east-silver width=0.9}
Almost disjoint functions below a singular cardinal. The horizontal axis is $\theta = \operatorname{cf}(\kappa)$, and the grey staircase has the heights $\kappa_\alpha$. The functions $f$ and $g$ agree at some places on the left and nowhere from the dashed line on. On a stationary set $f$ stays below one fixed height $\kappa_\beta$.
:::

::: lemma lem:east-small-values (Values in small sets)
Let $F$ be an almost disjoint family of functions $f$ with domain $\theta$ and $f(\alpha) \in A_\alpha$ for each $\alpha$. If the set $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha\}$ is stationary in $\theta$, then $|F| \le \kappa$.
:::

::: proof
For $\alpha \in S$ we replace $A_\alpha$ by its image under an injective function to $\kappa_\alpha$. The functions $f \in F$ change with it, and they stay almost disjoint. So we can assume $A_\alpha \subseteq \kappa_\alpha$ for $\alpha \in S$. The limit ordinals below $\theta$ form a club. So the set $S'$ of all limit ordinals in $S$ is stationary too.

*One function.* Let $f \in F$ and $\alpha \in S'$. Then $f(\alpha) < \kappa_\alpha = \sup_{\beta < \alpha} \kappa_\beta$. So there is a least $r(\alpha) < \alpha$ with $f(\alpha) < \kappa_{r(\alpha)}$. The function $r$ is regressive on $S'$. By Fodor's lemma (@thm:club-fodor) there are a stationary set $T_f \subseteq S'$ and a $\beta_f < \theta$ with $r(\alpha) = \beta_f$ for all $\alpha \in T_f$. So $f$ is bounded on $T_f$ by one cardinal: $f(\alpha) < \kappa_{\beta_f}$ for all $\alpha \in T_f$.

*All functions.* We send $f$ to the pair $(T_f, f \restriction T_f)$. This map is injective. If $f$ and $g$ have the same pair, then they agree on the stationary set $T_f$, which is unbounded in $\theta$. So $f = g$, since $F$ is almost disjoint. Now we count the pairs. There are at most $2^\theta$ sets $T_f$. For one set $T$ and one $\beta < \theta$ there are at most $\kappa_\beta^\theta$ functions from $T$ to $\kappa_\beta$. Let $\mu$ be the larger one of $\kappa_\beta$ and $\theta$. Then $\kappa_\beta^\theta \le 2^\mu < \kappa$. So the number of pairs is at most $2^\theta \cdot \theta \cdot \kappa = \kappa$.
:::

If the functions can take $\kappa_\alpha^+$ values, we cannot use Fodor's lemma directly. The trick is to compare the functions with each other. Below one function $f$ there is little room at each $\alpha$, since an ordinal below $\kappa_\alpha^+$ has at most $\kappa_\alpha$ predecessors.

::: lemma lem:east-next-values (Values in sets of the next size)
Let $F$ be an almost disjoint family of functions $f$ with domain $\theta$ and $f(\alpha) \in A_\alpha$ for each $\alpha$. If the set $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha^+\}$ is stationary in $\theta$, then $|F| \le \kappa^+$.
:::

::: proof
As before we can assume $A_\alpha \subseteq \kappa_\alpha^+$ for $\alpha \in S$. For $f \in F$ and a stationary set $T \subseteq S$ let
$$ F_{f, T} = \{g \in F : g(\alpha) \le f(\alpha) \text{ for all } \alpha \in T\} , \qquad F_f = \bigcup_T F_{f, T} . $$

*$F_f$ is small.* For $\alpha \in T$ the values $g(\alpha)$ with $g \in F_{f, T}$ are in the set $\{\gamma : \gamma \le f(\alpha)\}$. Its size is at most $\kappa_\alpha$, since $f(\alpha) < \kappa_\alpha^+$. So we can apply @lem:east-small-values to the family $F_{f, T}$, and get $|F_{f, T}| \le \kappa$. There are at most $2^\theta < \kappa$ sets $T$, and hence $|F_f| \le \kappa$.

*$F$ is not too large.* Suppose $|F| > \kappa^+$. Let $F' \subseteq F$ be a set of size $\kappa^+$. The union $\bigcup_{f \in F'} F_f$ has size at most $\kappa^+ \cdot \kappa = \kappa^+$. So there is a $g \in F$ that is in no $F_f$ with $f \in F'$.

Let $f \in F'$. Then $g \notin F_f$ says that $\{\alpha \in S : g(\alpha) \le f(\alpha)\}$ is not stationary. The set $S$ is stationary, and it is the union of this set and $T = \{\alpha \in S : f(\alpha) < g(\alpha)\}$. The union of two sets that are not stationary is not stationary. So $T$ is stationary, and it shows that $f \in F_{g, T} \subseteq F_g$. This is true for each $f \in F'$. So $F' \subseteq F_g$, and $\kappa^+ \le \kappa$. This is a contradiction.
:::

::: proof
We prove @thm:east-silver. If $2^\mu = \mu^+$ for all infinite $\mu < \kappa$, then $2^\mu < \kappa$ for these $\mu$, because $\kappa$ is a limit cardinal. So we are in the situation above. For $X \subseteq \kappa$ let $f_X$ be the function on $\theta$ with
$$ f_X(\alpha) = X \cap \kappa_\alpha \in \mathcal{P}(\kappa_\alpha) . $$
Let $X \ne Y$. There is a $\xi < \kappa$ that is in exactly one of the two sets. Let $\xi < \kappa_\beta$. Then $f_X(\alpha) \ne f_Y(\alpha)$ for all $\alpha \ge \beta$. So the functions $f_X$ form an almost disjoint family with $2^\kappa$ members. By hypothesis $|\mathcal{P}(\kappa_\alpha)| = \kappa_\alpha^+$ for each $\alpha < \theta$. @lem:east-next-values gives $2^\kappa \le \kappa^+$.
:::

What did the proof use? It needs $2^{\kappa_\alpha} = \kappa_\alpha^+$ only for a stationary set of $\alpha < \theta$. This also implies $2^\mu < \kappa$ for all $\mu < \kappa$. So the theorem has a stronger form: if GCH holds at stationary many places of a continuous sequence, then it holds at $\kappa$. If GCH fails at $\kappa$, then it fails already at $\kappa_\alpha$ for a club of $\alpha$. In @exr:east-silver-two you change the values below $\kappa$ to $\kappa_\alpha^{++}$.

Fodor's lemma needs $\theta > \omega$. So the proof says nothing about $\aleph_\omega$.

## Countable cofinality

Can GCH fail at $\aleph_\omega$ and hold below it? Here ZFC does not decide the answer, if certain large cardinals are consistent. We state three results. Their proofs are far beyond this book.

- Menachem Magidor started from a model with a supercompact cardinal. He built a model in which $\aleph_\omega$ is a strong limit cardinal and $2^{\aleph_\omega} > \aleph_{\omega + 1}$ [@magidor1977]. So SCH is false in it.
- In a second paper he used still larger cardinals. In the new model GCH is true below $\aleph_\omega$, and $2^{\aleph_\omega} = \aleph_{\omega + 2}$ [@magidor1977a]. So the theorem of Silver is false for $\aleph_\omega$ in this model.
- Saharon Shelah found that ZFC gives a bound. If $\aleph_\omega$ is a strong limit cardinal, then $2^{\aleph_\omega} < \aleph_{\omega_4}$ [@shelah1994].

The large cardinals are not only a convenience of the proof. Section 10.8 of this book says more about it: a model in which SCH fails gives inner models with large cardinals. So we cannot expect a proof that "ZFC and not SCH" is consistent from the consistency of ZFC in the way of this chapter. The index $\omega_4$ in the theorem of Shelah is no misprint. It comes from his theory of the possible cofinalities of products such as $\prod_n \aleph_n$. The last starred exercise, @exr:east-increasing, is a first step into this theory.

::: check chk:east-singular
1. Let $E(\aleph_0) = \aleph_{\omega + 3}$ be the only value. Find $2^{\aleph_\omega}$ in $M[G]$.
2. Let $E(\aleph_\alpha) = \aleph_{\alpha + 2}$ for each regular $\aleph_\alpha$ with $\alpha < \omega_1$. Find $2^{\aleph_{\omega_1}}$ in $M[G]$.
3. Where does the proof of @lem:east-small-values use that the sequence $(\kappa_\alpha)$ is continuous?
4. Let $\kappa = \aleph_{\omega_1}$, and let GCH be true at $\aleph_{\alpha + 1}$ for all $\alpha < \omega_1$ and at no other place that we know. Does the stronger form of Silver's theorem apply?
:::
