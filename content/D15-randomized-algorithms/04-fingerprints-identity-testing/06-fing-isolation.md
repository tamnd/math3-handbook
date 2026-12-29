---
title: The isolation lemma
---

A graph can have many perfect matchings: $K_{n,n}$ has $n!$ of them. A parallel algorithm that wants to find one must make all its processors look for the same one. Mulmuley, Vazirani and Vazirani found a way to do this with random weights [@mulmuley1987]. With good probability, one matching is lighter than all the others, and the processors can agree on it.

## The lemma

Let $X = \{1, \dots, m\}$ be a finite set, and let $\mathcal{F}$ be a family of subsets of $X$. Give each element $x \in X$ a weight $w(x)$. The weight of a set $S \subseteq X$ is $w(S) = \sum_{x \in S} w(x)$. A set $S \in \mathcal{F}$ has minimum weight if $w(S) \le w(T)$ for all $T \in \mathcal{F}$.

::: theorem thm:fing-isolation (Isolation lemma) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $\mathcal{F}$ be a nonempty family of subsets of $X = \{1, \dots, m\}$, and let $N \ge 1$. Choose the weights $w(1), \dots, w(m)$ independently and uniformly from $\{1, \dots, N\}$. Then
$$ \mathbb{P}\bigl(\text{exactly one set of } \mathcal{F}
    \text{ has minimum weight}\bigr) \ge 1 - \frac{m}{N} . $$
:::

The bound does not depend on the number of sets in $\mathcal{F}$, which can be close to $2^m$. This is the surprise of the **isolation lemma**.

::: proof
Call an element $x$ ambiguous if some set of minimum weight contains $x$ and some other set of minimum weight does not. Since $\mathcal{F}$ is nonempty and finite, it has at least one set of minimum weight. Let $D$ be the event that more than one set has minimum weight. If $D$ holds, take two such sets $S \ne T$. Then some $x$ lies in exactly one of $S$ and $T$, and this $x$ is ambiguous. So, by the union bound (@thm:union-bound),
$$ \mathbb{P}(D) \le \sum_{x=1}^{m} \mathbb{P}(x \text{ is ambiguous}) . $$

We show that each term is at most $\frac{1}{N}$.

Fix $x$, and fix the weights of all elements other than $x$. Let $\lambda_0$ be the least weight of a set $T \in \mathcal{F}$ with $x \notin T$, and let $\lambda_1$ be the least value of $w(S \setminus \{x\})$ for a set $S \in \mathcal{F}$ with $x \in S$. If there is no such set, put $\lambda_0 = \infty$ or $\lambda_1 = \infty$. Neither $\lambda_0$ nor $\lambda_1$ depends on $w(x)$. The least weight of a set that contains $x$ is $\lambda_1 + w(x)$, and the least weight of a set that does not contain $x$ is $\lambda_0$. So $x$ is ambiguous exactly when $\lambda_1 + w(x) = \lambda_0$, that is, when $w(x)$ is equal to the threshold
$$ \alpha_x = \lambda_0 - \lambda_1 . $$
If $w(x) < \alpha_x$, then every set of minimum weight contains $x$. If $w(x) > \alpha_x$, then none does. The weight $w(x)$ is independent of the other weights, and so of $\alpha_x$, and it takes each value with probability $\frac{1}{N}$. So $x$ is ambiguous with probability at most $\frac{1}{N}$, given any weights of the other elements. Hence the same bound holds without the condition.
:::

The proof never uses the structure of $\mathcal{F}$. It uses only that the weights are independent and that $w(x)$ takes no value with probability more than $\frac{1}{N}$. With $N = 2m$ the lemma gives a unique set of minimum weight with probability at least $\frac{1}{2}$. Mulmuley, Vazirani and Vazirani state it in this form.

::: example ex:fing-isolation-k33 (Weights on the three by three graph)
Take $K_{3,3}$ with its $m = 9$ edges and $N = 2m = 18$. Write the weight of $u_i v_j$ in the cell $(i, j)$:
$$ w = \begin{pmatrix} 3 & 7 & 12 \\ 5 & 1 & 9 \\
    11 & 4 & 6 \end{pmatrix} . $$
The six perfect matchings $\sigma = 123, 132, 213, 231, 312, 321$ have the weights $10, 16, 18, 27, 21, 24$. So the matching $\{u_1 v_1, u_2 v_2, u_3 v_3\}$ of weight $10$ is the unique one of minimum weight.

