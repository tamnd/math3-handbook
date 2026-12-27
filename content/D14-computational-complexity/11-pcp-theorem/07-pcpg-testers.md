---
title: Testers for a small circuit
---

In the last section the verifier knew the system and wanted to know if a solution exists. Now somebody also gives us a word $a$, and we ask if a circuit accepts *this* word. We want to read only a few bits of $a$. Then a word next to an accepted word cannot be told from it. So we ask for less: words that are far from all accepted words must be rejected.

## Far from accepted

The *relative distance* of two words of length $k$ is the part of the places at which they differ. Let $C$ be a circuit with $k \geq 1$ inputs. The word $a \in \{0, 1\}^k$ is *$\delta$-far* from $C$ if its relative distance to each word that $C$ accepts is at least $\delta$. If $C$ accepts no word, then each $a$ is $1$-far.

::: definition def:pcpg-tester (Assignment tester) {lean="none: Mathlib has no Boolean circuits"}
Let $q \geq 1$ and $\rho > 0$. An [[assignment-tester|**assignment tester**]] with $q$ bits and the strength $\rho$ is an algorithm. From a circuit $C$ with $k \geq 1$ inputs it computes a length $N \geq 1$ and a list of $R \geq 1$ constraints. Each constraint has $q$ places in a word $(a, \pi)$ with $a \in \{0, 1\}^k$ and $\pi \in \{0, 1\}^N$, and a table of accepted answers. The word $\pi$ is the *added proof*. For each circuit $C$ and each $a \in \{0, 1\}^k$ the following holds.

1. If $C(a) = 1$, then there is a $\pi$ such that $(a, \pi)$ satisfies all constraints.
2. If $a$ is $\delta$-far from $C$ with $0 < \delta \leq 1$, then for *each* $\pi$ the word $(a, \pi)$ violates at least the part $\rho \, \delta$ of the constraints.
:::

The numbers $q$ and $\rho$ belong to the algorithm and are the same for all circuits. The definition does not limit $N$, $R$ and the running time. We apply a tester only to circuits from a finite list. @fig:pcpg-tester shows the parts of the tester that we build next.

::: figure fig:pcpg-tester {fig=d14-pcpg-tester width=0.95}
The tester of @lem:pcpg-tester. Each constraint reads ten bits: one in the word $a$ and nine in the added proof.
:::

::: lemma lem:pcpg-tester (A tester with ten bits) {lean="none: uses the linearity test and circuits, which are not in Mathlib"}
There is an assignment tester with $q = 10$ bits and the strength $\rho = \frac{1}{20}$. The numbers $N$ and $R$ depend only on the numbers of the inputs and of the gates of the circuit.
:::

::: proof
*Construction.* Let $C$ have $k$ inputs and $s_0$ gates. If $s_0 = 0$, add one gate that is not used. @prop:pcpg-quadratic gives a system with $m = s_0 + 1$ equations in $s = k + s_0$ variables, and the first $k$ variables are the bits of the input. The added proof has the two tables $f$ and $g$ of @sec:pcpg-exponential, so $N = 2^s + 2^{s^2}$.

There is one constraint for each choice of the coins $y, y', B, B', c$ and of a place $i \in \{1, \dots, k\}$, so $R = k \cdot 2^{2s + 2s^2 + m}$. It reads the eight bits of @sec:pcpg-exponential, the bit $f(y + e_i)$ and the bit $a_i$, where $e_i$ is the word with a single $1$ at the place $i$. It accepts if the Tests 1 to 3 accept and

4. *Input:* $f(y + e_i) + f(y) = a_i$.

*Part 1.* Let $C(a) = 1$. Take the solution $z$ of the system that begins with $a$, and the honest tables. Then $f(y + e_i) + f(y) = z_i = a_i$.

*Part 2.* Let $a$ be $\delta$-far from $C$, and take any tables. A uniform constraint has uniform coins and a uniform $i$ that is independent of them. As in the proof of @lem:pcpg-long-proof there are these cases, with $\theta = \frac{1}{20}$.

- One of the tables has at least the distance $\theta$ from the linear functions. Then Test 1 rejects with probability at least $\frac{1}{20}$.
- Otherwise $f$ is near $y \mapsto u \cdot y$ and $g$ is near $B \mapsto w \cdot B$. If $w \neq u u^T$, or if $u$ is not a solution of the system, then Test 2 or Test 3 rejects with probability at least $\frac{1}{20}$.
- Now let $u$ be a solution. Then $C$ accepts the word $(u_1, \dots, u_k)$. So $a_i \neq u_i$ for at least the part $\delta$ of all $i$. For each such $i$ we have $f(y + e_i) + f(y) = u_i$ with probability at least $1 - 2 \theta$, by @lem:pcpg-correct. Test 4 rejects with probability at least $\frac{9}{10} \delta$.

If $C$ accepts no word, the last case does not occur. Since $\delta \leq 1$, the probability is at least $\frac{\delta}{20}$ in all cases.
:::

::: example ex:pcpg-tester-size (The size of a small tester)
Let $C$ be one AND gate, so $k = 2$ and $s_0 = 1$. Then $s = 3$ and $m = 2$. The added proof has $2^3 + 2^9 = 520$ bits. The number of constraints is $2 \cdot 2^{6 + 18 + 2} = 134\,217\,728$. For a circuit with two inputs and ten gates it is $2^{324}$, a number with $98$ digits. The main part of the exponent is $2 s^2$.
:::

## Two vertices for each constraint

The next section needs constraints on two vertices. The step is the same as in @ex:pcpg-formula-graph. Let $\Sigma_0 = \{0, 1\}^{10}$, an alphabet with $1024$ letters. From the list of constraints for $C$ we make a constraint graph $T_C$ over $\Sigma_0$.

- It has a *bit vertex* for each of the $k + N$ places of $(a, \pi)$. The first bit of its letter is the bit at this place, and the other bits are ignored.
- It has a *test vertex* for each of the $R$ constraints. Its letter proposes the ten answers.
- It has ten edges for each constraint, from its test vertex to its ten places. If a place occurs twice in the list, there are two parallel edges. The edge number $h$ is satisfied if the ten proposed answers are accepted by the constraint and the answer number $h$ is the bit at the place.

::: lemma lem:pcpg-tester-graph (The tester as a constraint graph) {lean="none: uses circuits and constraint graphs, which are not in Mathlib"}
The graph $T_C$ has $10 R$ edges and no loops. Let $a \in \{0, 1\}^k$.

1. If $C(a) = 1$, there is an assignment that violates no edge and has the bits of $a$ at the first $k$ bit vertices.
2. If $a$ is $\delta$-far from $C$, then each assignment that has the bits of $a$ at the first $k$ bit vertices violates at least the part $\frac{\delta}{200}$ of the edges.
:::

::: proof
For Part 1 take the added proof of @lem:pcpg-tester and the true answers. For Part 2 let the assignment have the word $(a, \pi)$ at the bit vertices. At least $\frac{\delta}{20} R$ constraints reject $(a, \pi)$. If the ten edges of such a constraint were all satisfied, then the proposed answers would be the true bits, and the constraint would accept them. So at least $\frac{\delta}{20} R$ of the $10 R$ edges are violated.
:::

::: check chk:pcpg-testers
1. A circuit accepts only the word $0000$. How far is $0011$ from it, and which part of the edges of $T_C$ is violated at least?
2. A circuit accepts all words. What does Part 2 of @def:pcpg-tester require?
3. Which of the four tests reads the word $a$?
:::
