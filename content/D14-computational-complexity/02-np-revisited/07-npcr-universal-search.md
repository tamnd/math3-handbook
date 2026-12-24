---
title: One algorithm that is as good as any
---

Nobody knows the fastest algorithm that finds satisfying assignments. L. A. Levin noticed in 1973 that we can nevertheless write down an algorithm that is as fast, up to a constant and a small factor [@levin1973]. It runs all programs at the same time. This is possible because we can check an answer when we see one.

The check matters. A program that says yes or no cannot be checked, but a program that writes an assignment can. So we ask for the assignment.

::: theorem thm:npcr-levin-search (Levin's universal search) {lean="none: Mathlib has no universal machine with a time bound"}
There are a machine $W$ and a polynomial $q$ with the following properties.

1. If $W$ halts on a formula $\varphi$, then its output is a satisfying assignment of $\varphi$.
2. For each machine $A$ there is a constant $c_A$ such that for each satisfiable formula $\varphi$: if $A$ halts on $\varphi$ after $t \geq 2$ steps and its output is a satisfying assignment, then $W$ halts on $\varphi$ after at most
$$ c_A \, (t \log t + q(|\varphi|)) $$ {#eq:npcr-levin-bound}
steps.
3. If $\mathrm{P} = \mathrm{NP}$, then there is a polynomial $r$ such that $W$ halts on each satisfiable formula $\varphi$ after at most $r(|\varphi|)$ steps.
:::

This method is called [[universal-search|**universal search**]]. The factor $\log t$ is the price of the universal machine, which has a fixed number of tapes (@cor:tihi-universal).

::: proof
*The machine $W$.* It works in stages $j = 1, 2, 3, \dots$ In stage $j$ it goes through all codes $\alpha$ of machines with $2|\alpha| \leq j$. For each of them it spends at most $2^{j - 2|\alpha|}$ steps on the following work, from the beginning:

- write $\langle \alpha, \varphi \rangle$ on a tape;
- run the universal machine $U$ on this word;
- if $U$ halts and the output is a word with one letter for each variable of $\varphi$, check if it satisfies $\varphi$.

If the check succeeds, $W$ writes the assignment and halts. A counter on a tape of its own stops the work after $2^{j - 2|\alpha|}$ steps. Then $W$ erases the other tapes. This proves 1.

*The cost of a stage.* There are $2^i$ words of length $i$. So the work in stage $j$ takes at most
$$ \sum_{1 \leq i \leq j/2} 2^i \cdot 2^{j - 2i} = 2^j \sum_{1 \leq i \leq j/2} 2^{-i} < 2^j $$ {#eq:npcr-levin-stage}
steps. The counter and the erasing cost a constant factor. The list of the codes has at most $2^{j/2 + 1}$ words with at most $j$ letters, which costs $O(j \, 2^{j/2}) = O(2^j)$ steps. So stage $j$ takes at most $C \, 2^j$ steps, and the stages $1, \dots, j$ take at most $2C \, 2^j$ steps. The constant $C$ does not depend on $\varphi$.

*The stage in which $A$ succeeds.* Let $\alpha$ be a code of $A$, and let $\varphi$ and $t$ be as in Part 2. The work for $\alpha$ consists of $O(|\alpha| + |\varphi|)$ steps for the input, at most $c |\alpha| + c_u (1 + t \log t)$ steps of $U$, and at most $q(|\varphi|)$ steps for the check. Together these are at most
$$ \tau = c'_A \, (t \log t + q(|\varphi|)) $$
steps, if we choose $q$ with $q(n) \geq n + 1$. Let $j \geq 2 |\alpha|$ be the least number with $2^{j - 2|\alpha|} \geq \tau$. Then $2^{j - 2 |\alpha|} < 2 \tau$, and $W$ halts in stage $j$ or before. So $W$ takes at most
$$ 2C \cdot 2^j \leq 4C \cdot 4^{|\alpha|} \cdot \tau $$ {#eq:npcr-levin-constant}
steps. This proves 2 with $c_A = 4C \cdot 4^{|\alpha|} \cdot c'_A$.

*Part 3.* Let $\mathrm{P} = \mathrm{NP}$. Then a machine $D$ decides $\mathrm{SAT}$ in polynomial time. The following machine $A$ finds an assignment for each satisfiable $\varphi$. For $i = 1, 2, \dots, m$ it puts the value $1$ for the $i$-th variable, drops the clauses that become true and the literals that become false, and asks $D$ if the rest is satisfiable. If the answer is no, it takes the value $0$. After each step the rest is satisfiable, so at the end the values form a satisfying assignment. $A$ calls $D$ at most $m$ times on formulas that are not longer than $\varphi$. So its time $t$ is polynomial in $|\varphi|$, and Part 2 gives the claim.
:::

::: example ex:npcr-levin (Four programs)
Let the only programs be $A_1, A_2, A_3, A_4$, where $A_i$ has a code with $i$ letters. On a certain formula, $A_1$ never halts, and $A_2$ soon halts with a wrong assignment. $A_3$ needs $1000$ steps for a satisfying assignment, and $A_4$ needs $20$, with the check included. In stage $j$ the program $A_i$ gets $2^{j - 2i}$ steps if $j \geq 2i$.

$A_4$ needs $2^{j - 8} \geq 20$, so it succeeds in stage $13$, where it gets $32$ steps. $A_3$ would need $2^{j - 6} \geq 1000$, so stage $16$. Up to the success the programs have got
$$ (2^{12} - 1) + (2^{10} - 1) + (2^8 - 1) + (2^5 - 1) + 20 = 4095 + 1023 + 255 + 31 + 20 = 5424 $$
steps at most. The time of $A_4$ was $20$, and $20 \cdot 4^4 = 5120$. @fig:npcr-dovetail shows how the time is divided.
:::

::: figure fig:npcr-dovetail {fig=d14-npcr-dovetail width=0.9}
The steps that the four programs of @ex:npcr-levin get in the stages $2$ to $13$, on a logarithmic axis. In each stage a program gets a quarter of what the program with the next shorter code gets. The dashed line shows the $20$ steps that $A_4$ needs. It succeeds in stage $13$.
:::

So if $\mathrm{P} = \mathrm{NP}$, we already have a program that solves all satisfiable formulas in polynomial time. We do not know its polynomial. And we have no guarantee for the formulas that are not satisfiable: on these $W$ never halts. We cannot repair this with a clock as long as we do not know $r$.

::: pitfall pit:npcr-levin-constant (The constant is not small)
The bound @eq:npcr-levin-bound hides a factor $4^{|\alpha|}$. If the best program for the usual formulas has a code of $1000$ letters, then $W$ is slower by a factor of $4^{1000} > 10^{600}$. The theorem says that a fast algorithm cannot stay unknown in the sense of the $O$-notation. It gives no program for daily use.
:::

The same works for each problem in $\mathrm{NP}$, with its verifier in the place of the check. All parts of the proof relativize, if $W$ and the machines $A$ use the same oracle and if we search certificates for an NP-complete set for this oracle.

::: check chk:npcr-universal-search
1. In @ex:npcr-levin, let $A_4$ need $40$ steps. In which stage does the search succeed?
2. Suppose that we gave each program in stage $j$ the same number of steps, $2^j$. What goes wrong with @eq:npcr-levin-stage?
3. Let $\mathrm{P} = \mathrm{NP}$ and suppose that someone tells us the polynomial $r$. How do we decide $\mathrm{SAT}$ with $W$?
:::
