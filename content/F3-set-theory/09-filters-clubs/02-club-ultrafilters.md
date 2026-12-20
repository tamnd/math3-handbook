---
title: Ultrafilters
---

A filter says that some sets are large. It need not decide about each set. The Fréchet filter on $\omega$ contains neither the even numbers nor the odd numbers. An ultrafilter decides about each set.

::: definition def:club-ultrafilter (Ultrafilter)
An **ultrafilter** on $S$ is a filter $U$ on $S$ such that $A \in U$ or $S \setminus A \in U$ for each $A \subseteq S$.
:::

::: lean def:club-ultrafilter
:::

Not both: $A \cap (S \setminus A) = \emptyset$, and a filter does not contain $\emptyset$. So an ultrafilter splits the subsets of $S$ into the large ones and the small ones, and the complement of a large set is small. For each point $a \in S$, the principal filter $\langle \{a\} \rangle$ is an ultrafilter. It contains $A$ if $a \in A$, and $S \setminus A$ if $a \notin A$. We call it the *principal ultrafilter at* $a$. @fig:club-ultrafilter-choice shows the choice that an ultrafilter makes.

::: figure fig:club-ultrafilter-choice {fig=f3-club-ultrafilter-choice width=0.75}
A set $S$ cut into a subset $A$ and its complement $S \setminus A$. An ultrafilter $U$ contains exactly one of the two parts, here $A$, in colour. If you cut $A$ again, $U$ contains exactly one of the two new parts.
:::

F2, Chapter 2 defines filters and ultrafilters in a Boolean algebra (@def:bool-filter, @def:bool-ultrafilter). The subsets of $S$ form a Boolean algebra, and on it the two definitions agree with ours. The next proposition gives two other forms of the definition.

::: proposition prop:club-ultrafilter-char (Three forms of an ultrafilter)
Let $U$ be a filter on $S$. These statements are equivalent.

1. $U$ is an ultrafilter.
2. $U$ is a maximal filter: no filter on $S$ contains $U$ as a proper subset.
3. For all $A, B \subseteq S$, if $A \cup B \in U$, then $A \in U$ or $B \in U$.
:::

::: proof
*1 implies 3.* Let $A \cup B \in U$ and $A \notin U$. Then $S \setminus A \in U$, so $(A \cup B) \cap (S \setminus A) \in U$. This set is a subset of $B$, so $B \in U$.

*3 implies 1.* For each $A \subseteq S$, $A \cup (S \setminus A) = S \in U$. So $A \in U$ or $S \setminus A \in U$.

*1 implies 2.* Let $G$ be a filter with $U \subseteq G$, and let $A \in G$. If $A \notin U$, then $S \setminus A \in U \subseteq G$, and $\emptyset = A \cap (S \setminus A) \in G$, a contradiction. So $G = U$.

*2 implies 1.* Let $U$ be maximal, and suppose that $S \setminus A \notin U$. Each $B \in U$ meets $A$: if $B \cap A = \emptyset$, then $B \subseteq S \setminus A$, and $S \setminus A \in U$. The intersection of finitely many members of $U$ is in $U$. So $U \cup \{A\}$ has the finite intersection property, and the filter that it generates contains $U$ and $A$. By maximality this filter is $U$, so $A \in U$.
:::

::: lean prop:club-ultrafilter-char
:::

::: proposition prop:club-finite-principal (Principal ultrafilters)
An ultrafilter $U$ on $S$ is principal if and only if it contains a finite set. Then $U = \langle \{a\} \rangle$ for a point $a \in S$. In particular, each ultrafilter on a finite set is principal.
:::

::: proof
Let $U = \langle A \rangle$ be an ultrafilter, and let $a \in A$. If $A$ had a second point $b$, then neither $\{a\}$ nor $S \setminus \{a\}$ would contain $A$. So $A = \{a\}$, and $A$ is finite.

Conversely, let $A \in U$ be finite. Then $A \ne \emptyset$, so $A = \{a_1\} \cup \dots \cup \{a_k\}$ with $k \ge 1$. By part 3 of @prop:club-ultrafilter-char and induction on $k$, some $\{a_i\}$ is in $U$. Then $\langle \{a_i\} \rangle \subseteq U$. The filter $\langle \{a_i\} \rangle$ is an ultrafilter, so it is maximal by part 2, and $U = \langle \{a_i\} \rangle$.
:::

