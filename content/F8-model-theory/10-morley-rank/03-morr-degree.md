---
title: The degree and the rank of a type
---

A set of rank $\alpha$ does not contain infinitely many disjoint definable sets of rank $\alpha$. It can contain some of them. This section shows that their number is bounded, and it uses the bound to describe a complete type by one formula.

## The degree

::: theorem thm:morr-degree (The Morley degree)
Let $X$ be a definable set in an $\aleph_0$-saturated structure $\mathfrak{M}$, with $\operatorname{MR}(X) = \alpha$ an ordinal.

1. $X$ is a disjoint union $X = X_1 \cup \dots \cup X_d$ of definable sets of rank $\alpha$ such that no $X_i$ contains two disjoint definable sets of rank $\alpha$.
2. For each such decomposition, $d$ is the largest number of pairwise disjoint definable subsets of rank $\alpha$ in $X$. So the number $d$ depends only on $X$.
3. If $X = X'_1 \cup \dots \cup X'_d$ is a second decomposition as in part 1, then after a change of the order the sets $X_i \setminus X'_i$ and $X'_i \setminus X_i$ have rank less than $\alpha$ for each $i$.
:::

::: definition def:morr-degree (Morley degree)
The number $d$ of @thm:morr-degree is the **Morley degree** $\operatorname{MD}(X)$ of $X$. For a formula $\varphi$ with parameters in any structure, $\operatorname{MD}(\varphi)$ is the degree of the set that $\varphi$ defines in an $\aleph_0$-saturated elementary extension.
:::

::: proof {of=thm:morr-degree}
*Part 1.* We build a tree of definable sets of rank $\alpha$. Put $X_\emptyset = X$. Let $X_s$ be defined for a finite binary string $s$. If $X_s$ contains two disjoint definable sets of rank $\alpha$, let $X_{s0}$ be one of them and put $X_{s1} = X_s \setminus X_{s0}$. Both have rank $\alpha$, by part 1 of @prop:morr-rank-rules. If $X_s$ contains no two such sets, then $s$ gets no successor.

The strings $s$ for which $X_s$ is defined form a tree $S$. Suppose that $S$ is infinite. By König's lemma (@thm:psc-konig) it has an infinite path $s_0, s_1, s_2, \dots$, where $s_i$ has length $i$. The sets $Z_i = X_{s_i} \setminus X_{s_{i+1}}$ are disjoint. Each $Z_i$ is the other successor of $X_{s_i}$, so it has rank $\alpha$. Then $\operatorname{MR}(X) \geq \alpha + 1$, a contradiction. So $S$ is finite. The sets $X_s$ at the leaves of $S$ are disjoint, their union is $X$, and none of them can be split.

*Part 2.* Let $X = X_1 \cup \dots \cup X_d$ be as in part 1, and let $W_1, \dots, W_m \subseteq X$ be disjoint definable sets of rank $\alpha$. By part 3 of @prop:morr-rank-rules each $W_j$ has an index $i(j)$ with $\operatorname{MR}(W_j \cap X_{i(j)}) = \alpha$. If $i(j) = i(l)$ for some $j \neq l$, then $X_{i(j)}$ contains two disjoint definable sets of rank $\alpha$, which is excluded. So $j \mapsto i(j)$ is injective, and $m \leq d$. The sets $X_1, \dots, X_d$ show that $d$ is reached.

*Part 3.* The map $j \mapsto i(j)$ for $W_j = X'_j$ is a bijection of $\{1, \dots, d\}$. Change the order so that $\operatorname{MR}(X'_i \cap X_i) = \alpha$. Since $X_i$ cannot be split, $X_i \setminus X'_i$ has rank less than $\alpha$. The same holds for $X'_i \setminus X_i$.
:::

The degree does not depend on the saturated model. The proof of @prop:morr-rank-invariant shows this as well: the statement "$\varphi(x, a)$ contains $m$ disjoint definable sets of rank at least $\alpha$" passes from $a$ to a tuple $b$ of the same type.

A set of rank $0$ is finite, and its degree is the number of its points. Here are the rules that we use most. Let $X$ and $Y$ be disjoint with ordinal ranks.

