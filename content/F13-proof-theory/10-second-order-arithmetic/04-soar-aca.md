---
title: Arithmetical comprehension
---

The set $K$ is defined by a formula with one quantifier: some run is finished after $t$ steps. $\mathsf{RCA}_0$ does not give this set. What do we get if we allow such formulas in comprehension? And is this what the theorem on rising sequences needs?

## The theory

::: definition def:soar-aca (The theory ACA₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
**Arithmetical comprehension** is the scheme
$$ \exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr) $$
for all arithmetical formulas $A(n)$, that is, formulas without quantifiers over sets, in which $X$ is not free. Parameters for numbers and for sets are allowed. $\mathsf{ACA}_0$ is $\mathsf{RCA}_0$ with this scheme.
:::

In $\mathsf{ACA}_0$ we have induction for each arithmetical formula $A(n)$: form the set $X$ of all $n$ with $A(n)$, and use induction for the formula $n \in X$. So all of Chapter 8 for the theories $\mathsf{I}\Sigma_n$ holds here, for instance collection (@thm:frag-collection), again with set parameters.

An ω-model $\mathcal{S}$ of $\mathsf{ACA}_0$ is a Turing ideal that contains the [[turing-jump|jump]] $X'$ of each member $X$, since the jump is defined by a $\Sigma^0_1$ formula with the parameter $X$. In particular it contains $\emptyset'$ and $K$. The computable sets are not such a model.

::: example ex:soar-range-of-f (The range of a function)
Let $f$ be a function. Its *range* is the set $\{ n : \exists j \; f(j) = n \}$. The formula is $\Sigma^0_1$, so $\mathsf{ACA}_0$ gives the range. In $\mathsf{RCA}_0$ we would need a $\Pi^0_1$ formula for the same set, and there is no reason why one should exist. If we look for $n$ among $f(0), f(1), f(2), \dots$ and have not yet found it, we do not know whether it still comes.

The programs of @ex:soar-eight-programs give a function with this problem. List the programs in the order in which they halt: $f(0) = 2$, $f(1) = 0$, $f(2) = 5$, $f(3) = 3$. No later program of the table halts. To have an infinite list we continue with $f(j) = 2j$ for $j \ge 4$. The function is *one-to-one*: it takes no value twice.
:::

## From ranges back to comprehension

The functions of this example look special. But if each of them has a range, then *all* arithmetical comprehension follows.

