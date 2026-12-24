---
title: The theorems of Artin and Brauer
---

Cyclic subgroups are the easiest subgroups, since their characters are known. Can each character of $G$ be written with characters induced from cyclic subgroups? Take $G = V_4$. Its cyclic subgroups are $1$ and three subgroups $\langle a \rangle$ of order $2$, and each character induced from them has an even degree. So the trivial character is not an integer combination of them. With rational coefficients it is:
$$ 1 = \tfrac{1}{2}\Bigl(\sum_{a \ne 1}\operatorname{Ind}_{\langle a \rangle}^{V_4}1 - \operatorname{Ind}_1^{V_4}1\Bigr), $$
since the sum is $6$ at $1$ and $2$ elsewhere, and $\operatorname{Ind}_1 1$ is $4$ at $1$ and $0$ elsewhere.

## Artin's theorem

::: theorem thm:indr-artin (Artin's induction theorem) {lean="none: Artin's induction theorem is not in Mathlib, and its proof is long and left to a later pass"}
Let $\chi$ be a character of $G$. Then $|G|\chi$ is an integer combination of characters $\operatorname{Ind}_A^G\lambda$, where $A$ is a cyclic subgroup of $G$ and $\lambda$ is a linear character of $A$. So $\chi$ is a rational combination of such characters.
:::

We call this result **Artin's induction theorem**. The proof builds the trivial character first, and then multiplies by $\chi$.

::: proof
For a cyclic group $A$, let $\theta_A(x) = |A|$ if $x$ generates $A$, and $\theta_A(x) = 0$ otherwise. For $B \le A$ and $x \in A$, the class formula gives $\operatorname{Ind}_B^A\theta_B(x) = [A : B]\theta_B(x)$ when $x \in B$, and $0$ otherwise, since $A$ is abelian. This is $|A|$ exactly when $x$ generates $B$. Each $x$ generates exactly one subgroup of $A$, so
$$ |A| \cdot 1_A = \sum_{B \le A}\operatorname{Ind}_B^A\theta_B. $$
We show that $\theta_A \in R(A)$ by induction on $|A|$. For $A = 1$, $\theta_A = 1$. In general, $\theta_A = |A| \cdot 1_A - \sum_{B < A}\operatorname{Ind}_B^A\theta_B$, and each term is in $R(A)$, since $\operatorname{Ind}$ sends characters to characters.

Now let $g \in G$. By the definition, $\operatorname{Ind}_A^G\theta_A(g)$ is the number of $x \in G$ such that $x^{-1}gx$ generates $A$. For each $x$, the element $x^{-1}gx$ generates exactly one cyclic subgroup. So
$$ |G| \cdot 1_G = \sum_{A}\operatorname{Ind}_A^G\theta_A, $$
with the sum over the cyclic subgroups of $G$. Multiply by $\chi$ and use @prop:indr-push-pull:
$$ |G|\chi = \sum_A \operatorname{Ind}_A^G(\theta_A \cdot \operatorname{Res}\chi). $$
Each $\theta_A \cdot \operatorname{Res}\chi$ lies in $R(A)$, since a product of characters is a character. Each element of $R(A)$ is an integer combination of linear characters of $A$, by @thm:rgal-abelian-degree-one. Since $\operatorname{Ind}$ is linear, the claim follows.
:::

@fig:indr-artin follows the proof for $\operatorname{sgn}$ on $S_3$. On the subgroups of order $2$, $\theta_{C_2} \cdot \operatorname{Res}\operatorname{sgn} = 0, -2$ is $\varepsilon - 1$. On $C_3$, $\theta_{C_3} = 0, 3, 3$ is $2 - \lambda - \bar\lambda$, and $\operatorname{sgn} = 1$ there. The five induced characters add up to $6\operatorname{sgn}$.

::: figure fig:indr-artin {fig=a8-indr-artin width=0.95}
The proof of Artin's theorem for $\chi = \operatorname{sgn}$ of $S_3$, on the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$. Each bar chart is one term $\operatorname{Ind}_A(\theta_A \cdot \operatorname{Res}\operatorname{sgn})$: $6, 0, 0$ from $A = 1$, three times $0, -2, 0$ from the subgroups of order $2$, and $0, 0, 6$ from $C_3$. Their sum is $6, -6, 6 = 6\operatorname{sgn}$.
:::

## Brauer's theorem

The denominators in Artin's theorem cannot be avoided with cyclic subgroups, as $V_4$ shows. Brauer showed that a slightly larger family of subgroups gives integer coefficients. A group $E$ is elementary if $E = C \times P$, where $P$ is a $p$-group for a prime $p$ and $C$ is cyclic of order prime to $p$.

::: theorem thm:indr-brauer (Brauer's induction theorem) {lean="none: Brauer's induction theorem is not in Mathlib, and its proof is long and left to a later pass"}
Each character of $G$ is an integer combination of characters $\operatorname{Ind}_E^G\lambda$, where $E$ is an elementary subgroup of $G$ and $\lambda$ is a linear character of $E$.
:::

We call this result **Brauer's induction theorem**, and we do not prove it here. A proof is in [@serre1977, Chapter 10]. @exr:indr-brauer-reduction does the first step: it reduces the theorem to the trivial character, and to one prime at a time.

The coefficients may be negative, so the theorem writes $\chi$ as a virtual character, not as a sum. For $V_4$, the group itself is elementary, and $1 = \operatorname{Ind}_{V_4}^{V_4}1$. For $S_3$, the subgroups $C_2$ and $C_3$ are elementary, and
$$ \operatorname{sgn} = \operatorname{Ind}_{C_2}^{S_3}\varepsilon - \operatorname{Ind}_{C_3}^{S_3}\lambda = (3, -1, 0) - (2, 0, -1). $$

Let $m$ be the exponent of $G$. The linear characters of the subgroups take their values in $\mathbb{Q}(\zeta_m)$. Brauer's theorem implies that each representation of $G$ is equivalent to one with all matrix entries in $\mathbb{Q}(\zeta_m)$ [@serre1977, Section 12.3].

::: check chk:indr-artin-brauer
1. Show that $S_3$ is not elementary.
2. Let $C_4 = \langle g \rangle$, and let $\lambda_2(g) = -1$. Show that $\theta_{C_4} = 2 \cdot 1 - 2\lambda_2$.
3. In the proof of Artin's theorem, why does $\operatorname{Ind}_B^A\theta_B$ lie in $R(A)$ when $\theta_B \in R(B)$?
:::
