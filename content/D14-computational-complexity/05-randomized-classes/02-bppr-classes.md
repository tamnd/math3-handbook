---
title: Machines that toss coins
---

A nondeterministic machine has two transition functions and may use either one at each step (@def:tihi-ntime). Now a coin chooses. The machine is the same, but we count the accepting paths in a new way.

::: definition def:bppr-machine (Probabilistic machine) {lean="none: Mathlib has no machines that toss coins"}
A [[probabilistic-turing-machine|**probabilistic Turing machine**]] is a machine with two transition functions $\delta_0$ and $\delta_1$. Before step $i$ it tosses a fair coin with the result $r_i \in \{0, 1\}$, and it uses $\delta_{r_i}$. The tosses are independent. The machine *runs in polynomial time* if there is a polynomial $p$ such that for each input $x$ and each sequence of coins it halts after at most $p(|x|)$ steps.

For such a machine $M$, an input $x$ of length $n$ and a word $r \in \{0, 1\}^{p(n)}$, let $M(x, r)$ be the answer of $M$ on $x$ with the coins $r$. If $M$ halts earlier, it does not use the rest of $r$. We put
$$ \Pr[M(x) \text{ accepts}] = \frac{\bigl| \{ r \in \{0, 1\}^{p(n)} : M(x, r) \text{ accepts} \} \bigr|}{2^{p(n)}} . $$ {#eq:bppr-count}
:::

So all paths toss the same number of coins, and a probability is a count of words. A larger polynomial $p$ gives the same number, since each word $r$ then has the same number of extensions. At a step with $\delta_0 = \delta_1$ the coin has no effect. We say that the machine *tosses a coin* at the other steps.

Three remarks on the model will be used often.

- The coins fall during the run. If the machine needs an old result again, it must write it on a work tape. This matters in @sec:bppr-walks, where the memory is small.
- With $t$ tosses the machine chooses a uniform number from $0$ to $2^t - 1$. It cannot choose one of three numbers with probability exactly $\frac13$ each within a fixed time, since $2^p$ is not a multiple of $3$. So the sizes of our random choices are powers of two.
- For fixed $r$ the machine is deterministic. A deterministic machine that has $x$ and $r$ on its tapes can compute $M(x, r)$ in polynomial time.

## Five classes

What does it mean that a machine with errors decides a set? There are several answers, and each gives a class.

::: definition def:bppr-classes (Randomized classes) {lean="none: Mathlib has no classes defined by coins"}
Let $A \subseteq \{0, 1\}^*$. In each case, $M$ is a probabilistic machine that runs in polynomial time, and the condition holds for *every* input $x$.

1. $A$ is in the [[complexity-class-rp|**class RP**]] if there is an $M$ with $\Pr[M(x) \text{ accepts}] \geq \frac12$ for $x \in A$, and $\Pr[M(x) \text{ accepts}] = 0$ for $x \notin A$. The class $\mathrm{coRP}$ has the complements of the sets in $\mathrm{RP}$.
2. $A$ is in the [[complexity-class-bpp|**class BPP**]] if there is an $M$ with $\Pr[M(x) \text{ accepts}] \geq \frac23$ for $x \in A$, and $\Pr[M(x) \text{ accepts}] \leq \frac13$ for $x \notin A$.
3. $A$ is in the [[complexity-class-zpp|**class ZPP**]] if there is an $M$ with a third halting state, the answer "?", such that $M$ never rejects an $x \in A$, never accepts an $x \notin A$, and answers "?" with probability at most $\frac12$.
4. $A$ is in the [[complexity-class-pp|**class PP**]] if there is an $M$ such that $x \in A$ exactly if $\Pr[M(x) \text{ accepts}] > \frac12$.
:::

The letters stand for *randomized* (R), *bounded error, probabilistic* (BP), *zero error, probabilistic* (ZP) and *polynomial time* (the last P). The classes come from the paper of J. Gill [@gill1977]. @fig:bppr-errors shows the conditions.

::: figure fig:bppr-errors {fig=d14-bppr-errors width=0.95}
The fraction of the coin words with the answer "accept", for four classes. The upper bar shows the values that are allowed for $x \in A$, the lower bar those for $x \notin A$. For $\mathrm{BPP}$ there is a gap between the two bars. For $\mathrm{PP}$ the bars meet at $\frac12$, and this value belongs to $x \notin A$.
:::

::: example ex:bppr-members (Two sets)
The set of the triples $\langle A, B, C \rangle$ of integer matrices with $AB = C$ is in $\mathrm{coRP}$. Freivalds' test accepts a member always, and it rejects any other triple with probability at least $\frac12$.

The set of the graphs with a perfect matching is in $\mathrm{RP}$. Let $G$ have $n$ vertices. The machine takes the least $t$ with $2^t \geq 2n$ and, by trial division, a prime $q \geq 2^t$ of size $O(n)$. Then it does @alg:gmx-tutte-test with random values from $0$ to $2^t - 1$. A yes is always right. By @thm:gmx-schwartz-zippel a no is wrong with probability at most $\frac{n}{2^t} \leq \frac12$.
:::

Both sets are also in $\mathrm{P}$, by the usual product and by an algorithm of J. Edmonds. A famous case was the set of the prime numbers. R. Solovay and V. Strassen found in 1977 a test that shows that it is in $\mathrm{coRP}$ [@solovay1977]. In 2004 M. Agrawal, N. Kayal and N. Saxena proved that it is in $\mathrm{P}$ [@agrawal2004].

::: pitfall pit:bppr-average (An average over the inputs)
The error bound holds for each input, and the probability is only over the coins. A deterministic program that is right on $99$ of $100$ inputs has no small error in this sense. For each input its error is $0$ or $1$, and for some inputs it is $1$. No repetition helps.
:::

## No error at all

The machines of $\mathrm{ZPP}$ are never wrong, but they can fail to answer. There is a second way to see this class: the answer always comes and is always right, but the time depends on the coins. For this we also need machines that do not halt within a fixed time. Such a machine tosses a coin before each step, without end. Let $T(x)$ be the number of its steps. Whether $T(x) > t$ holds depends only on the first $t$ coins, so the probability of this event is a count as in @eq:bppr-count.

::: proposition prop:bppr-zpp (Three forms of ZPP) {lean="none: Mathlib has no classes defined by coins"}
For a set $A \subseteq \{0, 1\}^*$ the following are equivalent.

1. $A \in \mathrm{ZPP}$.
2. $A \in \mathrm{RP} \cap \mathrm{coRP}$.
3. There are a probabilistic machine and a polynomial $q$ such that for each input $x$ the machine halts with probability $1$, each run that halts gives the right answer, and $\mathbb{E}[T(x)] \leq q(|x|)$.
:::

::: proof
*From 1 to 2.* Let $M$ be a machine for $A \in \mathrm{ZPP}$. If we change the answer "?" to "reject", then an $x \in A$ is still accepted with probability at least $\frac12$, and an $x \notin A$ is never accepted. So $A \in \mathrm{RP}$. If we change it to "accept", then an $x \in A$ is always accepted, and an $x \notin A$ is rejected with probability at least $\frac12$. So $A \in \mathrm{coRP}$.

*From 2 to 1.* Let $M_1$ show that $A \in \mathrm{RP}$. Let $M_2$ show that $A \in \mathrm{coRP}$: it accepts each $x \in A$ always, and rejects each $x \notin A$ with probability at least $\frac12$. Run both with new coins. If $M_1$ accepts, accept. If $M_2$ rejects, reject. Both cannot happen, since the first shows $x \in A$ and the second shows $x \notin A$. In all other cases answer "?". For $x \in A$ this has probability at most $\frac12$ because of $M_1$, and for $x \notin A$ because of $M_2$.

*From 1 to 3.* Run $M$ again and again, with new coins, until the answer is not "?". This answer is right. Run number $i + 1$ takes place with probability at most $2^{-i}$. Each run takes at most $p'(|x|)$ steps for a polynomial $p'$, the cleaning of the tapes included. So
$$ \mathbb{E}[T(x)] \leq \sum_{i \geq 0} 2^{-i} \, p'(|x|) = 2 p'(|x|) , $$
and the probability that no run answers is $0$.

*From 3 to 1.* We may take $q$ with integer coefficients that are at least $0$, and $q(n) \geq n + 1$. Add a clock of $2 q(|x|)$ steps (@lem:tihi-clock). If the clock stops the run, the answer is "?". Such a run says nothing about $x$, so no error arises. All other answers are right. By @thm:markov-inequality
$$ \Pr[T(x) > 2 q(|x|)] \leq \frac{\mathbb{E}[T(x)]}{2 q(|x|)} \leq \frac12 . $$
The machine with the clock halts on all sequences of coins after $O(q(|x|))$ steps.
:::

The answer "?" on a run that is cut off is important. If the clock said "reject" instead, the machine would be wrong on some $x \in A$, and it would show only $A \in \mathrm{RP}$.

## Between P and PSPACE

A machine for $\mathrm{P}$ ignores its coins, so $\mathrm{P} \subseteq \mathrm{ZPP}$. By @prop:bppr-zpp, $\mathrm{ZPP}$ is contained in $\mathrm{RP}$. For $\mathrm{RP} \subseteq \mathrm{BPP}$, run the machine twice and accept if one of the runs accepts. An $x \in A$ is accepted with probability at least $\frac34 \geq \frac23$, and an $x \notin A$ is never accepted.

Moreover $\mathrm{RP} \subseteq \mathrm{NP}$. Let the machine guess the coins. Some path accepts $x$ exactly if $\Pr[M(x) \text{ accepts}] > 0$, and this is the case exactly for $x \in A$. The difference between the two classes is the *number* of good words: one is enough for $\mathrm{NP}$, half of all words are needed for $\mathrm{RP}$.

::: proposition prop:bppr-pp (The place of PP) {lean="none: Mathlib has no classes defined by coins"}
$\mathrm{NP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$ and $\mathrm{BPP} \subseteq \mathrm{PP}$.
:::

::: proof
The inclusion $\mathrm{BPP} \subseteq \mathrm{PP}$ holds by the definitions, since $\frac13 \leq \frac12 < \frac23$.

*NP in PP.* Let $A \in \mathrm{NP}$. By @prop:tihi-np a nondeterministic machine $N$ decides $A$, and all its paths halt within $p(n)$ steps. The new machine tosses one coin $b$. If $b = 1$, it accepts. If $b = 0$, it runs $N$ with coins as the choices, and it accepts if this path of $N$ accepts. Let $a$ of the $2^{p(n)}$ choice words lead to acceptance. Then
$$ \Pr[\text{accept}] = \frac12 + \frac{a}{2^{p(n) + 1}} . $$
For $x \in A$ we have $a \geq 1$ and the probability is greater than $\frac12$. For $x \notin A$ it is exactly $\frac12$, and this counts as a rejection.

*PP in PSPACE.* Let $M$ be a machine for $A \in \mathrm{PP}$ with $p(n)$ steps. A deterministic machine goes through all words $r$ of length $p(n)$. For each word it runs $M(x, r)$ on the same cells, and it counts the acceptances. The word, the counter and the work of $M$ need $O(p(n))$ cells. At the end it accepts if the counter is greater than $2^{p(n) - 1}$.
:::

In $\mathrm{PP}$ a tie is a rejection. Is the class still closed under complement? Yes, but a machine for the complement must first remove the ties (@exr:bppr-pp-complement).

The gap between $\frac12$ and $\frac12 + 2^{-p(n)-1}$ is too small to see in polynomially many runs. This is the difference between $\mathrm{PP}$ and $\mathrm{BPP}$, and the next section makes it exact.

::: check chk:bppr-classes
1. A machine for $A$ accepts each $x \in A$ with probability at least $\frac{1}{10}$, and each $x \notin A$ with probability $0$. Is $A$ in $\mathrm{RP}$?
2. For which of the classes $\mathrm{RP}$, $\mathrm{BPP}$, $\mathrm{ZPP}$ and $\mathrm{PP}$ is the closure under complement clear from the definition?
3. A machine without a clock has the expected time $n^2$ and never errs. With which probability does it need more than $10 n^2$ steps, at most?
:::
