---
title: The maximal ergodic theorem
---

Convergence in $L^2$ says that $A_N f$ is near its limit on a large set, but the set can change with $N$. To get a limit at almost every point we must control all $N$ at the same time. So we ask how large the set of the points is where some average is large.

::: theorem thm:bkh-maximal (Maximal ergodic theorem)
Let $f \in L^1(\mu)$ be real, and let $E = \{ x : \sup_{N \ge 1} A_N f(x) > 0 \}$. Then
$$ \int_E f \, d\mu \ge 0 . $$ {#eq:bkh-maximal}
:::

This is the **maximal ergodic theorem**. The proof is Garsia's [@garsia1965]. It uses only that $f \mapsto f \circ T$ keeps the order and the integral, so $T$ need not be invertible or ergodic.

::: proof
Let $M_N = \max(S_0 f, S_1 f, \dots, S_N f)$. This function is integrable, and $M_N \ge S_0 f = 0$. Let $E_N = \{ M_N > 0 \}$. For $1 \le n \le N$ we have
$$ S_n f = f + (S_{n-1} f) \circ T \le f + M_N \circ T . $$
At a point of $E_N$ the maximum $M_N$ is one of the numbers $S_1 f, \dots, S_N f$. So $M_N \le f + M_N \circ T$ on $E_N$, and
$$ \int_{E_N} f \, d\mu \ge \int_{E_N} M_N \, d\mu - \int_{E_N} M_N \circ T \, d\mu \ge \int_X M_N \, d\mu - \int_X M_N \circ T \, d\mu = 0 . $$
The second step uses that $M_N = 0$ outside $E_N$ and $M_N \circ T \ge 0$ everywhere. The last step is @prop:mps-integral. The sets $E_N$ increase to $E$, and $\lvert f \rvert$ is an integrable bound. By dominated convergence $\int_{E_N} f \, d\mu \to \int_E f \, d\mu$.
:::

There is a picture for this theorem. Follow one orbit and plot the sums $S_0 f(x), S_1 f(x), \dots$. By @eq:bkh-cocycle the point $T^n x$ lies in $E$ exactly if $S_m f(x) > S_n f(x)$ for some $m > n$: a later sum is larger. @fig:bkh-maximal marks these times. They form blocks. Let a block of marked times start at $a$, and let $b$ be the first unmarked time after it. We claim that $S_b f(x) > S_a f(x)$. Let $m$ be the last time in $[a, b]$ at which the sum has its largest value for this interval. If $m < b$, then $m$ is marked, so some later sum is larger than $S_m f(x)$. By the choice of $m$ this sum comes after $b$, and it is larger than $S_b f(x)$. This would mark $b$. So $m = b$. Since $a$ is marked, some later sum is larger than $S_a f(x)$. It is at most $S_b f(x)$, whether it comes before $b$ or after $b$.

So the values of $f$ have a positive sum over each finished block of times in $E$. This is why its integral over $E$ is not negative.

::: figure fig:bkh-maximal {fig=n16-bkh-maximal width=0.95}
The sums $S_n f(x)$ along one orbit. A time $n$ is marked if some later sum is larger. Over each block of marked times the sum increases.
:::

::: corollary cor:bkh-weak-bound (Weak bound for the largest average)
Let $f \in L^1(\mu)$ and $\lambda > 0$. Then
$$ \mu \Big\{ \sup_{N \ge 1} \lvert A_N f \rvert > \lambda \Big\} \le \frac{\lVert f \rVert_1}{\lambda} . $$ {#eq:bkh-weak-bound}
:::

::: proof
Since $\lvert A_N f \rvert \le A_N \lvert f \rvert$, we may take $f \ge 0$. Apply @thm:bkh-maximal to $f - \lambda$. Here $A_N(f - \lambda) = A_N f - \lambda$, so $E = \{ \sup_N A_N f > \lambda \}$, and $0 \le \int_E (f - \lambda) \, d\mu \le \lVert f \rVert_1 - \lambda \mu(E)$.
:::

For one fixed $N$ this is Markov's inequality (@prop:lint-markov). The corollary gives the same bound for all $N$ together. It has the form of the inequality of Hardy and Littlewood (@thm:ldiff-maximal-inequality), where the averages are taken over balls and the constant is $3^n$ in place of $1$.

::: example ex:bkh-weak-sharp (The bound is reached)
Let $T$ be the cyclic step $j \mapsto j + 1$ on $\mathbb{Z}/k$, where each point has the measure $\frac1k$, and let $f = 1_{\{0\}}$. The orbit of $-i$ with $0 \le i < k$ meets $0$ first at the time $i$. So its largest average is $\frac{1}{i + 1}$. For $\lambda < \frac1k$ the set in @eq:bkh-weak-bound is the whole space, and for $\lambda \to \frac1k$ the bound $\frac{1}{k \lambda}$ tends to $1$. The constant $1$ cannot be made smaller.
:::

::: check chk:bkh-maximal
1. Give a system and an $f$ with $\int_E f \, d\mu = 0$ and $\mu(E) = 1$ in @thm:bkh-maximal, or show that this is impossible.
2. In the proof, why is $\int_{E_N} M_N \circ T \, d\mu \le \int_X M_N \, d\mu$?
3. For which $\lambda$ does @eq:bkh-weak-bound say nothing?
:::
