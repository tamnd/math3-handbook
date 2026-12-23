---
title: From spread families to a better bound
---

The proof of the bound of Erdős and Rado chooses one point that lies in many members, and removes it. This costs a factor $w$ in the first step, a factor $w - 1$ in the second, and so $w!$ in total. We do better if we remove a whole set of points at once, until no small set lies in too many members. Then a random choice finds the petals.

## Links

::: definition def:sunf-link (Link)
Let $\mathcal{F}$ be a family and $S$ a finite set. The *link* of $S$ in $\mathcal{F}$ is the family
$$ \mathcal{F}_S = \{ A \setminus S : S \subseteq A \in \mathcal{F} \} . $$
:::

The map $A \mapsto A \setminus S$ is injective on the members that contain $S$. So $\lvert \mathcal{F}_S \rvert$ is the number of members of $\mathcal{F}$ that contain $S$. For a $w$-uniform family $\mathcal{F}$ the link $\mathcal{F}_S$ is $(w - \lvert S \rvert)$-uniform. If the link has a sunflower with $r$ petals and the kernel $K$, then $\mathcal{F}$ has one with the kernel $K \cup S$: add $S$ to each of its sets.

Recall from @def:kkc-spread that a nonempty finite family $\mathcal{H}$ is $\tau$-spread if for every finite set $T$ at most the share $\tau^{\lvert T \rvert}$ of the members contain $T$. In D4 this is a [[spread-measure]] that gives every member the same probability. For $\tau < 1$ it means that large sets $T$ lie in few members. For example, take $w$ disjoint blocks with $m$ points each, and all $m^w$ sets with one point in every block. A set $T$ with at most one point in each block lies in the share $m^{-\lvert T \rvert}$ of the members, and all other sets lie in none. So this family is $\frac 1m$-spread.

::: lemma lem:sunf-spread-link (A spread link)
Let $\kappa > 0$ and $w \ge 1$, and let $\mathcal{F}$ be a finite $w$-uniform family with more than $\kappa^w$ members. Then there is a set $S$ with $\lvert S \rvert < w$ such that the link $\mathcal{F}_S$ is nonempty and $\frac{1}{\kappa}$-spread.
:::

