---
title: Gaps
---

Without a clock the hierarchy theorem is false. There are computable bounds $t$ such that the time $2^{t(n)}$ decides no more sets than the time $t(n)$. This is credited to B. A. Trakhtenbrot [@trakhtenbrot1964] and to A. Borodin [@borodin1972], who found it independently in 1964 and 1972.

For a fixed length $n$, look at the first $n$ machines on all words of length $n$. These are $n \, 2^n$ runs, and each has at most one time at which it halts. Finitely many times leave large gaps, and we put $t(n)$ at the left end of a gap.

::: theorem thm:tihi-gap (Gap theorem) {lean="none: Mathlib has no list of running times"}
Let $r \colon \mathbb{N} \to \mathbb{N}$ be computable with $r(m) \geq m$. There is a computable function $t$ with $t(n) \geq n + 1$ and the following property for each machine $M$ and all but finitely many words $x$. If $M$ halts on $x$ within $r(t(|x|))$ steps, then it halts on $x$ within $t(|x|)$ steps. This is the [[gap-theorem-complexity|**gap theorem of Borodin**]].
:::

::: proof
Fix $n$ and define the numbers $a_0 = n + 1$ and $a_{j+1} = r(a_j) + 1$. They increase, because $r(a_j) \geq a_j$. The intervals $I_j = \{ s : a_j < s \leq r(a_j) \}$ for $j \geq 0$ are disjoint, and some of them can be empty. Call $I_j$ *free* if no machine among $M_1, \dots, M_n$ halts on a word of length $n$ after exactly $s$ steps with $s \in I_j$. There are $n$ machines and $2^n$ words. So at most $n \, 2^n$ intervals are not free, and one of $I_0, \dots, I_{n 2^n}$ is free. Let $t(n) = a_j$ for the smallest $j$ such that $I_j$ is free.

*The function $t$ is computable.* To test $I_j$, run the machines $M_1, \dots, M_n$ on all words of length $n$ for $r(a_j)$ steps.

*The function $t$ has the property.* Let $M = M_i$, and let $x$ be a word of length $n \geq i$. Then $M$ does not halt on $x$ after $s$ steps with $t(n) < s \leq r(t(n))$. Only the finitely many words shorter than $i$ are excluded.
:::

@fig:tihi-gap shows the choice of $t(n)$ for one $n$.

::: figure fig:tihi-gap {fig=d14-tihi-gap width=0.95}
The first three intervals for $n = 3$ and $r(m) = 2^m$. The axis shows the logarithm of the logarithm of the number of steps. The dots are the times at which the three machines of @ex:tihi-gap halt on words of length $3$. The third interval contains no dot, so $t(3)$ is its left end.
:::

::: example ex:tihi-gap (A gap for $r(m) = 2^m$)
Let $n = 3$. The first three machines of our own list reject at once, so take three others in their place. On the eight words of length $3$ let them never halt or halt after $4$, $13$ or $64$ steps. The first interval goes from $5$ to $2^4 = 16$ and contains $13$, so it is not free. The next one starts after $a_1 = 17$ and ends at $2^{17} = 131\,072$, and it contains $64$. The third starts after $a_2 = 131\,073$ and ends at $2^{131073}$. All halting times are smaller, so it is free, and $t(3) = 131\,073$.
:::

Let $t$ be the function that the theorem gives for $r(m) = m \, 2^m$. If a machine decides $A$ in time $c \, 2^{t(n)}$, then this is at most $r(t(n))$ for $n \geq c$. So the machine needs at most $t(n)$ steps outside a finite set, and with a table for this set we get
$$ \mathrm{DTIME}(t) = \mathrm{DTIME}(2^t) . $$ {#eq:tihi-gap-classes}
But $t(n) \log t(n) = o(2^{t(n)})$. So if $2^t$ were time-constructible, @thm:tihi-time-hierarchy would say that the two classes are different. Therefore $2^t$ is not time-constructible, and the hierarchy theorem needs this condition.

M. Blum found in 1967 that a set need not have a best machine, even up to any fixed computable function [@blum1967]. We state *Blum's speedup theorem* without proof. For each nondecreasing computable function $r$ there is a decidable set $A$ without a best machine. For each machine $M$ that decides $A$, another machine $M'$ decides $A$ with $r(t'(x)) \leq t(x)$ for all but finitely many $x$. Here $t(x)$ and $t'(x)$ are the numbers of steps of $M$ and $M'$ on $x$. So one cannot always speak of "the time" that a set needs, but we can always ask if the set is in a given class.

::: check chk:tihi-gap
1. Which intervals $I_0, I_1, I_2$ do we get for $n = 2$ and $r(m) = m^2$?
2. In @ex:tihi-gap, let the halting times be $4$, $100$ and $200\,000$. What is $t(3)$ now?
3. Why does the theorem allow finitely many exceptions?
:::
