---
title: Decision trees and certificates
---

Recall the function of @ex:wcub-selector: the first bit selects, so $f(x) = x_2$ when $x_1 = 1$ and $f(x) = x_3$ when $x_1 = -1$. You can compute $f$ with two questions. First ask for $x_1$. If the answer is $1$, ask for $x_2$ and return it; else ask for $x_3$ and return it. @fig:dsen-tree draws this plan as a tree. Each input needs two questions, although $f$ depends on all three bits. This section counts such questions, and it counts the bits that a short proof of the value must show.

::: figure fig:dsen-tree {fig=d9-dsen-tree width=0.6}
A decision tree of depth 2 for the function in which $x_1$ selects $x_2$ or $x_3$. The root asks for $x_1$, the left edge is the answer $1$ and the right edge the answer $-1$. The four leaves carry the values. The tree reads two bits on each input and depends on three bits.
:::

## Decision trees

::: definition def:dsen-tree (Decision tree) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
A **decision tree for a Boolean function** of $n$ bits is a finite rooted tree with these labels. Each inner vertex carries an index $i \in [n]$ and has two children, one for the answer $x_i = 1$ and one for the answer $x_i = -1$. Each leaf carries a value in $\{-1, 1\}$. On the input $x$ the tree starts at the root. At each inner vertex with the label $i$ it goes to the child for the answer $x_i$, and it returns the value of the leaf that it reaches. The tree *computes* $f$ if it returns $f(x)$ on each input $x$. Its *depth* is the largest number of edges on a path from the root to a leaf. The *decision tree depth* $D(f)$ is the smallest depth of a tree that computes $f$.
:::

A constant function has a tree with one leaf and no question, so $D(f) = 0$. Conversely, a tree of depth 0 returns the same value on each input, so $D(f) = 0$ only for the two constants. At the other end, the tree that asks for $x_1, x_2, \dots, x_n$ in this order on each path has $2^n$ leaves, one for each input, and computes every $f$. So $D(f)$ is an integer from $0$ to $n$. A path may ask for the same index twice, but the second answer is known, so we can remove that question. Hence we may assume that no path repeats an index.

::: example ex:dsen-maj-depth (The majority needs all three bits)
We show $D(\mathrm{Maj}_3) = 3$. Take any tree of depth at most 2 in which no path asks a bit twice. Follow the input chosen by these answers: the first question gets the answer $1$, and the second question gets the answer $-1$. After two questions, one known vote is $1$ and one is $-1$. The third vote decides, and it can still be $1$ or $-1$. So the leaf has the wrong value for one of these two inputs. A path that stops earlier leaves even more open. The tree that asks all three bits has depth 3.
:::

The argument is an *adversary argument*: we answer the questions of the tree in a way that keeps the value open as long as possible. Such arguments give lower bounds for $D(f)$.

## Certificates

A tree proves its value by the answers on its path. A shorter proof may exist. In the selector at $x = (1, 1, -1)$, the two bits $x_1 = 1$ and $x_2 = 1$ fix the value $1$, whatever $x_3$ is. Such a set of bits is a certificate.

::: definition def:dsen-certificate (Certificate) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $f$ be a Boolean function on $n$ bits and let $x$ be a point. A set $S \subseteq [n]$ is a *certificate* of $f$ at $x$ if $f(y) = f(x)$ for each $y$ with $y_i = x_i$ for all $i \in S$. The number $C(f, x)$ is the smallest size of a certificate at $x$. The **certificate complexity** of $f$ is $C(f) = \max_x C(f, x)$. The one-sided forms are

$$ C^1(f) = \max_{f(x) = -1} C(f, x) , \qquad C^0(f) = \max_{f(x) = 1} C(f, x) , $$

the largest values over the points where $f$ is true and where $f$ is false. A largest value over no points is $0$.
:::

