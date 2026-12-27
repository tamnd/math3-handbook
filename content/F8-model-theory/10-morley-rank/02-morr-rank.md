---
title: The rank
---

The rule of Section 10.1 becomes a definition once we count in an $\aleph_0$-saturated model and let the count run through the ordinals. This section proves that the result does not depend on the model, and it proves the rules that make the rank computable.

In this chapter *definable* means definable with parameters. A definable set is a subset of some $M^n$.

## The definition

::: definition def:morr-rank (Morley rank)
Let $\mathfrak{M}$ be an $\aleph_0$-saturated structure, and let $X$ be a definable set in $\mathfrak{M}$. For each ordinal $\alpha$ we define when $\operatorname{MR}(X) \geq \alpha$, by recursion on $\alpha$.

1. $\operatorname{MR}(X) \geq 0$ if $X$ is not empty.
2. $\operatorname{MR}(X) \geq \alpha + 1$ if there are pairwise disjoint definable sets $X_0, X_1, X_2, \dots \subseteq X$ with $\operatorname{MR}(X_i) \geq \alpha$ for each $i \in \mathbb{N}$.
3. $\operatorname{MR}(X) \geq \lambda$ for a limit ordinal $\lambda$ if $\operatorname{MR}(X) \geq \alpha$ for each $\alpha < \lambda$.

The **Morley rank** $\operatorname{MR}(X)$ is the ordinal $\alpha$ with $\operatorname{MR}(X) \geq \alpha$ and not $\operatorname{MR}(X) \geq \alpha + 1$. If $\operatorname{MR}(X) \geq \alpha$ for each ordinal $\alpha$, then $\operatorname{MR}(X) = \infty$. For the empty set we put $\operatorname{MR}(\emptyset) = -\infty$.

Let $\varphi(x, a)$ be a formula with parameters $a$ in any structure $\mathfrak{M}$. Its rank $\operatorname{MR}(\varphi(x, a))$ is the rank of the set that it defines in an $\aleph_0$-saturated elementary extension of $\mathfrak{M}$.
:::

We use the order $-\infty < \alpha < \infty$ for all ordinals $\alpha$. We say that $X$ *has a rank* if $\operatorname{MR}(X) \neq \infty$.

The definition speaks of *the* ordinal $\alpha$, so we check that it exists. First, if $X \subseteq Y$ and $\operatorname{MR}(X) \geq \alpha$, then $\operatorname{MR}(Y) \geq \alpha$. For $\alpha = 0$ this is clear from part 1. At a successor the same sets $X_i$ serve for $Y$. At a limit it follows from the smaller ordinals. Second, if $\operatorname{MR}(X) \geq \alpha$ and $\beta \leq \alpha$, then $\operatorname{MR}(X) \geq \beta$. We use induction on $\alpha$. Let $\alpha = \gamma + 1$ and $\beta \leq \gamma$. Then $X$ contains some $X_0$ of rank at least $\gamma$, so of rank at least $\beta$ by induction, and the first remark applies. The limit case is part 3. So the ordinals $\alpha$ with $\operatorname{MR}(X) \geq \alpha$ form an initial segment that is closed under limits. If $X \neq \emptyset$, this segment consists of all ordinals or has a largest element.

@fig:morr-rank shows a set of rank $2$, which @ex:morr-classes computes.

::: figure fig:morr-rank {fig=f8-morr-rank width=0.72}
A set with an equivalence relation that has infinitely many infinite classes. Each row is a class. A row has infinitely many disjoint points, so it has rank $1$. There are infinitely many disjoint rows, so the whole set has rank $2$. The picture shows five rows and stops each of them after nine points.
:::

## The rank does not depend on the model

::: proposition prop:morr-rank-invariant (Invariance of the rank)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be $\aleph_0$-saturated $\mathcal{L}$-structures, and let $a$ in $M$ and $b$ in $N$ be finite tuples that satisfy the same $\mathcal{L}$-formulas. Then for each $\mathcal{L}$-formula $\varphi(x, y)$
$$ \operatorname{MR}(\varphi(\mathfrak{M}, a)) = \operatorname{MR}(\varphi(\mathfrak{N}, b)) . $$
In particular the rank of a formula with parameters in a structure $\mathfrak{K}$ is the same in all $\aleph_0$-saturated elementary extensions of $\mathfrak{K}$. In one $\aleph_0$-saturated model, two tuples $a, b$ with the same type over $\emptyset$ give $\operatorname{MR}(\varphi(x, a)) = \operatorname{MR}(\varphi(x, b))$.
:::

