---
title: The hydra and Peano arithmetic
---

Each battle ends, and the proof used a descent of ordinals below $\varepsilon_0$. After Section 6.3 you can guess what comes. We look for one strategy whose battles are walks, compare the length with the Hardy hierarchy, and choose hydras for which the length is too large for $\mathsf{PA}$.

## The head on the right

We say that a hydra is *in order* if at each node the ordinals of the children do not go up from left to right. Each hydra can be brought into order without a change of its ordinal. Then it looks like its code: the branches at the root are the terms $\omega^{\alpha_1} + \dots + \omega^{\alpha_k}$, from left to right.

The *head on the right* is found from the root by going to the last child again and again. Let Hercules cut this head at stage $n$, in a hydra in order with the code $\alpha \ne 0$. What is the next hydra? We show:
$$ \text{it is in order, and its code is } \beta \text{ if } \alpha = \beta + 1, \text{ and } \alpha[n] \text{ if } \alpha \text{ is a limit.} $$ {#eq:indp-right-cut}
Let $\alpha = \gamma + \omega^\delta$ with the last term $\omega^\delta$. The proof is by induction on the height of the hydra, and it follows the three cases of @def:onot-fundamental-sequence.

- If $\delta = 0$, the last branch is a head on the root. It goes, nothing grows, and $\gamma$ is left.
- If $\delta = \eta + 1$, the last child of the last branch is the head, and the grandparent is the root. The branch loses its head and has the code $\eta$. With the $n$ new copies there are $n + 1$ branches with the code $\eta$. So the code is $\gamma + \omega^\eta \cdot (n + 1) = \alpha[n]$. These branches stand on the right, and $\eta$ is smaller than all exponents of $\gamma$, so the hydra is in order.
- If $\delta$ is a limit, the grandparent of the head is inside the last branch. So the cut is a cut in this branch, seen as a hydra of its own, and by the hypothesis its code becomes $\delta[n]$. The new code is $\gamma + \omega^{\delta[n]} = \alpha[n]$. Since $\delta[n] < \delta$, the hydra is in order.

So the battle is a walk on codes, and the number of the stage grows in each step:
$$ (\beta + 1, \; n) \; \longrightarrow \; (\beta, \; n + 1) , \qquad (\lambda, \; n) \; \longrightarrow \; (\lambda[n], \; n + 1) \; \text{ for a limit } \lambda . $$ {#eq:indp-battle-step}
Compare this with the steps of Hardy in @eq:ptot-hardy-step. There is one difference: the number grows also at a limit step. That makes the battle longer.

Begin a battle at stage $n$ with the hydra in order of the code $\alpha$, and let Hercules always cut the head on the right. Let $B_\alpha(n)$ be the stage at which only the root is left. (In the sections before, the letter $B$ with a base as index was the bump. In this section the index is always a code, and $B_\alpha(n)$ is always a stage.) The number of steps is $B_\alpha(n) - n$. By @eq:indp-battle-step,
$$ B_0(n) = n , \qquad B_{\beta + 1}(n) = B_\beta(n + 1) , \qquad B_\lambda(n) = B_{\lambda[n]}(n + 1) . $$ {#eq:indp-battle}

::: example ex:indp-battle-lengths (Lengths)
For $\omega$ we get $B_\omega(n) = B_{n + 1}(n + 1) = 2n + 2$. In a battle with $\omega \cdot c$ the terms are used up one after another from the right, and each of them takes the stage from $n$ to $2n + 2$. If we add 2, this is a doubling: $2n + 4 = 2(n + 2)$. So
$$ B_{\omega \cdot c}(n) = 2^c (n + 2) - 2 , \qquad B_{\omega^2}(n) = B_{\omega \cdot (n + 1)}(n + 1) = 2^{n + 1} (n + 3) - 2 . $$ {#eq:indp-battle-omega}
From stage 1 the battles with the hydras $2$, $\omega$, $\omega + 1$, $\omega^2$ and $\omega^\omega$ take $2$, $3$, $5$, $13$ and $37$ steps. The battle with $\omega^2$ from the stages $1, \dots, 5$ gives this table.

| First stage $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| Steps $B_{\omega^2}(n) - n$ | $13$ | $36$ | $91$ | $218$ | $505$ |
| $H_{\omega^2}(n) - n$ | $6$ | $21$ | $60$ | $155$ | $378$ |

The battle with $\omega^\omega$ goes to $\omega^2$ at stage 2, and $1 + 36 = 37$. What if it begins at stage 2? Then the hydra is $\omega^3$ at stage 3 and $\omega^2 \cdot 4$ at stage 4. Four times a term $\omega^2$ has to be used up. The first one ends at stage $B_{\omega^2}(4) = 222$, the second one at stage $225 \cdot 2^{223} - 2$, and there are two more. @fig:indp-hydra-lengths shows the lengths that one can still draw.
:::

::: figure fig:indp-hydra-lengths {fig=f13-indp-hydra-lengths width=0.95}
The number of steps of battles from the stages 1 to 5, on a logarithmic scale. The hydras are $\omega$, $\omega \cdot 2$, $\omega \cdot 3$ and $\omega^2$. For the first three the length grows by the same amount from stage to stage. For $\omega^2$ it is more than doubled each time.
:::

In the second row of the table the numbers are smaller. This holds in general:
$$ B_\alpha(n) \ge H_\alpha(n) \quad \text{for all codes } \alpha \text{ and all } n . $$ {#eq:indp-battle-hardy}
We prove it by induction on $\alpha$, for all $n$ together. For $\alpha = 0$ both sides are $n$. For a successor, $B_{\beta + 1}(n) = B_\beta(n + 1) \ge H_\beta(n + 1) = H_{\beta + 1}(n)$. For a limit $\lambda$,
$$ B_\lambda(n) = B_{\lambda[n]}(n + 1) \ge H_{\lambda[n]}(n + 1) > H_{\lambda[n]}(n) = H_\lambda(n) . $$
The first inequality is the hypothesis for $\lambda[n] < \lambda$ and the number $n + 1$. The second one is part 1 of @lem:ptot-hardy-monotone.

## The unprovable sentence

A hydra is a finite object with a code number, and so is a battle with finitely many steps. A cut is a primitive recursive operation on code numbers. So "the battle from $h$ at stage 1 with the head on the right is over after $k$ steps" is a formula $r(h, k) = 0$ of $\mathsf{PRA}$ without quantifiers. The sentence
$$ \forall h \, \exists k \; r(h, k) = 0 $$ {#eq:indp-hydra-right}
says that Hercules wins all battles from stage 1 with this strategy. For all strategies together we use the finite bound of the last section. *For each hydra $h$ there is a number $k$ such that each battle from $h$ at stage 1 is over after at most $k$ steps*. This is also a sentence of arithmetic, since the battles with $k$ steps are finitely many finite objects.

::: theorem thm:indp-hydra-unprovable (The hydra and $\mathsf{PA}$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $h_n$ be the hydra in order with the code $e_{n + 1} + n$: a path with $n + 3$ edges, and to the right of it $n$ heads on the root. The battle from $h_n$ at stage 1 with the head on the right ends at a stage larger than $F_{\varepsilon_0}(n)$.

The sentence @eq:indp-hydra-right is true, and $\mathsf{PA}$ does not prove it. The sentence for all strategies is true, and $\mathsf{PA}$ does not prove it.
:::

::: proof
The first $n$ steps cut the $n$ heads on the root, and nothing grows. Then the stage is $n + 1$ and the code is $e_{n + 1} = \omega^{e_n}$. By @eq:indp-battle-hardy and @thm:ptot-hardy the battle ends at the stage
$$ B_{e_{n + 1}}(n + 1) \ge H_{\omega^{e_n}}(n + 1) = F_{e_n}(n + 1) > F_{e_n}(n) = F_{\varepsilon_0}(n) , $$
where the last inequality is part 2 of @thm:ptot-domination.

Suppose that $\mathsf{PA}$ proves @eq:indp-hydra-right. Then it proves $\forall n \, \exists k \; r(\hat{h}(n), k) = 0$, where the function sign $\hat{h}$ gives the code number of $h_n$. By @lem:ptot-search the program that searches for $k$ and gives out $k + 1$ is provably total in $\mathsf{PA}$. After $k$ steps the stage is $k + 1$. So the output is at least the stage at which the battle ends, and it is larger than $F_{\varepsilon_0}(n)$ for each $n$. This contradicts parts 1 and 2 of @cor:ptot-epsilon, as in the proof of @thm:indp-goodstein.

If $\mathsf{PA}$ proved the sentence for all strategies, it would prove @eq:indp-hydra-right too, because the head on the right is one of the choices. $\mathsf{PA}$ can check this. Both sentences are true: the first one by @thm:indp-hydra-ends, the second one by the argument with the finite tree of all battles.
:::

The $n$ heads on the right have the task that the second tower had in @thm:indp-goodstein. They let the clock run until the stage is larger than $n$. Only then the large tree is touched.

For one single hydra $h$ the situation is as for one single Goodstein sequence. Let $\alpha$ be the ordinal of $h$. $\mathsf{PA}$ proves the laws of the natural sum (@prop:onot-arithmetization), and so it proves that each cut makes the ordinal smaller. Then $\mathrm{TI}(\alpha + 1, A)$ for a suitable formula $A$ shows that each battle from $h$ ends. What $\mathsf{PA}$ does not have is one proof for all hydras.

Look at the height. For all hydras of height at most 2, that is, for the ordinals below $\omega^\omega$, one proof is enough, because all these ordinals are below one code. The same is true for height 3, for height 4 and for each other fixed height. The strength of $\mathsf{PA}$ is used up only when the height is not bounded.

::: check chk:indp-hydra-unprovable

1. Follow the battle with the hydra $\omega + 1$ from stage 1 by @eq:indp-battle-step.
2. Compute $B_{\omega \cdot 2 + 1}(1)$ with @eq:indp-battle-omega.
3. Where would the proof of @eq:indp-battle-hardy fail if we compared the hydra with $H$ at a larger number, that is, $B_\alpha(n)$ with $H_\alpha(n + 1)$?
4. Hercules always cuts the head on the left of a hydra in order. Does @eq:indp-right-cut tell you something about this battle?
:::
