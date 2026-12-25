---
title: Solutions
---

## Check yourself

::: answer chk:east-opening
1. The first and the fourth list. In $(1, 3, 2, 5)$ the values decrease. In $(1, 2, \omega, \omega + 1)$ the value at $\aleph_2$ has the cofinality $\aleph_0$. In the fourth list $\operatorname{cf}(\aleph_{\omega_2}) = \aleph_2 > \aleph_1$, and the next two values are regular and large enough.
2. The cofinality of $\aleph_{\omega_1 \cdot 2}$ is $\aleph_1$. So the laws do not exclude it for $2^{\aleph_0}$, and the law of cofinality excludes it for $2^{\aleph_1}$.
3. By the law of order $2^{\aleph_0} \le \aleph_5$. So it is one of $\aleph_1, \dots, \aleph_5$. The laws exclude none of them.
4. Take $\kappa = \aleph_0$ and $\lambda = \aleph_1$ with $2^{\aleph_0} = 2^{\aleph_1}$. The law at $\aleph_0$ gives cofinality at least $\aleph_1$, and the law at $\aleph_1$ gives at least $\aleph_2$. For example, the common value is not $\aleph_{\omega_1}$.
:::

::: answer chk:east-one
1. $\operatorname{cf}(\lambda) = \aleph_1$. So $2^{\aleph_0} = \aleph_{\omega_1}$, $2^{\aleph_1} = \aleph_{\omega_1 + 1}$ and $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.
2. Each antichain has size at most $\kappa$, and $\kappa \le \mu$.
3. By @thm:pcar-add-subsets cardinals are preserved, and $2^{\aleph_1} \ge \aleph_\omega$. The law of cofinality excludes $\aleph_\omega$, so $2^{\aleph_1} \ge \aleph_{\omega + 1}$. In $M$ the poset has at most $\aleph_\omega^{\aleph_1} = \aleph_{\omega + 1}$ elements, and $\aleph_{\omega + 1}^{\aleph_1} = \aleph_{\omega + 1}$ by @prop:cof-gch-powers. So @prop:pcar-power-bound gives $2^{\aleph_1} \le \aleph_{\omega + 1}$.
:::

::: answer chk:east-two
1. Only $\omega_3$. In $M[G_0]$ we have $2^{<\omega_2} = 2^{\aleph_1} = \aleph_3$. The poset is $\omega_2$-closed, so $\omega_1$ and $\omega_2$ survive. Its first row lists all $\aleph_3$ functions in $2^{\omega_1}$ in $\omega_2$ steps, so $\omega_3$ gets size $\aleph_2$. The $\omega_4$-chain condition preserves the rest.
2. $2^{\aleph_2} = \aleph_3$. As in the proof we use the bound in $M[G_0]$, now with $\omega_4$. We have $\aleph_5^{\aleph_4} = 2^{\aleph_4} = \aleph_5$ there. So $\mathcal{P}(\omega_4)$ has at most $|\omega_5|$ elements in the bad model, and $\omega_5$ is its third uncountable cardinal.
3. Two steps are enough: first $\operatorname{Fn}(\omega_4 \times \omega_1, 2, \omega_1)$, and then $\operatorname{Fn}(\omega_2 \times \omega, 2)$. After the first step $2^{\aleph_1} = 2^{\aleph_2} = \aleph_4$. In the second step the counts are $\aleph_2^{\aleph_0} = \aleph_2$ and $\aleph_2^{\aleph_1} = \aleph_2^{\aleph_2} = \aleph_4$.
4. $\aleph_7^{\aleph_1} = \aleph_7 \cdot \aleph_6 \cdot \aleph_5^{\aleph_1} = \aleph_7$, since $\aleph_5^{\aleph_1} = (2^{\aleph_1})^{\aleph_1} = \aleph_5$.
:::

::: answer chk:east-lemma
1. In "one value" the recursion need not stop at a countable stage $\zeta$. The antichain of the first coordinates can have size $\aleph_1$, and then $\mathbb{Q}$ need not have a lower bound for the second coordinates.
2. Yes. A map from $\omega$ onto $\omega_1^M$ in $M[G \times H]$ would be in $M[G]$ by part 2 of the lemma. The ccc of $\mathbb{P}$ excludes this.
3. Yes. Let $\lambda = \aleph_0$, and take a row of the generic function of $\mathbb{P}_1$. It is a function from $\omega_1$ to 2 in $M[H]$ that is not in $M$. If it were in $M[G]$, it would be in $M[G] \cap M[H] = M$, by @thm:pcar-product.
4. We never use a lower bound of the whole sequence. At each step $\xi < \lambda^+$ we use a bound of the earlier conditions. For two indices $\eta < \xi$ the condition $q_\xi$ is enough.
:::

