---
title: Probability spaces recalled
---

P1, @thm:rv-uniqueness said that a law on the line is fixed by its distribution function. The function gives only the probabilities of the half-lines $(-\infty, x]$, and the law gives the probabilities of all Borel sets. Why are the half-lines enough? A small example shows that this needs a reason.

::: example ex:pspace-two-sets (Two sets that do not fix a probability)
Let $\Omega = \{1, 2, 3, 4\}$ with all subsets as events. Let $\mathbb{P}$ be the uniform probability, and let $\mathbb{Q}$ give the mass $\frac12$ to each of the points $1$ and $4$ and nothing to $2$ and $3$. The two sets $\{1, 2\}$ and $\{1, 3\}$ generate all subsets of $\Omega$: their intersection is $\{1\}$, and with complements and unions we get each point. Yet
$$ \mathbb{P}(\{1, 2\}) = \mathbb{Q}(\{1, 2\}) = \tfrac12 , \qquad \mathbb{P}(\{1, 3\}) = \mathbb{Q}(\{1, 3\}) = \tfrac12 , $$
while $\mathbb{P}(\{1\}) = \frac14$ and $\mathbb{Q}(\{1\}) = \frac12$. Two probabilities agree on a family that generates the σ-algebra, and they differ.
:::

The family $\{ \{1, 2\}, \{1, 3\} \}$ is not closed under intersection, and this is what goes wrong. The half-lines are closed under intersection, since $(-\infty, x] \cap (-\infty, y] = (-\infty, \min(x, y)]$. This section recalls the facts of N6 that turn this remark into a proof. First it recalls the probability space itself, with its null events.

## Probability spaces and null events

A probability space $(\Omega, \mathcal{F}, \mathbb{P})$ is a set $\Omega$, a [[sigma-algebra]] $\mathcal{F}$ of subsets of $\Omega$ and a countably additive $\mathbb{P} \colon \mathcal{F} \to [0, 1]$ with $\mathbb{P}(\Omega) = 1$ (P1, @def:probability-space). In the words of N6 it is a measure space of total mass $1$. All the results of N6 on measure spaces apply to it, and the volume uses them by name.

An event $N$ with $\mathbb{P}(N) = 0$ is a *null event*. A property of the outcomes holds *almost surely*, written a.s., if the set of the outcomes where it fails is contained in a null event. This is the "almost everywhere" of N6, and of N3 for Lebesgue measure ([[almost-everywhere]]), in the language of probability. In @ex:pspace-first-head-even, a head comes almost surely: the sequence of all zeros is the only outcome without a head, and it is a null event.

The definition says "contained in a null event", and not "is a null event". The set where a property fails need not be an event. For example, take two random variables $X$ and $Y$ with $X = Y$ a.s., and change $Y$ on a subset of a null event that is not itself an event. The new $Y$ may stop being measurable. The completion removes this nuisance. It adds to $\mathcal{F}$ all subsets of null events.

::: proposition prop:pspace-complete (The completion of a probability space)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space, and let $\mathcal{N}$ be the family of the subsets of null events. Let $\bar{\mathcal{F}}$ be the family of the sets $A \cup M$ with $A \in \mathcal{F}$ and $M \in \mathcal{N}$, and put $\bar{\mathbb{P}}(A \cup M) = \mathbb{P}(A)$. Then:

1. $\bar{\mathcal{F}}$ is a σ-algebra that contains $\mathcal{F}$ and $\mathcal{N}$;
2. $\bar{\mathbb{P}}$ is well defined, and it is a probability on $\bar{\mathcal{F}}$ that extends $\mathbb{P}$;
3. each subset of a $\bar{\mathbb{P}}$-null set is in $\bar{\mathcal{F}}$, and $\bar{\mathbb{P}}$ is the only probability on $\bar{\mathcal{F}}$ that extends $\mathbb{P}$.
:::

::: proof
Each $M \in \mathcal{N}$ lies in a null event $N$. A countable union of sets $A_k \cup M_k$ is $(\bigcup A_k) \cup (\bigcup M_k)$, and $\bigcup M_k$ lies in the null event $\bigcup N_k$. For the complement, with $M \subseteq N$,
$$ (A \cup M)^c = (A^c \cap N^c) \cup (A^c \cap N \cap M^c) , $$
where $A^c \cap N^c \in \mathcal{F}$ and $A^c \cap N \cap M^c \subseteq N$. This proves part 1.

If $A \cup M = A' \cup M'$, with $M \subseteq N$ and $M' \subseteq N'$, then $A$ and $A'$ differ only inside $N \cup N'$. So $|\mathbb{P}(A) - \mathbb{P}(A')| \le \mathbb{P}(N \cup N') = 0$, and $\bar{\mathbb{P}}$ is well defined. If the sets $A_k \cup M_k$ are disjoint, so are the $A_k$, and $\bar{\mathbb{P}}(\bigcup (A_k \cup M_k)) = \mathbb{P}(\bigcup A_k) = \sum \mathbb{P}(A_k)$. This proves part 2.

A $\bar{\mathbb{P}}$-null set $A \cup M$ has $\mathbb{P}(A) = 0$, so it lies in the null event $A \cup N$, and its subsets are in $\mathcal{N}$. Any extension $\mathbb{Q}$ of $\mathbb{P}$ has $\mathbb{P}(A) \le \mathbb{Q}(A \cup M) \le \mathbb{P}(A \cup N) = \mathbb{P}(A)$. This proves part 3.
:::