::: lean prop:club-finite-principal
:::

So a set with $n$ points has exactly $n$ ultrafilters. On an infinite set, a nonprincipal ultrafilter contains no finite set, so it contains each cofinite set: it contains the Fréchet filter. The next theorem shows that such ultrafilters exist. It needs the axiom of choice, through Zorn's lemma.

::: theorem thm:club-ultrafilter-exists (Ultrafilter lemma)
Assume the axiom of choice. Each filter $F$ on $S$ is contained in an ultrafilter on $S$.
:::

::: proof
Let $P$ be the set of the filters on $S$ that contain $F$, ordered by inclusion. It contains $F$. Let $C$ be a chain in $P$. If $C$ is empty, $F$ is an upper bound of $C$. If not, let $G$ be the union of the members of $C$. Then $G$ contains $F$, so $S \in G$, and $\emptyset \notin G$, since $\emptyset$ is in no member of $C$. If $A \in G$ and $A \subseteq B$, then $A$ is in a member $H$ of $C$, so $B \in H \subseteq G$. If $A, B \in G$, then $A \in H_1$ and $B \in H_2$ for members of $C$. As $C$ is a chain, one of them contains the other, and $A \cap B$ is in the larger one. So $G$ is a filter, and it is an upper bound of $C$ in $P$.

By Zorn's lemma (@thm:cho-zorn), $P$ has a maximal element $U$. Each filter that contains $U$ contains $F$, so it is in $P$, and it equals $U$. So $U$ is a maximal filter on $S$, and an ultrafilter by @prop:club-ultrafilter-char.
:::

::: lean thm:club-ultrafilter-exists
:::

Apply the theorem to the Fréchet filter on $\omega$. The result is an ultrafilter $U$ that contains each cofinite set. It contains no finite set $A$, since $\omega \setminus A \in U$. By @prop:club-finite-principal, $U$ is nonprincipal. The same argument works on each infinite set.

The proof does not tell you which sets are in $U$. Let $E$ be the set of the even numbers, and $\mathcal{F}$ the Fréchet filter. Both $\mathcal{F} \cup \{E\}$ and $\mathcal{F} \cup \{\omega \setminus E\}$ have the finite intersection property. So some nonprincipal ultrafilter contains $E$, and another contains the odd numbers. The proof uses a choice function through Zorn's lemma, and it gives no rule that decides whether a given set is in $U$. In this sense we cannot write a nonprincipal ultrafilter down: each one in this book comes from @thm:club-ultrafilter-exists.

*The ultrafilters on a finite set.* The program of Section 9.1 lists the ultrafilters too. It keeps the filters that decide about each set.

::: algorithm alg:club-ultrafilters (The ultrafilters on a finite set)
1. input: a number $n \le 4$
2. for each filter $F$ on $S = \{0, \dots, n - 1\}$, from @alg:club-filters:
3. | if $A \in F$ or $S \setminus A \in F$ for each $A \subseteq S$:
4. | | output $F$
:::

In Go, the complement of the set with code `a` has the code `full&^a`, where `full` is the code of $S$:

```go file=examples/F3/filter/filter.go region=ultra
if !IsFilter(n, f) {
    return false
}
full := uint(1)<<n - 1
for a := uint(0); a <= full; a++ {
    if !f.Has(a) && !f.Has(full&^a) { // neither a nor S \ a
        return false
    }
}
return true
```

For $n = 0, \dots, 4$ the program finds $n$ ultrafilters. The tests check that the intersection of the members of each one has exactly one point, as @prop:club-finite-principal says.

::: check chk:club-ultrafilters
1. List the ultrafilters on $\{a, b, c\}$, and the members of each.
2. Let $U$ be a nonprincipal ultrafilter on $\omega$. Which of these sets must be in $U$? (a) $\omega \setminus \{5\}$. (b) $\{n : n \ge 100\}$. (c) The even numbers. (d) The prime numbers.
3. Show that part 3 of @prop:club-ultrafilter-char fails for the Fréchet filter on $\omega$.
:::
