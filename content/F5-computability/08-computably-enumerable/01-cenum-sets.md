---
title: Computably enumerable sets
---

A program that halts on the members of a set and runs for ever on the other numbers confirms each member in finite time. Dovetailing turns such a program into a list (@prop:halt-dovetail). This section takes the domains of programs as the definition and shows that other natural definitions give the same sets.

::: definition def:cenum-ce (Computably enumerable set)
A set $A \subseteq \mathbb{N}$ is a **computably enumerable set**, or c.e. set, if $A = W_e$ for some $e$, that is, if $A$ is the domain of a partial computable function of one argument. A set $A \subseteq \mathbb{N}^k$ is c.e. if it is the domain of a partial computable function of $k$ arguments.
:::

::: lean def:cenum-ce
:::

Older books say recursively enumerable, or r.e. F2 used the word *listable set* for a set that a program can list, and @thm:cenum-equivalent-forms shows that this is the same notion. By the definition, $W_0, W_1, W_2, \dots$ is a list of all c.e. sets, each of them many times over. A program $P_e$ with $W_e = A$ answers "yes" on the members of $A$ and gives no answer on the others.

Every decidable set is c.e. If a program computes the indicator function $\chi_A$, change it so that it loops when the answer is $0$. The new program halts exactly on $A$. Mathlib calls a c.e. predicate `REPred`.

::: theorem thm:cenum-equivalent-forms (Four forms of the definition)
For a set $A \subseteq \mathbb{N}$ the following are equivalent.

1. $A$ is the domain of a partial computable function.
2. $A$ is the range of a partial computable function.
3. $A = \emptyset$, or $A$ is the range of a total computable function.
4. $A = \{ x : \exists y \, R(x, y) \}$ for a decidable relation $R \subseteq \mathbb{N}^2$.
:::

::: lean thm:cenum-equivalent-forms
:::

Form 3 is a printing machine: a program that prints $f(0), f(1), f(2), \dots$ in turn prints exactly the members of $A$. It may print them in any order and many times. Form 4 says that each member has a witness $y$ that a program can check.

::: proof
We prove $1 \Rightarrow 4 \Rightarrow 3 \Rightarrow 2 \Rightarrow 1$, along the square of @fig:cenum-forms.

($1 \Rightarrow 4$) Let $A = W_e$. By @exr:murec-graph, $x \in W_e$ exactly when $\exists s \, T(e, x, s)$, and Kleene's predicate $T$ is primitive recursive (@thm:murec-normal-form). Take $R(x, s) = T(e, x, s)$.

($4 \Rightarrow 3$) Let $A \ne \emptyset$ and fix $a \in A$. Define
$$ f(z) = \begin{cases} \pi_1(z) & \text{if } R(\pi_1(z), \pi_2(z)), \\ a & \text{otherwise.} \end{cases} $$
Then $f$ is total and computable, and each of its values is in $A$. If $x \in A$ with the witness $y$, then $f(\pi(x, y)) = x$. So $A$ is the range of $f$.

($3 \Rightarrow 2$) A total function is a partial one, and $\emptyset$ is the range of the function that is defined nowhere.

($2 \Rightarrow 1$) Let $A$ be the range of $\varphi_e$. On the input $x$, a program runs through $z = 0, 1, 2, \dots$ and writes $z = \pi(u, t)$. It runs $P_e$ on $u$ for $t$ steps, and halts if the run halts with the output $x$. It halts exactly when $\varphi_e(u) = x$ for some $u$, so its domain is $A$.
:::

::: figure fig:cenum-forms {fig=f5-cenum-forms width=0.9}
The four forms of a c.e. set, and the proofs of @thm:cenum-equivalent-forms between them. Each arrow names the construction that turns a description of one form into a description of the next.
:::

The proof of $2 \Rightarrow 1$ dovetails over the pairs $(u, t)$, as Chapter 6 did. The order of the list is lost on the way. In @fig:cenum-opening the program $P_{10}$ halts at once on $10$, so $10$ comes before $9$. A program that printed an infinite set in increasing order would decide it (@exr:cenum-squares), so $K$ has no such list.

The c.e. sets are closed under and, or, $\exists$ and bounded $\forall$, but not under negation or unbounded $\forall$.

::: proposition prop:cenum-union (Closure under union, intersection and preimages)
If $A$ and $B$ are c.e., then so are $A \cup B$ and $A \cap B$. If $f$ is total and computable and $B$ is c.e., then $f^{-1}(B)$ is c.e. In particular, if $A \le_m B$ and $B$ is c.e., then $A$ is c.e.
:::

::: proof
Let $A = W_a$ and $B = W_b$. For $A \cap B$, run $P_a$ on $x$ and then $P_b$ on $x$. For $A \cup B$, run $P_a$ and $P_b$ on $x$ in turns, one step each, and halt as soon as one of the runs halts. For $f^{-1}(B)$, compute $f(x)$ and run $P_b$ on it. A reduction is such an $f$ (@def:rice-many-one).
:::

::: lean prop:cenum-union
:::

::: proposition prop:cenum-projection (Projection)
If $R \subseteq \mathbb{N}^2$ is c.e., then $\{ x : \exists y \, R(x, y) \}$ is c.e.
:::

::: proof
The proof of $1 \Rightarrow 4$ works for sets of pairs, so $R(x, y) \iff \exists s \, Q(x, y, s)$ for a decidable $Q$. Then $\exists y \, R(x, y) \iff \exists z \, Q(x, \pi_1(z), \pi_2(z))$, and the relation $Q(x, \pi_1(z), \pi_2(z))$ of $x$ and $z$ is decidable. Form 4 applies.
:::

::: lean prop:cenum-projection
:::

A search over a witness keeps a set c.e., while a search over all $y$ for a counterexample does not, as @sec:cenum-rice-shapiro shows. By @exr:murec-graph, the domain and the graph of a partial computable function are c.e. Conversely, a function with a c.e. graph is computable (@exr:cenum-graph).

::: check chk:cenum-sets
1. Is the set of $e$ such that $P_e$ has an instruction $\mathrm{halt}$ c.e.?
2. Give a total computable function whose range is $K$.
3. Why does the proof of $4 \Rightarrow 3$ need an element $a \in A$?
:::
