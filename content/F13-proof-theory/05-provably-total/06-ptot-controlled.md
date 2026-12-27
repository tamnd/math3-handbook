---
title: Walks with a speed limit
---

We now turn to the other half of the question. Which functions can $\mathsf{PA}$ *not* prove total? In Chapter 4 a proof in $\mathsf{PA}$ became a walk down along ordinals below $\varepsilon_0$. If we can bound the length of such a walk, we can bound what the proof can do. This section is about walks only.

## No bound without a condition

How long can a strictly descending sequence of codes be that begins with $\omega$? The first step can go to any number $m$, and then $m, m - 1, \dots, 0$ has $m + 1$ members. So each length is possible, and there is no bound. The reason is the first jump, which goes to a code of any size.

A machine that works on codes does not jump like this. In one unit of time it can write one more sign, or it can double what it has. The size of the code after $i$ steps is at most some computable function of $i$ and of the size at the start. We measure the size of a code by its norm $N$, the number of signs $\omega$ (@def:onot-norm). There are only finitely many codes with a norm of at most $m$. This makes all the difference.

::: definition def:ptot-controlled (Controlled sequence) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $g \colon \mathbb{N} \to \mathbb{N}$, let $n$ be a number and $\alpha$ a code. A **controlled descending sequence** from $\alpha$, for $g$ and $n$, is a finite sequence of codes
$$ \alpha > \alpha_1 > \alpha_2 > \dots > \alpha_l \qquad \text{with} \qquad N(\alpha_i) \le g^{(i)}(n) \; \text{ for } i = 1, \dots, l . $$ {#eq:ptot-controlled}
Its *length* is $l$. The start $\alpha$ is not counted, and there is no condition on $N(\alpha)$.
:::

So $\alpha_1$ has a norm of at most $g(n)$, $\alpha_2$ one of at most $g(g(n))$, and so on. The number $n$ is the budget at the start, and $g$ says how fast the budget may grow.

::: example ex:ptot-controlled (A budget that grows by one)
Let $g(x) = x + 1$. Then the condition is $N(\alpha_i) \le n + i$. We begin with $\omega \cdot 2$ and $n = 2$, and look for a long sequence. The first member may have the norm 3. The code $\omega + 2$ has norm 4 and is not allowed yet, and the largest code below $\omega \cdot 2$ that is allowed is $\omega + 1$. Then we can go to $\omega$. From $\omega$ we have to jump to a number, and now the budget is 5. So we go to 5, and then down one by one:
$$ \omega \cdot 2 \; > \; \omega + 1 > \omega > 5 > 4 > 3 > 2 > 1 > 0 . $$
The length is 8. @fig:ptot-controlled compares the norms with the budget.
:::

::: figure fig:ptot-controlled {fig=f13-ptot-controlled width=0.9}
The longest sequence from $\omega \cdot 2$ for $g(x) = x + 1$ and $n = 2$. The line of the budget rises by one at each step. The bars are the norms of the eight members. They touch the line at the first step and at the jump from $\omega$ to 5, and nowhere else.
:::

Is this sequence the longest one? In each step we took the largest code that the budget allows, and this is always the best choice. To see it, note that a controlled sequence from a code $\beta$ is also one from each larger code, for the same $g$ and $n$. So a larger code has at least as long sequences. After the first step to $\alpha_1$ the rest is a controlled sequence from $\alpha_1$ for $g$ and $g(n)$. Among the finitely many codes for $\alpha_1$ the largest one is therefore the best. For $g(x) = x + 1$ this gives the following lengths.

| Start | $n = 0$ | $n = 1$ | $n = 2$ | $n = 3$ | $n = 4$ | $n = 5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\omega$ | 2 | 3 | 4 | 5 | 6 | 7 |
| $\omega \cdot 2$ | 2 | 5 | 8 | 11 | 14 | 17 |
| $\omega^2$ | 2 | 5 | 8 | 15 | 22 | 37 |
| $\omega^2 \cdot 2$ | 2 | 5 | 16 | 39 | 182 | 757 |
| $\omega^3$ | 2 | 5 | 16 | 39 | 182 | 12277 |
| $\omega^\omega$ | 2 | 5 | 16 | 183 | > 20000 | > 20000 |
| $\omega^{\omega^\omega}$ | 2 | 5 | 184 | > 20000 | > 20000 | > 20000 |

The lengths are finite, and they explode when the start goes up. This looks like the fast-growing hierarchy, and we will now prove one half of this.

## Bounds below $\varepsilon_0$

Before the theorem we need some bookkeeping. Proofs about growth often end with a composition of several functions, each with its own bound. We put all such bounds into one. Say that a function $f \colon \mathbb{N}^k \to \mathbb{N}$ *has a bound below* $\varepsilon_0$ if there is a code $\alpha$ below $\varepsilon_0$ such that
$$ f(x_1, \dots, x_k) \le F_\alpha \bigl( \max(x_1, \dots, x_k) + 1 \bigr) \qquad \text{for all } x_1, \dots, x_k . $$ {#eq:ptot-bound}
Why $+ 1$? All functions $F_\alpha$ have the value 1 at 0. The first column of the table shows a length 2 for $n = 0$, and no $F_\alpha(0)$ is a bound for it.

::: lemma lem:ptot-bounds (Bounds can be put together) {lean="none: planned in math3-lean on the codes of Chapter 3"}

1. For all codes $\alpha_1, \dots, \alpha_r$ there is a code $\delta$ with $F_{\alpha_i}(y) \le F_\delta(y)$ for all $i$ and all $y \ge 1$.
2. If $f$ and $g_1, \dots, g_r$ have bounds below $\varepsilon_0$, then so has the function $x \mapsto f(g_1(x), \dots, g_r(x))$.
3. Each primitive recursive function, each $F_\alpha$ and each $H_\alpha$ has a bound below $\varepsilon_0$.
:::

::: proof

1. Let $\mu$ be the largest of the codes and $c$ the largest of their norms. If $c = 0$, all codes are 0. Let $c \ge 1$ and $\delta = \mu + c$. If $y \ge c$, then @thm:ptot-domination and @eq:ptot-succ-step give $F_{\alpha_i}(y) \le F_\mu(y) \le F_\delta(y)$. Now let $1 \le y < c$. By @eq:ptot-fast, $F_{\mu + j + 1}(1) = F_{\mu + j}(F_{\mu + j}(1)) > F_{\mu + j}(1)$, and so $F_{\mu + j}(1) \ge j + 2$ by induction on $j$. Therefore
$$ F_\delta(y) \ge F_{\mu + c}(1) \ge F_\mu(F_{\mu + c - 1}(1)) \ge F_\mu(c) \ge F_{\alpha_i}(c) > F_{\alpha_i}(y) . $$

2. Take one $\delta$ for the codes in all the bounds, and let $y = \max(x) + 1$. Then $f(g_1(x), \dots, g_r(x)) \le F_\delta(F_\delta(y) + 1)$. Since $F_\delta(y) + 1 \le F_\delta(F_\delta(y))$, this is at most $F_\delta^{(3)}(y)$. For $y \ge 1$ we have $F_{\delta + 1}(y) \ge F_\delta^{(2)}(y)$ and
$$ F_{\delta + 2}(y) \ge F_{\delta + 1}^{(2)}(y) \ge F_\delta^{(4)}(y) . $$
So $\delta + 2$ gives a bound.

3. Let $f$ be primitive recursive, and take $m$ from @prop:ptot-primitive-recursive. We may make $m$ larger, so let $m \ge f(0, \dots, 0)$. If $\max(x) \ge 1$, then $f(x) < F_m(\max x) < F_m(\max(x) + 1)$. If all arguments are 0, then $f(x) \le m < F_m(1)$. For $F_\alpha$ use that it is increasing. For $H_\alpha$ let $c = N(\alpha)$. Since $\alpha \le \omega^\alpha$, @lem:ptot-hardy-monotone and @thm:ptot-hardy give
$$ H_\alpha(n) \le H_\alpha(n + c) \le H_{\omega^\alpha}(n + c) = F_\alpha(n + c) . $$ {#eq:ptot-h-below-f}
This is a composition of $F_\alpha$ with a primitive recursive function, so part 2 applies.
:::

From now on we do not compute such codes. We say "has a bound below $\varepsilon_0$" and quote the lemma.

## The theorem

::: theorem thm:ptot-controlled (The length of controlled sequences) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $g$ be primitive recursive and $\alpha$ a code below $\varepsilon_0$. There is a code $\beta$ below $\varepsilon_0$, which depends only on $\alpha$ and $g$, with the following property. For each $n$ all controlled descending sequences from $\alpha$ for $g$ and $n$ have a length of at most $F_\beta(n + 1)$.
:::

The idea is to let a walk of Hardy run beside the given sequence. The walk is a machine with a counter that grows. We want the counter to be always larger than the norm of the next member $\alpha_{i + 1}$. Then $H_{\alpha_{i + 1}}$ is below $H_{\alpha_i}$ at the counter, by @lem:ptot-hardy-monotone, and each member costs a part of the value $H_\alpha$. But between two members the budget grows by $g$, so the counter has to grow by $g$ too. For this it needs some free steps. We make room for them: in the place of each term $\omega^\eta$ of a code we put $\omega^{\eta + k}$. Then between two codes there is always a term $\omega^k$ to spend, and $H_{\omega^k} = F_k$ grows faster than $g$ if $k$ is large enough.

::: proof
*A nicer $g$.* The function $x \mapsto x + 1 + g(0) + \dots + g(x)$ is primitive recursive, strictly increasing, above $x$ and not below $g$. By induction on $i$ its repetitions are not below those of $g$. So each controlled sequence for $g$ is one for this function. We may assume that $g$ is strictly increasing and $g(x) \ge x + 1$.

*The number $k$.* The function $x \mapsto x \cdot (g(x) + 1)$ is primitive recursive. By @prop:ptot-primitive-recursive there is a $k$ with
$$ x \cdot (g(x) + 1) \le F_k(x) \qquad \text{for all } x \ge 1 . $$ {#eq:ptot-choice-of-k}

*Codes with more room.* For a code $\eta = \omega^{\eta_1} + \dots + \omega^{\eta_r}$ let
$$ \hat{\eta} = \omega^{\eta_1 + k} + \dots + \omega^{\eta_r + k} , \qquad \hat{0} = 0 . $$ {#eq:ptot-room}
We need two facts.

(a) *If $\eta < \xi$, then $\hat{\eta} + \omega^k$ is normal and $\hat{\eta} + \omega^k \le \hat{\xi}$.* All exponents in $\hat{\eta}$ are at least $k$, so the sum is normal. Compare the lists of exponents of $\eta$ and $\xi$. If the list of $\eta$ is a proper beginning of the list of $\xi$, then $\hat{\xi}$ is $\hat{\eta}$ with at least one more term, which is at least $\omega^k$. If not, look at the first place where they differ. There $\eta$ has a smaller exponent than $\xi$, and this is still so after we add $k$. So $\hat{\eta} + \omega^k < \hat{\xi}$.

(b) *$N(\hat{\eta} + \omega^k) \le (k + 1)(N(\eta) + 1)$.* Each of the $r$ terms gets $k$ more signs $\omega$, and $r \le N(\eta)$. So $N(\hat{\eta}) \le (k + 1) N(\eta)$, and $\omega^k$ has the norm $k + 1$.

*The counter.* Let $q(m) = (k + 1)(g(m) + 1)$, and let
$$ M_0 = q(n) , \qquad M_{i + 1} = F_k(M_i) . $$
We claim $M_i \ge q(g^{(i)}(n))$. This holds for $i = 0$. For the step let $m = g^{(i)}(n)$ and $x = q(m)$, so that $x \ge k + 1$ and $x \ge g(m)$. By @eq:ptot-choice-of-k
$$ q(g(m)) = (k + 1)(g(g(m)) + 1) \le x \cdot (g(x) + 1) \le F_k(x) \le F_k(M_i) = M_{i + 1} . $$

*The descent.* Let $\alpha_0 = \alpha$, and let $\alpha_1, \dots, \alpha_l$ be a controlled sequence. For $i < l$ put $\eta = \alpha_{i + 1}$. By (b)
$$ N(\hat{\eta} + \omega^k) \le (k + 1) \bigl( g^{(i + 1)}(n) + 1 \bigr) = q(g^{(i)}(n)) \le M_i . $$
So we can compare the two functions of Hardy at $M_i$. By (a), part 3 of @lem:ptot-hardy-monotone and @thm:ptot-hardy
$$ H_{\hat{\alpha}_i}(M_i) \ge H_{\hat{\alpha}_{i + 1} + \omega^k}(M_i) = H_{\hat{\alpha}_{i + 1}}(F_k(M_i)) = H_{\hat{\alpha}_{i + 1}}(M_{i + 1}) . $$ {#eq:ptot-pay}
We put these inequalities together for $i = 0, \dots, l - 1$ and use $H_\eta(x) \ge x$ and $M_{i + 1} > M_i$:
$$ H_{\hat{\alpha}}(q(n)) \ge H_{\hat{\alpha}_l}(M_l) \ge M_l > l . $$ {#eq:ptot-length}

*The code $\beta$.* The code $\hat{\alpha}$ depends only on $\alpha$ and $k$, and $q$ depends only on $g$ and $k$. By @lem:ptot-bounds the function $n \mapsto H_{\hat{\alpha}}(q(n))$ has a bound $F_\beta(n + 1)$ with $\beta < \varepsilon_0$.
:::

There is no induction on ordinals in this proof, apart from those in the results on $F_\alpha$ and $H_\alpha$ that it uses. The induction in @eq:ptot-pay is on $i$. The value $H_{\hat{\alpha}}(q(n))$ is an account, and each member of the sequence takes something from it. So $\mathsf{PA}$ can follow the proof as soon as it knows that the account exists. We use this in @exr:ptot-totality-consistency.

Small numbers $n$ need no extra care here. The counter begins with $q(n)$, which is at least $k + 1$, and the condition on the norm is true from the first step on.

::: check chk:ptot-controlled

1. Find the longest controlled sequence from $\omega$ for $g(x) = 2x$ and $n = 3$. What is the longest one for $n = 0$?
2. In the table the rows for $\omega^2 \cdot 2$ and $\omega^3$ agree up to $n = 4$. Give the reason.
3. Compute $\hat{\eta}$ for $\eta = \omega^2 + 2$ and $k = 3$. Check the bound (b) for it.
4. Where does the proof use that $\alpha_{i + 1}$ is controlled, and where that it is smaller than $\alpha_i$?
:::
