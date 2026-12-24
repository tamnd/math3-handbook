---
title: Easton's theorem
---

All tools are ready. We force with the Easton product over a model of GCH. At each regular $\lambda$ we cut it into two parts and apply Easton's lemma. First we write down what the last two sections give together.

::: corollary cor:east-low (Functions on λ come from the lower part)
Let GCH be true in $M$, let $E \in M$ be an Easton function in $M$, and let $G$ be generic on $\mathbb{P} = \mathbb{P}_E^M$ over $M$. Let $\lambda$ be an infinite regular cardinal of $M$, and let $G^{\le \lambda} = G \cap \mathbb{P}^{\le \lambda}$. Then each function from $\lambda$ to the ordinals that is in $M[G]$ is in $M[G^{\le \lambda}]$.
:::

::: proof
By part 1 of @lem:east-split we can write $G$ as $G^{\le \lambda} \times G^{> \lambda}$. This filter is generic on $\mathbb{P}^{\le \lambda} \times \mathbb{P}^{> \lambda}$ over $M$. By parts 2 and 3 the two factors satisfy the hypotheses of @lem:east-easton. Part 2 of that lemma is the claim.
:::

The theorem answers the question of Section 8.1. It also gives the value at the regular cardinals about which $E$ says nothing.

::: theorem thm:east-easton (Easton)
Let GCH be true in $M$, let $E \in M$ be an Easton function in $M$, and let $G$ be generic on $\mathbb{P} = \mathbb{P}_E^M$ over $M$.

1. $M$ and $M[G]$ have the same cardinals and the same cofinalities.
2. For each $\kappa \in \operatorname{dom}(E)$ we have $2^\kappa = E(\kappa)$ in $M[G]$.
3. Let $\kappa$ be an infinite regular cardinal that is not in $\operatorname{dom}(E)$. Then $2^\kappa$ in $M[G]$ is the least cardinal $\nu > \kappa$ with $\operatorname{cf}(\nu) > \kappa$ and $\nu \ge E(\mu)$ for all $\mu \in \operatorname{dom}(E)$ with $\mu < \kappa$.
:::

The name **Easton's theorem** is used for this theorem, and also for its form with a class of cardinals in the next section.

::: proof
*Part 1.* It is enough to show that each uncountable regular cardinal $\delta$ of $M$ is regular in $M[G]$. Then all successor cardinals of $M$ are preserved, and limits of cardinals are cardinals. If $\operatorname{cf}^M(\gamma) = \delta$, then $\gamma$ has in $M[G]$ the same cofinality as $\delta$, and this is $\delta$.

Suppose that $\delta$ is not regular in $M[G]$, and let $\lambda = \operatorname{cf}^{M[G]}(\delta) < \delta$. Then $\lambda$ is an infinite regular cardinal in $M[G]$, and hence also in the smaller model $M$. Let $f : \lambda \to \delta$ be a function in $M[G]$ with unbounded range. By @cor:east-low we have $f \in M[G^{\le \lambda}]$. By @lem:east-split the poset $\mathbb{P}^{\le \lambda}$ has the $\lambda^+$-chain condition in $M$. The cardinal $\delta$ is regular in $M$, and $\delta \ge \lambda^+$. So $\delta$ is regular in $M[G^{\le \lambda}]$, by @thm:pcar-cc. This contradicts $f$.

