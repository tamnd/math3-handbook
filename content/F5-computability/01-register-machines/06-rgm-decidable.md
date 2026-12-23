---
title: Decidable sets
---

Hilbert's decision problem asks for an algorithm that answers yes or no. An answer of this kind is a function with the two values $1$ and $0$, so the questions with an algorithm are the sets whose indicator function is computable. This section defines these sets and shows that they are closed under the Boolean operations.

## Decidable sets

Recall from F1 that the indicator function $\chi_A$ of a subset $A$ of $\mathbb{N}^k$ is $1$ on $A$ and $0$ off $A$. It is a total function.

::: definition def:rgm-decidable (Decidable set)
A subset $A$ of $\mathbb{N}^k$ is a **decidable set** when its indicator function $\chi_A \colon \mathbb{N}^k \to \mathbb{N}$ is computable. A property of $k$ numbers is a decidable predicate when the set of the tuples that have it is decidable.
:::

::: lean def:rgm-decidable
:::

So $A$ is decidable when some program halts on every input $x$, with $1$ in $R_0$ when $x \in A$ and $0$ when $x \notin A$. Such a program decides $A$. Decidable sets are also called computable or recursive sets.

Every finite set is decidable: a program can compare the input with each element in turn, using $\mathrm{dec}$ as a test for $0$. The set of even numbers is decidable, by the program IsEven of the package, which flips $R_0$ between $1$ and $0$ once for each unit of $x$. The set of primes is decidable: the macro program IsPrime tries the divisors $d = 2, \dots, x - 1$, with a call of Rem for each, and returns $0$ as soon as one divides $x$. Its expansion has $73$ instructions. The set of pairs $(x, y)$ with $x < y$ is decidable too, since $x < y$ exactly when $(x + 1) \mathbin{\dot -} y = 0$.

## Closure under the Boolean operations

::: theorem thm:rgm-decidable-closure (Closure of the decidable sets) {lean="none: the proof needs the macros, which this library has not stated yet"}
Let $A$ and $B$ be decidable subsets of $\mathbb{N}^k$. Then the complement $\mathbb{N}^k \setminus A$, the union $A \cup B$ and the intersection $A \cap B$ are decidable.
:::

::: proof
Let $P_A$ and $P_B$ be programs that compute $\chi_A$ and $\chi_B$. The indicators of the three sets are
$$ \chi_{\mathbb{N}^k \setminus A} = 1 \mathbin{\dot -} \chi_A, \qquad \chi_{A \cap B} = \chi_A \cdot \chi_B, \qquad \chi_{A \cup B} = 1 \mathbin{\dot -} \big( (1 \mathbin{\dot -} \chi_A)(1 \mathbin{\dot -} \chi_B) \big). $$
Each is a composite of $\chi_A$, $\chi_B$, the constant $1$, truncated subtraction and multiplication. These are computable by hypothesis and by the programs of @sec:rgm-computable, so the composites are computable by @prop:rgm-macro. They are total, since $\chi_A$ and $\chi_B$ are.
:::

For example the set of odd primes is decidable, as the intersection of the primes with the complement of the even numbers. By induction, finite unions and intersections of decidable sets are decidable too. An infinite union need not be: every subset of $\mathbb{N}$ is a union of one-element sets, which are decidable, and @sec:rgm-counting shows that most subsets of $\mathbb{N}$ are not decidable.

## Sets of strings and of formulas

A set of strings over $\{ 1, \dots, b \}$ is decidable when the set of their codes $\operatorname{str}_b(w)$ of @prop:rgm-strings is decidable. By part 3 of that proposition, the choice among the codes of @sec:rgm-coding does not change which sets are decidable.

The formulas of propositional logic in F2 are strings over a finite alphabet, once the variables $p_1, p_2, \dots$ are written with a letter $p$ followed by the digits of the index. The algorithm of the truth table (@alg:plf-truth-table) checks whether a formula is a tautology in finitely many steps, by evaluating the formula (@alg:plf-eval) under each of its $2^n$ truth assignments (@def:plf-truth-assignment). Its steps act on finite strings and tables, which have codes, so it can be written as a program on the codes, and the set of tautologies is decidable. Writing that program out is long, and the Church-Turing thesis of Chapter 4 lets us skip it. The same holds for the set of strings that are formulas, and for the derivations of F2 (@prop:inc-derivation-check).

## Halting as an answer

A program can answer by halting or running for ever, in place of $1$ or $0$. The program HaltsIfEven of the package halts on $x$ exactly when $x$ is even:
$$ 1\ \mathrm{dec}(1, 4), \quad 2\ \mathrm{dec}(1, 5), \quad 3\ \mathrm{dec}(2, 1), \quad 4\ \mathrm{halt}, \quad 5\ \mathrm{dec}(2, 5). $$
For a decidable set this answer is no weaker: from a program $P_A$ that decides $A$, the macro program
$$ 1\ R_0 \leftarrow P_A(R_1, \dots, R_k), \quad 2\ \mathrm{dec}(0, 4), \quad 3\ \mathrm{halt}, \quad 4\ \mathrm{goto}\ 4 $$
halts exactly on $A$. The converse fails, and this is the subject of Part II of the volume. A program that halts exactly on $A$ answers yes in finitely many steps, but the answer no never comes; the search through derivations in @sec:rgm-algorithms is of this kind. The sets on which some program halts are the computably enumerable sets of Chapter 8, and the halting problem of Chapter 6 is such a set that is not decidable.

::: check chk:rgm-decidable
1. Is the empty subset of $\mathbb{N}$ decidable? Is $\mathbb{N}$?
2. Give an infinite decidable set whose complement is finite, and an infinite decidable set whose complement is infinite.
3. A program halts on $x$ with $5$ in $R_0$ when $x$ is prime and with $0$ otherwise. Does it decide the primes in the sense of @def:rgm-decidable? Is the set of primes decidable?
:::