- If $\operatorname{MR}(X) = \operatorname{MR}(Y)$, then $\operatorname{MD}(X \cup Y) = \operatorname{MD}(X) + \operatorname{MD}(Y)$: put the two decompositions together.
- If $\operatorname{MR}(Y) < \operatorname{MR}(X)$, then $\operatorname{MD}(X \cup Y) = \operatorname{MD}(X)$: add $Y$ to one part of $X$.
- A definable bijection keeps the degree, since it keeps the ranks of all definable subsets.

::: figure fig:morr-degree {fig=f8-morr-degree width=0.72}
A set $X$ of rank $\alpha$ and degree $3$. The three parts $X_1, X_2, X_3$ have rank $\alpha$. In each way to cut a part in two, one of the two pieces has smaller rank, such as the shaded piece $Y$ of $X_2$. The curves and the point stand for sets of smaller rank. The areas in the picture have no meaning.
:::

@fig:morr-degree shows the picture to keep in mind: finitely many large parts, and sets of smaller rank that can be moved from one part to another.

::: example ex:morr-degrees (Four degrees)

1. *The plane and the curves.* Any two definable subsets of rank $2$ in $\mathbb{C}^2$ meet (@ex:morr-plane), so $\operatorname{MD}(\mathbb{C}^2) = 1$. In the same way $\operatorname{MD}(\mathbb{C}) = 1$. The curve $x(x - 1) = 0$ is the union of two disjoint lines, so its degree is $2$.
2. *Infinitely many infinite classes.* In @ex:morr-classes, the argument at the end shows that two disjoint definable sets do not both have rank $2$. So $\operatorname{MR}(M) = 2$ and $\operatorname{MD}(M) = 1$.
3. *Two infinite classes.* Let $E$ have exactly two classes on $M$, both infinite. As in @ex:morr-classes, each class has rank $1$ and cannot be split into two infinite definable sets. So $\operatorname{MR}(M) = 1$ and $\operatorname{MD}(M) = 2$.
4. *A finite number of classes of each kind.* If $M$ has $r$ infinite classes and finitely many finite ones, then $M$ has rank $1$ and degree $r$. The finite classes do not change the degree, by the second rule above.
:::

## The rank of a type

::: definition def:morr-type-rank (Rank of a type)
Let $\mathfrak{M}$ be a structure, $A \subseteq M$ and $p \in S_n(A)$. The *rank* $\operatorname{MR}(p)$ is the least rank of a formula in $p$. If it is an ordinal $\alpha$, then the *degree* $\operatorname{MD}(p)$ is the least degree of a formula of rank $\alpha$ in $p$. For a tuple $a$ we write $\operatorname{MR}(a/A)$ for $\operatorname{MR}(\operatorname{tp}(a/A))$.
:::

If $A \subseteq B$, then $\operatorname{tp}(a/B)$ contains more formulas, so $\operatorname{MR}(a/B) \leq \operatorname{MR}(a/A)$. And $\operatorname{MR}(a/A) = 0$ if and only if $a$ lies in a finite set that is definable over $A$.

::: proposition prop:morr-type-formula (One formula fixes the type)
Let $\mathfrak{M}$ be a structure and $A \subseteq M$.

1. Let $p \in S_n(A)$ with $\operatorname{MR}(p) = \alpha$ an ordinal, and let $\varphi \in p$ have rank $\alpha$ and degree $\operatorname{MD}(p)$. Then an $\mathcal{L}(A)$-formula $\psi$ lies in $p$ if and only if $\operatorname{MR}(\varphi \wedge \neg \psi) < \alpha$. So $p$ is the only type in $S_n(A)$ that contains $\varphi$ and has rank at least $\alpha$.
2. Each $\mathcal{L}(A)$-formula $\varphi$ in $n$ variables that has a solution lies in a type $p \in S_n(A)$ with $\operatorname{MR}(p) = \operatorname{MR}(\varphi)$.
3. Let $\mathfrak{M}$ be $\aleph_0$-saturated and $A = M$. If $\varphi$ has ordinal rank $\alpha$ and degree $d$, then exactly $d$ types in $S_n(M)$ contain $\varphi$ and have rank $\alpha$. Each type in $S_n(M)$ with an ordinal rank has degree $1$.
:::

