---
title: Languages and terms
---

A first-order formula is a string of symbols, as a propositional formula was. This section fixes the symbols and defines the first kind of string, the terms. A term names an object, as $x + y$ or $S(0)$ does in arithmetic. The next section builds formulas from terms.

## Symbols and languages

Some symbols are the same in each first-order language. These are the logical symbols. The rest depend on the subject: arithmetic needs $0$, $+$ and $<$, and the theory of graphs needs a symbol for the edge relation.

::: definition def:fol-language (First-order language)
The *logical symbols* are:

1. the variables $v_0, v_1, v_2, \dots$, one for each natural number;
2. the constant $\bot$, the connectives $\neg$, $\wedge$, $\vee$, $\to$ and $\leftrightarrow$, and the quantifiers $\forall$ and $\exists$;
3. the equality symbol $=$, and the two parentheses $($ and $)$.

A **first-order language** $\mathcal{L}$ is a set of further symbols, disjoint from the logical symbols, of three kinds:

1. constant symbols;
2. function symbols, each with a natural number $n \geq 1$, its *arity*;
3. relation symbols, each with a natural number $n \geq 1$, its arity.

A **constant symbol**, a **function symbol** and a **relation symbol** are the symbols of these three kinds. A function or relation symbol with arity $n$ is $n$-ary; with arity $1$ or $2$ it is unary or binary.
:::

::: lean def:fol-language
:::

We write $x$, $y$, $z$, $u$ and $w$ for variables, as we wrote $p$, $q$ and $r$ for propositional variables. Each variable is one symbol. A constant symbol will name one object, an $n$-ary function symbol an operation with $n$ inputs, and an $n$-ary relation symbol a relation between $n$ objects. But the language itself gives no meaning. It is a list of symbols with their arities, and @sec:fol-structures adds the meaning.

The equality symbol is a logical symbol, and it will always mean equality. A relation symbol is also called a predicate symbol, since a unary relation symbol stands for a predicate (@def:predicate).

::: example ex:fol-languages (Some languages)
1. The language of arithmetic $\mathcal{L}_{\mathrm{ar}} = \{0, S, +, \cdot, <\}$: a constant symbol $0$, a unary function symbol $S$ (for "successor", the map $n \mapsto n + 1$), binary function symbols $+$ and $\cdot$, and a binary relation symbol $<$.
2. The language of orders $\{<\}$, with one binary relation symbol.
3. The language of graphs $\{E\}$, with one binary relation symbol $E$ for the edges.
4. The language of groups $\{e, \cdot\}$, with a constant symbol $e$ and a binary function symbol $\cdot$.
5. The small language $\{c, f, R\}$, with a constant symbol $c$, a unary function symbol $f$ and a binary relation symbol $R$. We use it for examples with no fixed meaning.
6. The empty language $\varnothing$. Its formulas can still use $=$.
:::

A language may be infinite, for example a language with one constant symbol $c_r$ for each real number $r$. Chapter 7 uses such languages. In this chapter nothing depends on the size of the language.

## Terms

A term is a string built from variables and constant symbols by the function symbols. The official form puts each function symbol before its arguments, with no parentheses, as the Polish notation of @ex:plf-polish did for connectives.

::: definition def:fol-term (Term)
Let $\mathcal{L}$ be a language. A *construction sequence of terms* is a finite sequence of strings $\tau_1, \dots, \tau_m$ in which each $\tau_k$ is

1. a variable or a constant symbol of $\mathcal{L}$, or
2. $f \tau_{i_1} \tau_{i_2} \cdots \tau_{i_n}$ for an $n$-ary function symbol $f$ of $\mathcal{L}$ and indices $i_1, \dots, i_n < k$.

A **term** of $\mathcal{L}$ is the last string of some construction sequence of terms.
:::

::: lean def:fol-term
:::

As for formulas, each string in a construction sequence of terms is a term. Each term is a variable, a constant symbol, or $f t_1 \cdots t_n$ for an $n$-ary $f$ and shorter terms $t_1, \dots, t_n$. Conversely, these strings are terms. So the set of terms is the smallest set of strings that contains the variables and the constant symbols and is closed under the function symbols. A term with no variables is a *closed term*.

::: example ex:fol-term (A term of arithmetic)
In $\mathcal{L}_{\mathrm{ar}}$ the string $\cdot + x S 0 y$ is a term, because of the construction sequence
$$
x, \quad 0, \quad S0, \quad + x S 0, \quad y, \quad \cdot + x S 0 y .
$$
In the usual notation this term is $(x + S(0)) \cdot y$. The strings $S 0 0$, $+ x$ and $x y$ are not terms: each one has the wrong number of arguments for its first symbol, or more than one symbol and no function symbol at the start.
:::