::: proof
By symmetry it is enough to show the following by induction on $\alpha$, for all $\varphi$, $a$ and $b$ at once: if $\operatorname{MR}(\varphi(\mathfrak{M}, a)) \geq \alpha$, then $\operatorname{MR}(\varphi(\mathfrak{N}, b)) \geq \alpha$.

For $\alpha = 0$ the tuple $a$ satisfies $\exists x \, \varphi(x, y)$, and so does $b$. For a limit ordinal the claim follows from the smaller ordinals.

Let $\operatorname{MR}(\varphi(\mathfrak{M}, a)) \geq \alpha + 1$. There are formulas $\varphi_i(x, y_i)$ and tuples $c_i$ in $M$ such that the sets $\varphi_i(\mathfrak{M}, c_i)$ are pairwise disjoint subsets of $\varphi(\mathfrak{M}, a)$ of rank at least $\alpha$. The map $a \mapsto b$ is partial elementary, and its domain is finite. By @lem:mtyp-extend-one we extend it to the elements of $c_0$, then to those of $c_1$, and so on. The domain is finite at each step, so the lemma applies with $\kappa = \aleph_0$. This gives tuples $d_0, d_1, \dots$ in $N$ such that $(a, c_0, \dots, c_k)$ and $(b, d_0, \dots, d_k)$ satisfy the same $\mathcal{L}$-formulas for each $k$. So the sets $\varphi_i(\mathfrak{N}, d_i)$ are pairwise disjoint subsets of $\varphi(\mathfrak{N}, b)$. By the induction hypothesis for $\varphi_i$, $c_i$ and $d_i$ they have rank at least $\alpha$. So $\operatorname{MR}(\varphi(\mathfrak{N}, b)) \geq \alpha + 1$.

For the second statement take $a = b$ in $\mathfrak{K}$. For the third take $\mathfrak{N} = \mathfrak{M}$.
:::

::: pitfall pit:morr-saturated (The rank is not counted in a small model)
In a structure that is not $\aleph_0$-saturated, the count of disjoint parts can give a smaller number. In the example of Section 10.1 with one class of each finite size, no definable set has two infinite disjoint definable parts, but the rank is at least $2$. Indeed, let $c_1, \dots, c_k$ lie in an $\aleph_0$-saturated extension, $k \geq 0$. The conditions "$x$ is not in relation $E$ to $c_1, \dots, c_k$, and its class has more than $m$ elements" for $m \geq 1$ form a partial type. So some element satisfies all of them. In this way we find infinitely many infinite classes.
:::

## Rules

::: proposition prop:morr-rank-rules (Rules for the rank)
Let $X$ and $Y$ be definable sets in an $\aleph_0$-saturated structure $\mathfrak{M}$.

1. If $X \subseteq Y$, then $\operatorname{MR}(X) \leq \operatorname{MR}(Y)$.
2. $\operatorname{MR}(X) = 0$ if and only if $X$ is finite and not empty.
3. $\operatorname{MR}(X \cup Y) = \max(\operatorname{MR}(X), \operatorname{MR}(Y))$.
4. Let $k \geq 1$, and let $Y_0, Y_1, \dots \subseteq Y$ be definable sets of rank at least $\alpha$ such that no point lies in more than $k$ of them. Then $\operatorname{MR}(Y) \geq \alpha + 1$.
5. If $f \colon X \to Y$ is definable and onto, then $\operatorname{MR}(X) \geq \operatorname{MR}(Y)$.
6. If $f \colon X \to Y$ is definable and onto and each fiber $f^{-1}(y)$ is finite, then $\operatorname{MR}(X) = \operatorname{MR}(Y)$. In particular a definable bijection keeps the rank.
:::

::: proof
*Part 1* was shown after the definition.

*Part 2.* A finite set with $m$ points does not contain infinitely many disjoint nonempty sets. An infinite definable set contains infinitely many one-point sets, and these are definable.

*Part 3.* By part 1 it is enough to show by induction on $\alpha$: if $\operatorname{MR}(X \cup Y) \geq \alpha$, then $X$ or $Y$ has rank at least $\alpha$. This holds for $\alpha = 0$. Let $\operatorname{MR}(X \cup Y) \geq \alpha + 1$, with disjoint sets $Z_i \subseteq X \cup Y$ of rank at least $\alpha$. By induction $Z_i \cap X$ or $Z_i \cap Y$ has rank at least $\alpha$. One of the two cases holds for infinitely many $i$, say the first one. Then the sets $Z_i \cap X$ for these $i$ show that $\operatorname{MR}(X) \geq \alpha + 1$. Let $\alpha$ be a limit. For each $\beta < \alpha$ the set $X$ or the set $Y$ has rank at least $\beta$. One of them does so for a set of ordinals $\beta$ without an upper bound below $\alpha$, so for all $\beta < \alpha$.

