---
title: Easton's lemma
---

Two properties of posets have kept our cardinals. A chain condition preserves large cardinals, and closure preserves small ones. In a product $\mathbb{P} \times \mathbb{Q}$ one factor can have the first property and the other factor the second one. We force with one of them. Does the other one keep its property in the new model?

For closure we saw that the answer can be no. The poset $\mathbb{P}_1$ of the last section is $\omega_1$-closed in $M$ and not in $M[G]$. But what we need from closure is only its consequence, that no short new functions appear. This consequence survives. Easton proved this lemma for his theorem [@easton1970]. We fix an infinite cardinal $\lambda$ of $M$ and write $\lambda^+$ for the next cardinal in $M$. Recall the index of closure from @def:pcar-closed: in a $\lambda^+$-closed poset each decreasing sequence of length at most $\lambda$ has a lower bound.

::: lemma lem:east-easton (Easton's lemma)
Let $\lambda$ be an infinite cardinal of $M$. Let $\mathbb{P}, \mathbb{Q} \in M$ be forcing posets such that in $M$ the poset $\mathbb{P}$ has the $\lambda^+$-chain condition and $\mathbb{Q}$ is $\lambda^+$-closed. Let $G \times H$ be generic on $\mathbb{P} \times \mathbb{Q}$ over $M$.

1. $\mathbb{P}$ has the $\lambda^+$-chain condition in $M[H]$.
2. Each function from $\lambda$ to the ordinals that is in $M[G][H]$ is in $M[G]$. In particular $\lambda$ has the same subsets in $M[G][H]$ and in $M[G]$.
:::

::: figure fig:east-lemma {fig=f9-east-lemma width=0.9}
What each factor keeps after the other one. From $M$ to $M[H]$ the poset $\mathbb{Q}$ is $\lambda^+$-closed, and $\mathbb{P}$ keeps its chain condition. From $M$ to $M[G]$ the poset $\mathbb{P}$ has the $\lambda^+$-cc. After it $\mathbb{Q}$ can lose its closure, but it adds no new function on $\lambda$.
:::

::: proof
*Part 1.* The ordinal $\lambda^+$ of $M$ is still a cardinal in $M[H]$, by @thm:pcar-closed. Suppose that in $M[H]$ there is an antichain of $\mathbb{P}$ of this size. Then there is an injective function $a : \lambda^+ \to \mathbb{P}$ in $M[H]$ with pairwise incompatible values. Let $\dot a$ be a name for $a$. Some $q_0 \in H$ forces that $\dot a$ is such a function.

We work in $M$ and build a decreasing sequence $(q_\xi)_{\xi < \lambda^+}$ below $q_0$ and conditions $a_\xi \in \mathbb{P}$ such that
$$ q_\xi \Vdash \dot a(\check \xi) = \check a_\xi . $$
At the step $\xi$ we have a decreasing sequence $(q_\eta)_{\eta < \xi}$ of length less than $\lambda^+$. It has a lower bound, because $\mathbb{Q}$ is $\lambda^+$-closed. (For $\xi = 0$ take $q_0$ itself as the bound, and call the new condition again $q_0$.) By @lem:fnam-decide there is a condition below this bound that decides the value of $\dot a(\check \xi)$. We take it as $q_\xi$ and the value as $a_\xi$. The recursion is in $M$, since forcing is definable in $M$ and $M$ satisfies the axiom of choice.

Let $\eta < \xi < \lambda^+$. Then $q_\xi$ forces $\dot a(\check \eta) = \check a_\eta$ and $\dot a(\check \xi) = \check a_\xi$, and it forces that these two values are incompatible in $\mathbb{P}$. Two conditions of $\mathbb{P}$ are compatible in a generic extension if and only if they are compatible in $M$. So $a_\eta$ and $a_\xi$ are incompatible in $M$. The conditions $a_\xi$ form an antichain of size $\lambda^+$ in $M$, a contradiction.

*Part 2.* Let $f \in M[G][H]$ be a function from $\lambda$ to the ordinals. Its range is a set, so $f : \lambda \to \theta$ for some ordinal $\theta$. Let $\dot f$ be a name for $f$ with respect to $\mathbb{P} \times \mathbb{Q}$. Some $(p_0, q_0) \in G \times H$ forces that $\dot f$ is a function from $\check \lambda$ to $\check \theta$. We look for one condition $q \in H$ such that after $q$ the filter $G$ decides all values of $\dot f$.

*What we want.* Let $D$ be the set of all $q \in \mathbb{Q}$ for which there are sequences $(A_\xi)_{\xi < \lambda}$ and $(h_\xi)_{\xi < \lambda}$ in $M$ with these properties for each $\xi < \lambda$.

- $A_\xi$ is an antichain in $\mathbb{P}$ of conditions $p \le p_0$, and it is maximal: each $r \le p_0$ is compatible with an element of $A_\xi$.
- $h_\xi$ is a function from $A_\xi$ to $\theta$. If $p \in A_\xi$ and $\alpha = h_\xi(p)$, then $(p, q) \Vdash \dot f(\check \xi) = \check \alpha$.

The set $D$ is in $M$, by @thm:fnam-definability. We show that $D$ is dense below $q_0$.

*One value.* Let $\xi < \lambda$ and $q_1 \le q_0$. We find a $q^* \le q_1$ and one pair $(A_\xi, h_\xi)$ with these two properties for $q^*$. In $M$ we choose by recursion on $\zeta$ conditions $p_\zeta \in \mathbb{P}$ and $r_\zeta \in \mathbb{Q}$ and ordinals $\alpha_\zeta < \theta$. Suppose that they are chosen for all $\eta < \zeta$, where $\zeta < \lambda^+$. The conditions $p_\eta \le p_0$ are pairwise incompatible, and the sequence $(r_\eta)_{\eta < \zeta}$ is decreasing below $q_1$. There are two cases.

- Some $p \le p_0$ is incompatible with $p_\eta$ for all $\eta < \zeta$. By closure there is a lower bound $r \le q_1$ of the conditions $r_\eta$. We extend $(p, r)$ to a condition $(p_\zeta, r_\zeta)$ that decides $\dot f(\check \xi)$, and we let $\alpha_\zeta$ be the value. Then $p_\zeta$ is incompatible with all earlier $p_\eta$.
- There is no such $p$. Then the recursion stops at $\zeta$.

The recursion stops at some $\zeta < \lambda^+$. If not, then $\{p_\zeta : \zeta < \lambda^+\}$ would be an antichain of size $\lambda^+$ in $\mathbb{P}$, against the chain condition. Let $\zeta$ be the stage at which it stops, let $A_\xi = \{p_\eta : \eta < \zeta\}$, and let $h_\xi(p_\eta) = \alpha_\eta$. The antichain $A_\xi$ is maximal below $p_0$, since the second case is true. The sequence $(r_\eta)_{\eta < \zeta}$ has length less than $\lambda^+$. So it has a lower bound $q^* \le q_1$. For each $\eta < \zeta$ we have $(p_\eta, q^*) \le (p_\eta, r_\eta)$. Hence $(p_\eta, q^*)$ forces $\dot f(\check \xi) = \check \alpha_\eta$.

*All values.* Let $q_1 \le q_0$. In $M$ we build a decreasing sequence $(s_\xi)_{\xi < \lambda}$ below $q_1$. At the step $\xi$ we take a lower bound of the conditions $s_\eta$ with $\eta < \xi$. Below this bound the last paragraph gives a condition $s_\xi$ with a pair $(A_\xi, h_\xi)$. At the end the sequence has length $\lambda$, and by closure it has a lower bound $q$. Smaller conditions force more, so $q$ and the pairs $(A_\xi, h_\xi)$ show that $q \in D$. So $D$ is dense below $q_0$.

*The function in $M[G]$.* Since $H$ is generic and $q_0 \in H$, there is a $q \in H \cap D$. Fix the sequences $(A_\xi)$ and $(h_\xi)$ of $q$ in $M$. Since $p_0 \in G$, the filter $G$ meets each $A_\xi$ in exactly one element $p$, by @lem:fpos-maximal-antichain and @prop:fpos-dense-below. Then $(p, q) \in G \times H$, and so $f(\xi) = h_\xi(p)$. This describes $f$ from $G$ and two sequences of $M$. So $f \in M[G]$. A subset of $\lambda$ is given by its characteristic function, and the last claim follows.
:::

Where did we use the two hypotheses? In "one value" the closure works along a sequence whose length we do not know at the start. The chain condition promises that it is less than $\lambda^+$. In "all values" the closure works along a sequence of length $\lambda$. Nowhere did we need that $\lambda$ is regular. So the lemma is also true for $\lambda = \aleph_\omega$ and the poset properties with $\aleph_{\omega + 1}$.

::: remark rem:east-second-proof (A shorter proof of part 2 from part 1)
Let $f : \lambda \to \theta$ be in $M[H][G]$. By part 1 we can work over $M[H]$, where $\mathbb{P}$ has the $\lambda^+$-cc. So in $M[H]$ there are maximal antichains $A_\xi$ of $\mathbb{P}$ and functions $h_\xi$ on them as in the proof, and each $A_\xi$ has at most $\lambda$ elements. We can code all this by one function from $\lambda \times \lambda$ to $\mathbb{P} \times \theta$. This is a function on a set of size $\lambda$ in $M[H]$, and $\mathbb{Q}$ is $\lambda^+$-closed. By @thm:pcar-closed the function is in $M$. So $f \in M[G]$. The proof above has the advantage that one sees what $q$ does.
:::

## Back to two cardinals

Take $\lambda = \aleph_0$, and the posets $\mathbb{P}_0$ and $\mathbb{P}_1$ of @prop:east-order. The first one has the ccc, which is the $\aleph_1$-chain condition. The second one is $\omega_1$-closed in $M$. Part 2 of the lemma says that all reals of $M[G \times H]$ are in $M[G]$. So $\mathbb{P}_1$ adds no reals to $M[G]$. We also get $2^{\aleph_0} = \aleph_3$ from @thm:east-one for $M[G]$, without a second count.

For larger cardinals this division of work is what we want. The values of $2^\mu$ for $\mu \le \lambda$ come from the factor with the chain condition, and the closed factor does not disturb them.

::: example ex:east-lemma-needs (The chain condition is needed)
Let $\lambda = \aleph_0$, let $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$ and let $\mathbb{Q} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$. Then $\mathbb{Q}$ is $\omega_1$-closed in $M$. But $\mathbb{P}$ has an antichain of size $\aleph_1$: the conditions $\{(0, \alpha)\}$ for $\alpha < \omega_1$. We show that part 2 fails.

In $M[G]$ the ordinal $\omega_1^M$ is countable. So there are ordinals $\gamma_0 < \gamma_1 < \dots$ in $M[G]$ with supremum $\omega_1^M$. Let $g : \omega_1^M \to 2$ be the union of $H$, and let $y(n) = g(\gamma_n)$. We claim that $y \notin M[G]$. Let $x \in 2^\omega \cap M[G]$. A condition $q \in \mathbb{Q}$ is countable in $M$, so its domain is bounded in $\omega_1^M$, and some $\gamma_n$ is above the bound. We extend $q$ by the value $1 - x(n)$ at $\gamma_n$. So the conditions that force $y \ne x$ are dense. This dense set is in $M[G]$, and $H$ is generic over $M[G]$. Hence $y \ne x$. So $\mathbb{Q}$ adds a new real to $M[G]$, although it adds no real to $M$.
:::

::: check chk:east-lemma
1. Which step of the proof of part 2 fails in @ex:east-lemma-needs?
2. Let $\mathbb{P}$ have the ccc and let $\mathbb{Q}$ be $\sigma$-closed in $M$. Is $\omega_1^M$ a cardinal in $M[G \times H]$?
3. Can $M[G][H]$ have new functions from $\lambda^+$ to $2$ that are not in $M[G]$? Give an example with the posets of @prop:east-order.
4. In part 1 the recursion has $\lambda^+$ steps, and $\mathbb{Q}$ need not have lower bounds for sequences of this length. Why is this no problem?
:::
