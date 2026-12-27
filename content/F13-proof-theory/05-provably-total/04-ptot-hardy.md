---
title: One step at a time
---

To compute $F_3(2)$ we have to repeat a function that repeats a function that repeats a function. The recursion is short on paper, but it is hard to see what a machine does while it works. This section takes the hierarchy apart into steps that are as small as possible. The state of the machine is a pair of a code $\alpha$ and a number $n$, and there are two kinds of steps:
$$ (\alpha + 1, \; n) \; \longrightarrow \; (\alpha, \; n + 1) , \qquad (\lambda, \; n) \; \longrightarrow \; (\lambda[n], \; n) \; \text{ for a limit } \lambda . $$ {#eq:ptot-hardy-step}
In both cases the code goes one step down, as in the walks of @def:onot-fundamental-sequence. There the number $n$ was fixed. Here it grows by 1 at each successor step. The machine stops when the code is 0, and the number that it holds then is the result.

::: definition def:ptot-hardy (Hardy hierarchy) {lean="none: planned in math3-lean on the codes of Chapter 3"}
The **Hardy hierarchy** is the family of functions $H_\alpha \colon \mathbb{N} \to \mathbb{N}$, one for each code $\alpha$ below $\varepsilon_0$, with
$$ H_0(n) = n , \qquad H_{\alpha + 1}(n) = H_\alpha(n + 1) , \qquad H_\lambda(n) = H_{\lambda[n]}(n) \; \text{ for a limit } \lambda . $$ {#eq:ptot-hardy}
:::

The first functions are slow. $H_k(n) = n + k$ for a finite $k$, and $H_\omega(n) = H_{n + 1}(n) = 2n + 1$.

::: example ex:ptot-hardy-walk (All steps of a small value)
We compute $H_{\omega^2}(1)$. The first step uses $\omega^2[1] = \omega \cdot 2$, and the second one $(\omega \cdot 2)[1] = \omega + 2$.

| Step | Code | Number | Kind of the step that follows |
| --- | --- | --- | --- |
| 0 | $\omega^2$ | 1 | limit |
| 1 | $\omega \cdot 2$ | 1 | limit |
| 2 | $\omega + 2$ | 1 | successor |
| 3 | $\omega + 1$ | 2 | successor |
| 4 | $\omega$ | 3 | limit |
| 5 | $4$ | 3 | successor |
| 6 | $3$ | 4 | successor |
| 7 | $2$ | 5 | successor |
| 8 | $1$ | 6 | successor |
| 9 | $0$ | 7 | none |

So $H_{\omega^2}(1) = 7$. Look at step 4. The machine arrives at $\omega$ with the number 3, and so it goes on to $\omega[3] = 4$. The two steps from $\omega + 2$ made this number larger. @fig:ptot-hardy shows the whole walk. The result is also $F_2(1)$, and this is no accident.
:::

::: figure fig:ptot-hardy {fig=f13-ptot-hardy width=0.95}
The walk for $H_{\omega^2}(1)$ in ten states. Each state has the code in the upper row and the number in the lower row. At a limit the code falls and the number stays. At a successor the code falls by one and the number grows by one.
:::

::: theorem thm:ptot-hardy (Hardy and fast-growing) {lean="none: planned in math3-lean on the codes of Chapter 3"}

1. If $\gamma + \xi$ is normal, then $H_{\gamma + \xi}(n) = H_\gamma(H_\xi(n))$ for all $n$.
2. $H_{\omega^\alpha}(n) = F_\alpha(n)$ for all codes $\alpha$ and all $n$.
3. $H_\alpha(n)$ is $n$ plus the number of successor steps on the walk from $(\alpha, n)$ to the code 0.
:::

::: proof

1. We use induction on $\xi$. For $\xi = 0$ both sides are $H_\gamma(n)$. If $\xi = \eta + 1$, then $\gamma + \eta$ is normal, and
$$ H_{\gamma + \eta + 1}(n) = H_{\gamma + \eta}(n + 1) = H_\gamma(H_\eta(n + 1)) = H_\gamma(H_{\eta + 1}(n)) . $$
Let $\xi$ be a limit. The last term of $\gamma + \xi$ is the last term of $\xi$, so $(\gamma + \xi)[n] = \gamma + \xi[n]$. This sum is normal too, since $\xi[n]$ is 0 or its first exponent is at most the first exponent of $\xi$. So $H_{\gamma + \xi}(n) = H_{\gamma + \xi[n]}(n) = H_\gamma(H_{\xi[n]}(n)) = H_\gamma(H_\xi(n))$.

2. We use induction on $\alpha$. First, $H_{\omega^0}(n) = H_1(n) = H_0(n + 1) = n + 1 = F_0(n)$. Next, $\omega^{\alpha + 1}[n] = \omega^\alpha \cdot (n + 1)$ is a sum of $n + 1$ equal terms. Part 1 takes off one term after another, so
$$ H_{\omega^{\alpha + 1}}(n) = H_{\omega^\alpha \cdot (n + 1)}(n) = H_{\omega^\alpha}^{(n + 1)}(n) = F_\alpha^{(n + 1)}(n) = F_{\alpha + 1}(n) . $$
For a limit $\alpha$ we have $\omega^\alpha[n] = \omega^{\alpha[n]}$. So $H_{\omega^\alpha}(n) = H_{\omega^{\alpha[n]}}(n) = F_{\alpha[n]}(n) = F_\alpha(n)$.

3. The value $H_\alpha(n)$ does not change along the walk, and at the end it is the number. The number begins with $n$ and grows by 1 at each successor step.
:::

So $F_\alpha(n) - n$ is the number of successor steps on a walk down from $\omega^\alpha$. In this sense $F_\alpha$ counts. The function that is hard to compute is nothing but the length of a walk, and the ordinal says how the walk goes.

::: pitfall pit:ptot-normal-sum (Only for normal sums)
Part 1 needs that nothing is swallowed. The sum $1 + \omega$ is not normal, and it is $\omega$. So $H_{1 + \omega}(3) = H_\omega(3) = 7$, but $H_1(H_\omega(3)) = 8$.
:::

The part of the hierarchy between $\omega$ and $\omega^2$ has simple formulas. By part 1, $H_{\omega \cdot k}$ repeats $n \mapsto 2n + 1$ $k$ times, and this gives $H_{\omega \cdot k}(n) = 2^k (n + 1) - 1$. With $k = n + 1$ this is $H_{\omega^2}(n) = 2^{n + 1}(n + 1) - 1$, the formula for $F_2$.

The functions $H_\alpha$ behave as the functions $F_\alpha$ do, but the inequalities are weaker.

::: lemma lem:ptot-hardy-monotone (The order of the Hardy hierarchy) {lean="none: planned in math3-lean on the codes of Chapter 3"}
For all codes $\alpha$, $\beta$ and all $n$:

1. $H_\alpha(n) \ge n$ and $H_\alpha(n) < H_\alpha(n + 1)$;
2. if $\alpha \to_n \beta$, then $H_\beta(n) \le H_\alpha(n)$;
3. if $\beta \le \alpha$ and $N(\beta) \le n$, then $H_\beta(n) \le H_\alpha(n)$.
:::

::: proof
Parts 1 and 2 are proved together by induction on $\alpha$, and $\alpha = 0$ is clear. Let $\alpha = \gamma + 1$. Then $H_\alpha(n) = H_\gamma(n + 1) > H_\gamma(n) \ge n$, and $H_\alpha(n) = H_\gamma(n + 1) < H_\gamma(n + 2) = H_\alpha(n + 1)$. If $\alpha \to_n \beta$ and $\beta \ne \alpha$, then $\gamma \to_n \beta$, so $H_\beta(n) \le H_\gamma(n) < H_\alpha(n)$. For a limit $\alpha$ the proof is that of @thm:ptot-domination, with $H$ in the place of $F$ in @eq:ptot-limit-step. Part 3 follows from part 2 and @lem:onot-norm-step.
:::

In part 3 the condition on the norm is needed. $H_5(0) = 5$ is larger than $H_\omega(0) = 1$. @exr:ptot-hardy-increasing asks for the proof with all steps, and for the first place at which $H_\omega$ passes $H_5$.

::: check chk:ptot-hardy

1. How many steps does the walk for $H_{\omega + 2}(1)$ have, and how many of them are successor steps? Read this from the table.
2. Write $H_{\omega^2 + \omega}(1)$ as one value of $F_2$.
3. Which step of the proof of part 1 of @thm:ptot-hardy fails for $\gamma = 1$ and $\xi = \omega$?
:::