::: answer chk:east-product
1. Up to the difference between an undefined $p(\kappa)$ and $p(\kappa) = \emptyset$, a condition is a pair in $\mathbb{P}_0 \times \mathbb{P}_1$. The supports are finite, so all are allowed.
2. Neither of them is. The cofinality of $\aleph_\omega$ is $\aleph_0$. The cofinality of $\aleph_{\omega_n}$ is $\aleph_n$, and it must be greater than $\aleph_n$.
3. It has the coordinates $\aleph_0$ and $\aleph_1$, with the posets $\operatorname{Fn}(\omega_2 \times \omega, 2)$ and $\operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)$. It has the $\aleph_2$-chain condition.
4. The poset $\operatorname{Fn}(E(\lambda) \times \lambda, 2, \lambda)$ is not $\lambda^+$-closed. For $\xi < \lambda$ let $p_\xi$ have the value 0 at all $(0, \eta)$ with $\eta < \xi$. This sequence of length $\lambda$ has no lower bound, since a bound would have $\lambda$ elements.
:::

::: answer chk:east-theorem
1. $2^{\aleph_1} = \aleph_2$, since $\aleph_2$ is greater than $\aleph_1$, regular and at least $E(\aleph_0)$. For $\aleph_3$ we need a cardinal of at least $\aleph_{\omega_3}$ whose cofinality is greater than $\aleph_3$. This is $\aleph_{\omega_3 + 1}$. The same cardinal is $2^{\aleph_4}$.
2. The equation $\nu = E(\kappa)$ for $\kappa \in \operatorname{dom}(E)$. It uses $E(\kappa) \ge E(\mu)$ for $\mu \le \kappa$.
3. Yes, for example with $\theta = |\mathbb{P}_E|^+$, if $\mathbb{P}_E$ is infinite. Such a large $\theta$ does not help to preserve smaller cardinals.
4. The poset is $\aleph_{\omega + 1}$-closed. So by @thm:pcar-closed no $\aleph_n$ gets a new subset, and no cardinal up to $\aleph_{\omega + 1}$ is lost.
:::

::: answer chk:east-class
1. The value of a name $\tau$ has a rank that is at most the rank of $\tau$, and this is an ordinal of $M$. The set $g$ contains pairs $(n, \beta)$ for all ordinals $\beta$ of $M$. So its rank is larger than each ordinal of $M$.
2. Step 1 fails already. The set $G \cap \operatorname{Fn}(\omega, \alpha)$ is not a generic filter on $\operatorname{Fn}(\omega, \alpha)$, because there is an $n$ with $g(n) \ge \alpha$, and no element of $G \cap \operatorname{Fn}(\omega, \alpha)$ decides the value at $n$. There is no cut into a set and a closed class.
3. Each condition is an element of $M$, so it is a set in $M$. A function whose domain is a proper class of $M$ is not an element of $M$.
:::

::: answer chk:east-singular
1. All $2^{\aleph_n}$ are $\aleph_{\omega + 3}$. This is a regular cardinal above $\aleph_\omega$. So $2^{\aleph_\omega} = \aleph_{\omega + 3}$.
2. Here $\rho = \aleph_{\omega_1}$ with cofinality $\aleph_1$. So $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.
3. To find $r(\alpha) < \alpha$ with $f(\alpha) < \kappa_{r(\alpha)}$. For this $\kappa_\alpha$ must be the supremum of the earlier $\kappa_\beta$.
4. No. In a continuous increasing sequence with supremum $\aleph_{\omega_1}$ the cardinals $\kappa_\alpha$ with limit $\alpha$ are limit cardinals. So the places with a successor cardinal $\kappa_\alpha$ are not a stationary set.
:::

