---
title: Padding, and what is not known
---

## Longer words

The time of a machine is counted against the length of its input. The [[padding-argument|**padding argument**]] uses this. Write so many extra symbols after each word of a set that a slow machine for the set is fast in the new length. Then a statement on small time bounds gives one on large ones.

::: proposition prop:tihi-padding (Equalities go up) {lean="none: Mathlib has no time classes"}
1. If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{EXP} = \mathrm{NEXP}$.
2. If $\mathrm{DTIME}(n^2) = \mathrm{NTIME}(n^2)$, then $\mathrm{DTIME}(T) = \mathrm{NTIME}(T)$ for each time-constructible $T$ with $T(n) \geq n^2$ for all $n$.
:::

::: proof
In both parts one inclusion is clear.

1. Let $N$ decide $A$ in time $c \, 2^{n^k}$ with $k \geq 1$. The padded set $A'$ consists of the words $x \, 0 \, 1^s$ with $x \in A$ and $s = 2^{|x|^k}$. A nondeterministic machine decides $A'$ in polynomial time as follows. It finds the last $0$ of its input and the word $x$ before it, and it counts the ones after it in binary. It computes $|x|^k$ and tests if $\operatorname{bin}(s)$ is a $1$ with $|x|^k$ zeros, up to the end of $\operatorname{bin}(s)$. If $s$ is wrong, it rejects. Otherwise it runs $N$ on $x$, which takes at most $c \, 2^{|x|^k} = c \, s$ steps. So $A' \in \mathrm{NP}$, and by hypothesis $A' \in \mathrm{P}$.

Now decide $A$ without guesses. On $x$ of length $n$, write the word $x \, 0 \, 1^s$ with $s = 2^{n^k}$. Its length is $m = n + 1 + 2^{n^k} \leq 2^{n^k + n + 1}$. A machine for $A'$ takes at most $c' m^d \leq c' \, 2^{d(n^k + n + 1)}$ steps on it, so $A \in \mathrm{EXP}$.

2. Let $N$ decide $A$ in time $c \, T$. Let $g(n) = \lceil \sqrt{T(n)} \, \rceil$, and let $A'$ consist of the words $x \, 0 \, 1^s$ with $x \in A$ and $s = g(|x|)$. From $\operatorname{bin}(T(n))$ the machine finds $\operatorname{bin}(g(n))$ digit by digit in a time that is polynomial in $\log T(n)$. So it computes $g(n)$ in $O(T(n))$ steps.

We show that $A' \in \mathrm{NTIME}(m^2)$. On an input of length $m$, find the last $0$, the word $x$ before it, and the number $s$ of the ones after it, in $O(m)$ steps. Then compute $g(|x|)$ under a clock for $c'' m^2$ steps, where $c''$ is so large that this computation takes at most $c'' \, T(|x|)$ steps. If the clock runs out or if $g(|x|) \neq s$, reject. Otherwise run $N$ on $x$. If $s = g(|x|)$, then $T(|x|) \leq s^2 \leq m^2$. So for a correct word the clock does not run out, and the run of $N$ takes at most $c \, m^2$ steps.

By hypothesis a deterministic machine decides $A'$ in $O(m^2)$ steps. To decide $A$, write $x \, 0 \, 1^{g(n)}$ in $O(T(n))$ steps and run this machine. Since $T(n) \geq n^2$ and $T(n) \geq 1$, we have $n \leq g(n)$ and $1 \leq g(n) \leq 2\sqrt{T(n)}$. So $m = n + 1 + g(n) \leq 3 \, g(n) \leq 6 \sqrt{T(n)}$, and the run takes $O(m^2) = O(T(n))$ steps. So $A \in \mathrm{DTIME}(T)$.
:::

Part 2 uses twice that $T$ is constructible: for the test of a padded word and for the writing of one.

::: example ex:tihi-padding (A set in $\mathrm{NTIME}(2^n)$)
Let a machine $N$ decide $A$ in time $2^n$, for $n \geq 2$. For a word $x$ with $10$ letters, the padded word is $x \, 0 \, 1^{1024}$ with $1035$ letters. $N$ takes at most $1024$ steps on $x$, so its time is linear in the padded length. A deterministic machine for $A'$ that takes $m^3$ steps gives one for $A$ that takes about $1035^3 \approx 1.1 \cdot 10^9$ steps on $x$, and in general about $8^n$ steps.
:::

So if $\mathrm{EXP} \neq \mathrm{NEXP}$, then $\mathrm{P} \neq \mathrm{NP}$: differences go down. If $\mathrm{EXP} = \mathrm{NEXP}$, it is still possible that $\mathrm{P} \neq \mathrm{NP}$, because a word cannot be made shorter. Chapter 2 finds what an equality for large bounds says about the sets in $\mathrm{NP}$ with few words.

Part 2 starts from the exponent $2$ and not from $1$, because $\mathrm{DTIME}(n) = \mathrm{NTIME}(n)$ is false for the machines of this chapter. W. J. Paul, N. Pippenger, E. Szemerédi and W. T. Trotter proved this in 1983 [@paul1983]. We state their theorem without proof. Its method does not carry over to $n^2$.

## The classes so far

@fig:tihi-classes shows what we have.

::: figure fig:tihi-classes {fig=d14-tihi-classes width=0.95}
The classes of this chapter. A line from one class up to another means that the lower class is contained in the upper one. Thick lines are inclusions that are known to be strict. For the thin lines we do not know this. The dashed arcs also show strict inclusions, over two steps each.
:::

The hierarchy theorems separate two classes of the same kind with different bounds: $\mathrm{DTIME}(n) \subsetneq \mathrm{DTIME}(n^2) \subsetneq \mathrm{P} \subsetneq \mathrm{EXP}$ and $\mathrm{NP} \subsetneq \mathrm{NEXP}$. The theorem of 1983 separates two kinds of machines at one bound. For the bound $n^2$ we have no such proof. On 24 December 2026 all of the following were open:

- Is $\mathrm{P} = \mathrm{NP}$?
- Is $\mathrm{NP} = \mathrm{EXP}$?
- Is $\mathrm{EXP} = \mathrm{NEXP}$?

The answers are not independent. Since $\mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{EXP}$ and $\mathrm{P} \neq \mathrm{EXP}$, at least one of the first two answers is no. Since $\mathrm{NP} \neq \mathrm{NEXP}$, the second and the third answer cannot both be yes. The class $\mathrm{E}$ gives an odd example: $\mathrm{NP} \neq \mathrm{E}$ is easy to prove, but nobody knows if one of the two classes contains the other (@exr:tihi-np-e).

::: check chk:tihi-padding
1. A set $A$ is in $\mathrm{NTIME}(n^6)$. How many ones does the proof of Part 2 add to a word of length $10$, for $T(n) = n^6$?
2. Suppose that $\mathrm{P} = \mathrm{NP}$. Show that $\mathrm{NP} \neq \mathrm{EXP}$.
3. Why can we not prove in the same way that $\mathrm{EXP} = \mathrm{NEXP}$ gives $\mathrm{P} = \mathrm{NP}$?
:::