::: lemma lem:soar-range (Ranges give ACA₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
$\mathsf{RCA}_0$ together with the axiom "each one-to-one function has a range" proves all axioms of $\mathsf{ACA}_0$.
:::

::: proof
We work in $\mathsf{RCA}_0$ with this axiom.

1. *Comprehension for $\Sigma^0_1$ formulas.* Let $A(n)$ be $\exists m \, \theta(n, m)$ with a bounded $\theta$ (one bound $m$ for several variables is enough). Define
$$ f(j) = \begin{cases} 2n + 1 & \text{if } j \text{ codes the pair } (n, m) \text{ and } m \text{ is the least number with } \theta(n, m) , \\ 2j & \text{otherwise.} \end{cases} $$
The condition is a bounded formula, so the function $f$ exists. It is one-to-one. An even value $2j$ comes only from $j$. An odd value $2n + 1$ comes only from the code of $(n, m)$ with the least $m$. Let $R$ be the range of $f$. If $A(n)$ holds, then there is a least $m$ with $\theta(n, m)$, and so $2n + 1 \in R$. If $2n + 1 \in R$, then $A(n)$ holds. So $\{ n : A(n) \} = \{ n : 2n + 1 \in R \}$, and this set exists by $\Delta^0_1$ comprehension with the parameter $R$.

2. *Comprehension for all arithmetical formulas.* Write the formula with all its quantifiers in front, the bounded ones too. This uses only rules of logic, no collection, and leaves a formula without quantifiers behind them. Quantifiers of one kind that stand side by side form a block. So it is enough to treat $\exists \vec{y}_1 \, \forall \vec{y}_2 \, \exists \vec{y}_3 \dots \theta$ with $k$ blocks and $\theta$ without quantifiers. If a formula begins with $\forall$, we take the complement of the set for its negation. We use induction on $k$. This induction is ours. It takes place outside the theory, and for each $k$ it gives another proof in the theory. The case $k = 1$ is step 1. Let $A(n)$ be $\exists \vec{y} \, B(n, \vec{y})$, where $B$ begins with $\forall$ and has $k$ blocks. By the hypothesis for the formula $\neg B$, the set $Y$ of the codes of all $(n, \vec{y})$ with $\neg B(n, \vec{y})$ exists. So $A(n)$ is equivalent to $\exists \vec{y} \; (n, \vec{y}) \notin Y$. This is a $\Sigma^0_1$ formula with the parameter $Y$, and step 1 applies.
:::

Step 2 is typical for $\mathsf{ACA}_0$. One quantifier is as good as many, since the result of one step is a set, and a set may be a parameter in the next step.

## Four statements of the same strength

A *tree* is a set $T$ of finite sequences of numbers that contains each initial segment of each of its members. The members are its *nodes*, and the nodes $\sigma n$, with one number $n$ more, are the *children* of $\sigma$. A *path* of $T$ is a function $P$ such that $P(0), \dots, P(k - 1)$ is a node for each $k$. The [[konig-lemma|lemma of König]] was proved in F2 for trees of zeros and ones (@thm:psc-konig). Here a node can have any finite number of children.

::: theorem thm:soar-aca (Four equivalent statements) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Over $\mathsf{RCA}_0$ the following are equivalent.

1. $\mathsf{ACA}_0$.
2. Each one-to-one function has a range.
3. Each sequence $x_0 \le x_1 \le x_2 \le \dots$ of real numbers with an upper bound has a limit.
4. Each infinite tree in which each node has only finitely many children has a path.
:::

"Equivalent over $\mathsf{RCA}_0$" means: if we add one of the four to $\mathsf{RCA}_0$, then we can prove the other three. Think of 1 as a scheme of axioms, and of 2, 3 and 4 as one sentence each. @fig:soar-aca shows the plan. All arrows go through 1 and 2.

::: figure fig:soar-aca {fig=f13-soar-aca width=0.9}
The plan of the proof. From arithmetical comprehension we prove the three theorems. From each of the two theorems on the right we get back the range of a given one-to-one function, and from ranges we get back comprehension. The numbers at the arrows are the steps of the proof.
:::

::: proof
Each step takes place in $\mathsf{RCA}_0$ with the statement at the start of the arrow.

*Step 1, from 1 to 2.* The range is defined by the $\Sigma^0_1$ formula $\exists j \, f(j) = n$.

*Step 2, from 2 to 1.* This is @lem:soar-range.

*Step 3, from 1 to 3.* Let $b$ be a rational upper bound of all $x_k$. For each $n$ look at the integers $i$ such that $i \cdot 2^{-n - 1} < x_k$ for some $k$. There are such integers, and they are bounded, since $i \cdot 2^{-n - 1} < b$. By arithmetical induction there is a largest one, $i(n)$. The function $n \mapsto i(n)$ has an arithmetical definition, so it exists. Let $q_n = i(n) \cdot 2^{-n - 1}$. Then
$$ q_n < x_k \; \text{ for some } k , \qquad \text{and} \qquad x_k \le q_n + 2^{-n - 1} \; \text{ for all } k . $$ {#eq:soar-limit-steps}
Let $n \le m$, and take $k$ so large that $x_k$ exceeds both $q_n$ and $q_m$. Then $q_n < x_k \le q_m + 2^{-m - 1}$ and $q_m < x_k \le q_n + 2^{-n - 1}$. So $|q_n - q_m| < 2^{-n - 1}$. This makes $q$ a real number $x$, with $|x - q_n| \le 2^{-n - 1}$. By @eq:soar-limit-steps we have $|x_k - q_n| \le 2^{-n - 1}$ as soon as $x_k > q_n$. So $|x - x_k| \le 2^{-n}$ from some $k$ on. Hence $x$ is the limit.

*Step 4, from 3 to 2.* Let $f$ be one-to-one. As in @sec:soar-opening we add a small number for each value:
$$ c_k = \sum_{i \le k} 2^{-f(i) - 1} . $$
These sums exist by @lem:soar-recursion, and they rise. They have the bound 1. To see this, fix $k$, and from the sum $c_k$ take only the terms with $f(i) \le j$. By induction on $j$ their sum is at most $2^{-1} + 2^{-2} + \dots + 2^{-j - 1} < 1$. In each step at most one term is new, since $f$ takes the value $j + 1$ at most once. (We compare two finite sums, and this is a $\Delta^0_1$ formula.) For the largest value $j$ among $f(0), \dots, f(k)$ we get $c_k < 1$.

Let $c$ be the limit, so $c_k \le c$ for all $k$. We claim that $n$ is in the range of $f$ if and only if
$$ \forall k \, \bigl( c - c_k < 2^{-n - 1} \rightarrow \exists i \le k \; f(i) = n \bigr) . $$ {#eq:soar-range-from-limit}
Suppose first that $n = f(i)$, and that $i > k$. Then $c - c_k \ge c_i - c_k \ge 2^{-n - 1}$. So if $c - c_k < 2^{-n - 1}$, then $i \le k$. Now suppose that @eq:soar-range-from-limit holds. Since $c$ is the limit, there is a $k$ with $c - c_k < 2^{-n - 1}$, and so some $i \le k$ has $f(i) = n$.

In @eq:soar-range-from-limit the comparison $c < c_k + 2^{-n - 1}$ is $\Sigma^0_1$ (@def:soar-real). It stands on the left of an implication, so the whole formula is $\Pi^0_1$, with the parameters $c$ and $f$. The definition of the range is $\Sigma^0_1$. So $\Delta^0_1$ comprehension gives the range.

*Step 5, from 1 to 4.* Let $T$ be such a tree. The set
$$ E = \{ \sigma \in T : \text{infinitely many nodes of } T \text{ extend } \sigma \} $$
has an arithmetical definition, so it exists. The empty sequence is in $E$. We claim that each $\sigma \in E$ has a child in $E$. Suppose not. The children of $\sigma$ are finitely many, and each has only finitely many extensions in $T$. By collection there is one bound for the codes of all these extensions. So $\sigma$ has finitely many extensions, a contradiction. Now start with the empty sequence, and go from each $\sigma \in E$ to its first child in $E$. By @lem:soar-recursion this gives a path.

*Step 6, from 4 to 2.* Let $f$ be one-to-one. We build a tree whose path is a table: at the place $n$ it says whether $n$ is a value of $f$, and where. Let $T$ be the set of all finite sequences $\tau$ such that

- for all $m$ and $n$ below the length of $\tau$: $f(m) = n$ if and only if $\tau(n) = m + 1$;
- for each $n$ below the length of $\tau$: if $\tau(n) > 0$, then $f(\tau(n) - 1) = n$.

So $\tau(n) = 0$ means "$n$ is not among the first values of $f$". The set $T$ is given by a bounded formula, and with $\tau$ it contains each initial segment, since then fewer $m$ and $n$ have to be tested. A node of length $n$ has at most two children: $\tau(n)$ is 0 or $m + 1$ with $f(m) = n$, and there is at most one such $m$.

*$T$ is infinite.* Let $k$ be given. By @lem:soar-bounded-sets the set of all $n < k$ in the range of $f$ exists. By @lem:frag-coding there is a sequence $\tau$ of length $k$ with $\tau(n) = m + 1$ and $f(m) = n$ for these $n$, and $\tau(n) = 0$ for the other $n < k$. It is a node.

Let $P$ be a path. If $P(n) > 0$, then $n$ is in the range. If $n = f(m)$, look at the node of the path with a length greater than $m$ and $n$. It says $P(n) = m + 1 > 0$. So the range of $f$ is $\{ n : P(n) > 0 \}$, and it exists.
:::

::: example ex:soar-back-and-forth (From the function to the limit and back)
Take $f$ of @ex:soar-range-of-f, with the values 2, 0, 5, 3 and then 8, 10, 12 and so on. The first sums are
$$ c_0 = \tfrac{1}{8} , \quad c_1 = \tfrac{5}{8} , \quad c_2 = \tfrac{41}{64} , \quad c_3 = \tfrac{45}{64} , \qquad \text{and the limit is} \quad c = \tfrac{45}{64} + \tfrac{1}{384} = \tfrac{271}{384} . $$
Now forget $f(4), f(5), \dots$ and use only $c$. Is 4 a value? We need a $k$ with $c - c_k < 2^{-5}$. For $k = 3$ the difference is $\frac{1}{384}$. The values up to $f(3)$ are 2, 0, 5, 3. So 4 is not a value, now or later. Is 1 a value? Here $k = 1$ is enough: $c - c_1 = \frac{31}{384} < \frac{1}{4}$, and 1 is not among 2 and 0.

In the tree of step 6 the path begins with $2, 0, 1, 4, 0, 3$. It says: 0 is the value $f(1)$, 1 is no value, 2 is the value $f(0)$, 3 is the value $f(3)$, 4 is no value, 5 is the value $f(2)$. The sequence $0$ of length 1 is a node too. It claims that 0 is no value, and the test looks only at $f(0)$. At length 2 the test sees $f(1) = 0$, so this node has no children.
:::

The tree of step 6 has at most two children at each node. Why is it so strong, while the trees of zeros and ones in the next section are weaker? In a tree of zeros and ones we know that the children of $\sigma$ are among $\sigma 0$ and $\sigma 1$. In step 6 we only know that a child $\sigma (m + 1)$ would be the only one of its kind. No program finds a bound for $m$. The missing bound is the place where the range of $f$ is hidden.

## Reverse mathematics

In a first course one proves a theorem from axioms. Here we also proved an *axiom* from a theorem, over a weak base theory. The study of such equivalences is called **reverse mathematics**. H. Friedman began it in the 1970s [@friedman1975], and Simpson's book is the standard work [@simpson2009].

The base theory must be weak. Over a theory that proves all four statements, they are equivalent for a trivial reason. Over $\mathsf{RCA}_0$ the theorem gives information: a proof of the theorem on rising sequences cannot do with less than arithmetical comprehension. Each theory that contains $\mathsf{RCA}_0$ and proves the theorem on rising sequences also proves all axioms of $\mathsf{ACA}_0$.

::: check chk:soar-aca

1. In @ex:soar-back-and-forth, which $k$ shows that 6 is not a value of $f$? (Use $c - c_3 = \frac{1}{384}$.)
2. Where does step 4 use that $f$ is one-to-one?
3. In step 5, which part cannot be done in $\mathsf{RCA}_0$?
4. $\mathsf{ACA}_0$ has the scheme for infinitely many formulas, and statement 2 is one sentence. What follows for the axioms of $\mathsf{ACA}_0$?
:::
