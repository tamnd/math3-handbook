---
title: Consequences of the axioms
---

A machine has 50 parts. Each part fails during a year with probability $0.001$, and we know nothing about how the failures depend on each other. Can we say anything about the chance that some part fails? The answer is yes: the chance is at most $50 \cdot 0.001 = 0.05$, whatever the dependence is. This section proves this bound and the other rules that you used with dice, from the axioms and nothing else.

## The basic rules

::: theorem thm:probability-properties (Rules of probability)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space and let $A, B \in \mathcal{F}$.

1. (Complement) $\mathbb{P}(A^c) = 1 - \mathbb{P}(A)$.
2. (Difference) If $A \subseteq B$, then $\mathbb{P}(B \setminus A) = \mathbb{P}(B) - \mathbb{P}(A)$.
3. (Monotonicity) If $A \subseteq B$, then $\mathbb{P}(A) \le \mathbb{P}(B)$.
4. (Inclusion-exclusion) $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$.
:::

::: proof
1. The sets $A$ and $A^c$ are disjoint, and $A \cup A^c = \Omega$. By finite additivity (@prop:ps-finite-additivity), $\mathbb{P}(A) + \mathbb{P}(A^c) = \mathbb{P}(\Omega) = 1$.
2. Since $A \subseteq B$, the set $B$ is the disjoint union of $A$ and $B \setminus A$. So $\mathbb{P}(B) = \mathbb{P}(A) + \mathbb{P}(B \setminus A)$, and we subtract $\mathbb{P}(A)$, which is a finite number.
3. By part 2, $\mathbb{P}(B) - \mathbb{P}(A) = \mathbb{P}(B \setminus A) \ge 0$.
4. The set $A \cup B$ is the disjoint union of $A$ and $B \setminus A$, and $B \setminus A = B \setminus (A \cap B)$ with $A \cap B \subseteq B$. By finite additivity and part 2,
$$ \mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B \setminus (A \cap B)) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B) . $$
:::

::: lean thm:probability-properties
:::

The values of $\mathbb{P}$ lie in $[0, 1]$ by the definition. Monotonicity shows again that $\mathbb{P}(A) \le \mathbb{P}(\Omega) = 1$, so this part of the definition could be dropped: it follows from the other parts once we know $\mathbb{P}(A) \ge 0$.

::: example ex:ps-at-least-one-six (At least one six)
Roll a die four times, with the 1296 equally likely words of length 4. Let $A$ be "at least one six". Its complement "no six" has $5^4 = 625$ words. So $\mathbb{P}(A) = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0.518$. The complement rule turns a hard count, the words with one, two, three or four sixes, into an easy one.
:::

