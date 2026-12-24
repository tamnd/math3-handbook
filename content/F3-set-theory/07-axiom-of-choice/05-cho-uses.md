---
title: Zorn's lemma at work
---

This section applies Zorn's lemma three times. Each proof has the same shape. You order a family of partial objects by inclusion, show that the union of a chain is again a partial object, and show that a maximal partial object is complete.

## Linear extensions

A linear extension of a partial order $\le$ on a set $A$ is a total order $\preceq$ on $A$ that contains it: $x \le y$ implies $x \preceq y$. For finite sets the next algorithm builds one with no choice.

::: algorithm alg:cho-linear-extension (A linear extension of a finite poset)
1. input: a finite partially ordered set $(A, \le)$
2. set $L$ to the empty list
3. while some point of $A$ is not in $L$: append to $L$ a point that is minimal among the points not in $L$
4. return $L$
:::

Each finite nonempty poset has a minimal element, so step 3 always finds a point. If $x < y$, then $y$ is not minimal while $x$ is left, so $x$ comes first. The package `examples/F3/zorn` takes the least minimal point at each step, so that the result is the same on each run:

```go file=examples/F3/zorn/zorn.go region=linext
left := make([]bool, p.N) // the points not yet listed
for x := range left {
    left[x] = true
}
var out []int
for len(out) < p.N {
    for x := 0; x < p.N; x++ {
        if left[x] && minimalIn(p, left, x) {
            out = append(out, x) // x is minimal among the points left
            left[x] = false
            break
        }
    }
}
return out
```

@fig:cho-szpilrajn shows the result on the divisors of $12$. The same package counts the linear extensions of a poset with $n$ points, over the sets that are closed downward, at most $2^n$ in number. The divisors of $12$ have $5$ of them. For infinite sets, Zorn's lemma replaces the loop.

::: figure fig:cho-szpilrajn {fig=f3-cho-szpilrajn width=0.55}
The divisors of $12$ ordered by divisibility, and the linear extension $1, 2, 3, 4, 6, 12$ that @alg:cho-linear-extension gives. The divisibility order has $5$ linear extensions in all.
:::