::: answer chk:east-computing
1. $\aleph_\omega$ is singular. The supremum of the $2^{\aleph_n}$ is $\aleph_{\omega + 1}$, so $\sigma = \omega + 1$. Its cofinality is greater than $\aleph_\omega$, so $\pi = \omega + 1$. Since $3 \le \omega + 1$, the answer is $\aleph_{\omega + 1}$.
2. $\aleph_0$ and $\aleph_3$.
3. The law of order. The first rule gives $2^{\aleph_3} = \aleph_6$, and $\aleph_5 < \aleph_6$.
4. Only for $\alpha = 0$ and $\alpha = \omega$. The values are $\aleph_1$ and $\aleph_{\omega + 1}$. For $1 \le n < \omega$ step 4 gives $\aleph_n^{\aleph_0} = \aleph_n$ if $n \ge 2$, and step 3 gives $\aleph_1^{\aleph_0} = 2^{\aleph_0} = \aleph_1$.
:::

## Exercises

::: solution exr:east-second-value
The laws ask for a value of at least $\aleph_4$ with cofinality at least $\aleph_2$. The cardinals $\aleph_4$, $\aleph_5$ and $\aleph_{\omega + 1}$ are regular and large enough, and $\operatorname{cf}(\aleph_{\omega_2}) = \aleph_2$. So these four are allowed. The cardinal $\aleph_3$ is too small, and $\aleph_\omega$ and $\aleph_{\omega_1}$ have the cofinalities $\aleph_0$ and $\aleph_1$. In general the allowed values are the cardinals $\nu \ge \aleph_4$ with $\operatorname{cf}(\nu) \ge \aleph_2$.
:::

::: solution exr:east-omega-one
$\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1 > \aleph_0$, so the law of cofinality holds at $\aleph_0$, and the law of order says nothing about one value. Let $\aleph_\alpha$ be singular with $\alpha < \omega_1$. Then $\alpha$ is a countable limit ordinal, so $\operatorname{cf}(\aleph_\alpha) = \operatorname{cf}(\alpha) = \omega$. So no smaller singular cardinal is possible. For $2^{\aleph_1}$ the laws ask for at least $\aleph_{\omega_1}$ and a cofinality of at least $\aleph_2$. The least such cardinal is $\aleph_{\omega_1 + 1}$.
:::

::: solution exr:east-cube
$\aleph_2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_2$. Hausdorff's formula gives $\aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2^{\aleph_0} = \aleph_3$. In the same way $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0}$. By induction $\aleph_n^{\aleph_0} = \aleph_n$ for all $n \ge 2$.
:::

::: solution exr:east-bad-tables
Plans 1, 2 and 4 are not Easton functions.

1. The law of cofinality fails at $\aleph_1$, since $\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1$.
2. $\operatorname{cf}(\aleph_{\omega_n}) = \aleph_n$, so the law fails at each $\aleph_n$. For $n = 0$ the value is $\aleph_\omega$.
3. $\operatorname{cf}(\aleph_{\omega_{n + 1}}) = \aleph_{n + 1} > \aleph_n$, and the values increase. So this is an Easton function.
4. $\operatorname{cf}(\aleph_{\omega_5 + \omega}) = \aleph_0$, so the law fails at $\aleph_{\omega + 1}$.
:::

::: solution exr:east-upper-values
1. $\operatorname{cf}(\lambda) = \aleph_4$. We have $2^{\aleph_0} = \aleph_1$ and $2^{\aleph_1} = \aleph_2$. For $\mu = \aleph_2$ and $\mu = \aleph_3$ the cofinality of $\lambda$ is greater than $\mu$, so $2^\mu = \aleph_{\omega_4}$. For $\aleph_4 \le \mu < \aleph_{\omega_4}$ we have $2^\mu = \aleph_{\omega_4 + 1}$. For $\mu \ge \aleph_{\omega_4}$ we have $2^\mu = \mu^+$, and for $\mu = \aleph_{\omega_4}$ this is $\aleph_{\omega_4 + 1}$ too.
2. For $\mu < \kappa$ and for $\mu \ge \lambda$ the theorem gives $2^\mu = \mu^+$. Let $\kappa \le \mu < \lambda$. If $\mu^+ = \lambda$, then $\lambda$ is regular and $\operatorname{cf}(\lambda) > \mu$. So $2^\mu = \lambda = \mu^+$. If $\mu^+ \ne \lambda$, then $\mu^+ < \lambda \le 2^\mu$.
:::