*Parts 2 and 3.* Let $\kappa$ be an infinite regular cardinal. In $M$ let $\nu$ be the least cardinal with
$$ \nu > \kappa, \qquad \operatorname{cf}(\nu) > \kappa, \qquad \nu \ge E(\mu) \text{ for all } \mu \in \operatorname{dom}(E) \text{ with } \mu \le \kappa . $$ {#eq:east-next}
There are such cardinals, since the successor of a large cardinal is one. If $\kappa \in \operatorname{dom}(E)$, then $\nu = E(\kappa)$: the cardinal $E(\kappa)$ has the three properties, and the third one gives $\nu \ge E(\kappa)$. If $\kappa \notin \operatorname{dom}(E)$, then $\nu$ is the cardinal of part 3. So we have to show $2^\kappa = \nu$ in $M[G]$. By part 1 the properties of $\nu$ mean the same in $M$ and in $M[G]$.

*The upper bound.* By @cor:east-low all subsets of $\kappa$ in $M[G]$ are in $M[G^{\le \kappa}]$. We count them there. If $\operatorname{dom}(E)$ has no element $\mu \le \kappa$, then the lower part is trivial, and $M[G^{\le \kappa}] = M$. In this case $\nu = \kappa^+$, and this is $2^\kappa$ in $M$.

In the other case we work in $M$ and count the conditions of $\mathbb{P}^{\le \kappa}$. As in the proof of @lem:east-split, a condition $p$ gives a function $\hat p$ of size less than $\kappa$ on the set $I$ of triples $(\mu, \alpha, \xi)$ with $\mu \in \operatorname{dom}(E)$, $\mu \le \kappa$, $\alpha < E(\mu)$ and $\xi < \mu$. Since all $E(\mu)$ are at most $\nu$, we have $|I| \le \nu$. By @prop:cof-gch-powers and $\operatorname{cf}(\nu) > \kappa$ we have $\nu^\kappa = \nu$. So there are at most $\nu$ functions $\hat p$. The condition $p$ is determined by $\hat p$ and $\operatorname{dom}(p)$, and there are at most $2^\kappa = \kappa^+ \le \nu$ domains. Hence $|\mathbb{P}^{\le \kappa}| \le \nu$. This poset has the $\kappa^+$-chain condition. By @prop:pcar-power-bound, $M[G^{\le \kappa}]$ satisfies $2^\kappa \le |\nu^\kappa| = \nu$. So the same is true in $M[G]$.

*The lower bound.* Let $\mu \in \operatorname{dom}(E)$ with $\mu \le \kappa$. Let $g_\mu$ be the union of all $p(\mu)$ with $p \in G$ and $\mu \in \operatorname{dom}(p)$. Let $\alpha < \beta < E(\mu)$. A piece $p(\mu)$ has fewer than $\mu$ elements, so we can extend it at a new place $\xi < \mu$ by the values 0 at $(\alpha, \xi)$ and 1 at $(\beta, \xi)$. So the conditions that make the rows $\alpha$ and $\beta$ different are dense, and $g_\mu$ has $E(\mu)$ different rows. In the same way $g_\mu$ is defined on all of $E(\mu) \times \mu$. By part 1 the ordinal $E(\mu)$ is a cardinal in $M[G]$. So $2^\kappa \ge 2^\mu \ge E(\mu)$ in $M[G]$. By the theorem of Cantor and the law of cofinality, $2^\kappa$ has all three properties in @eq:east-next. Hence $2^\kappa \ge \nu$.
:::

Note that part 1 contains the successors of singular cardinals. For example, $\aleph_{\omega + 1}$ is preserved, although there is no lower part at $\aleph_\omega$. If its cofinality became $\aleph_n$, then the cut at $\aleph_n$ would give the contradiction.

::: example ex:east-lists-true (The lists of Section 8.1)
Let $M$ be a model of GCH.

- The list $(3, 5, 5, 7)$. The theorem gives $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ and $2^{\aleph_3} = \aleph_7$. By part 3 we also get $2^{\aleph_n} = \aleph_7$ for $n = 4, 5, 6$ and $2^{\aleph_n} = \aleph_{n + 1}$ for $n \ge 7$.
- The two values of Section 8.3. For $E(\aleph_0) = \aleph_3$ and $E(\aleph_1) = \aleph_5$ the powers of $\aleph_0, \dots, \aleph_5$ are $\aleph_3, \aleph_5, \aleph_5, \aleph_5, \aleph_5, \aleph_6$. This agrees with @prop:east-order.
- The list $(\omega + 1, \omega + 1, \omega + 1, \omega + 1)$. Here $2^{\aleph_n} = \aleph_{\omega + 1}$ for $n \le 3$, and by part 3 for all $n \in \omega$. The next regular cardinal is $\aleph_{\omega + 1}$, and its power is $\aleph_{\omega + 2}$.
- The list $(\omega_1, \omega_1 + 1, \omega_1 + 1, \omega_1 + 1)$. We can also start with less. Let $E$ have the domain $\{\aleph_0\}$ and the value $E(\aleph_0) = \aleph_{\omega_1}$. By part 3 the value $2^{\aleph_1}$ is the least $\nu \ge \aleph_{\omega_1}$ with $\operatorname{cf}(\nu) > \aleph_1$. This is $\aleph_{\omega_1 + 1}$.
:::

## Where does GCH fail first?

::: example ex:east-first-failure (The first failure of GCH in four models)
In each of these models we look for the least infinite cardinal $\kappa$ with $2^\kappa \ne \kappa^+$. We force over a model of GCH.

| Easton function | First failure of GCH |
|---|---|
| $E(\aleph_0) = \aleph_3$, $E(\aleph_1) = \aleph_5$ | $\aleph_0$ |
| $E(\aleph_3) = \aleph_5$ | $\aleph_3$ |
| $E(\aleph_{\omega + 1}) = \aleph_{\omega + 3}$ | $\aleph_{\omega + 1}$ |
| $E(\aleph_1) = \aleph_2$, $E(\aleph_2) = \aleph_{\omega_1 + 1}$ | $\aleph_2$ |

In the third row the powers $2^{\aleph_n} = \aleph_{n + 1}$ and also $2^{\aleph_\omega} = \aleph_{\omega + 1}$ are as in GCH. The poset has one coordinate and is $\aleph_{\omega + 1}$-closed. So by @thm:pcar-closed no cardinal up to $\aleph_\omega$ gets a new subset.
:::

Can the first failure be a singular cardinal? In the models of Easton it cannot, since @prop:east-singular will give $2^\kappa = \kappa^+$ at a singular $\kappa$ if GCH holds below $\kappa$. For other models the question is much harder. Section 8.8 comes back to it.

## The theorem as a result on consistency

@thm:east-easton starts from a countable transitive model. As in Chapter 6, we want a statement that assumes only that ZFC is consistent. Then $E$ must be given by a formula. A formula can define different sets in different models. We read it in $\mathbf{L}$, since $\mathbf{L}$ does not change when we force.

::: corollary cor:east-consistency (Consistency form)
Let $\varepsilon(x, y)$ be a formula such that ZFC and $\mathbf{V} = \mathbf{L}$ prove: "the pairs $(x, y)$ with $\varepsilon(x, y)$ form a set, and this set is an Easton function". If ZFC is consistent, then ZFC is also consistent with the following two sentences together.

- $\mathbf{L}$ and $\mathbf{V}$ have the same cardinals.
- If $\varepsilon(\kappa, \nu)$ is true in $\mathbf{L}$, then $2^\kappa = \nu$.
:::

::: proof
We use @thm:fnam-consistency with ZFC and $\mathbf{V} = \mathbf{L}$ as the theory of the ground model. This theory is consistent if ZFC is, by @thm:gchl-consistency, and it proves GCH. Let $M$ be a countable transitive model of a long enough finite part of this theory. The formula $\varepsilon$ defines an Easton function $E \in M$ in $M$. Let $G$ be generic on $\mathbb{P}_E^M$ over $M$.

The models $M$ and $M[G]$ have the same ordinals. So they have the same constructible sets (@prop:cstr-l-absolute), and $\mathbf{L}$ in the sense of $M[G]$ is $M$. By @thm:east-easton the model $M[G]$ has the same cardinals as $M$, and $2^\kappa = E(\kappa)$ is true in it for $\kappa \in \operatorname{dom}(E)$. So both sentences are true in $M[G]$.
:::

If $\varepsilon$ speaks about a list of indices such as $(3, 5, 5, 7)$, we can forget $\mathbf{L}$ in the result. The two models have the same cardinals, so $\aleph_n$ is the same cardinal in both. So if ZFC is consistent, then it is consistent that $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ and $2^{\aleph_3} = \aleph_7$. The same is true for each list of four natural numbers that satisfies the two laws, and also for a rule such as $2^{\aleph_n} = \aleph_{n + 2}$ for all $n \in \omega$.

This answers the question at the start. For the cardinals $\aleph_0$ to $\aleph_3$ the two laws are the only restriction on finite indices that ZFC proves, if ZFC is consistent. @rem:cof-easton in Volume F3 stated this theorem without a proof, and here is the proof that it promised for a set of regular cardinals. The remark also speaks about all regular cardinals at one time. This is the subject of the next section.

::: check chk:east-theorem
1. Let $E(\aleph_0) = \aleph_2$ and $E(\aleph_2) = \aleph_{\omega_3}$. Find $2^{\aleph_1}$, $2^{\aleph_3}$ and $2^{\aleph_4}$ in $M[G]$.
2. Which part of the proof uses that the values of $E$ do not decrease?
3. Is $\mathbb{P}_E$ a poset with the $\theta$-chain condition for some cardinal $\theta$? Find one from the size of the poset.
4. Let $E(\aleph_{\omega + 1}) = \aleph_{\omega + 3}$ be the only value. Why are all $2^{\aleph_n}$ as in $M$?
:::