::: theorem thm:cho-szpilrajn (Szpilrajn's extension theorem)
Assume the axiom of choice. Each partial order on a set $A$ has a linear extension.
:::

::: proof
Let $R$ be a partial order on $A$. Let $P$ be the set of the partial orders on $A$ that contain $R$, ordered by inclusion. It contains $R$. Let $C$ be a nonempty chain in $P$, and let $S = \bigcup C$. Any two pairs of $S$ lie in one member of $C$, since $C$ is a chain. So $S$ is reflexive, antisymmetric and transitive, and $S \in P$ is an upper bound of $C$. By Zorn's lemma, $P$ has a maximal element $M$.

Suppose that $M$ is not total. Take $a$, $b$ with neither $a \mathrel{M} b$ nor $b \mathrel{M} a$. Let

$$
M' = M \cup \{(x, y) : x \mathrel{M} a \text{ and } b \mathrel{M} y\}.
$$

Then $M'$ contains $(a, b)$, so it is larger than $M$. @exr:cho-szpilrajn-step asks you to check that $M'$ is a partial order. This contradicts the maximality of $M$. So $M$ is total, and it is a linear extension of $R$.
:::

::: lean thm:cho-szpilrajn
:::

Edward Szpilrajn proved the theorem in 1930 [@szpilrajn1930].

## Finite character

Many families of sets have this form: a set is in the family exactly when each of its finite parts is.

::: definition def:cho-finite-character (Finite character)
A family $\mathcal{F}$ of sets has **finite character** if, for each set $X$, $X \in \mathcal{F}$ if and only if each finite subset of $X$ is in $\mathcal{F}$.
:::

::: lean def:cho-finite-character
:::

The chains of a poset form a family of finite character, since a set is a chain when each subset with two elements is. So do the independent sets of a graph, and the linearly independent sets of a vector space. A nonempty family of finite character contains $\emptyset$, as $\emptyset$ is a finite subset of each member.

::: proposition prop:cho-tukey (Tukey's lemma)
Assume the axiom of choice. Each nonempty family of finite character has a maximal element under inclusion.
:::

We call this statement **Tukey's lemma**.

::: proof
Order $\mathcal{F}$ by inclusion. The empty chain has the upper bound $\emptyset \in \mathcal{F}$. Let $C$ be a nonempty chain in $\mathcal{F}$, and let $U = \bigcup C$. A finite subset $\{u_1, \dots, u_k\}$ of $U$ has each $u_j$ in some $X_j \in C$. The sets $X_1, \dots, X_k$ are nested, so the largest of them contains all the $u_j$. So each finite subset of $U$ is a subset of a member of $C$, and it is in $\mathcal{F}$ by finite character. So $U \in \mathcal{F}$. By Zorn's lemma, $\mathcal{F}$ has a maximal element.
:::

::: lean prop:cho-tukey
:::

::: proposition prop:cho-hausdorff (The Hausdorff maximal principle)
Assume the axiom of choice. In each partially ordered set, each chain is a subset of a maximal chain.
:::

We call this statement the **Hausdorff maximal principle**.

::: proof
Let $C$ be a chain in $P$. Let $\mathcal{F}$ be the family of the sets $X \subseteq P \setminus C$ such that $C \cup X$ is a chain. It contains $\emptyset$, and it has finite character, since $C \cup X$ is a chain when $C \cup X_0$ is a chain for each finite $X_0 \subseteq X$. By Tukey's lemma, $\mathcal{F}$ has a maximal element $X$, and $C \cup X$ is a maximal chain that contains $C$.
:::

::: lean prop:cho-hausdorff
:::

::: example ex:cho-independent-set (A maximal independent set)
A set of vertices of a graph is independent if no edge joins two of its vertices. A set is independent if and only if each subset with two elements is, so the independent sets have finite character. By Tukey's lemma, each graph has a maximal independent set. For a finite graph, the greedy loop of @alg:cho-maximal-chain with "not adjacent" in place of "comparable" finds one with no choice.
:::

Hausdorff stated the maximal principle in 1914, in his book on set theory [@hausdorff1914]. Kuratowski gave a maximum principle for families of sets in 1922 [@kuratowski1922], and Zorn proposed his principle for proofs in algebra in 1935 [@zorn1935]. Tukey used the name "Zorn's lemma" in his book of 1940 [@tukey1940].

## Bases of vector spaces {#sec:cho-hamel link=A2}

A2, Chapter 1 proves that each vector space has a basis, with Zorn's lemma taken as an axiom. Tukey's lemma gives the same proof in two lines. Let $V$ be a vector space over a field $F$. A set $S \subseteq V$ is linearly independent if and only if each finite subset of $S$ is, since a linear relation uses finitely many vectors. So the independent sets have finite character, and Tukey's lemma gives a maximal independent set $B$. If a vector $v$ were outside the span of $B$, then $B \cup \{v\}$ would be independent and larger. So $B$ spans $V$, and $B$ is a basis.

For $\mathbb{R}$ as a vector space over $\mathbb{Q}$, A2 calls such a basis a Hamel basis. Chapter 6 gives its size. Each real number is a finite combination of elements of $B$ with rational coefficients, so $\mathfrak{c} \le |B| \cdot \aleph_0$ by @thm:crd-union-bound. As $B$ is infinite, @prop:crd-max gives $|B| = \mathfrak{c}$. The basis exists, but no one can list it: its existence comes from choice.

::: check chk:cho-uses
1. Run @alg:cho-linear-extension on the set $\{a, b, c, d\}$ with $a < c$, $b < c$ and $b < d$. How many linear extensions does this order have?
2. Does the family of the finite subsets of $\omega$ have finite character? Does the family of the sets with at most $3$ elements?
3. Which maximal chains of @fig:cho-chain contain the chain $\emptyset \subseteq \{1\}$?
:::
