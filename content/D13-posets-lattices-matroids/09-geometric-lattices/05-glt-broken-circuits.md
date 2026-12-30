---
title: Broken circuits
---

@sec:glt-characteristic gives the coefficients $w_k$ of $\chi(M, t)$ as sums of Möbius values with signs. This section counts $\lvert w_k \rvert$ directly. Put the elements in a row, and remove from each circuit its least element. Then $\lvert w_k \rvert$ is the number of $k$-sets that contain none of these pieces. For $K_4$ the counts are $1, 6, 11, 6$.

## Definition

In this section $M$ is a matroid of rank $r$ on a finite set $E$, and $<$ is a total order on $E$. For $A \subseteq E$ and $e \in E$ we put $A_{>e} = \{ a \in A : a > e \}$.

::: definition def:glt-broken-circuit (Broken circuit) {lean="none: Mathlib has no broken circuits; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $C$ be a circuit of $M$ (@def:mtd-circuit), and let $c$ be the least element of $C$. The set $C \setminus \{c\}$ is a **broken circuit** of $M$ with respect to the order. A set $A \subseteq E$ is an *NBC set* if it contains no broken circuit. We write $N_k$ for the number of NBC sets with $k$ elements.
:::

The letters NBC stand for "no broken circuit". Stanley removes the largest element of each circuit instead [@stanley2007, Definition 4.10]. Reverse the order, and one convention becomes the other. So each result below holds for both.

Two special cases. If $M$ has a [[matroid-loop|loop]] $\ell$, then $\{\ell\}$ is a circuit, the empty set is a broken circuit, and no set is NBC. If $M$ has no circuits, then there are no broken circuits, and every set is NBC.

Each NBC set is independent. Indeed, a dependent set contains a circuit $C$, and so it contains the broken circuit of $C$. In particular $N_k = 0$ for $k > r$.

::: example ex:glt-k4-broken (Broken circuits of $K_4$)
Name the edges of $K_4$ by their ends, and order them as $12 < 13 < 14 < 23 < 24 < 34$. The circuits of $M(K_4)$ are the four triangles and the three 4-cycles (@ex:mtd-k4-circuits). The triangles have the least edges $12, 12, 13, 23$, and they give the broken circuits
$$ \{13, 23\}, \quad \{14, 24\}, \quad \{14, 34\}, \quad \{24, 34\} . $$
Each 4-cycle gives a broken circuit with three edges, and each of these contains one of the four pairs: $\{14, 23, 34\} \supseteq \{14, 34\}$, $\{13, 24, 34\} \supseteq \{24, 34\}$ and $\{14, 23, 24\} \supseteq \{14, 24\}$. So a set is NBC exactly when it contains none of the four pairs. @fig:glt-broken shows them.

Now count. The empty set and the six edges are NBC. Of the 15 pairs, all but four are NBC, which gives 11. The edge $12$ is in no broken circuit. The pairs of the other five edges that are NBC are
$$ \{13, 14\}, \ \{13, 24\}, \ \{13, 34\}, \ \{14, 23\}, \ \{23, 24\}, \ \{23, 34\} . $$
A short check shows that no three of the five edges have all their three pairs in this list. So the NBC sets with three edges are the six sets made of $12$ and one of these pairs. The counts are $N = (1, 6, 11, 6)$. Up to sign these are the coefficients of $(t - 1)(t - 2)(t - 3)$ in @eq:glt-k4-poly.
:::

::: figure fig:glt-broken {fig=d13-glt-broken width=0.95}
Left: $K_4$ with its six edges named by their ends, in the order $12 < 13 < 14 < 23 < 24 < 34$. Right: four copies, one for each triangle. In each copy the least edge of the triangle is dashed, and its other two edges are thick. The two thick edges form a broken circuit, whose name is below. The edges outside the triangle are light.
:::

## The theorem

The example is no accident. Stanley proves the next theorem with labels on the maximal chains of $L(M)$ [@stanley2007, Theorem 4.12]. The proof below pairs sets instead.

::: theorem thm:glt-broken-circuits (Broken circuit theorem) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
For each total order on $E$,
$$ \chi(M, t) = \sum_{k=0}^{r} (-1)^k N_k \, t^{r-k} . $$ {#eq:glt-broken}
So $\lvert w_k \rvert = N_k$ for $0 \le k \le r$ if $M$ has no loops.
:::

::: proof
Plan: start from the sum over all subsets in @eq:glt-subsets, and cancel in pairs the terms of the sets that contain a broken circuit.

For $A \subseteq E$ let $D(A)$ be the set of the elements $e \in E$ with $e \in \operatorname{cl}(A_{>e})$.

Step 1: $D(A) \neq \emptyset$ exactly when $A$ contains a broken circuit. Let $C$ be a circuit with the least element $c$, and let $C \setminus \{c\} \subseteq A$. Then $C \setminus \{c\} \subseteq A_{>c}$. The element $c$ is not in $A_{>c}$, and $C \subseteq A_{>c} \cup \{c\}$. So $c \in \operatorname{cl}(A_{>c})$ by the description of the closure by circuits in @sec:mtd-closure, and $c \in D(A)$. Conversely, let $e \in D(A)$. Since $e \notin A_{>e}$, the same description gives a circuit $C$ with $e \in C \subseteq A_{>e} \cup \{e\}$. The other elements of $C$ are greater than $e$. So $e$ is the least element of $C$, and $C \setminus \{e\} \subseteq A$ is a broken circuit.

Step 2: if $X \subseteq E$ and $e \in \operatorname{cl}(X)$, then $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$. Indeed $X \cup \{e\} \subseteq \operatorname{cl}(X)$, so $\operatorname{cl}(X \cup \{e\}) \subseteq \operatorname{cl}(\operatorname{cl}(X)) = \operatorname{cl}(X)$. The other inclusion holds because the closure is monotone (@thm:mtd-closure).

Step 3: let $D(A) \neq \emptyset$, let $e$ be the least element of $D(A)$, and let $A' = A \mathbin{\triangle} \{e\}$. Then $\operatorname{cl}(A') = \operatorname{cl}(A)$ and $D(A') = D(A)$. For the first claim, put $X = A \setminus \{e\}$. Then $A_{>e} \subseteq X$, so $e \in \operatorname{cl}(X)$, and Step 2 gives $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$. The sets $A$ and $A'$ are $X$ and $X \cup \{e\}$ in some order, so they have the same closure. For the second claim, let $f \in E$.

- If $f \ge e$, then $A'_{>f} = A_{>f}$, since the two sets can differ only in $e$. So $f \in D(A')$ exactly when $f \in D(A)$.
- If $f < e$, put $X_f = A_{>f} \setminus \{e\}$. Then $A_{>e} \subseteq X_f$, so $e \in \operatorname{cl}(X_f)$. By Step 2 the sets $X_f$ and $X_f \cup \{e\}$ have the same closure. These are $A_{>f}$ and $A'_{>f}$ in some order, so again $f \in D(A')$ exactly when $f \in D(A)$.

