---
title: What can the powers be?
---

For each infinite cardinal $\kappa$ there is a cardinal $2^\kappa$, the size of $\mathcal{P}(\kappa)$. The class function that sends each infinite cardinal $\kappa$ to $2^\kappa$ is the **continuum function**. GCH (@def:cof-gch) says that it sends each cardinal to its successor. Without GCH we know less. What do we know?

## A game with four values

Play this game. Choose four infinite cardinals. Then try to find a model of ZFC in which they are the values
$$ 2^{\aleph_0}, \quad 2^{\aleph_1}, \quad 2^{\aleph_2}, \quad 2^{\aleph_3} . $$
We write a choice as a list of four indices. The list $(1, 2, 3, 4)$ means $2^{\aleph_0} = \aleph_1$, $2^{\aleph_1} = \aleph_2$ and so on. So it is the list of GCH. The list $(3, 5, 5, 7)$ means $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ and $2^{\aleph_3} = \aleph_7$.

Some lists lose at once. For $(4, 3, 4, 5)$ we would need $2^{\aleph_1} < 2^{\aleph_0}$, but each subset of $\omega$ is a subset of $\omega_1$. For $(2, 2, 2, 4)$ we would need $2^{\aleph_2} = \aleph_2$, against Cantor. Two laws contain all reasons of this kind.

::: proposition prop:east-laws (The two laws)
Let $\kappa$ and $\lambda$ be infinite cardinals.

1. If $\kappa \le \lambda$, then $2^\kappa \le 2^\lambda$.
2. $\operatorname{cf}(2^\kappa) > \kappa$.
:::

::: proof
*Part 1.* If $\kappa \le \lambda$, then $\mathcal{P}(\kappa) \subseteq \mathcal{P}(\lambda)$. *Part 2* is @cor:cof-cof-power.
:::

We call them the law of order and the law of cofinality. They hold for all infinite cardinals, regular and singular. The law of cofinality contains the theorem of Cantor: if $\mu$ is an infinite cardinal, then $\operatorname{cf}(\mu) \le \mu$, so $\operatorname{cf}(\mu) > \kappa$ gives $\mu > \kappa$.

What does the second law say about an index? By @prop:cof-aleph-omega we have $\operatorname{cf}(\aleph_\alpha) = \operatorname{cf}(\alpha)$ for a limit ordinal $\alpha$. For $\alpha = 0$ and for a successor $\alpha$ the cardinal $\aleph_\alpha$ is regular (@thm:cof-successor-regular). So we can read off which values the law allows at $\aleph_n$.

| Value | Its cofinality | Allowed for $2^{\aleph_n}$ if |
|---|---|---|
| $\aleph_m$ | $\aleph_m$ | $m > n$ |
| $\aleph_\omega$ | $\aleph_0$ | never |
| $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | always |
| $\aleph_{\omega_1}$ | $\aleph_1$ | $n = 0$ |
| $\aleph_{\omega_2}$ | $\aleph_2$ | $n \le 1$ |
| $\aleph_{\omega_1 + \omega}$ | $\aleph_0$ | never |

::: figure fig:east-laws {fig=f9-east-laws width=0.9}
Which values can $2^{\aleph_n}$ have? Each column belongs to one $n$. A cell with a cross is forbidden by the law of cofinality. The dots show the list $(3, 5, 5, 7)$. The shaded cells are forbidden by the law of order as soon as we know the dot in the column before.
:::

::: example ex:east-lists (Four lists)
We test four lists with the two laws. @fig:east-laws shows the first one.