*Part 4.* We use induction on $k$. For $k = 1$ the sets are disjoint. Let $k \geq 2$. First suppose that some $Y_i$ has an infinite set $J$ of indices $j \neq i$ with $\operatorname{MR}(Y_i \cap Y_j) \geq \alpha$. A point of $Y_i$ lies in at most $k - 1$ of the sets $Y_j$ with $j \in J$. By induction, applied to the sets $Y_i \cap Y_j$ in $Y_i$, we get $\operatorname{MR}(Y_i) \geq \alpha + 1$.

Otherwise each $i$ has finitely many such $j$. Then we choose indices $i_0 < i_1 < \cdots$ one after the other, so that $\operatorname{MR}(Y_{i_r} \cap Y_{i_s}) \geq \alpha$ holds for no $r < s$. Put $Z_s = Y_{i_s} \setminus (Y_{i_0} \cup \dots \cup Y_{i_{s-1}})$. The set $Y_{i_s}$ is the union of $Z_s$ and of $s$ sets whose rank is not at least $\alpha$. By part 3, $\operatorname{MR}(Z_s) \geq \alpha$. The sets $Z_s$ are disjoint, so $\operatorname{MR}(Y) \geq \alpha + 1$.

*Part 5.* We show by induction on $\alpha$ that $\operatorname{MR}(Y) \geq \alpha$ gives $\operatorname{MR}(X) \geq \alpha$. For $\alpha = 0$ and for limits this is direct. If the disjoint sets $Y_i \subseteq Y$ have rank at least $\alpha$, then by induction the disjoint sets $f^{-1}(Y_i)$ have rank at least $\alpha$. So $\operatorname{MR}(X) \geq \alpha + 1$.

