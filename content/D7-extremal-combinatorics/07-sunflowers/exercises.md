---
title: Exercises
---

::: exercise exr:sunf-eight-triples {level=1}
The family $124$, $135$, $236$, $147$, $257$, $346$, $156$, $237$ of triples in $[7]$ has exactly two sunflowers with three petals. Find them, and give the kernels. (Which point lies in the most members?)
:::

::: exercise exr:sunf-two-petals {level=1}
Let $r = 2$.

1. What do @eq:sunf-erdos-rado and the block family say about $f_2(w)$? Compare with the true value.
2. How many members can a family of subsets of $[n]$ without a sunflower with two petals have?
3. Let $0 \le k < w$ and $n \ge 2w - k$. How many sunflowers with two petals and a kernel of $k$ points does the family of all $w$-sets in $[n]$ have?
:::

::: exercise exr:sunf-four-values {level=1}
Let $A$ be a random member of the family $\emptyset$, $\{1\}$, $\{1, 2\}$, $\{1, 2, 3\}$, each with probability $\frac 14$. Compute $H(A)$ with rule 1. Then compute $H(A_1)$, $H(A_2 \mid A_1)$ and $H(A_3 \mid A_1, A_2)$, and check the chain rule. Which of the numbers $H(A_2)$ and $H(A_2 \mid A_1)$ is larger?
:::

::: exercise exr:sunf-one-or-two {level=1}
Let $n \ge 2$, and let $\mathcal{F}$ be the family of all subsets of $[n]$ that contain 1 or 2 (or both). Show that $\mathcal{F}$ is union-closed, count its members, and find all frequencies.
:::

::: exercise exr:sunf-pairs-four {level=2}
Show that $f_4(2) = 10$.

1. Find two different families of 10 pairs without a sunflower with four petals. (Use a graph with 7 vertices for the first one, and a graph with a triangle as a component for the second one.)
2. Let $G$ be a graph with maximum degree at most 3, and with at most 3 pairwise disjoint edges. Use the Tutte-Berge formula (@thm:gmat-tutte-berge) to show that $G$ has at most 10 edges. (For the best set $S$ look at the components of $G - S$. How many edges can a component with 3, 5 or 7 vertices have?)
:::

::: exercise exr:sunf-disjoint-spread {level=2}
Let $w \ge 1$ and $r \ge 2$.

1. Let $\mathcal{F}$ be a family of $m$ pairwise disjoint $w$-sets. Find the smallest $\tau$ for which it is $\tau$-spread.
2. Let $\kappa > (r-1)w$, and let $\mathcal{H}$ be a $w$-uniform family that is $\frac 1\kappa$-spread. Show that $\mathcal{H}$ has $r$ pairwise disjoint members.
3. Conclude with @lem:sunf-spread-link that $f_r(w) \le ((r-1)w)^w$. Compare this with @eq:sunf-erdos-rado.
:::

::: exercise exr:sunf-threshold-two {level=2 compute=true}
Compare the two bounds of @sec:sunf-history for $r = 2$.

1. Show by hand, with $(w!)^{1/w} > \frac we$, that the bound of @thm:sunf-log-bound is smaller for all $w$ with $1914 \le w \le 2047$ and for all $w \ge 2088$.
2. Find with a program all $w$ at which the better bound changes.
3. What is the true value of $f_2(w)$? What does this say about the comparison of two upper bounds?
:::

::: exercise exr:sunf-lower-twelve {level=2}
1. Compare the lower bounds for $f_3(12)$ that come from blocks with two points, from the 6 pairs and from the 20 triples. Compare them with the upper bound @eq:sunf-erdos-rado.
2. Show that $f_3(w) \ge 0.73 \cdot 20^{w/3}$ for all $w \ge 1$.
3. Use $f_4(2) = 10$ to improve the lower bound $3^w$ for $f_4(w)$ when $w$ is even.
:::

::: exercise exr:sunf-small-member {level=2}
Let $\mathcal{F}$ be a finite union-closed family.

1. Let $\{a\} \in \mathcal{F}$. Show that $a$ has a frequency of at least $\frac 12$.
2. Let $\{a, b\} \in \mathcal{F}$ with $a \ne b$. Show that $a$ or $b$ has a frequency of at least $\frac 12$. (Sort the members by their intersection with $\{a, b\}$.)
:::

::: exercise exr:sunf-union-entropy {level=2}
Let $0 < p < 1$, and let $A$ and $B$ be independent random subsets of $[n]$ that contain each point with probability $p$, independently. Compute $H(A)$ and $H(A \cup B)$, and show that $H(A \cup B) > H(A)$ if and only if $p < \psi$.
:::

::: exercise exr:sunf-small-n {level=2}
Let $k \ge 2$ and $n \ge k + 1$. Show that a $(k-1)$-intersecting family of $k$-sets in $[n]$ has at most $\max(n - k + 1, \, k + 1)$ members, and that both numbers occur. So for which $n$ is the star of a $(k-1)$-set not the largest family? (If the family is not contained in a star, show that all its members lie in one set with $k + 1$ points.)
:::