- $(3, 5, 5, 7)$. The indices do not decrease. At the place $n$ the law of cofinality asks for an index greater than $n$, and $3 > 0$, $5 > 1$, $5 > 2$, $7 > 3$. Both laws are satisfied.
- $(\omega + 1, \omega + 1, \omega + 1, \omega + 1)$. The four values are equal, so the law of order holds. The cardinal $\aleph_{\omega + 1}$ is regular and greater than $\aleph_3$, so the law of cofinality holds.
- $(\omega, 5, 5, 7)$. This list breaks both laws. We have $\operatorname{cf}(\aleph_\omega) = \aleph_0$, so $\aleph_\omega$ cannot be $2^{\aleph_0}$. Also $\aleph_\omega > \aleph_5$, so the values decrease.
- $(\omega_1, \omega_1, \omega_1 + 1, \omega_1 + 1)$. The first value is allowed, since $\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1 > \aleph_0$. The second one is not, since the law asks for a cofinality greater than $\aleph_1$. The list $(\omega_1, \omega_1 + 1, \omega_1 + 1, \omega_1 + 1)$ satisfies both laws.
:::

If all four indices are finite, then the test needs no cofinalities. The list must not decrease, and the index at the place $n$ must be greater than $n$. So there are finitely many good lists with indices up to a given bound. In @exr:east-count-lists you count those with indices from 1 to 6, and a program checks the number.

## What we ask

A list that breaks a law is impossible in each model of ZFC. If a list satisfies both laws, is there a model for it? The laws do not say this. There could be a third law that nobody has found yet, for example "if $2^{\aleph_0} = 2^{\aleph_1}$, then $2^{\aleph_1} = 2^{\aleph_2}$".

There is none, not for four cardinals and not for all regular cardinals together. This is the main theorem of the chapter. A plan for the regular cardinals is a function $E$, and the model comes from one poset that depends on $E$. We go there in three steps. First we change one value (Section 8.2). Then we change two values, and learn what can go wrong (Section 8.3). Then we find the reason why the changes at different cardinals do not disturb each other (Section 8.4).

For singular cardinals the two laws are not all. Suppose for example that $2^{\aleph_n} = \aleph_{n + 2}$ for each $n$. The laws would allow $2^{\aleph_\omega} = \aleph_{\omega + 7}$. We will see that in the models of Easton $2^{\aleph_\omega} = \aleph_{\omega + 1}$. For singular cardinals of uncountable cofinality there is a third law in ZFC itself. It is Silver's theorem, which Section 8.8 proves.

## Conventions

In this chapter $M$ is a countable transitive model of ZFC. As before, a smaller condition is a stronger one, and $\mathbb{1}$ is the largest condition. We often work with GCH in $M$. Such an $M$ exists if there is any countable transitive model of ZFC, since the class $\mathbf{L}$ of $M$ is one (@thm:gchl-gch). Words such as "cardinal", "regular" and $2^\kappa$ depend on the model, so we name the model. When $M$ and $M[G]$ have the same cardinals and cofinalities, the first two words mean the same in both, and we can drop it.

One consequence of GCH is used in every section. If $\kappa$ is regular, then $2^{<\kappa} = \kappa$, where $2^{<\kappa}$ is the supremum of $2^\mu$ for the cardinals $\mu < \kappa$, as in @eq:pcar-weak-power. For $\kappa = \omega$ this is true without GCH. For $\kappa > \omega$ each $2^\mu = \mu^+$ with infinite $\mu < \kappa$ is at most $\kappa$, and the supremum of the cardinals $\mu^+$ is $\kappa$.

::: check chk:east-opening
1. Which of the lists $(2, 2, 3, 4)$, $(1, 3, 2, 5)$, $(1, 2, \omega, \omega + 1)$ and $(1, \omega_2, \omega_2 + 1, \omega_2 + 1)$ satisfy both laws?
2. Can $2^{\aleph_0} = \aleph_{\omega_1 \cdot 2}$ be excluded by the two laws? Can $2^{\aleph_1} = \aleph_{\omega_1 \cdot 2}$?
3. Let $2^{\aleph_4} = \aleph_5$. What can $2^{\aleph_0}$ be?
4. Find infinite cardinals $\kappa < \lambda$ such that the law of cofinality at $\lambda$ gives more information on the value $2^\kappa = 2^\lambda$ than the law at $\kappa$.
:::
