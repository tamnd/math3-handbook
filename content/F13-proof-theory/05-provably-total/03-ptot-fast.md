---
title: The fast-growing hierarchy
---

The row $F_0, F_1, F_2, \dots$ of @sec:ptot-opening has two rules: add 1, and repeat. The third rule comes in at the limits. For a limit $\lambda$ no function stands directly before $F_\lambda$. But $\lambda$ has a fundamental sequence $\lambda[0] < \lambda[1] < \dots$ (@def:onot-fundamental-sequence), and we let the input $n$ choose the member $\lambda[n]$.

::: definition def:ptot-fast-growing (Fast-growing hierarchy) {lean="none: planned in math3-lean on the codes of Chapter 3, because the function of Mathlib repeats n times"}
The **fast-growing hierarchy** is the family of functions $F_\alpha \colon \mathbb{N} \to \mathbb{N}$, one for each code $\alpha$ below $\varepsilon_0$, with
$$ F_0(n) = n + 1 , \qquad F_{\alpha + 1}(n) = F_\alpha^{(n + 1)}(n) , \qquad F_\lambda(n) = F_{\lambda[n]}(n) \; \text{ for a limit } \lambda . $$ {#eq:ptot-fast}
Here $f^{(k)}$ is $f$ repeated $k$ times, so $f^{(0)}(n) = n$ and $f^{(k + 1)}(n) = f(f^{(k)}(n))$.
:::

This is a recursion on $\alpha$, since $\alpha < \alpha + 1$ and $\lambda[n] < \lambda$. The members of the fundamental sequences are those of Chapter 3: $\omega[n] = n + 1$, $\omega^{\eta + 1}[n] = \omega^\eta \cdot (n + 1)$ and $\omega^\delta[n] = \omega^{\delta[n]}$ for a limit $\delta$, and only the last term of a sum changes. So $F_\omega(n) = F_{n + 1}(n)$.

::: example ex:ptot-values (The first values)
By @exr:ptot-formulas, $F_1(n) = 2n + 1$ and $F_2(n) = 2^{n + 1}(n + 1) - 1$. So we get the following values.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $F_0(n)$ | 1 | 2 | 3 | 4 | 5 | 6 |
| $F_1(n)$ | 1 | 3 | 5 | 7 | 9 | 11 |
| $F_2(n)$ | 1 | 7 | 23 | 63 | 159 | 383 |

$F_3(n)$ repeats $F_2$. We have $F_3(0) = F_2(0) = 1$ and $F_3(1) = F_2(F_2(1)) = F_2(7) = 2047$. For $n = 2$ there are three repetitions: $F_2(2) = 23$, then $F_2(23) = 402\,653\,183$, and then
$$ F_3(2) = 402\,653\,184 \cdot 2^{402\,653\,184} - 1 = 3 \cdot 2^{402\,653\,211} - 1 , $$ {#eq:ptot-f3-of-2}
because $402\,653\,184 = 3 \cdot 2^{27}$. This is a number with $121\,210\,695$ digits. For $n = 3$ the first two of four repetitions give $63$ and $F_2(63) = 2^{70} - 1$. So $F_3(3)$ has more than $2^{2^{70}}$ digits.

At $0$ each function has the value 1: a successor step repeats once, and a limit step passes to $\lambda[0]$, so $F_\alpha(0) = F_0(0) = 1$. For the ordinal $\omega$ we get $F_\omega(1) = F_2(1) = 7$ and $F_\omega(2) = F_3(2)$. All other values $F_\alpha(n)$ with $\alpha \ge 3$ and $n \ge 1$ are too large to be written down. This begins at the argument 1, with $F_4(1) = F_3(2047)$ and $F_{\omega + 1}(1) = F_\omega(7) = F_8(7)$.
:::

@fig:ptot-fast shows the repetitions for $F_3(1)$, and @fig:ptot-table shows where the values that one can write end.

::: figure fig:ptot-fast {fig=f13-ptot-fast width=0.95}
The value $F_3(1) = 2047$, taken apart. In the upper row $F_2$ is applied two times, first to 1 and then to 7. Below it each application of $F_2$ is a row of applications of $F_1$. There are two of them for the input 1 and eight for the input 7.
:::

::: figure fig:ptot-table {fig=f13-ptot-table width=0.95}
The values of the first functions. The light cells have at most ten digits. Two cells, for the argument 2, hold the number with $121\,210\,695$ digits. In the dark cells the number of digits itself has more than twenty digits.
:::

## Which function is larger?

One expects that $F_\beta(n) < F_\alpha(n)$ for $\beta < \alpha$. The table says that this is false for small $n$. We have $3 < \omega$, but $F_3(1) = 2047$ and $F_\omega(1) = 7$. The reason is that $F_\omega(1)$ is $F_2(1)$, since $\omega[1] = 2$. For the argument $n$ the function $F_\alpha$ sees only the codes on the walk from $\alpha$ with the number $n$. The code 3 is on this walk if $\alpha = \omega$ and $n \ge 2$.

So the comparison goes along walks. Write $\alpha \to_n \beta$ if the walk from $\alpha$ with the number $n$ meets $\beta$. This includes $\beta = \alpha$. A sum $\gamma + \xi$ of codes is called *normal* if nothing is swallowed: one of the two is 0, or the last exponent of $\gamma$ is at least the first exponent of $\xi$.

::: lemma lem:ptot-walks (Facts about walks) {lean="none: planned in math3-lean with an own type of codes"}
Let $n \in \mathbb{N}$.

1. If $\xi \to_n \eta$ and $\gamma + \xi$ is normal, then $\gamma + \xi \to_n \gamma + \eta$. Also $\omega^\xi \to_n \omega^\eta$.
2. $\lambda[n + 1] \to_{n + 1} \lambda[n]$ for each limit $\lambda$.
3. If $\beta < \alpha$ and $N(\beta) \le n$, then $\alpha \to_n \beta$. The step of the walk that arrives at $\beta$ is a step from $\beta + 1$ to $\beta$.
:::

::: proof
Parts 1 and 2 are parts 1 to 3 of @exr:onot-walks. Here is the reason in short.

1. A step changes only the last term of a code. So a walk from $\xi$ becomes a walk from $\gamma + \xi$ if we write $\gamma$ in front of each member. For the power it is enough to look at one step from $\xi$ to $\eta$. If $\xi$ is a limit, then $\omega^\xi[n] = \omega^{\xi[n]}$ is one step too. If $\xi = \eta + 1$, then $\omega^\xi[n] = \omega^\eta \cdot (n + 1)$. Each walk reaches 0, so by the first claim the last terms go away one after another, until $\omega^\eta$ is left.
2. Let $\lambda = \gamma + \omega^\delta$. If $\delta = \eta + 1$, then $\lambda[n + 1] = \lambda[n] + \omega^\eta$, and the last term goes away as before. If $\delta$ is a limit, then $\delta[n + 1] \to_{n + 1} \delta[n]$ by induction on the code, and part 1 gives the claim for $\omega^\delta$ and for $\lambda$.
3. The first sentence is part 3 of @lem:onot-norm-step. Suppose that the last step goes from a limit $\delta$ to $\delta[n] = \beta$. Since $\beta < \delta$ and $N(\beta) \le n$, part 2 of @lem:onot-norm-step gives $\beta < \delta[n]$, and this is impossible. So the step starts at $\beta + 1$.
:::

We say that $g$ *dominates* $f$ if $f(n) < g(n)$ for all $n$ from some number on.

::: theorem thm:ptot-domination (The order of the hierarchy) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $\alpha$ and $\beta$ be codes and $n \in \mathbb{N}$.

1. $F_\alpha(n) \ge n + 1$.
2. $F_\alpha(n) < F_\alpha(n + 1)$.
3. If $\alpha \to_n \beta$, then $F_\beta(n) \le F_\alpha(n)$.
4. If $\beta < \alpha$ and $n \ge \max(1, N(\beta))$, then $F_\beta(n) < F_\alpha(n)$.

So $F_\alpha$ dominates $F_\beta$ for all $\beta < \alpha$.
:::

::: proof
We prove parts 1, 2 and 3 together, by induction on $\alpha$. For $\alpha = 0$ all three are clear.

*Successor.* Let $\alpha = \gamma + 1$, and let the claims hold for $\gamma$. By part 1 for $\gamma$ each application of $F_\gamma$ makes a number larger. So
$$ F_\alpha(n) = F_\gamma^{(n + 1)}(n) \ge F_\gamma(n) \ge n + 1 . $$ {#eq:ptot-succ-step}
This is part 1. If $n \ge 1$, there is a second application, and so $F_\alpha(n) > F_\gamma(n)$. For part 2 we use that $F_\gamma^{(n + 1)}$ is strictly increasing, and then one more application:
$$ F_\alpha(n) = F_\gamma^{(n + 1)}(n) < F_\gamma^{(n + 1)}(n + 1) < F_\gamma^{(n + 2)}(n + 1) = F_\alpha(n + 1) . $$
For part 3 let $\alpha \to_n \beta$ and $\beta \ne \alpha$. The first step leads to $\gamma$, so $\gamma \to_n \beta$. By part 3 for $\gamma$ and @eq:ptot-succ-step, $F_\beta(n) \le F_\gamma(n) \le F_\alpha(n)$.

*Limit.* Let $\alpha$ be a limit, and let the claims hold for all smaller codes. Part 1 holds because it holds for $\alpha[n]$. If $\alpha \to_n \beta$ and $\beta \ne \alpha$, then $\alpha[n] \to_n \beta$, and so $F_\beta(n) \le F_{\alpha[n]}(n) = F_\alpha(n)$. This is part 3. For part 2 we compare two different functions:
$$ F_\alpha(n) = F_{\alpha[n]}(n) < F_{\alpha[n]}(n + 1) \le F_{\alpha[n + 1]}(n + 1) = F_\alpha(n + 1) . $$ {#eq:ptot-limit-step}
The first inequality is part 2 for $\alpha[n]$. The second one is part 3 for $\alpha[n + 1]$, with $\alpha[n + 1] \to_{n + 1} \alpha[n]$ from @lem:ptot-walks.

*Part 4.* By part 3 of @lem:ptot-walks the walk from $\alpha$ with the number $n$ meets $\beta + 1$ and then $\beta$. So $F_{\beta + 1}(n) \le F_\alpha(n)$. We saw above that $F_\beta(n) < F_{\beta + 1}(n)$ for $n \ge 1$.
:::

We prove the parts together, because part 2 for a limit uses part 3 for smaller codes. Part 3 itself needs only part 1. The bound in part 4 cannot be made smaller in general. For $\beta = 3$ and $\alpha = \omega$ we have $N(\beta) = 3$. At $n = 1$ the function $F_3$ is larger, at $n = 2$ the two are equal, and from $n = 3$ on $F_\omega$ is larger.

::: pitfall pit:ptot-other-sequences (The sequences matter)
The proof used one special property of our fundamental sequences, $\lambda[n + 1] \to_{n + 1} \lambda[n]$. A sequence that goes up to $\lambda$ need not have it. Take for $\omega \cdot 2$ the sequence $0, 4, \omega, \omega + 1, \omega + 2, \dots$ with the places $0, 1, 2, \dots$ It goes up strictly to $\omega \cdot 2$. But for the function $G$ with $G(n) = F_{\lambda[n]}(n)$ we get
$$ G(1) = F_4(1) = F_3(F_3(1)) = F_3(2047) , \qquad G(2) = F_\omega(2) = F_3(2) . $$
So $G(1) > G(2)$, and $G$ is not increasing. Worse things can happen. In @exr:ptot-other-omega a new sequence for $\omega$ makes $F_\omega$ as large as one likes. When you read that a function "grows like $F_\alpha$", look for the fundamental sequences and for the number of repetitions first.
:::

## The primitive recursive functions

How far do the primitive recursive functions go? They stay below $F_\omega$, and the functions $F_k$ with a finite $k$ are enough to bound them.

::: proposition prop:ptot-primitive-recursive (Primitive recursive functions) {lean="none: planned in math3-lean on the codes of Chapter 3"}

1. For each primitive recursive $f \colon \mathbb{N}^k \to \mathbb{N}$ there is a natural number $m$ with $f(x) < F_m(\max x)$ for all $x$ with $\max x \ge 1$.
2. $A(n, n) < F_\omega(n)$ for all $n \ge 1$, and $n \mapsto A(n, n)$ dominates each $F_k$ with $k \in \mathbb{N}$.
3. $F_\omega$ is computable and not primitive recursive.
:::

::: proof
First we show $A(m, n) \le F_m(n)$ for $n \ge 1$, by induction on $m$. For $m = 0$ both are $n + 1$. The equations of @def:prec-ackermann say that $A(m + 1, n)$ comes from 1 by $n + 1$ applications of the function $A_m(y) = A(m, y)$. All numbers on the way are at least 1. So by the induction hypothesis and part 2 of @thm:ptot-domination
$$ A(m + 1, n) = A_m^{(n + 1)}(1) \le F_m^{(n + 1)}(1) \le F_m^{(n + 1)}(n) = F_{m + 1}(n) . $$ {#eq:ptot-ackermann-bound}

1. By @thm:prec-ackermann-dominates there is an $m$ with $f(x) < A(m, \max x)$ for all $x$. For $\max x \ge 1$ this is at most $F_m(\max x)$.
2. For $n \ge 1$, $A(n, n) \le F_n(n) < F_{n + 1}(n) = F_\omega(n)$. The function $F_k$ is primitive recursive, since each function comes from the one before by a primitive recursion. So $F_k(n) < A(m, n)$ for some $m$ and all $n$. For $n \ge m$ this is at most $A(n, n)$, because $A$ increases in both arguments (@prop:prec-ackermann-monotone).
3. A computable function gives $F_{n + 1}(n)$, because the recursion of @eq:ptot-fast is a program. If $F_\omega$ were primitive recursive, part 1 would give an $m$ with $F_\omega(n) < F_m(n)$ for all $n \ge 1$. But $F_\omega(n) = F_{n + 1}(n) > F_m(n)$ for $n = m + 1$.
:::

The proposition goes in one direction only. A function with the values 0 and 1 need not be primitive recursive, and it need not even be computable. The function with the value 1 at the codes of programs that stop on themselves and 0 elsewhere is an example. The growth of the values says nothing about the time that a program needs to find them. In @sec:ptot-classification we will bound the running time, and then "if" is true too.

So the first $\omega$ functions of the hierarchy belong to the primitive recursive functions, and $F_\omega$ plays the part of the Ackermann function. The hierarchy goes on for a long time after it. The functions $F_{\omega + 1}$, $F_{\omega \cdot 2}$, $F_{\omega^2}$, $F_{\omega^\omega}$ and $F_{\omega^{\omega^\omega}}$ are all computable by the same short program @alg:ptot-hierarchy. Their values are out of reach, but their definitions are not, and a theory can prove facts about them.

::: check chk:ptot-fast

1. Compute $F_{\omega + 1}(0)$ and write $F_{\omega + 1}(1)$ with one function $F_k$ of a finite index.
2. From which $n$ on does the theorem give $F_{\omega + 1}(n) < F_{\omega \cdot 2}(n)$?
3. Where does the proof of @thm:ptot-domination fail for the function $G$ of @pit:ptot-other-sequences?
4. Which part of @prop:ptot-primitive-recursive needs the condition $n \ge 1$, and what happens at 0?
:::
