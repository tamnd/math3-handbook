---
title: Gaps
---

The hierarchy theorem needs a bound $g$ that a machine can compute in time $g$. One may think that this condition only makes the proof easier. But without it the theorem is false. There are computable bounds $t$ such that the time $2^{t(n)}$ decides no more sets than the time $t(n)$. B. A. Trakhtenbrot found this in 1964, and A. Borodin found it again and published it in 1972 [@borodin1972].

The reason is a count. For a fixed length $n$, look at the first $n$ machines on all words of length $n$. These are $n \, 2^n$ runs, and each has at most one time at which it halts. On the infinite line of the numbers, finitely many times leave large gaps. We put $t(n)$ at the left end of a gap.

::: theorem thm:tihi-gap (Gap theorem) {lean="none: Mathlib has no list of machines with their running times"}
Let $r \colon \mathbb{N} \to \mathbb{N}$ be computable with $r(m) \geq m$. There is a computable function $t$ with $t(n) \geq n + 1$ such that for each machine $M$ and all but finitely many words $x$: if $M$ halts on $x$ within $r(t(|x|))$ steps, then it halts on $x$ within $t(|x|)$ steps. In particular, if $M$ decides $A$ in time $r(t(n))$, then $M$ decides $A$ with at most $t(n)$ steps on all inputs outside a finite set. This is the [[gap-theorem-complexity|**gap theorem of Borodin**]].
:::

::: proof
Fix $n$ and define the numbers $a_0 = n + 1$ and $a_{j+1} = r(a_j) + 1$. They increase, because $r(a_j) \geq a_j$. The intervals
$$ I_j = \{ s : a_j < s \leq r(a_j) \} \qquad (j = 0, 1, 2, \dots) $$ {#eq:tihi-intervals}
are disjoint, and some of them can be empty. Call $I_j$ *free* if no machine among $M_1, \dots, M_n$ halts on a word of length $n$ after exactly $s$ steps with $s \in I_j$. There are $n$ machines and $2^n$ words. So at most $n \, 2^n$ intervals are not free, and one of $I_0, \dots, I_{n 2^n}$ is free. Let $t(n) = a_j$ for the smallest $j$ such that $I_j$ is free.

*The function $t$ is computable.* To test $I_j$, run the machines $M_1, \dots, M_n$ on all words of length $n$ for $r(a_j)$ steps. This is a finite computation.

*The function $t$ has the property.* Let $M = M_i$, and let $x$ be a word of length $n \geq i$. Then $M$ does not halt on $x$ after $s$ steps with $t(n) < s \leq r(t(n))$. So if it halts within $r(t(n))$ steps, it halts within $t(n)$ steps. Only the words shorter than $i$ are excluded, and they are finitely many.
:::

@fig:tihi-gap shows the choice of $t(n)$ for one $n$.

::: figure fig:tihi-gap {fig=d14-tihi-gap width=0.95}
The first three intervals for $n = 3$ and $r(m) = 2^m$. The horizontal axis shows the logarithm of the logarithm of the number of steps. The dots are the times at which the first three machines halt on words of length $3$, in the example of the text. The first two intervals each contain a dot. The third contains none, so $t(3)$ is its left end.
:::

::: example ex:tihi-gap (A gap for $r(m) = 2^m$)
Let $n = 3$. Suppose that the first three machines of the list, on the eight words of length $3$, either never halt or halt after $4$, $13$ or $64$ steps. We have $a_0 = 4$ and $r(4) = 16$. The interval from $5$ to $16$ contains $13$, so it is not free. The next one starts after $a_1 = 17$ and ends at $2^{17} = 131\,072$, and it contains $64$. The third starts after $a_2 = 131\,073$. All halting times are smaller, so it is free, and $t(3) = 131\,073$. No run of these machines on a word of length $3$ halts after more than $131\,073$ and at most $2^{131073}$ steps.
:::

Take $r(m) = m \, 2^m$ in the theorem, and let $t$ be the function that it gives. If a machine decides $A$ in time $c \, 2^{t(n)}$, then this is at most $r(t(n))$ for $n \geq c$. So the machine needs at most $t(n)$ steps on all inputs outside a finite set. With a table for the finite set we get
$$ \mathrm{DTIME}(t) = \mathrm{DTIME}(2^t) . $$ {#eq:tihi-gap-classes}
But $t(n) \log t(n) = o(2^{t(n)})$. So if $2^t$ were time-constructible, @thm:tihi-time-hierarchy would say that the two classes are different. This is no contradiction. It shows that $2^t$ is not time-constructible, and that this condition cannot be left out of the hierarchy theorem.

The bound $t$ is very large and is made for this purpose only. For the bounds of @prop:tihi-constructible there is no gap.

M. Blum found a further fact of this kind in 1967 [@blum1967]. A set need not have a best machine, even up to a constant factor or up to any fixed computable function. *Blum's speedup theorem*, stated here without proof, says the following. For each nondecreasing computable function $r$ there is a decidable set $A$ such that for each machine $M$ that decides $A$ there is a machine $M'$ that also decides $A$, with
$$ r \bigl( \text{the number of steps of } M' \text{ on } x \bigr) \leq \text{the number of steps of } M \text{ on } x $$
for all but finitely many $x$. So one cannot always speak of "the time" that a set needs. We can always ask if it is in a given class.

::: check chk:tihi-gap
1. Which intervals $I_0, I_1, I_2$ do we get for $n = 2$ and $r(m) = m^2$?
2. In @ex:tihi-gap, let the halting times be $4$, $100$ and $200\,000$. What is $t(3)$ now?
3. Why does the theorem allow finitely many exceptions?
:::