So $C(f) = \max(C^0(f), C^1(f))$. The set $[n]$ is a certificate at each point, so all three numbers lie between $0$ and $n$. The empty set is a certificate at $x$ exactly when $f$ is constant. So for a constant function all three numbers are $0$, and for a function that is not constant both $C^0$ and $C^1$ are at least 1.

For $\mathrm{OR}_n$, a true point has some coordinate $x_i = -1$, and that one coordinate is a certificate. So $C^1(\mathrm{OR}_n) = 1$. At the only false point $(1, \dots, 1)$, a set $S \ne [n]$ misses some $j$, and the change of $x_j$ to $-1$ makes the value true. So $C^0(\mathrm{OR}_n) = n$. One side can be small and the other large.

## Three inequalities

::: proposition prop:dsen-certificates (Trees and certificates) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Every Boolean function $f$ satisfies

$$ C(f) \le D(f) \le C^0(f) \, C^1(f) \qquad \text{and} \qquad \deg f \le D(f) . $$
:::

::: proof
Plan: a path of a tree is a certificate, which gives the first inequality. For the second, we ask the bits of a 1-certificate again and again, and we show that each round makes the 0-certificates shorter. For the degree, we write $f$ as a sum over the leaves.

*First inequality.* Take a tree of depth $D(f)$ that computes $f$, and a point $x$. Let $S$ be the set of the indices on the path of $x$. A point $y$ that agrees with $x$ on $S$ gets the same answers, so it reaches the same leaf, and $f(y) = f(x)$. So $S$ is a certificate, and $C(f, x) \le |S| \le D(f)$.

*Restrictions.* Fix the coordinates in a set $T$ to the values $a$, and let $g$ be the function of the other coordinates. If $S$ is a certificate of $f$ at a point $(z, a)$, then $S \setminus T$ is a certificate of $g$ at $z$. The false points of $g$ are false points of $f$, and the same holds for the true points. So $C^0(g) \le C^0(f)$ and $C^1(g) \le C^1(f)$.

*Second inequality.* We use induction on $k = C^0(f)$, for all Boolean functions on all numbers of bits at once. If $k = 0$, then either $f$ has no false point, or the empty set certifies a false point. In both cases $f$ is constant, and $D(f) = 0$.

Let $k \ge 1$. Then $f$ is not constant, so it has a true point. Pick a true point $y$ and a certificate $T$ at $y$ with $|T| \le C^1(f)$. The tree starts with all questions for the bits in $T$, which is a full tree of depth $|T|$. For each answer $a \in \{-1, 1\}^T$ we must then compute the restriction $g_a$.

We claim $C^0(g_a) \le k - 1$. Let $z$ be a false point of $g_a$, so $x = (z, a)$ is a false point of $f$. Let $S$ be a certificate of $f$ at $x$ with $|S| \le k$. If $S \cap T = \emptyset$, there is a point that agrees with $x$ on $S$ and with $y$ on $T$. Its value is $1$ by $S$ and $-1$ by $T$, which is impossible. So $S$ meets $T$, and $S \setminus T$ is a certificate of $g_a$ at $z$ with at most $k - 1$ elements. If $g_a$ has no false point, then $C^0(g_a) = 0 \le k - 1$.

By induction, $D(g_a) \le C^0(g_a) \, C^1(g_a) \le (k - 1) \, C^1(f)$. The whole tree has depth at most $|T| + (k - 1) C^1(f) \le k \, C^1(f)$.

*Degree.* Take a tree of depth $D(f)$ in which no path repeats an index. For a leaf $\ell$, let $p_\ell(x)$ be the product of the factors $\frac{1}{2}(1 + b x_i)$ over the questions $i$ on the path to $\ell$, with $b$ the answer on that edge. Each factor is $1$ when $x_i = b$ and $0$ otherwise. So $p_\ell(x) = 1$ when $x$ reaches $\ell$ and $p_\ell(x) = 0$ otherwise, and