The official form has no parentheses, but it is hard to read. When we write about terms, we use the usual notation: $f(t_1, \dots, t_n)$ for $f t_1 \cdots t_n$, and $t_1 + t_2$ and $t_1 \cdot t_2$ for a binary symbol that is not a letter, with parentheses where they are needed. This is a convention about how we write, as the dropping of the outer parentheses was in Chapter 1. The term itself is the string in Polish form.

## Unique readability of terms

A term must be read in one way only, or its value in a structure will not be defined. Chapter 1 proved this for formulas by counting parentheses (@thm:plf-unique-readability). Terms have no parentheses, so we count arities. Give each symbol a *weight*: a variable and a constant symbol have weight $1$, and an $n$-ary function symbol has weight $1 - n$. The weight of a string is the sum of the weights of its symbols.

::: lemma lem:fol-term-weight (Weights of terms)
Each term has weight $1$, and each nonempty proper initial segment of a term has weight at most $0$.
:::

::: proof
By induction on terms, as in @thm:plf-induction-formulas. A variable or a constant symbol has weight $1$, and it has no nonempty proper initial segment. Let $t = f t_1 \cdots t_n$, and suppose that the claim holds for $t_1, \dots, t_n$. Then $t$ has weight $(1 - n) + n \cdot 1 = 1$. A nonempty proper initial segment of $t$ is $f t_1 \cdots t_{i - 1} u$ for some $i$ with $1 \leq i \leq n$ and some initial segment $u$ of $t_i$, with $u \neq t_n$ when $i = n$. If $u$ is empty or a proper initial segment of $t_i$, then $u$ has weight at most $0$, and the segment has weight at most $(1 - n) + (i - 1) + 0 = i - n \leq 0$. If $u = t_i$, then $i < n$, and the segment has weight $(1 - n) + i \leq 0$.
:::

::: corollary cor:fol-term-no-prefix (No term starts another term)
No term is a proper initial segment of another term.
:::

::: proof
A term has weight $1$, and a nonempty proper initial segment of a term has weight at most $0$.
:::

::: theorem thm:fol-unique-readability (Unique readability of terms)
Each term $t$ is of exactly one of the forms: a variable, a constant symbol, or $f t_1 \cdots t_n$ for an $n$-ary function symbol $f$ and terms $t_1, \dots, t_n$. In the last case $f$, and the terms $t_1, \dots, t_n$, are determined by $t$.
:::

::: proof
The first symbol of $t$ decides the form, and in the last case it is $f$. Suppose that $f t_1 \cdots t_n = f u_1 \cdots u_n$ with terms $t_i$ and $u_i$. Remove $f$: the strings $t_1 \cdots t_n$ and $u_1 \cdots u_n$ are equal. Then one of $t_1$ and $u_1$ is an initial segment of the other, so $t_1 = u_1$ by @cor:fol-term-no-prefix. Remove $t_1$ from both strings and repeat the argument for $t_2$ and $u_2$, and so on up to $t_n = u_n$.
:::

::: lean thm:fol-unique-readability
:::

So each term has one formation tree, as each propositional formula had by @cor:plf-unique-tree. The leaves are the variables and constant symbols, and each inner node is a function symbol with one child for each argument. @fig:fol-term-tree shows the tree of the term of @ex:fol-term.

::: figure fig:fol-term-tree {fig=f2-fol-term-tree width=0.85}
The formation tree of the term $\cdot + x S 0 y$, that is, $(x + S(0)) \cdot y$. Each inner node is a function symbol, with one child for each argument. Next to each symbol is its weight, and the table on the right lists the symbols of the string with their weights and the running sums. The weights of the whole string add up to $1$, and the weights of each proper initial segment add up to at most $0$.
:::

Unique readability gives definitions by recursion on terms, with the same proof as @thm:plf-recursion-formulas. For example, the set $\operatorname{var}(t)$ of the variables of a term $t$ is $\{x\}$ for a variable $x$, $\varnothing$ for a constant symbol, and $\operatorname{var}(t_1) \cup \dots \cup \operatorname{var}(t_n)$ for $f t_1 \cdots t_n$. The value of a term in a structure (@prop:fol-term-value) and the substitution of a term for a variable (@def:fol-term-substitution) are defined in the same way.

A program stores a term as its tree, not as its string. The package examples/F2/fol has a type `Term` with a variable name, or a function symbol with a list of argument terms. A constant symbol is a function symbol with no arguments there. The function `Vars` computes $\operatorname{var}(t)$ by the recursion above, and `String` prints the term in the usual notation.

::: check chk:fol-terms
1. In $\mathcal{L}_{\mathrm{ar}}$, write $S(x + S(S(0))) \cdot (y + 0)$ in Polish form, and give its weight.
2. Which of these strings are terms of $\mathcal{L}_{\mathrm{ar}}$: $+ + x y z$, $+ x + y$, $S S S 0$, $\cdot 0$?
3. A term has $k$ binary function symbols, no other function symbols, and no constant symbols. How many variables does it have, counted with repetition?
:::
