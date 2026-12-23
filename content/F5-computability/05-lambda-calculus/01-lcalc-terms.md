---
title: "Terms"
---

The λ-calculus writes the rule $x \mapsto x^2 + 1$ as $\lambda x.\, x^2 + 1$, and makes such rules the objects of the theory.

::: definition def:lcalc-term (λ-term)
Fix an infinite set of variables $x, y, z, x', \dots$. The **λ-terms** are given by three rules:

1. each variable $x$ is a λ-term;
2. if $M$ and $N$ are λ-terms, then the application $(M N)$ is a λ-term;
3. if $x$ is a variable and $M$ is a λ-term, then the abstraction $(\lambda x.\, M)$ is a λ-term.

There are no other λ-terms. In this chapter "term" means λ-term.
:::

::: lean def:lcalc-term
:::

The application $M N$ is $M$ applied to $N$, and $\lambda x.\, M$ is the function that sends $x$ to $M$. Application groups to the left, so $M N P$ is $((M N) P)$, the body of a $\lambda$ goes as far right as it can, and $\lambda x y.\, M$ is $\lambda x.\, \lambda y.\, M$.

A term is a tree, as @fig:lcalc-tree draws, and we define functions on terms by recursion on this tree.

## Free and bound variables

An occurrence of $x$ is bound by the nearest $\lambda x$ above it in the tree, and free if there is none. This is the [[bound-variable|bound variable]] of F1, with $\lambda$ as the binder in place of $\forall$. A variable $x$ is a **free variable of a λ-term** $M$ when $x$ has a free occurrence in $M$. The set $\operatorname{FV}(M)$ of these variables satisfies
$$ \operatorname{FV}(x) = \{ x \}, \qquad \operatorname{FV}(M N) = \operatorname{FV}(M) \cup \operatorname{FV}(N), \qquad \operatorname{FV}(\lambda x.\, M) = \operatorname{FV}(M) \setminus \{ x \}. $$ {#eq:lcalc-fv}
A term with no free variables is closed. In $x (\lambda x.\, x y)$ the first $x$ is free and the second is bound.

Two terms that differ only in the names of their bound variables are said to be equal up to **α-equivalence**, written $M =_\alpha N$. Precisely, $=_\alpha$ is the least equivalence relation that contains $\lambda x.\, M =_\alpha \lambda y.\, M[y/x]$, for $y$ not in $M$, and is preserved by the term-building rules. From here on we treat α-equivalent terms as equal.

::: figure fig:lcalc-tree {fig=f5-lcalc-tree width=1.0}
The tree of $c_2 = \lambda f x.\, f (f x)$, left, and of $(\lambda x.\, x x)(\lambda y.\, y)$, right. A node $@$ is an application, with the function on the left and the argument on the right. A dashed arc joins each bound occurrence to its $\lambda$, and the number under a leaf is its de Bruijn index.
:::

The numbers in @fig:lcalc-tree drop names altogether. Replace each bound occurrence by its *de Bruijn index*, the number of $\lambda$ nodes passed on the way up to its binder. Then $\lambda x y.\, x$ and $\lambda y z.\, y$ both become $\lambda\, \lambda\, 1$: two terms are α-equivalent exactly when they have the same tree of indices.

::: algorithm alg:lcalc-parse (Read a term)
Input: a string such as `\x y. x (y z)`, with `\` for $\lambda$, and a table of named terms. Output: the tree of the term, with de Bruijn indices for the bound variables.

1. read a term as a list of atoms, applied from the left. An atom is a name, a bracketed term, or `\x1 ... xk.` followed by a term that extends to the end of the enclosing bracket
2. keep the list of the names bound around the current position, innermost first
3. replace a name by its position in that list, else by the term of the table, else by a free variable
:::

`Parse` follows these steps, and `String` prints a tree back with names.

## Substitution

Applying $\lambda x.\, M$ to $N$ gives $M$ with $N$ in place of $x$. This is the [[term-substitution|substitution]] of F2 (@def:fol-term-substitution), with the same danger. Put $y$ for $x$ in the constant function $\lambda y.\, x$: the naive answer $\lambda y.\, y$ is the identity. The free $y$ has been captured, as in @fig:fol-capture of F2, and the cure is to rename the bound variable first.

The substitution $M[N/x]$ of $N$ for the free occurrences of $x$ in $M$ is defined by recursion on $M$:
$$ x[N/x] = N, \quad y[N/x] = y, \quad (P Q)[N/x] = P[N/x]\, Q[N/x], \quad (\lambda y.\, P)[N/x] = \lambda y.\, P[N/x], $$ {#eq:lcalc-subst}
where $y \ne x$, and in the last case $y$ is chosen, by renaming, outside $\operatorname{FV}(N) \cup \{ x \}$. So $(\lambda y.\, x)[y/x] = \lambda y'.\, y$. With de Bruijn indices no renaming is needed.

::: proposition prop:lcalc-substitution (Substitution lemma) {lean="none: the proof is long and is left to a later pass"}
Let $x \ne y$ and $x \notin \operatorname{FV}(P)$. Then
$$ M[N/x][P/y] = M[P/y]\, [\, N[P/y]/x \,]. $$
:::

::: proof
By induction on $M$. If $M = x$, both sides are $N[P/y]$. If $M = y$, both sides are $P$, since $x \notin \operatorname{FV}(P)$. Other variables stay. Applications follow from the induction hypothesis, and so does $M = \lambda z.\, Q$, after renaming $z$ away from $x$, $y$, $N$ and $P$.
:::

::: check chk:lcalc-terms
1. Put in all brackets in $\lambda x.\, x y \lambda z.\, z x$, and give its free variables.
2. Which of $\lambda x y.\, x y$, $\lambda y x.\, y x$ and $\lambda x y.\, y x$ are α-equivalent?
3. Compute $(\lambda x.\, y x)[x z/y]$.
:::