::: solution exr:east-equal-powers
Take $\operatorname{Fn}(\omega_2 \times \omega, 2)$, which is @thm:east-one with $\kappa = \aleph_0$ and $\lambda = \aleph_2$. The cofinality of $\aleph_2$ is greater than $\aleph_0$ and $\aleph_1$. So $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$. Yes, there is a bijection, since both sets have the size $\aleph_2$ in this model.
:::

::: solution exr:east-strict
1. Let $E(\aleph_0) = \aleph_2$ and $E(\aleph_1) = \aleph_3$. This is an Easton function. By @thm:east-easton there is a model with $2^{\aleph_0} = \aleph_2 < \aleph_3 = 2^{\aleph_1}$.
2. By @thm:east-one with $\kappa = \aleph_0$ we need $\operatorname{cf}(\lambda) > \aleph_0$, and then $2^{\aleph_0} = \lambda$. For $\lambda = \aleph_1$ CH is true. For $\lambda > \aleph_1$ we have $2^{\aleph_1} = \lambda$ if $\operatorname{cf}(\lambda) > \aleph_1$, and $2^{\aleph_1} = \lambda^+$ if $\operatorname{cf}(\lambda) = \aleph_1$. So the cardinals $\lambda > \aleph_1$ of cofinality $\aleph_1$ are the ones to use. The least is $\aleph_{\omega_1}$. It gives $2^{\aleph_0} = \aleph_{\omega_1}$ and $2^{\aleph_1} = \aleph_{\omega_1 + 1}$.
:::

::: solution exr:east-size
1. The proof of @thm:east-easton shows $|\mathbb{P}_E^{\le \lambda}| \le \nu$ with $\nu = E(\lambda)$. For $\alpha < E(\lambda)$ let $p_\alpha$ have the domain $\{\lambda\}$ and the value $p_\alpha(\lambda) = \{((\alpha, 0), 0)\}$. These are $E(\lambda)$ different conditions.
2. *Upper bound.* A condition is determined by its support, which is one of $2^{\aleph_0} = \aleph_1$ sets, and by its pieces. The piece at $\aleph_n$ is an element of a set of size $\aleph_{n + 2}$. So there are at most $\aleph_1 \cdot \aleph_\omega^{\aleph_0}$ conditions, and by GCH this is $\aleph_{\omega + 1}$. *Lower bound.* There is no uncountable regular limit cardinal here, so each support is allowed. For each function $h$ with $h(n) < \omega_{n + 2}$ let $p_h(\aleph_n) = \{((h(n), 0), 0)\}$. The number of these $h$ is $\prod_n \aleph_{n + 2}$. By @thm:cof-konig this is greater than $\sum_n \aleph_{n + 1} = \aleph_\omega$.
:::

::: solution exr:east-constant
1. Let $E(\aleph_n) = \aleph_{\omega + 1}$ for all $n \in \omega$. The function is constant, and $\aleph_{\omega + 1}$ is regular and greater than each $\aleph_n$. So it is an Easton function, and @thm:east-easton gives the model. The cardinal $\aleph_{\omega + 1}$ is regular and not in the domain. Its power is the least $\nu > \aleph_{\omega + 1}$ with cofinality greater than $\aleph_{\omega + 1}$. This is $\aleph_{\omega + 2}$.
2. $2^{<\aleph_\omega} = \aleph_{\omega + 1} = 2^{\aleph_0}$. By @eq:east-singular-power we get $2^{\aleph_\omega} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_{\omega + 1}$. This needs no information about the model.
:::

::: solution exr:east-strong-limit
$\kappa$ is a limit cardinal of cofinality $\omega_1$. If it is singular, then @thm:east-silver gives $2^\kappa = \kappa^+$. It is singular: a regular $\kappa$ would be $\omega_1$, and this is not a strong limit cardinal. By @thm:cof-power-cof we have $\kappa^+ \le \kappa^{\aleph_1} \le \kappa^\kappa = 2^\kappa = \kappa^+$.

A function from $\omega$ to $\kappa$ is bounded, since $\operatorname{cf}(\kappa) > \omega$. So $\kappa^{\aleph_0} \le \sum_{\alpha < \kappa} |\alpha|^{\aleph_0}$. Each term is at most $2^{\mu}$ for an infinite $\mu < \kappa$, and hence less than $\kappa$. So the sum is at most $\kappa$.
:::