::: proof
*Part 1.* Let $\psi \in p$. Then $\varphi \wedge \psi \in p$, so it has rank $\alpha$ and degree at least $\operatorname{MD}(p) = \operatorname{MD}(\varphi)$. If $\varphi \wedge \neg \psi$ also had rank $\alpha$, then the degree of $\varphi$ would be at least $\operatorname{MD}(p) + 1$. So $\operatorname{MR}(\varphi \wedge \neg \psi) < \alpha$. Now let $\psi \notin p$. Then $\varphi \wedge \neg \psi \in p$, so its rank is at least $\alpha$. This proves the equivalence. Let $q \in S_n(A)$ contain $\varphi$ and have rank at least $\alpha$. For $\psi \in p$ the formula $\varphi \wedge \neg \psi$ has rank less than $\alpha$, so it is not in $q$, and $\psi \in q$. So $p \subseteq q$, and $p = q$.

*Part 2.* Let $\beta = \operatorname{MR}(\varphi)$, an ordinal or $\infty$. Let $\Sigma$ consist of $\varphi$ and of $\neg \psi$ for each $\mathcal{L}(A)$-formula $\psi$ with $\operatorname{MR}(\psi) < \beta$. If a finite part of $\Sigma$ had no solution, then $\varphi$ would imply a disjunction $\psi_1 \vee \dots \vee \psi_m$ of formulas of rank less than $\beta$. By part 3 of @prop:morr-rank-rules the disjunction has rank less than $\beta$, a contradiction. So $\Sigma$ is a partial type, and it lies in some $p \in S_n(A)$. No formula in $p$ has rank less than $\beta$, and $\varphi \in p$, so $\operatorname{MR}(p) = \beta$.

*Part 3.* Let $\varphi_1, \dots, \varphi_d$ define a decomposition as in @thm:morr-degree, with parameters in $M$. By part 2 there is a type $p_i \in S_n(M)$ of rank $\alpha$ with $\varphi_i \in p_i$. The degree of $\varphi_i$ is $1$, so by part 1 it is the only one. The types $p_1, \dots, p_d$ are different, since the sets are disjoint. A type that contains $\varphi$ contains one of the $\varphi_i$. So there are exactly $d$ types. For the second statement let $\varphi$ be in $p$ with $\operatorname{MR}(\varphi) = \operatorname{MR}(p)$. Then $p$ contains one of the $\varphi_i$, and this formula has degree $1$.
:::

So in a structure where each formula has a rank, a complete type is no longer an infinite list of independent facts. One formula with its rank and degree decides all others. Section 10.4 counts types in this way.

::: example ex:morr-type-degree (Degree 2 over a small set)
Let $E$ have exactly two classes on $M$, both infinite. Over $\emptyset$ there is only one $1$-type $p$, since for any two elements of $M$ some automorphism moves one to the other. The formula $x = x$ is in $p$, and each formula in $p$ defines all of $M$. So $\operatorname{MR}(p) = 1$ and $\operatorname{MD}(p) = 2$. Over a set $A$ with one element $a$ there are two types of rank $1$, given by $E(x, a)$ with $x \neq a$ and by $\neg E(x, a)$. Both have degree $1$. The number of the types of rank $1$ over $M$ is $2$, as part 3 says.

The case of infinitely many infinite classes gives a second way to see rank $2$. For the countable model $M$ of @ex:morr-classes, the types in $S_1(M)$ are these: one type $x = m$ of rank $0$ for each $m \in M$; one type "$x$ is a new element of the class $C$" of rank $1$ for each class $C$; and one type "$x$ is in a new class" of rank $2$. An automorphism argument in an elementary extension shows that there are no others.
:::

::: check chk:morr-degree

1. Find the rank and the degree of $V(f) \subseteq \mathbb{C}^2$ for $f = (y - x^2)(y - x^2 - 1)(y - x)$.
2. Let $\operatorname{MR}(X) = \operatorname{MR}(Y)$ be an ordinal and $X \subseteq Y$. Show that $\operatorname{MD}(X) \leq \operatorname{MD}(Y)$, and that equality holds if and only if $\operatorname{MR}(Y \setminus X) < \operatorname{MR}(Y)$.
3. Find a type $p$ over $\emptyset$ in the field $\mathbb{C}$ with rank $0$ and degree $3$.
:::