Look at the edge $u_1 v_1$. The matchings without it are $213, 231, 312, 321$, so $\lambda_0 = 18$. The matchings with it are $123$ and $132$, so $\lambda_1 = 10 - 3 = 7$. The threshold is $\alpha = 11$. The edge would be ambiguous only for the weight $11$. Its weight $3$ is smaller, so it lies in every matching of minimum weight. For the edge $u_2 v_2$ we get $\lambda_0 = 16$ and $\lambda_1 = 9$, so $\alpha = 7$, and its weight is $1$. @fig:fing-isolation shows the two least weights for $u_1 v_1$ as functions of its weight.
:::

::: figure fig:fing-isolation {fig=d15-fing-isolation width=0.85}
The two least weights for the edge $u_1 v_1$ of @ex:fing-isolation-k33, as functions of its weight $w$ from $1$ to $18$. The rising line is the least weight $7 + w$ of a matching with the edge. The dashed flat line is the least weight $18$ of a matching without it. They cross at the threshold $w = 11$, which is circled. The actual weight $w = 3$ is marked on the rising line.
:::

The bound $1 - m/N$ is crude for most families. For $K_{4,4}$, with $m = 16$ edges and $24$ perfect matchings, we drew $100000$ weight vectors for each $N$, with the generator PCG seeded with $(2026, 4)$. The share of vectors with a unique matching of minimum weight was $0.86271$ for $N = 16$, $0.92941$ for $N = 32$ and $0.96455$ for $N = 64$. The lemma gives $0$, $\frac{1}{2}$ and $\frac{3}{4}$. An exercise shows that for the family of the $m$ sets $\{x\}$ the failure probability is still at least $\frac{3m}{8N}$ when $N \ge m$ and $m \ge 2$. So no bound of the form $1 - cm/N$ with $c < \frac{3}{8}$ holds for all families.

::: example ex:fing-isolation-pairs (Pairs from three elements)
Let $U = \{a, b, c\}$, so $m = 3$, and let $\mathcal{F}$ hold the three sets $\{a, b\}$, $\{a, c\}$ and $\{b, c\}$. Each set is $U$ without one element, so its weight is $w(U)$ minus the weight of the missing element. A set of minimum weight leaves out an element of maximum weight. So the set of minimum weight is unique exactly when the maximum of $w(a), w(b), w(c)$ is taken only once.

We count the weight vectors in $\{1, \dots, N\}^3$ whose maximum $k$ is taken once. There are $3$ choices for the element with the weight $k$, and $(k - 1)^2$ choices for the other two weights. For $N = 6$ this gives
$$ \sum_{k=1}^{6} 3(k - 1)^2 = 3(0 + 1 + 4 + 9 + 16 + 25) = 165 $$
of the $216$ vectors, a share of $\frac{55}{72} \approx 0.764$. The lemma gives $1 - \frac{3}{6} = \frac{1}{2}$. For $N = 3$ the share is $\frac{15}{27} = \frac{5}{9}$, while the lemma gives only $0$.
:::

## Parallel computation

The next section finds the matching with determinants, all computed at once. We say what this means. The class NC holds the problems that a parallel machine solves in time polynomial in $\log n$ on $n^{O(1)}$ processors, where $n$ is the size of the input. D14 Computational Complexity defines it in Chapter 6 with circuits. Its randomized version, with random bits, is called RNC.

The determinant is in NC. Csanky showed that the determinant of an $n \times n$ matrix over a field of characteristic $0$ can be computed in $O(\log^2 n)$ parallel steps of field arithmetic with polynomially many processors [@csanky1976]. Mulmuley, Vazirani and Vazirani use an algorithm of Pan. It computes $\det B$ and all the cofactors of an $n \times n$ matrix $B$ whose entries are integers of $\ell$ bits. It takes time $O(\log^2 n)$ on $O(n^{3.5} \ell)$ processors [@mulmuley1987]. We use this as a fact from outside the book.

::: check chk:fing-isolation

1. In the proof of @thm:fing-isolation, why does $\alpha_x$ not depend on $w(x)$?
2. A family has $m = 50$ elements. How large must $N$ be for the lemma to give a unique set of minimum weight with probability at least $0.9$?
3. In @ex:fing-isolation-k33, change the weight of $u_1 v_1$ to $11$. Which matchings have minimum weight now?
:::