The completion of the Borel sets of $[0, 1]$ under $\lambda$ is the σ-algebra of the Lebesgue measurable sets. It is much larger. The [[cantor-set]] $K$ has measure $0$ and as many points as $[0, 1]$, so it has $2^{\mathfrak{c}}$ subsets, and all of them are Lebesgue measurable. There are only $\mathfrak{c}$ Borel sets, so most subsets of $K$ are not Borel. Most of the volume works on a space that may or may not be complete. The results do not change, since an event and its version in the completion differ by a null set. Chapter 13 needs a complete space once, and says so there.

## The π-λ theorem

A family $\mathcal{P}$ of subsets of $\Omega$ is a *π-system* if it is closed under finite intersections. A family $\mathcal{L}$ is a *λ-system*, or Dynkin system, if it contains $\Omega$, contains $B \setminus A$ whenever it contains $A \subseteq B$, and contains the union of each increasing sequence of its sets. The two words are those of N6, Section 2.5, and the π-λ theorem of N6 (@thm:salg-pi-lambda) joins them: if a λ-system contains a π-system $\mathcal{P}$, then it contains the σ-algebra $\sigma(\mathcal{P})$ generated by $\mathcal{P}$.

A probability gives a λ-system at once: the events on which two probabilities agree. The rules for $B \setminus A$ and for increasing unions are the rules $\mathbb{P}(B \setminus A) = \mathbb{P}(B) - \mathbb{P}(A)$ and the continuity of probability (P1, @thm:continuity-of-probability). This is the whole proof of the next theorem, the form of N6, @thm:salg-uniqueness that the volume uses.

::: theorem thm:pspace-law-unique (A probability is fixed on a π-system)
Let $\mu$ and $\nu$ be probabilities on a measurable space $(E, \mathcal{E})$, and let $\mathcal{P}$ be a π-system with $\sigma(\mathcal{P}) = \mathcal{E}$. If $\mu(A) = \nu(A)$ for every $A \in \mathcal{P}$, then $\mu = \nu$ on $\mathcal{E}$. In particular:

1. two probabilities on the Borel sets of $\mathbb{R}$ with the same distribution function are equal;
2. two probabilities on the Borel sets of $\mathbb{R}^n$ with the same joint distribution function are equal;
3. two probabilities on the product σ-algebra of $\{0, 1\}^{\mathbb{N}}$ that agree on the cylinder sets are equal.
:::

::: proof
Let $\mathcal{L} = \{ A \in \mathcal{E} : \mu(A) = \nu(A) \}$. It contains $E$, since both have mass $1$. If $A \subseteq B$ are in $\mathcal{L}$, then $\mu(B \setminus A) = \mu(B) - \mu(A) = \nu(B) - \nu(A) = \nu(B \setminus A)$. If $A_1 \subseteq A_2 \subseteq \cdots$ are in $\mathcal{L}$, then by continuity $\mu(\bigcup A_k) = \lim \mu(A_k) = \lim \nu(A_k) = \nu(\bigcup A_k)$. So $\mathcal{L}$ is a λ-system that contains $\mathcal{P}$, and by the π-λ theorem it contains $\sigma(\mathcal{P}) = \mathcal{E}$.

For part 1, the half-lines $(-\infty, x]$ with $\emptyset$ form a π-system. They generate the Borel sets of $\mathbb{R}$: they give $(a, b] = (-\infty, b] \setminus (-\infty, a]$, the open interval $(a, b)$ is the union of the $(a, b - \frac1k]$, and each open set is a countable union of open intervals with rational ends. Part 2 is the same with the sets $(-\infty, x_1] \times \cdots \times (-\infty, x_n]$, closed under intersection by taking the smaller $x_i$ in each coordinate. For part 3, the cylinders of @eq:pspace-cylinder with $\emptyset$ form a π-system, since two cylinders are disjoint or nested, and they generate the product σ-algebra by definition.
:::

The proof does not use that the measures have mass $1$, only that they are finite and agree on $E$. @exr:pspace-intervals asks for the form with the intervals $(a, b]$. The theorem is the reason why a probability is often given only on a small family of sets. The distribution function, the joint distribution function and the probabilities of the cylinders are such families.

::: example ex:pspace-law-from-halflines (A law from its half-lines)
Let $U$ be uniform on $(0, 1)$, and let $X = -\ln U$. Then $\mathbb{P}(X \le x) = \mathbb{P}(U \ge e^{-x}) = 1 - e^{-x}$ for $x \ge 0$, and $0$ for $x < 0$. This is the distribution function of the exponential law with rate $1$. By @thm:pspace-law-unique, the law of $X$ is the exponential law on every Borel set, not only on the half-lines. For example $\mathbb{P}(X \in \mathbb{Q}) = 0$, and $\mathbb{P}(X \in K) = \int_K e^{-x} \, dx$ for the Cantor set $K$, which is $0$. Neither set is a half-line or a finite union of intervals, and the theorem still gives their probabilities.
:::

::: pitfall pit:pspace-pi-system (The generator must be closed under intersection)
"$\mu$ and $\nu$ agree on a family that generates the σ-algebra" is not enough, as @ex:pspace-two-sets shows. Check that the family is a π-system, or add its finite intersections to it. For the sets $\{1, 2\}$ and $\{1, 3\}$ we must add $\{1\}$. A probability that agrees with $\mathbb{P}$ on $\{1, 2\}$, $\{1, 3\}$ and $\{1\}$ is $\mathbb{P}$.
:::

::: check chk:pspace-recall
1. Show that the family of the intervals $[a, b)$ of $[0, 1)$ with $0 \le a \le b \le 1$ is a π-system.
2. Let $X = Y$ a.s. and $Y = Z$ a.s. Show that $X = Z$ a.s.
3. On $\{1, 2, 3, 4\}$, find a probability other than the uniform one that agrees with it on $\{1, 2\}$ and on $\{2, 3\}$. Which set must be added to the two to make a π-system?
:::