$$ f(x) = \sum_{\ell} v_\ell \, p_\ell(x) , $$ {#eq:dsen-leaves}

where $v_\ell$ is the value of the leaf. Each $p_\ell$ is a product of at most $D(f)$ factors in distinct variables. So the right side is a multilinear polynomial of degree at most $D(f)$. By the uniqueness in @thm:wcub-expansion, it is the expansion of $f$, and $\deg f \le D(f)$.
:::

For the selector, the leaves of @fig:dsen-tree give $f = \frac{1 + x_1}{2} x_2 + \frac{1 - x_1}{2} x_3$, after we join the two leaves below each question. This is the formula of @ex:wcub-selector. For $\mathrm{Maj}_3$ the degree is 3, and @ex:dsen-maj-depth gives $D = 3$, so here $\deg f = D(f)$. The certificate complexity of $\mathrm{Maj}_3$ is 2, since two equal votes fix the result. So $C < D$ can hold.

::: example ex:dsen-and-or (A tight case of the second inequality)
Let $f$ be the AND of $m$ copies of OR, each on its own block of $m$ bits, so $n = m^2$. The function is true when each block holds a coordinate $-1$. A true point has the certificate of one coordinate $-1$ in each block, so $C^1(f) \le m$. A false point has a block of $m$ coordinates $1$, and this block is a certificate, so $C^0(f) \le m$.

We show $D(f) = m^2$ by an adversary. Answer $1$ to each question, except when it asks for the last unread bit of its block; answer $-1$ then. Before all bits are read, some block $B$ has an unread bit, and all read bits of $B$ have the answer $1$. Each other block either is fully read with one answer $-1$, or has only answers $1$ so far. Set all unread bits to $-1$: then each block is true and $f = -1$. Set all unread bits to $1$: then $B$ is false and $f = 1$. So no leaf is correct before all $m^2$ bits are read. Now $m^2 = D(f) \le C^0 C^1 \le m^2$, so $C^0 = C^1 = m$ and the second inequality is an equality.
:::

Two pitfalls. First, a certificate belongs to a point: $\{1, 2\}$ certifies the selector at $(1, 1, -1)$ but not at $(-1, 1, -1)$. Second, $C(f)$ is the largest over $x$ of the smallest certificate at $x$, not the size of one set that certifies every point.

Our program finds $D(f)$ by recursion over restrictions. A restriction is a pair: the set `fixed` of fixed coordinates and their values in `z`, with the bit convention of Chapter 1. The depth is 0 if $f$ is constant on the restriction, and else 1 plus the best choice of the next bit.

```go file=examples/D9/measures/measures.go region=depth
memo := map[[2]int]int{}
var depth func(fixed, z int) int
depth = func(fixed, z int) int {
    if fixes(v, z, fixed) {
        return 0
    }
    key := [2]int{fixed, z}
    if d, ok := memo[key]; ok {
        return d
    }
    best := n
    for i := 0; i < n; i++ {
        if fixed&(1<<i) == 0 {
            a := depth(fixed|1<<i, z)      // the child with x_{i+1} = 1
            b := depth(fixed|1<<i, z|1<<i) // the child with x_{i+1} = -1
            best = min(best, 1+max(a, b))
        }
    }
    memo[key] = best
    return best
}
return depth(0, 0)
```

It confirms $D = 2$ for the selector, $D = 3$ for $\mathrm{Maj}_3$, and $D = 4$ and $D = 9$ for the AND of ORs with $m = 2$ and $m = 3$.

::: check chk:dsen-trees

1. Find $C^0$, $C^1$ and $D$ of $\mathrm{AND}_2$.
2. Find a certificate of size 2 of $\mathrm{Maj}_3$ at $(1, -1, -1)$. Is there a certificate of size 1?
3. A tree has depth 3. What is the largest possible degree of the function that it computes? Which function on 3 bits reaches it?
:::