::: solution exr:east-konig-check
First, $\operatorname{cf}(\aleph_\pi) > \aleph_\beta$. In step 2.1 the value is one from the table, which passed step 1, or a cardinal chosen with this property. In step 2.2 it is $\aleph_\sigma$ with this property, or the regular cardinal $\aleph_{\sigma + 1}$ with $\sigma \ge \beta$.

- *Step 3 answers.* Then $\alpha \le \pi$ and the answer is $\pi$. We have $\operatorname{cf}(\aleph_\pi) > \aleph_\beta = \operatorname{cf}(\aleph_\alpha)$, so $\pi \ne \alpha$. Hence $\pi > \alpha$.
- *Step 4 answers.* Here $\aleph_\beta = \operatorname{cf}(\aleph_\alpha)$ is not less than $\operatorname{cf}(\aleph_\alpha)$. So the answer is $\alpha + 1$.
:::

::: solution exr:east-gimel
1. For regular $\kappa$ we have $\kappa^{\operatorname{cf}(\kappa)} = \kappa^\kappa = 2^\kappa$.
2. By @eq:east-singular-power we have $2^\kappa = \rho^{\operatorname{cf}(\kappa)}$. In the first case take $\mu < \kappa$ with $\mu \ge \operatorname{cf}(\kappa)$ and $2^\mu = \rho$. Then $\rho^{\operatorname{cf}(\kappa)} = 2^\mu = \rho$. In the second case $\rho$ is the supremum of the values $2^{\kappa_\alpha}$ for a cofinal sequence of length $\operatorname{cf}(\kappa)$, and it is none of them. So $\operatorname{cf}(\rho) = \operatorname{cf}(\kappa)$, and $2^\kappa = \rho^{\operatorname{cf}(\rho)}$.

By induction on $\kappa$ this gives $2^\kappa$ from the gimel function: when we come to $\kappa$ we know $2^\mu$ for all $\mu < \kappa$, and so we know $\rho$ and the case.
:::

::: solution exr:east-count-lists
1. The program `Allowed` in `examples/F9/easton` tests a list, and `Lists(4, 6)` goes through all $6^4 = 1296$ lists. It finds 90.
2. A good list for $\aleph_0, \dots, \aleph_{n + 1}$ with the last index $v$ comes from a good list with a last index $u \le v$, and the second law asks for $v > n + 1$. So $a_{n + 1}(v) = \sum_{u \le v} a_n(u)$ if $v > n + 1$, and $a_{n + 1}(v) = 0$ if not. The first row is $a_0(v) = 1$.

| $v$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $a_0(v)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $a_1(v)$ | 0 | 2 | 3 | 4 | 5 | 6 |
| $a_2(v)$ | 0 | 0 | 5 | 9 | 14 | 20 |
| $a_3(v)$ | 0 | 0 | 0 | 14 | 28 | 48 |

The sum of the last row is $14 + 28 + 48 = 90$.
:::

::: solution exr:east-inaccessible
1. Let $E$ have the domain $\{\theta\}$ and the value $E(\theta) = \theta^{++}$. The value is regular and greater than $\theta$. So this is an Easton function. By @thm:east-easton cardinals and cofinalities are preserved, and $2^\theta = \theta^{++}$ in $M[G]$. The poset is $\theta$-closed in $M$. So cardinals $\mu < \theta$ have no new subsets, and $2^\mu = \mu^+$ is true as in $M$. Hence GCH fails at $\theta$ and nowhere below. The cardinal $\theta$ is still regular, uncountable and a strong limit cardinal, so it is inaccessible. Let $\mu < \theta$ be inaccessible in $M[G]$. Then $\mu$ is regular in $M$, and $2^\eta < \mu$ for $\eta < \mu$ is also true in $M$. So $\mu$ would be inaccessible in $M$. This is impossible, and $\theta$ is the first one.
2. Yes. Cardinals and cofinalities are preserved, so $\theta$ is regular and uncountable in $M[G]$. Let $\mu < \theta$. Then there is a regular $\kappa$ with $\mu \le \kappa < \theta$, and $2^\mu \le 2^\kappa = \kappa^{++} < \theta$. So $\theta$ is a strong limit cardinal. It is not in the domain of $E$. By part 3 of the theorem $2^\theta$ is the least $\nu > \theta$ with $\operatorname{cf}(\nu) > \theta$ and $\nu \ge \kappa^{++}$ for all regular $\kappa < \theta$. This is $\theta^+$.
:::