*Part 6.* The sizes of the fibers have a finite bound $k$. Otherwise the formulas "$y$ has at least $m$ preimages under $f$" for $m \geq 1$ form a partial type over a finite set. An element of $\mathfrak{M}$ would realize it by @lem:mtyp-one-variable, and its fiber would be infinite. By part 5 it is enough to show by induction on $\alpha$ that $\operatorname{MR}(X') \geq \alpha$ gives $\operatorname{MR}(f(X')) \geq \alpha$ for each definable $X' \subseteq X$. For $\alpha = 0$ and for limits this is direct. Let $X_0, X_1, \dots \subseteq X'$ be disjoint of rank at least $\alpha$. By induction the sets $f(X_i)$ have rank at least $\alpha$. A point $y$ lies in at most $k$ of them, since it has at most $k$ preimages. By part 4, $\operatorname{MR}(f(X')) \geq \alpha + 1$.
:::

The images $f(X_i)$ in part 6 can meet each other, and this is why part 4 is there. The fibers must be finite: the projection of $M^2$ onto $M$ has infinite fibers, and it lowers the rank from $2$ to $1$ when $M$ is an infinite set in the empty language.

## Three computations

::: example ex:morr-plane (Curves and the plane)
The field $\mathbb{C}$ is $\aleph_0$-saturated. Indeed, let $A \subseteq \mathbb{C}$ be finite and let $k$ be the subfield generated by $A$, which is countable. Each type over $A$ extends to a type over $k$. By @prop:mtyp-prime-ideals a type $p \in S_1(k)$ is given by a prime ideal of $k[x]$. If the ideal is generated by an irreducible polynomial, then each root in $\mathbb{C}$ realizes $p$. If it is $0$, then each number that is transcendental over $k$ realizes $p$.

*The line.* $\mathbb{C}$ is infinite, and its definable subsets are finite or cofinite (@cor:acfm-line). So there are no two disjoint infinite definable subsets, and $\operatorname{MR}(\mathbb{C}) = 1$.

*Curves.* Let $f \in \mathbb{C}[x, y]$ be a polynomial that is not constant, and let $V(f)$ be the set of its zeros in $\mathbb{C}^2$. Write $f = \sum_j c_j(x) y^j$. If $a \in \mathbb{C}$ is not a common root of all $c_j$, then the polynomial $f(a, y)$ is not $0$, and $V(f)$ has finitely many points over $a$. There are finitely many common roots $a$, and for them $V(f)$ contains the line $\{a\} \times \mathbb{C}$. So $V(f)$ is the union of finitely many lines, of rank $1$, and of a set with finite fibers over a subset of $\mathbb{C}$. By parts 3 and 6 its rank is at most $1$. The set $V(f)$ is infinite, since $\mathbb{C}$ is algebraically closed. So $\operatorname{MR}(V(f)) = 1$.

*The plane.* The disjoint lines $\{a\} \times \mathbb{C}$ give $\operatorname{MR}(\mathbb{C}^2) \geq 2$. By @thm:acfm-elimination a definable subset of $\mathbb{C}^2$ is a finite union of sets given by equations $f_1 = \dots = f_m = 0$ and one inequation $g \neq 0$. If one $f_i$ is not the polynomial $0$, then such a set lies in a curve or is empty, so its rank is at most $1$. If there is no such $f_i$, then the set is empty or it is the complement of a curve or of the empty set. So each definable $X \subseteq \mathbb{C}^2$ has rank at most $1$, or it contains a set $\{g \neq 0\}$ with $g$ not the polynomial $0$. Two sets $\{g \neq 0\}$ and $\{h \neq 0\}$ meet, since the polynomial $gh$ is not $0$ at each point. So no two disjoint definable sets have rank at least $2$, and $\operatorname{MR}(\mathbb{C}^2) = 2$.

Section 10.7 finds the numbers $1$ and $2$ again, as transcendence degrees.
:::

::: example ex:morr-classes (Infinitely many infinite classes)
Let $E$ be an equivalence relation on a countable set $M$ with infinitely many classes, all infinite. Two such structures are isomorphic: map the classes onto the classes, and each class onto its image. If $A \subseteq M$ is finite, the isomorphism can fix $A$ as well.

*The model is $\aleph_0$-saturated.* Let $p \in S_1(A)$ with $A$ finite. By @prop:mtyp-realize some countable elementary extension $\mathfrak{N}$ realizes $p$. It has infinitely many classes, all infinite. An isomorphism from $\mathfrak{N}$ to $\mathfrak{M}$ that fixes $A$ carries the realization into $\mathfrak{M}$.

*A class has rank 1.* Let $C$ be a class and $X \subseteq C$ definable over a finite set $A$. Two elements of $C \setminus A$ are exchanged by an automorphism that fixes all other elements. So $X$ contains all of $C \setminus A$ or no element of it, and $X$ is finite or cofinite in $C$. So $\operatorname{MR}(C) = 1$.

*The set $M$ has rank 2.* The classes are infinitely many disjoint sets of rank $1$, so $\operatorname{MR}(M) \geq 2$. Let $X$ and $Y$ be disjoint definable sets, both definable over a finite set $A$. Let $O$ be the union of the classes that do not meet $A$. For two elements of $O$ there is an automorphism that fixes $A$ and moves one to the other. So $O$ lies in $X$ or is disjoint from $X$, and the same holds for $Y$. One of $X$ and $Y$, say $X$, is disjoint from $O$. Then $X$ lies in finitely many classes, and $\operatorname{MR}(X) \leq 1$ by part 3. So $M$ does not contain two disjoint definable sets of rank at least $2$, and $\operatorname{MR}(M) = 2$.
:::

::: example ex:morr-dense-order (A dense order has no rank)
Let $\mathfrak{M}$ be an $\aleph_0$-saturated dense linear order without endpoints. We show by induction on $\alpha$ that each interval $(a, b)$ with $a < b$ has rank at least $\alpha$. It is not empty, which is the case $\alpha = 0$, and limits are direct. The interval $(a, b)$ contains elements $c_0 < c_1 < c_2 < \cdots$, since the order is dense. The intervals $(c_i, c_{i+1})$ are disjoint, and by induction each has rank at least $\alpha$. So $\operatorname{MR}((a, b)) \geq \alpha + 1$. So each interval has rank $\infty$. By part 3 a definable set in $\mathfrak{M}$ is finite or has rank $\infty$, since it is a finite union of points and intervals (@thm:dfn-dlo-qe).
:::

::: check chk:morr-rank

1. Let $X \subseteq Y$ with $\operatorname{MR}(Y) = \alpha$ an ordinal. Show that $X$ or $Y \setminus X$ has rank $\alpha$. Can both have rank $\alpha$?
2. Find the rank of the set $\{(x, y) \in \mathbb{C}^2 : xy = 1 \text{ or } x = 0\}$.
3. Let $M$ be an $\aleph_0$-saturated infinite set in the empty language. Which part of @prop:morr-rank-rules shows that the set of all $(x, y) \in M^2$ with $x \neq y$ has the same rank as $M^2$?
4. Let $\operatorname{MR}(X) = \alpha$ be an ordinal and $\beta < \alpha$. Show that $X$ contains a definable set of rank $\beta$. Hint: if not, each definable subset of $X$ of rank at least $\beta$ has rank at least $\beta + 1$.
:::