::: exercise exr:sunf-intersections {level=2}
A family $\mathcal{G}$ of subsets of $[n]$ is closed under intersections if $A \cap B \in \mathcal{G}$ for all $A, B \in \mathcal{G}$. Let $\mathcal{G}$ be such a family with at least one member different from $[n]$.

1. Show that some point of $[n]$ lies in at most $0.6181 \, \lvert \mathcal{G} \rvert$ members.
2. State a conjecture for such families that is equivalent to the conjecture of Frankl, and prove that it is equivalent.
:::

::: exercise exr:sunf-equality {level=3}
Find all pairs $(x, y)$ in $[0, 1]^2$ with equality in @lem:sunf-two-variables.
:::

::: exercise exr:sunf-log-frequency {level=3}
Let $\mathcal{F}$ be a union-closed family with $m \ge 2$ members, all finite. Show without entropy that some point lies in at least $\frac{m - 1}{\log_2 m}$ members. (Take a smallest set $T$ of points that meets each nonempty member. What can you say about the sets $A \cap T$ with $A \in \mathcal{F}$?)
:::

::: exercise exr:sunf-kernel-size {level=3}
Let $0 \le l < k \le n$ and $r \ge 2$. Let $\mathcal{F}$ be a family of $k$-sets in $[n]$ that has no sunflower with $r$ petals and a kernel of at most $l$ points. (Sunflowers with a larger kernel are allowed.) Show that
$$ \lvert \mathcal{F} \rvert \le \frac{k!}{(k-l-1)!} \, (r-1)^{l+1} \binom{n-l-1}{k-l-1} . $$
Give an example which shows that for fixed $k$, $l$ and $r$ the order $n^{k-l-1}$ is right.
:::

::: exercise exr:sunf-infinite {level=3}
An infinite sunflower is an infinite family of sets in which all intersections of two distinct members are the same set.

1. Let $w \ge 1$. Show that every infinite family of $w$-sets contains an infinite sunflower.
2. Find an infinite family of finite sets that has no sunflower with three petals.
:::

::: exercise exr:sunf-nearly-closed {level=4 source=chaselovett2022}
This exercise shows that the constant $\psi$ is best possible for families that are nearly closed under unions [@chaselovett2022]. For large $n$ let $m = \lceil \psi n + n^{2/3} \rceil$. Let $\mathcal{F}_1$ be the family of all $m$-sets in $[n]$, let $\mathcal{F}_2$ be the family of all subsets of $[n]$ with at least $(1 - \psi) n$ points, and let $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2$.

1. Show that $\binom nm \ge \frac{1}{n+1} 2^{h(m/n) n}$. (Which value of a binomial random variable with the parameters $n$ and $\frac mn$ is most likely?)
2. Show that $\lvert \mathcal{F}_2 \rvert / \lvert \mathcal{F}_1 \rvert \to 0$ for $n \to \infty$.
3. Let $A$ and $B$ be independent uniform random members of $\mathcal{F}$. Show that $\mathbb{P}(A \cup B \in \mathcal{F}) \to 1$. (First take $A$ and $B$ in $\mathcal{F}_1$. Find the mean of $\lvert A \cup B \rvert$, and use Chebyshev's inequality.)
4. Show that all points have the same frequency in $\mathcal{F}$, and that it tends to $\psi$.
:::

::: exercise exr:sunf-six-points {level=2 compute=true}
Let $\mathcal{F}$ be a family of triples in $[6]$ without a sunflower with three petals.

1. Show by hand that $\lvert \mathcal{F} \rvert \le 10$. (In how many members can a pair of points lie?)
2. Find a family with 10 members with a program. How many are there? Check that in your family every two members meet.
3. Use @prop:sunf-copies to show $f_3(3) \ge 20$.
:::

::: exercise exr:sunf-lean {level=2 lean=true}
Let `X : Finset α`. State and prove in Lean with Mathlib:

1. The family `X.powerset` is closed under unions.
2. If `a ∈ X`, then exactly half of the members of `X.powerset` contain `a`. (Avoid division: say that twice one number is another number.)
:::

## Talk about it

- Show a friend three edges at one vertex and three disjoint edges, and ask for the largest graph without both pictures. Which argument convinces a person who has never seen a proof?
- Why does the entropy argument for unions stop at 0.38196, while all examples point to one half? What would a proof of one half have to see that this proof does not see?
- *Teach it.* Give each student one card with a pair or a triple of numbers. Let the class find three cards that form a sunflower, and count how many cards they need until they always succeed. Compare with the bound $w! \cdot 2^w$.
- Project: Search for union-closed families in which the largest frequency is close to $\frac 12$, but which are not power sets. Start with random generators, and change one generator at a time. Which of your families are products of smaller ones?
