---
title: Steps down
---

In the free game the player chooses. For a program, or for a formula that describes the game, a fixed rule is better: the state $\alpha$ and one number $n$ determine the next state. From a successor $\alpha + 1$ the next state is $\alpha$. From a limit such as $\omega^\omega$ there is no largest smaller ordinal, so we must fix one for each $n$. This section makes a choice for all limits below $\varepsilon_0$, and the rest of the book uses it. Then it answers a question: which codes does one meet on the way down?

## A sequence for each limit

Each code $\alpha \ne 0$ has a last term. Write $\alpha = \gamma + \omega^\delta$, where $\omega^\delta$ is the last term and $\gamma$ is the sum of the others. If $\delta = 0$, the last term is $1$, and $\alpha = \gamma + 1$ is a successor. If $\delta > 0$, then $\alpha$ is a limit.

::: definition def:onot-fundamental-sequence (Fundamental sequence) {lean="none: planned in math3-lean with an own type of codes"}
Let $\lambda = \gamma + \omega^\delta$ be a code with the last term $\omega^\delta$ and $\delta > 0$. The **fundamental sequence** of $\lambda$ is the sequence of codes $\lambda[0], \lambda[1], \lambda[2], \dots$ with
$$ \lambda[n] = \gamma + \omega^\delta[n], \qquad \omega^{\eta + 1}[n] = \omega^\eta \cdot (n + 1), \qquad \omega^\delta[n] = \omega^{\delta[n]} \; \text{ if } \delta \text{ is a limit.} $$ {#eq:onot-fundamental}
A *step with the number* $n$ goes from $\alpha + 1$ to $\alpha$, and from a limit $\lambda$ to $\lambda[n]$. There is no step from $0$. The *walk* from $\alpha$ with the number $n$ is the sequence of codes that begins with $\alpha$ and goes on by steps with the number $n$.
:::

The third rule is a recursion on the exponent, which has fewer signs $\omega$. The sums in the definition are codes: each exponent of $\gamma$ is at least $\delta$, and the exponents in $\omega^\delta[n]$ are below $\delta$, as part 1 of @lem:onot-norm-step shows. We also write $(\alpha + 1)[n] = \alpha$ and $0[n] = 0$, so that $\alpha[n]$ has a meaning for each code. @fig:onot-fundamental has four examples.

::: figure fig:onot-fundamental {fig=f13-onot-fundamental width=1.0}
The first members of four fundamental sequences, for $\omega^2$, $\omega^2 + \omega$, $\omega^\omega$ and $\omega^{\omega + 1}$. Only the last term of a code changes. If its exponent is a successor, the sequence repeats one smaller power. If its exponent is a limit, the sequence goes on inside the exponent.
:::

::: example ex:onot-fundamental (Some members)
$\omega = \omega^{0 + 1}$, so $\omega[n] = \omega^0 \cdot (n + 1) = n + 1$. Then $\omega^\omega[n] = \omega^{\omega[n]} = \omega^{n + 1}$, and $\omega^{\omega^\omega}[2] = \omega^{\omega^3}$. For a code with more terms, $(\omega^\omega + \omega^2 \cdot 2)[1] = \omega^\omega + \omega^2 + \omega \cdot 2$.
:::

Other books take $\omega^{\eta + 1}[n] = \omega^\eta \cdot n$. Then $\omega[0] = 0$. With our choice each sequence begins one place later. This makes some formulas of Chapter 5 shorter, and it changes the values of the functions there. So compare the conventions before you compare numbers from two books.

## What a walk meets

Take $\omega^2$ and $n = 2$. The walk begins $\omega^2$, $\omega \cdot 3$, $\omega \cdot 2 + 3$, $\omega \cdot 2 + 2$, and so on: it is @eq:onot-thirteen. It jumps over $\omega \cdot 2 + 7$, and it meets $\omega + 3$. The codes that it misses are the long ones.

::: lemma lem:onot-norm-step (Walks meet all short codes) {lean="none: planned in math3-lean with an own type of codes"}
Let $\lambda$ be a limit code, let $\alpha$ and $\beta$ be codes, and let $n \in \mathbb{N}$.

1. $\lambda[n] < \lambda[n + 1] < \lambda$.
2. If $\beta < \lambda$ and $N(\beta) \le n$, then $\beta < \lambda[n]$.
3. Each walk from $\alpha$ is finite and ends with $0$. If $\beta < \alpha$ and $N(\beta) \le n$, then the walk from $\alpha$ with the number $n$ meets $\beta$.
:::

::: proof
Let $\lambda = \gamma + \omega^\delta$ with the last term $\omega^\delta$.

*Part 1.* We use induction on $N(\lambda)$. If $\delta = \eta + 1$, then $\omega^\eta \cdot (n + 1) < \omega^\eta \cdot (n + 2) < \omega^{\eta + 1}$ by @def:onot-code. If $\delta$ is a limit, the hypothesis gives $\delta[n] < \delta[n + 1] < \delta$, and the powers of $\omega$ have the same order. In both cases put $\gamma$ in front. The terms of $\gamma$ agree, and the order stays.

*Part 2.* We use induction on $N(\lambda)$ again. Let $\beta < \lambda$ and $N(\beta) \le n$.

If $\beta \le \gamma$, then $\beta \le \gamma < \gamma + \omega^\delta[n] = \lambda[n]$, since $\omega^\delta[n] > 0$.

Let $\beta > \gamma$. We claim that the code $\beta$ begins with all terms of $\gamma$. If not, then $\beta$ and $\gamma$ differ first at a place where $\gamma$ still has a term, and because of $\beta > \gamma$ the exponent of $\beta$ is larger there. Then the same place shows $\beta > \gamma + \omega^\delta = \lambda$, a contradiction. So $\beta = \gamma + \rho$, where $\rho \ne 0$ is the rest of the code. Let $\xi$ be the first exponent of $\rho$. If $\xi \ge \delta$, then $\beta \ge \lambda$. So $\xi < \delta$. All terms of $\rho$ have exponents at most $\xi$. There are at most $n$ terms, since each has a sign $\omega$ and $N(\rho) \le N(\beta) \le n$. Also $N(\xi) < N(\rho) \le n$.

- Let $\delta = \eta + 1$. Then $\xi \le \eta$, and $\rho$ has at most $n$ terms with exponents at most $\eta$. So $\rho \le \omega^\eta \cdot n < \omega^\eta \cdot (n + 1) = \omega^\delta[n]$.
- Let $\delta$ be a limit. It has a smaller norm than $\lambda$, and $\xi < \delta$ and $N(\xi) \le n$. The hypothesis gives $\xi < \delta[n]$. The first exponent of $\rho$ is smaller than $\delta[n]$, so $\rho < \omega^{\delta[n]} = \omega^\delta[n]$.

In both cases $\beta = \gamma + \rho < \gamma + \omega^\delta[n] = \lambda[n]$.

*Part 3.* Each step goes to a smaller code, by part 1. There is no infinite descending sequence of codes (@thm:onot-order-type), so the walk ends, and it can end only at $0$. Let $\beta < \alpha$ and $N(\beta) \le n$. If the walk is at a code $\zeta > \beta$, the next code is still at least $\beta$. For $\zeta = \zeta' + 1$ this holds since $\beta \le \zeta'$. For a limit $\zeta$ it holds by part 2. So the walk never jumps from above $\beta$ to below $\beta$. It begins above $\beta$ and ends at $0 \le \beta$, so it meets $\beta$.
:::

Part 2 says that the $\lambda[n]$ come as near to $\lambda$ as we want: each $\beta < \lambda$ is below $\lambda[N(\beta)]$. So $\lambda$ is the supremum of its fundamental sequence. The bound in the lemma is almost the best one. If $N(\beta) \le n + 1$, then $\rho$ has at most $n + 1$ terms, and $N(\xi) \le n$. The same proof gives $\beta \le \lambda[n]$, and the walk still meets $\beta$. With $N(\beta) = n + 2$ it can fail: the walk from $\omega$ goes to $n + 1$ and never meets $n + 2$. A program tested part 2 for all 447 pairs $\beta < \lambda$ of codes of norm at most 5 with a limit $\lambda$, for each $n$ from $N(\beta)$ to 8.

A larger number gives a walk that is at least as long, and it meets at least as much. The walk from $\alpha$ with the number $n + 1$ meets each code that the walk with the number $n$ meets. This does not follow from the lemma, since the codes on a walk can be long. @exr:onot-walks proves it, and Chapter 5 uses it.

## The walk from $\omega^\omega$

::: example ex:onot-walk (From $\omega^\omega$ with $n = 2$)
The first step replaces $\omega$ in the exponent by $3$. After it there are only finite exponents. Then a step takes the last term $\omega^{i + 1}$ and puts $\omega^i \cdot 3$. This is the game of @sec:onot-opening with three new boxes, when the player always takes a box of the smallest level. So the walk has $1 + M_3(3) = 1 + (1 + 3 \cdot 13) = 41$ steps. It begins
$$ \omega^\omega, \quad \omega^3, \quad \omega^2 \cdot 3, \quad \omega^2 \cdot 2 + \omega \cdot 3, \quad \omega^2 \cdot 2 + \omega \cdot 2 + 3, \quad \omega^2 \cdot 2 + \omega \cdot 2 + 2, \quad \dots $$
By @lem:onot-norm-step it meets all codes of norm at most 2, and they are $\omega$, $2$, $1$ and $0$. It meets more, for example $\omega^2 + 1$ after 27 steps and $\omega^2$ after 28 steps (@fig:onot-walk). It does not meet $\omega \cdot 3 + 1$, which has norm 7.
:::

::: figure fig:onot-walk {fig=f13-onot-walk width=1.0}
The walk from $\omega^\omega$ with the number $2$: 41 steps in rows from left to right. A thick frame marks the codes of norm at most $2$. @lem:onot-norm-step promises that the walk meets them.
:::

With the numbers $0$, $1$, $2$ and $3$ the walk from $\omega^\omega$ has $3$, $8$, $41$ and $342$ steps. From $\omega^{\omega^\omega}$ the walk with $n = 2$ has $11\,732\,075\,878\,616$ steps. A program found this number with no walk of that length: each term $\omega^\delta$ takes the same number of steps wherever it stands, so the lengths for the terms can be computed one after another. This is the start of Chapter 5, where the number $n$ also grows during the walk. Chapter 6 shows that Goodstein sequences and the battles with the hydra are such walks.

::: check chk:onot-fundamental

1. Compute $(\omega^{\omega^2} + \omega^\omega)[3]$ and $\omega^{\omega^2 \cdot 2}[1]$.
2. Which codes of norm at most $3$ lie below $\omega^2$? Look for them on the walk from $\omega^2$ with $n = 3$.
3. Where does the proof of part 3 use that each step goes to a smaller code?
:::