::: proof
Look at all subsets $S$ of members of $\mathcal{F}$ with
$$ \lvert \mathcal{F}_S \rvert \ge \kappa^{-\lvert S \rvert} \, \lvert \mathcal{F} \rvert . $$ {#eq:sunf-heavy}
The empty set is one of them. Let $S$ be one with the largest number of points. The link $\mathcal{F}_S$ is nonempty, since $\lvert \mathcal{F} \rvert > 0$. If $\lvert S \rvert = w$, then $S$ is a member and $\mathcal{F}_S = \{\emptyset\}$. But the right side of @eq:sunf-heavy is $\kappa^{-w} \lvert \mathcal{F} \rvert > 1$, a contradiction. So $\lvert S \rvert < w$.

Now let $T$ be a nonempty finite set. If $T$ meets $S$, or if no member of $\mathcal{F}$ contains $S \cup T$, then no member of $\mathcal{F}_S$ contains $T$. Otherwise the number of members of $\mathcal{F}_S$ that contain $T$ is $\lvert \mathcal{F}_{S \cup T} \rvert$. The set $S \cup T$ is larger than $S$, so @eq:sunf-heavy fails for it. Hence
$$ \lvert \mathcal{F}_{S \cup T} \rvert < \kappa^{-\lvert S \rvert - \lvert T \rvert} \, \lvert \mathcal{F} \rvert \le \kappa^{-\lvert T \rvert} \, \lvert \mathcal{F}_S \rvert . $$
For $T = \emptyset$ the share is 1, which is allowed.
:::

::: example ex:sunf-link (Nine triples)
Let $\mathcal{F}$ be the family with the nine members
$$ 123, \; 124, \; 125, \; 126, \; 127, \; 147, \; 345, \; 367, \; 456 , $$
and let $\kappa = 2$. Since $9 > 2^3$, the lemma applies. A set with 2 points satisfies @eq:sunf-heavy if it lies in at least $\frac 94$ members, so in at least 3. The pair $12$ lies in five members. Every other pair lies in at most two. So the proof takes $S = \{1, 2\}$, and the link is the family $\{3\}, \{4\}, \{5\}, \{6\}, \{7\}$, as in @fig:sunf-link. Each point lies in $\frac 15 \le \frac 12$ of its members, so it is $\frac 12$-spread. The five members of $\mathcal{F}$ that contain $12$ form a sunflower.
:::

::: figure fig:sunf-link {fig=d7-sunf-link width=1}
The family of @ex:sunf-link. Left: the nine members as rows, and the points $1, \dots, 7$ as columns. The five marked rows contain the set $S = \{1, 2\}$. Right: the link of $S$ has the five members $\{3\}, \dots, \{7\}$.
:::

## Random parts

::: theorem thm:sunf-log-bound (A bound with a logarithm)
Let $w \ge 1$ and $r \ge 2$. Every family of more than
$$ \Big( 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) \Big)^w $$ {#eq:sunf-log-bound}
distinct sets with $w$ points each has a sunflower with $r$ petals.
:::

For the proof we need the bound for thresholds from D4. Let $X$ be a finite set and $\mathcal{U}$ a nontrivial up-set of subsets of $X$: with a set it contains all larger subsets of $X$, it is not empty, and it does not contain $\emptyset$. Let $X_p$ be a random subset of $X$ that contains each point with probability $p$, independently. The probability $\mathbb{P}(X_p \in \mathcal{U})$ increases with $p$, and it is $\frac 12$ at the critical probability $p_c(\mathcal{U})$. Let the minimal elements of $\mathcal{U}$ have at most $\ell$ points. If the family of the minimal elements is $\tau$-spread, then @cor:kkc-fknp gives
$$ p_c(\mathcal{U}) \le 16 \, \tau \, \big( \lfloor \log_2 \ell \rfloor + 1 \big) . $$ {#eq:sunf-fknp}

::: proof
Plan: pass to a spread link. Put each point at random into one of $2r$ parts. Every part contains a member of the link with probability at least $\frac 12$, so on average at least $r$ parts do. Parts are disjoint, so this gives $r$ disjoint members of the link.

*Step 1, the link.* Let $\mathcal{F}$ be the family. If it is infinite, replace it by a finite subfamily that is still large enough. Let $L = \lfloor \log_2 w \rfloor$ and $\kappa = 32 r (L + 1)$. By @lem:sunf-spread-link there is a set $S$ with $\lvert S \rvert < w$ such that $\mathcal{H} = \mathcal{F}_S$ is nonempty and $\frac 1\kappa$-spread. All members of $\mathcal{H}$ have $w' = w - \lvert S \rvert$ points, and $1 \le w' \le w$.

*Step 2, the up-set.* Let $X$ be the union of the members of $\mathcal{H}$, a finite set. Let $\mathcal{U}$ be the family of all subsets of $X$ that contain a member of $\mathcal{H}$. This is an up-set. It is not empty, and $\emptyset \notin \mathcal{U}$ since $w' \ge 1$. All members of $\mathcal{H}$ have the same size, so none contains another one, and the minimal elements of $\mathcal{U}$ are exactly the members of $\mathcal{H}$. By @eq:sunf-fknp with $\tau = \frac 1\kappa$ and $\ell = w' \le w$,
$$ p_c(\mathcal{U}) \le \frac{16}{\kappa} \, \big( \lfloor \log_2 w' \rfloor + 1 \big) \le \frac{16 (L + 1)}{32 r (L + 1)} = \frac{1}{2r} . $$

*Step 3, the parts.* Put each point of $X$ into one of the parts $X_1, \dots, X_{2r}$, each with probability $\frac{1}{2r}$, independently of the other points. Fix $i$. The set $X_i$ contains each point with probability $\frac{1}{2r}$, independently. So it has the law of $X_p$ with $p = \frac{1}{2r} \ge p_c(\mathcal{U})$, and it contains a member of $\mathcal{H}$ with probability at least $\frac 12$. Let $N$ be the number of $i$ for which this happens. The expectation of a sum is the sum of the expectations, so
$$ \mathbb{E}[N] \ge 2r \cdot \frac 12 = r . $$
A random variable takes a value at least as large as its expectation. So some partition of $X$ has at least $r$ parts that contain a member of $\mathcal{H}$.

*Step 4, the sunflower.* Choose $r$ such parts and a member of $\mathcal{H}$ in each. These $r$ members are nonempty and lie in disjoint parts, so they are distinct and pairwise disjoint. They form a sunflower in $\mathcal{H}$ with the empty kernel. If we add $S$ to each, we get a sunflower in $\mathcal{F}$ with $r$ petals and the kernel $S$.
:::

@fig:sunf-random-parts shows Step 3 for $r = 3$. The theorem of D4 does all the hard work. It says that a random part of density $\frac{1}{2r}$ contains a whole member, although a fixed member lies in it only with the tiny probability $(2r)^{-w'}$.

::: figure fig:sunf-random-parts {fig=d7-sunf-random-parts width=1}
A random partition of 36 points into $2r = 6$ parts, for $r = 3$. The digit at a point is the number of its part. The family has as members the 60 pairs of neighboring points in the grid. The pairs that lie inside one part are joined by lines. Three thick lines from three different parts form a sunflower with the empty kernel.
:::

::: pitfall pit:sunf-independent-parts (The parts are not independent)
Each single part $X_i$ is a random set with independent points. But different parts depend on each other: if a point lies in $X_1$, it does not lie in $X_2$. So we may not multiply probabilities of events for different parts. The proof does not do this. It adds expectations, and for this no independence is needed.
:::

The theorem holds for all $w \ge 1$ and $r \ge 2$, but for small $w$ it says less than the bound of Erdős and Rado. The next section finds the exact place where this changes.

::: check chk:sunf-spread
1. Let $\mathcal{F}$ be the family of all 45 pairs in $[10]$. For which $\tau$ is it $\tau$-spread?
2. In @ex:sunf-link take $\kappa = 1$. Which sets $S$ can the proof of @lem:sunf-spread-link choose?
3. Where does the proof of @thm:sunf-log-bound use that the link has members with at least one point?
:::