For three events, apply part 4 twice. Write $A \cup B \cup C = (A \cup B) \cup C$ and $(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$. Then
$$ \mathbb{P}(A \cup B \cup C) = \mathbb{P}(A) + \mathbb{P}(B) + \mathbb{P}(C) - \mathbb{P}(A \cap B) - \mathbb{P}(A \cap C) - \mathbb{P}(B \cap C) + \mathbb{P}(A \cap B \cap C) . $$
@exr:ps-inclusion-exclusion-three asks you to fill in the steps. The pattern continues to $n$ events, with signs that alternate, as in the counting principle of inclusion and exclusion.

## The union bound

Inclusion-exclusion needs the probabilities of all the intersections. Often we do not know them. Then a bound helps: drop all the corrections, and the sum of the probabilities is too large, never too small. @fig:ps-union-bound shows why: in the sum, the parts where the events overlap count twice or three times.

::: figure fig:ps-union-bound {fig=p1-union-bound width=1.0}
The union bound. (a) Three overlapping events $A_1$, $A_2$ and $A_3$, with areas about $0.18$, $0.15$ and $0.13$; their union is shaded and has the area $0.35$. (b) The three probabilities stacked give $0.46$, more than the probability $0.35$ of the union, because the overlaps count more than once.
:::

::: theorem thm:union-bound (Union bound)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space and let $A_1, A_2, A_3, \ldots \in \mathcal{F}$. Then
$$ \mathbb{P}\left(\bigcup_{n=1}^{\infty} A_n\right) \le \sum_{n=1}^{\infty} \mathbb{P}(A_n) . $$
The same holds for finitely many events: $\mathbb{P}(A_1 \cup \cdots \cup A_n) \le \mathbb{P}(A_1) + \cdots + \mathbb{P}(A_n)$.
:::

::: proof
We make the events disjoint without changing their union. Put $B_1 = A_1$ and
$$ B_n = A_n \setminus (A_1 \cup \cdots \cup A_{n-1}) \quad \text{for } n \ge 2 . $$
So $B_n$ is the part of $A_n$ that is not in an earlier event. Each $B_n$ is in $\mathcal{F}$ by @prop:ps-sigma-closed.

The sets $B_n$ are pairwise disjoint. Let $m < n$. Then $B_m \subseteq A_m$, and $B_n$ has no point of $A_m$, so $B_m \cap B_n = \varnothing$.

The sets $B_n$ have the same union as the sets $A_n$. Each $B_n \subseteq A_n$, so $\bigcup_n B_n \subseteq \bigcup_n A_n$. Conversely, let $\omega \in \bigcup_n A_n$, and let $n$ be the smallest index with $\omega \in A_n$. Then $\omega$ is in no earlier $A_m$, so $\omega \in B_n$.

Now countable additivity and monotonicity (@thm:probability-properties, part 3, with $B_n \subseteq A_n$) give
$$ \mathbb{P}\left(\bigcup_{n} A_n\right) = \mathbb{P}\left(\bigcup_{n} B_n\right) = \sum_{n} \mathbb{P}(B_n) \le \sum_{n} \mathbb{P}(A_n) . $$
For finitely many events, put $A_k = \varnothing$ for the indices after the last one.
:::

::: lean thm:union-bound
:::

The method of the proof, to replace events by disjoint pieces with the same union, is the main tool of this chapter. We use it again for continuity in @sec:ps-continuity.

::: example ex:ps-machine (The machine with 50 parts)
Let $A_k$ be the event "part $k$ fails", with $\mathbb{P}(A_k) = 0.001$ for $k = 1, \ldots, 50$. The event "some part fails" is $A_1 \cup \cdots \cup A_{50}$. By the union bound its probability is at most $50 \cdot 0.001 = 0.05$, so the machine works with probability at least $0.95$. If the parts fail independently, the exact value is $1 - 0.999^{50} \approx 0.0488$, close to the bound. If part 1 fails exactly when all the others fail, the value is $0.001$. The bound holds in all cases.
:::

::: example ex:ps-birthday-bound (Shared birthdays)
Put $n$ people in a room, and suppose that each birthday is one of 365 days, all equally likely and independent. For a pair of people, the chance that they share a birthday is $\frac{1}{365}$. There are $\binom{n}{2}$ pairs, so by the union bound
$$ \mathbb{P}(\text{some pair shares a birthday}) \le \binom{n}{2} \frac{1}{365} . $$
For $n = 10$ this gives at most $\frac{45}{365} \approx 0.123$; the exact value is about $0.117$. The bound is good when it is small. For $n = 30$ it gives $\frac{435}{365} > 1$, which is true and useless.
:::

::: pitfall pit:ps-union-bound-equality (The union bound is not an equality)
The union bound becomes an equality only when the overlaps have probability 0. A common error is to add probabilities of events that are not disjoint, such as "the chance of at least one six in 6 rolls is $6 \cdot \frac16 = 1$". The right value is $1 - (5/6)^6 \approx 0.665$. A sum of probabilities above 1 is a sure sign that the events overlap.
:::

::: check chk:ps-rules
1. If $\mathbb{P}(A) = 0.6$, $\mathbb{P}(B) = 0.5$ and $\mathbb{P}(A \cup B) = 0.8$, find $\mathbb{P}(A \cap B)$ and $\mathbb{P}(A \setminus B)$.
2. Can there be events with $\mathbb{P}(A) = 0.7$, $\mathbb{P}(B) = 0.6$ and $\mathbb{P}(A \cap B) = 0.2$? Give a reason.
3. Show that $\mathbb{P}(A \cap B) \ge \mathbb{P}(A) + \mathbb{P}(B) - 1$ for all events $A$ and $B$.
:::
