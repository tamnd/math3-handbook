---
title: Cohen's theorem
---

To show that a ring is Noetherian we must find finitely many generators for every ideal. Cohen proved that the primes are enough [@cohen1950]. The idea is to look at an ideal that is as large as possible among the bad ones, and to show that it must be prime.

::: theorem thm:nart-cohen (Cohen's theorem)
A ring $A$ is Noetherian exactly when every prime ideal of $A$ is finitely generated.
:::

::: proof
One direction holds by the definition. For the other, suppose that $A$ is not Noetherian, so the set $\Sigma$ of the ideals that are not finitely generated is not empty. We find a prime in $\Sigma$, in two steps; the details are @exr:nart-cohen.

First, $\Sigma$ has a maximal element. Let $(I_j)$ be a chain in $\Sigma$ and $I = \bigcup_j I_j$. If $I$ had generators $c_1, \dots, c_m$, all of them would lie in one $I_j$, and then $I_j = I$ would be finitely generated. So $I \in \Sigma$, and Zorn's lemma gives a maximal element $P$ of $\Sigma$.

Second, $P$ is prime. It is proper, since $A = (1)$ is finitely generated and so does not lie in $\Sigma$. Suppose $a, b \notin P$ and $ab \in P$. The ideal $P + (a)$ is larger than $P$, so it has finitely many generators, say $p_1, \dots, p_n \in P$ and $a$. The ideal $(P : a) = \{ x \in A : xa \in P \}$ contains $P$ and $b$, so it has finitely many generators too. Then
$$ P = (p_1, \dots, p_n) + a \, (P : a) , $$ {#eq:nart-cohen}
and the right side has finitely many generators, a contradiction.
:::

::: lean thm:nart-cohen
:::

@fig:nart-cohen shows the first step in $k[x_1, x_2, \dots]$. The ideal $J_1$ of the even variables is not finitely generated, and adding the odd variables one at a time gives a rising chain of such ideals. Its union is $\mathfrak{m} = (x_1, x_2, \dots)$, which has no finite set of generators either. Here $\mathfrak{m}$ is maximal among all proper ideals, and it is a prime that is not finitely generated, as the theorem predicts.

::: figure fig:nart-cohen {fig=a7-nart-cohen width=0.95}
A rising chain of ideals of $k[x_1, x_2, \dots]$ that are not finitely generated. A filled dot means that the variable lies in the ideal of its row. Row $J_1$ holds the even variables, and each row adds one odd variable. The union $\mathfrak{m}$ of the chain holds every variable.
:::

The same two steps work for principal ideals. A union of a chain of ideals that are not principal is not principal, by the argument above with $m = 1$. In the second step there is a small twist.

::: proposition prop:nart-principal-primes (Principal primes)
If every prime ideal of $A$ is principal, then every ideal of $A$ is principal.
:::

::: proof
Suppose not, and let $P$ be maximal among the ideals that are not principal, by Zorn's lemma as above. Then $P \neq A$. We show that $P$ is prime, which contradicts the hypothesis. Suppose $a, b \notin P$ and $ab \in P$. The ideal $P + (a)$ is larger than $P$, so $P + (a) = (c)$. Let $J = (P : c)$. Write $c = p + ra$ with $p \in P$; then $bc = bp + rab \in P$, so $J$ contains $P$ and $b$. So $J$ is larger than $P$ and $J = (d)$. We claim $P = cJ$. Here $cJ \subseteq P$ by the definition of $J$. If $x \in P \subseteq (c)$, then $x = yc$ with $yc \in P$, so $y \in J$ and $x \in cJ$. So $P = (cd)$ is principal, a contradiction. Hence $P$ is prime.
:::

::: lean prop:nart-principal-primes
:::

So a domain in which every prime is principal is a principal ideal domain. In $k[x, y]$ the test fails at the prime $(x, y)$. If $(x, y) = (f)$, then $f$ divides $x$ and $y$, so $f$ is a unit, while $(x, y)$ is proper.

::: check chk:nart-cohen
1. In the proof of @thm:nart-cohen, why does $(P : a)$ contain $P$?
2. Show that the ideal $J_1 = (x_2, x_4, x_6, \dots)$ of $k[x_1, x_2, \dots]$ is not finitely generated.
3. Find a prime of $\mathbb{Z}[x]$ that is not principal.
:::