Step 4: the pairing. Let $\mathcal{B}$ be the family of the sets that contain a broken circuit, and for $A \in \mathcal{B}$ let $\varphi(A) = A \mathbin{\triangle} \{\min D(A)\}$. By Steps 1 and 3, $\varphi(A) \in \mathcal{B}$ and $\min D(\varphi(A)) = \min D(A)$, so $\varphi(\varphi(A)) = A$. Also $\varphi(A) \neq A$. So $\varphi$ divides $\mathcal{B}$ into pairs. The two sets of a pair have the same closure, and so the same rank, since $r(\operatorname{cl}(A)) = r(A)$. Their sizes differ by $1$. So their terms in @eq:glt-subsets cancel, and
$$ \chi(M, t) = \sum_{A \text{ NBC}} (-1)^{\lvert A \rvert} \, t^{r - r(A)} . $$
Each NBC set $A$ is independent, so $r(A) = \lvert A \rvert$. Group the sets by size, and @eq:glt-broken follows. If $M$ has no loops, compare with @eq:glt-characteristic: $w_k = (-1)^k N_k$.
:::

The proof needs no separate case for loops. If $M$ has a loop, then all sets are in $\mathcal{B}$, all terms cancel, and both sides of @eq:glt-broken are $0$.

The NBC sets change with the order, but by the theorem their numbers do not. For the reverse order $34 < 24 < 23 < 14 < 13 < 12$ on $K_4$, the triangles give the broken circuits $\{12, 13\}$, $\{12, 14\}$, $\{13, 14\}$ and $\{23, 24\}$. Now the set $\{12, 13\}$ is not NBC, but the counts stay $1, 6, 11, 6$.

