---
title: The length is a Hardy function
---

A term of a Goodstein sequence has an ordinal and a base. The state of the machine in @sec:ptot-hardy has the same two parts, a code $\alpha$ and a number $n$. It goes from a limit $\lambda$ to $\lambda[n]$ and keeps $n$, and it goes from $\alpha + 1$ to $\alpha$ and adds 1 to $n$. The sequence adds 1 to the base in each step. Do the two processes walk on the same path?

## One step under the glass

Take the first step from 4. In base 2 the ordinal is $\omega^\omega$, and in base 3 it is $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. Now let the machine begin with the code $\omega^\omega$ and the number 2:
$$ \omega^\omega \to \omega^3 \to \omega^2 \cdot 3 \to \omega^2 \cdot 2 + \omega \cdot 3 \to \omega^2 \cdot 2 + \omega \cdot 2 + 3 \to \omega^2 \cdot 2 + \omega \cdot 2 + 2 . $$ {#eq:indp-one-step}
The first four steps are limit steps with the number 2. The last one is a successor step, and it changes the number to 3. The machine arrives at the ordinal of the next term, together with the next base.

Why does this work? Put 3 for $\omega$ in all codes of the row except the last one. You get
$$ 3^3 , \quad 3^3 , \quad 3^2 \cdot 3 , \quad 3^2 \cdot 2 + 3 \cdot 3 , \quad 3^2 \cdot 2 + 3 \cdot 2 + 3 , $$
and each of these is 27. The limit steps with the number 2 only rewrite the number 27. They break up a power $3^{e + 1}$ into three times $3^e$, as you do when you subtract with paper and pencil and have to borrow. Then the successor step subtracts 1. So a step of the sequence is a walk with some limit steps, which prepare the subtraction, and one successor step, which carries it out (@fig:indp-cichon).

::: figure fig:indp-cichon {fig=f13-indp-cichon width=0.95}
One step from 4, seen twice. The upper row has the terms 4 in base 2 and 26 in base 3. The lower row has the walk from $\omega^\omega$ with the number 2. Below each code stands its value with 3 for $\omega$. It is 27 until the last step, which subtracts 1.
:::

For the general proof we need a name for the values. For a code $\alpha$ and a number $c \ge 2$ let $v_c(\alpha)$ be the number that comes out if we put $c$ for $\omega$:
$$ v_c(0) = 0 , \qquad v_c(\omega^{\alpha_1} + \dots + \omega^{\alpha_k}) = c^{v_c(\alpha_1)} + \dots + c^{v_c(\alpha_k)} . $$ {#eq:indp-value}
And let $K(\alpha)$ be the largest coefficient in $\alpha$, where we look also into the exponents, their exponents and so on. So $K(\omega^{\omega \cdot 4} \cdot 2 + 3) = 4$ and $K(0) = 0$. The coefficients decide if a code is the hereditary form of a number: with $c$ for $\omega$, the code $\omega \cdot 3$ becomes a correct form in base 4 and not in base 3.

By definition $v_b(o_b(m)) = m$ and $v_{b + 1}(o_b(m)) = B_b(m)$, and $K(o_b(m)) \le b - 1$. There is also a way back:
$$ \text{if } K(\alpha) \le b - 1, \text{ then } o_b(v_b(\alpha)) = \alpha . $$ {#eq:indp-back}
We prove this by induction on the norm. Let $\alpha = \omega^{\alpha_1} \cdot a_1 + \dots + \omega^{\alpha_k} \cdot a_k$ with $\alpha_1 > \dots > \alpha_k$ and $1 \le a_i \le b - 1$. The hypothesis holds for the exponents, so $o_b(v_b(\alpha_i)) = \alpha_i$. Since $o_b$ is strictly increasing by @lem:oar-hereditary, the numbers $v_b(\alpha_1), \dots, v_b(\alpha_k)$ also go down. So $v_b(\alpha) = b^{v_b(\alpha_1)} \cdot a_1 + \dots + b^{v_b(\alpha_k)} \cdot a_k$ is written in base $b$ with correct digits, and $o_b$ gives $\alpha$ back.

::: lemma lem:indp-step (One step of the sequence is a walk) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $b \ge 2$ and $m \ge 1$, and let $m' = B_b(m) - 1$ be the next term, which stands in base $b + 1$. The walk from $o_b(m)$ with the number $b$ goes through limit steps to a successor, and the successor step after them leads to $o_{b + 1}(m')$. So
$$ H_{o_b(m)}(b) = H_{o_{b + 1}(m')}(b + 1) . $$
:::

::: proof
The plan has three steps: the walk reaches a successor $\beta + 1$, limit steps do not change the value $v_{b + 1}$, and the coefficients of $\beta$ stay small enough for @eq:indp-back.

*Step 1.* Let $\alpha = o_b(m)$. It is not 0, since $m \ge 1$. A limit step never leads to 0, and a walk is finite. So the limit steps from $\alpha$ end at a successor $\beta + 1$.

*Step 2.* For each limit $\lambda$ we have $v_{b + 1}(\lambda[b]) = v_{b + 1}(\lambda)$. We use induction on the norm. Let $\omega^\delta$ be the last term of $\lambda$. The other terms do not change. If $\delta = \eta + 1$, then $\omega^\delta$ is replaced by $\omega^\eta \cdot (b + 1)$, and with $e = v_{b + 1}(\eta)$ the value of both is $(b + 1)^{e + 1}$. If $\delta$ is a limit, then $\omega^\delta$ is replaced by $\omega^{\delta[b]}$, and $v_{b + 1}(\delta[b]) = v_{b + 1}(\delta)$ by the induction hypothesis.

So $v_{b + 1}(\beta + 1) = v_{b + 1}(\alpha) = B_b(m)$, and $v_{b + 1}(\beta) = B_b(m) - 1 = m'$.

*Step 3.* We claim: *if $\gamma + \omega^\delta$ is a normal sum with $K(\gamma) \le b$ and $K(\delta) \le b$, then the limit steps with the number $b$ lead from it to a successor $\beta + 1$ with $K(\beta) \le b$.* We use induction on the ordinal $\delta$, for all $\gamma$ together.

If $\delta = 0$, then $\beta = \gamma$. Let $\delta > 0$. We write $\delta$ as a normal sum $\delta = \gamma_1 + \omega^{\delta_1}$. Then $\delta_1 < \delta$, so by the hypothesis the limit steps lead from $\delta$ to a successor $\eta + 1$ with $K(\eta) \le b$. As long as the exponent is a limit, a step from $\gamma + \omega^\delta$ is a step in the exponent. So $\gamma + \omega^\delta$ goes to $\gamma + \omega^{\eta + 1}$, and the next step leads to
$$ \gamma + \omega^\eta \cdot (b + 1) = \gamma' + \omega^\eta \quad \text{with} \quad \gamma' = \gamma + \omega^\eta \cdot b . $$
All exponents of $\gamma$ are at least $\delta$, and $\delta > \eta$. So the coefficient of $\omega^\eta$ in $\gamma'$ is $b$ and no larger, and $K(\gamma') \le b$. The hypothesis for $\eta < \delta$ and $\gamma'$ gives the claim.

Now apply the claim to $\alpha = o_b(m)$, where $K(\alpha) \le b - 1$. We get $K(\beta) \le b$. By @eq:indp-back for the base $b + 1$ we have $\beta = o_{b + 1}(v_{b + 1}(\beta)) = o_{b + 1}(m')$.

At last we follow the Hardy function. It does not change along limit steps with the number $b$, and $H_{\beta + 1}(b) = H_\beta(b + 1)$. So $H_\alpha(b) = H_\beta(b + 1)$.
:::

The condition $m \ge 1$ is needed. For $m = 0$ the sequence has ended, and there is no walk from the code 0.

## The last base

We need Goodstein sequences with other start bases too. The *sequence from $m$ in base $b$* begins with the term $m$ in base $b$ and goes on by the same rule. By @thm:oar-goodstein it ends. Its last base is the base of the first term that is 0, and the number of steps is the last base minus $b$.

::: theorem thm:indp-cichon (The length of a Goodstein sequence) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $b \ge 2$ and $m \ge 0$. The last base of the sequence from $m$ in base $b$ is $H_{o_b(m)}(b)$.

In particular, the last base of the Goodstein sequence from $m$ is $H_{o_2(m)}(2)$, and its number of steps is $H_{o_2(m)}(2) - 2$.
:::

::: proof
Let $B$ be the last base. For $c = b, b + 1, \dots, B$ let $g_c$ be the term in base $c$, so $g_b = m$ and $g_B = 0$. For $c < B$ we have $g_c \ge 1$, and @lem:indp-step says $H_{o_c(g_c)}(c) = H_{o_{c + 1}(g_{c + 1})}(c + 1)$. So all these values are equal, and
$$ H_{o_b(m)}(b) = H_{o_B(0)}(B) = H_0(B) = B . $$
:::

Neither side of the equation needs the other one for its definition. On the left there is a recursion on ordinals. On the right there is a game with numbers that needs no ordinal at all. The theorem is due to Cichon [@cichon1983], and it makes the unprovability proof of the next section short.

::: example ex:indp-last-bases (Last bases)
By @thm:ptot-hardy, $H_{\gamma + \xi}(n) = H_\gamma(H_\xi(n))$ for normal sums, and $H_{\omega^\alpha} = F_\alpha$. With $H_k(n) = n + k$ and $H_\omega(n) = 2n + 1$ we get the last base for each small start.

| Start $m$ | $o_2(m)$ | Last base $H_{o_2(m)}(2)$ |
| --- | --- | --- |
| 0 | $0$ | $2$ |
| 1 | $1$ | $3$ |
| 2 | $\omega$ | $5$ |
| 3 | $\omega + 1$ | $H_\omega(3) = 7$ |
| 4 | $\omega^\omega$ | $F_\omega(2) = F_3(2) = 3 \cdot 2^{402\,653\,211} - 1$ |
| 5 | $\omega^\omega + 1$ | $F_\omega(3) = F_4(3)$ |
| 6 | $\omega^\omega + \omega$ | $F_\omega(5) = F_6(5)$ |
| 7 | $\omega^\omega + \omega + 1$ | $F_\omega(7) = F_8(7)$ |
| 8 | $\omega^{\omega + 1}$ | $F_{\omega + 1}(2)$ |
| 19 | $\omega^{\omega^\omega} + \omega + 1$ | $F_{\omega^\omega}(7)$ |
| 100 | $\omega^{\omega^\omega + \omega} + \omega^{\omega^\omega + 1} + \omega^\omega$ | $F_{\omega^\omega + \omega}(F_{\omega^\omega + 1}(F_\omega(2)))$ |

For $m = 19$ we used $19 = 2^{2^2} + 2 + 1$ and $H_{\omega + 1}(2) = 7$. From 4 on the entries are beyond all numbers that one can compute, except the first of them.
:::

The theorem also answers questions about the way. When is the ordinal of the sequence from 4 equal to $\omega^2$? The walk from $(\omega^\omega, 2)$ goes through $(\omega^3, 2)$ to $(\omega^2 \cdot 3, 2)$. By part 1 of @thm:ptot-hardy, the number at the code $\omega^2 \cdot 2$ is $F_2(2) = 23$, and at $\omega^2$ it is $F_2(23) = 402\,653\,183$. These are the bases of the last section.

::: pitfall pit:indp-start-with-base (The number stands for the base)
The Hardy function takes the base as its argument, and the Goodstein sequence begins with the base 2. So the last base is a value at the argument 2, for each start $m$. The start enters through the ordinal. When $m$ grows, the ordinal goes up and the argument stays.
:::

The last remark tells us what to do next. In Chapter 5 a function is too fast for $\mathsf{PA}$ if it runs along the towers $e_n$ and has $n$ as its argument too. Here the argument is always 2. We need starts $m$ whose ordinals are towers and whose sequences first make the base larger than $n$.

::: check chk:indp-cichon

1. Go from the term 60 in base 5 to the next term by a walk, as in @eq:indp-one-step. How many limit steps are there? How many are there for the term 41 in base 4?
2. Which of the codes $\omega^3 \cdot 2 + 1$, $\omega^\omega$ and $\omega^{\omega \cdot 2}$ have the form $o_2(m)$ for some $m$?
3. Compute $H_{o_3(4)}(3)$ in two ways: from the hierarchy, and from the sequence from 4 in base 3.
4. Where does step 3 of the proof use that the exponents of $\gamma$ are larger than $\eta$?
:::
