---
title: How far does an automorphism move a uniformizer?
---

Let $\zeta$ be a root of unity of order $8$ and $L = \mathbb{Q}_2(\zeta)$. By @thm:lunr-cyclotomic this field is totally ramified of degree $4$ over $\mathbb{Q}_2$, and $\Pi = \zeta - 1$ is a uniformizer. We use the valuation $v_L$ with $v_L(\Pi) = 1$. So $v_L(2) = 4$.

The Galois group has the four elements $\sigma_1, \sigma_3, \sigma_5, \sigma_7$ with $\sigma_a(\zeta) = \zeta^a$. How far does $\sigma_a$ move $\Pi$? We have
$$ \sigma_a(\Pi) - \Pi = \zeta^a - \zeta = \zeta(\zeta^{a - 1} - 1) . $$ {#eq:lrmg-opening}
For $a = 3$ this is $\zeta(\zeta^2 - 1)$. The number $i = \zeta^2$ satisfies $(i - 1)^2 = -2i$, so $v_L(i - 1) = 2$. For $a = 7$ we get $\zeta(\zeta^6 - 1)$, and $\zeta^6 = -i$ gives the same valuation $2$. For $a = 5$ we have $\zeta^4 = -1$, so the difference is $-2\zeta$, of valuation $4$.

So $\sigma_5$ is nearer to the identity than $\sigma_3$ and $\sigma_7$. @fig:lrmg-opening shows the four conjugates of $\zeta$ as the ends of a tree.

::: figure fig:lrmg-opening {fig=t5-lrmg-opening width=0.95}
The four roots of $x^4 + 1$ in $\mathbb{Q}_2(\zeta_8)$. Two roots separate at the level that is the valuation $v_L$ of their difference. The two roots in each of the pairs $\{\zeta, \zeta^5\}$ and $\{\zeta^3, \zeta^7\}$ separate at level $4$, and the two pairs separate at level $2$. All four roots are in the class of $1$, because they agree modulo $\Pi$.
:::

What do these numbers say about $\sigma_a$ on the other elements? Each $y \in \mathcal{O}_L$ is a polynomial in $\Pi$ with coefficients in $\mathbb{Z}_2$. So $\sigma_a(y) - y$ is divisible by $\sigma_a(\Pi) - \Pi$. Hence $\sigma_3$ and $\sigma_7$ are the identity on the ring $\mathcal{O}_L/\Pi^2$ and not on $\mathcal{O}_L/\Pi^3$. The automorphism $\sigma_5$ is the identity even on $\mathcal{O}_L/\Pi^4$, and not on $\mathcal{O}_L/\Pi^5$.

Compare this with a tame extension. For $L = \mathbb{Q}_3(\sqrt3)$ and $\Pi = \sqrt3$ the automorphism maps $\Pi$ to $-\Pi$. The difference $-2\Pi$ has the valuation $1$, so $\sigma$ is not the identity on $\mathcal{O}_L/\Pi^2$. An unramified extension is still further from this: the Frobenius automorphism moves elements of the residue field.

So the group $G = \operatorname{Gal}(L/K)$ has a chain of subgroups. The first one contains the automorphisms that are trivial on the residue field, the next one those that are trivial modulo $\Pi^2$, and so on. The later the chain becomes trivial, the deeper is the ramification. This chapter studies this chain. Four questions lead us.

1. What are the quotients of the chain? The answer shows that $G$ is solvable (@sec:lrmg-quotients).
2. How does the chain behave for a field $M$ with $K \subseteq M \subseteq L$? It is easy for the subgroup $\operatorname{Gal}(L/M)$. For the quotient group the numbers must be changed (@sec:lrmg-herbrand).
3. What does the chain say about norms from $L$ to $K$ (@sec:lrmg-norm-index)?
4. How can we find the chain from a polynomial (@sec:lrmg-computing)?

The group itself can hide the difference. The field $\mathbb{Q}_2(\sqrt5, \sqrt3)$ has the same group $\mathbb{Z}/2 \times \mathbb{Z}/2$ as $\mathbb{Q}_2(\zeta_8)$. But its chain is not the same, because it contains the unramified field $\mathbb{Q}_2(\sqrt5)$.

::: check chk:lrmg-opening
1. Compute $v_L(\sigma(\Pi) - \Pi)$ for $L = \mathbb{Q}_2(\sqrt2)$, $\Pi = \sqrt2$ and the automorphism $\sigma \neq 1$.
2. Let $L = \mathbb{Q}_2(\zeta_8)$. Find the sum of the numbers $v_L(\sigma_a(\Pi) - \Pi)$ for $a = 3, 5, 7$, and compare it with $v_L(g'(\Pi))$ for the minimal polynomial $g(x)$ of $\Pi$.
3. Is $\sigma_3\sigma_7$ nearer to the identity than $\sigma_3$?
:::