The function `NBC` of `examples/D13/flats` counts the NBC sets of each size. It removes the lowest bit of each circuit and then tests every subset.

```go file=examples/D13/flats/flats.go region=nbc
bc := BrokenCircuits(m)
out := make([]int64, m.N+1)
for a := range Set(1 << m.N) {
    if !HasBroken(a, bc) {
        out[a.Len()]++
    }
}
return out
```

The tests check @eq:glt-broken and the pairing $\varphi$ of the proof for every order of the elements of every matroid without loops on at most five elements, and for a fixed order on larger matroids.

## Möbius values

The pairing $\varphi$ keeps the closure. So it also cancels terms flat by flat, and this gives a count for each Möbius value.

::: corollary cor:glt-nbc-mobius (Möbius values by NBC sets) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $M$ have no loops, and let $F$ be a flat of $M$. Then $(-1)^{r(F)} \mu(F)$ is the number of NBC sets $A$ with $\operatorname{cl}(A) = F$. Each of these sets has $r(F)$ elements, and there is at least one of them.
:::

::: proof
After the proof of @prop:glt-subsets we saw that $\mu(F) = \sum_{\operatorname{cl}(A) = F} (-1)^{\lvert A \rvert}$. In this sum the sets that contain a broken circuit cancel in pairs, by Step 4 above. An NBC set $A$ with $\operatorname{cl}(A) = F$ is independent with $r(A) = r(F)$, so $\lvert A \rvert = r(F)$, and its term is $(-1)^{r(F)}$. This proves the count.

Now we build one such set. Go through the elements of $F$ in increasing order, and put an element into $A$ when it is not in the closure of the elements already in $A$. An element that is added raises the rank by $1$, so $A$ is independent. Each element of $F$ is in $A$ or in the closure of a part of $A$, so $F \subseteq \operatorname{cl}(A) \subseteq \operatorname{cl}(F) = F$.

Suppose that $A$ contains a broken circuit $C \setminus \{c\}$, where $c$ is the least element of $C$. Then $c \notin A$, since $A$ is independent. Also $c \in \operatorname{cl}(C \setminus \{c\}) \subseteq F$. So when the process met $c$, the element $c$ was in the closure of the set $S$ of the elements added before, all of them less than $c$. So some circuit $C'$ has $c \in C' \subseteq S \cup \{c\}$. Since $c$ is no loop, $C'$ has an element less than $c$, and so $C' \neq C$. By the elimination law (C3) of @thm:mtd-circuits, a circuit lies in $(C \cup C') \setminus \{c\} \subseteq A$. This is impossible, because $A$ is independent.
:::

So the corollary proves again that $(-1)^{r(F)} \mu(F) > 0$ for each flat $F$, which is part 3 of @thm:mfl-sign for geometric lattices. Here the positive number is a count. In @ex:glt-k4-broken the flat $E$ has the six NBC sets with three edges, and $\mu(E) = -6$, the value $(-1)^{3} \, 3!$ of $\Pi_4$ in @thm:mob-partition-lattice. The triangle $\{12, 13, 23\}$ has the two NBC sets $\{12, 13\}$ and $\{12, 23\}$, so its Möbius value is $2$. The flat $\{12, 34\}$ has the one NBC set $\{12, 34\}$, and its value is $1$.

::: check chk:glt-broken-circuits

1. Order the edges of a triangle as $a < b < c$. Find its broken circuits and the numbers $N_k$, and compare them with $\chi$ of the triangle.
2. In @ex:glt-k4-broken, find the NBC sets whose closure is the triangle $\{23, 24, 34\}$.
3. Why does no NBC set have more than $r$ elements?
:::