::: solution exr:east-class-countable
1. Let $\alpha > 0$ be an ordinal of $M$, and let $g_\alpha(n) = \bigcup G(\alpha, n)$. The conditions that are defined at $(\alpha, n)$ are dense. So $g_\alpha$ is a function from $\omega$ to $\alpha$. For $\gamma < \alpha$ the conditions $p$ with $p(\alpha, n) = \gamma$ for some $n$ are dense. So $g_\alpha$ is onto $\alpha$. It is in $M[G]$, because the set of all pairs of the name for $(n, \gamma)$ and the condition $\{((\alpha, n), \gamma)\}$ is a name for it. The ordinals of $M[G]$ are those of $M$, since the rank of the value of a name is at most the rank of the name.
2. Let $\mathbb{P}_\beta$ be the set of all $p \in \mathbb{P}$ with $\operatorname{dom}(p) \subseteq \beta \times \omega$. This is a set in $M$. Let $D \in M$ be dense in $\mathbb{P}_\beta$. The class of all $p \in \mathbb{P}$ whose restriction to $\beta \times \omega$ is in $D$ is dense in $\mathbb{P}$, and it is definable. So $G$ meets it, and $G_\beta$ meets $D$. Thus $G_\beta$ is generic on $\mathbb{P}_\beta$ over $M$, and $M[G_\beta]$ is a model of ZFC by @thm:fnam-zfc. A name $\tau \in M$ is a set. So all conditions in it, and in the names inside it, are in one $\mathbb{P}_\beta$, and the value of $\tau$ is in $M[G_\beta]$. So $M[G] = \bigcup_\beta M[G_\beta]$.
3. Suppose that $X \in M[G]$ is the set of all subsets of $\omega$ that are in $M[G]$. Then $X \in M[G_\beta]$ for some $\beta$. This model is transitive, so all elements of $X$ are in $M[G_\beta]$. Let $\delta$ be the first uncountable ordinal of $M[G_\beta]$. By part 1 there is a function $g_\delta$ from $\omega$ onto $\delta$ in $M[G]$. Let $R$ be the set of all pairs $(m, n)$ with $g_\delta(m) < g_\delta(n)$. By a bijection of $\omega \times \omega$ and $\omega$ in $M$ we code $R$ as a subset of $\omega$. The code is in $M[G]$, so it is in $X$, and $R \in M[G_\beta]$. In $M[G_\beta]$ the relation $R$ gives a map from $\omega$ onto an ordinal. We identify $m$ and $n$ if neither $(m, n)$ nor $(n, m)$ is in $R$, and we send $n$ to the order type of its predecessors. This is the map $g_\delta$. So $\delta$ is countable in $M[G_\beta]$, a contradiction.
:::

::: solution exr:east-silver-two
Let $\kappa = \aleph_{\omega_1}$, $\theta = \omega_1$ and $\kappa_\alpha = \aleph_\alpha$. The sequence is continuous, and $2^\mu < \kappa$ for all $\mu < \kappa$.

*Lemma.* Let $F$ be an almost disjoint family of functions $f$ with $f(\alpha) \in A_\alpha$, and let $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha^{++}\}$ be stationary. Then $|F| \le \kappa^{++}$.

*Proof.* We can assume $A_\alpha \subseteq \kappa_\alpha^{++}$ for $\alpha \in S$. We define $F_{f, T}$ and $F_f$ as in the proof of @lem:east-next-values. For $\alpha \in T$ the values $g(\alpha) \le f(\alpha)$ with $g \in F_{f, T}$ lie in a set of size at most $\kappa_\alpha^+$. So that lemma gives $|F_{f, T}| \le \kappa^+$, and $|F_f| \le 2^\theta \cdot \kappa^+ = \kappa^+$. Suppose $|F| > \kappa^{++}$, and let $F' \subseteq F$ have size $\kappa^{++}$. Then $\bigcup_{f \in F'} F_f$ has size at most $\kappa^{++}$, and there is a $g \in F$ outside. For each $f \in F'$ the set $\{\alpha \in S : g(\alpha) \le f(\alpha)\}$ is not stationary. So $f(\alpha) < g(\alpha)$ on a stationary set, and $f \in F_g$. Hence $\kappa^{++} = |F'| \le |F_g| \le \kappa^+$, a contradiction.

*The result.* The functions $f_X(\alpha) = X \cap \kappa_\alpha$ for $X \subseteq \kappa$ are almost disjoint. Their values at $\alpha$ are in $\mathcal{P}(\kappa_\alpha)$, which has size $\aleph_{\alpha + 2} = \kappa_\alpha^{++}$. So $2^\kappa \le \kappa^{++} = \aleph_{\omega_1 + 2}$.
:::

::: solution exr:east-increasing
1. Write $B = \bigcup_n B_n$ with $B_0 \subseteq B_1 \subseteq \dots$ and $|B_n| \le \aleph_n$. Let $g(0) = 0$, and for $n \ge 1$ let $g(n)$ be the supremum of $f(n) + 1$ over all $f \in B_{n - 1}$. These are at most $\aleph_{n - 1}$ ordinals below the regular cardinal $\omega_n$, so $g(n) < \omega_n$. If $f \in B_m$, then $f \in B_{n - 1}$ for all $n > m$. So $f(n) < g(n)$ for all $n > m$.
2. We use recursion on $\xi$. Let $f_\eta$ be given for all $\eta < \xi$, where $\xi < \omega_{\omega + 1}$. The set $B = \{f_\eta : \eta < \xi\}$ has at most $\aleph_\omega$ elements. Part 1 gives a function $f_\xi$ with $f_\eta <^* f_\xi$ for all $\eta < \xi$.
3. $|\Pi| \le \aleph_\omega^{\aleph_0} \le 2^{\aleph_\omega} = \aleph_{\omega + 1}$. Let $(h_\xi)_{\xi < \omega_{\omega + 1}}$ be a list of all elements of $\Pi$, with repetitions if necessary. In part 2 we take $B = \{f_\eta : \eta < \xi\} \cup \{h_\xi\}$. Then $h_\xi <^* f_\xi$ for each $\xi$.
4. Let $(f_\xi)$ be the sequence of Shelah, and suppose $|C| \le \aleph_\omega$. For each $h \in C$ choose $\xi(h)$ with $h <^* f_{\xi(h)}$. The cardinal $\aleph_{\omega + 1}$ is regular, so there is a $\xi < \omega_{\omega + 1}$ with $\xi(h) \le \xi$ for all $h \in C$. By the choice of $C$ there is an $h \in C$ with $f_\xi <^* h$. Then $f_\xi <^* h <^* f_{\xi(h)}$, and $f_{\xi(h)}$ is $f_\xi$ or $<^* f_\xi$. So $f_\xi <^* f_\xi$, which is impossible. The book of Shelah [@shelah1994] proves the existence of the sequence, and much more on such products.
:::

::: solution exr:east-lean
```lean
import Mathlib.SetTheory.Cardinal.Cofinality.Ordinal

open Cardinal Ordinal

theorem law_of_order {κ μ : Cardinal} (h : κ ≤ μ) :
    (2 : Cardinal) ^ κ ≤ 2 ^ μ :=
  power_le_power_left two_ne_zero h

theorem law_of_cofinality {κ : Cardinal} (h : ℵ₀ ≤ κ) :
    κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two

example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have h1 := law_of_cofinality le_rfl
  rw [h, ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0] at h1
  exact lt_irrefl _ h1
```

In Mathlib the type of all cardinals is `Cardinal`. Its cofinality function `cof` takes an ordinal, so we write `.ord.cof`, where `ord` gives the first ordinal of the size $2^\kappa$. The law of order is one lemma of Mathlib, and so is the law of cofinality. The condition of the second one is that $\kappa$ is infinite. For the last claim we suppose $2^{\aleph_0} = \aleph_\omega$. Then `h1` says $\aleph_0 < \operatorname{cf}(2^{\aleph_0})$, and we rewrite the right side: `ord_aleph` turns it into the cofinality of $\omega_\omega$, `cof_omega` into that of $\omega$, and `cof_omega0` into $\aleph_0$. So `h1` becomes $\aleph_0 < \aleph_0$.
:::
