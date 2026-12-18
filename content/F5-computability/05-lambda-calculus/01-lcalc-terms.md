---
title: "Terms"
---

In mathematics a function is often given by a rule: "the function $x \mapsto x^2 + 1$". The λ-calculus writes this rule as $\lambda x.\, x^2 + 1$, and makes the rules themselves the objects of the theory. There are no numbers and no sets in the pure calculus, only variables, rules and the application of a rule to an argument.

::: definition def:lcalc-term (λ-term)
Fix an infinite set of variables $x, y, z, x', \dots$. The **λ-terms** are given by three rules:

1. each variable $x$ is a λ-term;
2. if $M$ and $N$ are λ-terms, then the application $(M N)$ is a λ-term;
3. if $x$ is a variable and $M$ is a λ-term, then the abstraction $(\lambda x.\, M)$ is a λ-term.

There are no other λ-terms. In this chapter "term" means λ-term.
:::

The application $M N$ means "the function $M$ applied to $N$", and the abstraction $\lambda x.\, M$ means "the function that sends $x$ to $M$". Brackets are dropped by three conventions. Application groups to the left, so $M N P$ is $((M N) P)$. The body of a $\lambda$ goes as far right as it can, so $\lambda x.\, M N$ is $\lambda x.\, (M N)$. And $\lambda x y.\, M$ is $\lambda x.\, \lambda y.\, M$. A function of two arguments is a function that returns a function, so $(\lambda x y.\, x) a b$ is $((\lambda x.\, (\lambda y.\, x)) a) b$.

A term is a tree, as @fig:lcalc-tree draws: a variable is a leaf, an application a node with two children, and an abstraction a node with one child, its body. Functions on terms are defined by recursion on this tree, and facts about terms are proved by induction on it.

## Free and bound variables

An occurrence of $x$ in a term is bound when it lies in the body of a $\lambda x$ above it in the tree, and it is free otherwise. It is bound by the nearest such $\lambda x$. This is the [[bound-variable|bound variable]] of F1, with $\lambda$ as the binder in place of $\forall$. A variable $x$ is a **free variable of a λ-term** $M$ when $x$ has a free occurrence in $M$. The set $\operatorname{FV}(M)$ of these variables is given by
$$ \operatorname{FV}(x) = \{ x \}, \qquad \operatorname{FV}(M N) = \operatorname{FV}(M) \cup \operatorname{FV}(N), \qquad \operatorname{FV}(\lambda x.\, M) = \operatorname{FV}(M) \setminus \{ x \}. $$ {#eq:lcalc-fv}
A term with no free variables is closed. In $x (\lambda x.\, x y)$ the first $x$ is free, the second is bound, and $\operatorname{FV} = \{ x, y \}$.

The name of a bound variable does not matter: $\lambda x.\, x$ and $\lambda y.\, y$ are the same rule. Two terms that differ only in the names of their bound variables are said to be equal up to **α-equivalence**, written $M =_\alpha N$. Precisely, $\lambda x.\, M =_\alpha \lambda y.\, M[y/x]$ when $y$ does not occur in $M$, and $=_\alpha$ is the least equivalence relation that contains these renamings and is preserved by the two term-building rules. From here on we treat α-equivalent terms as equal, and write $M = N$ for $M =_\alpha N$. The renaming must not catch a free variable: $\lambda x.\, y$ and $\lambda y.\, y$ are not α-equivalent.

::: figure fig:lcalc-tree {fig=f5-lcalc-tree width=1.0}
The tree of $c_2 = \lambda f x.\, f (f x)$, left, and of $(\lambda x.\, x x)(\lambda y.\, y)$, right. A node $@$ is an application, with the function on the left and the argument on the right. A dashed arc joins each bound occurrence to its $\lambda$, and the number under the leaf is its de Bruijn index: the number of $\lambda$ nodes between the leaf and its binder.
:::

The numbers in @fig:lcalc-tree give a way to drop names altogether. Replace each bound occurrence by its *de Bruijn index*, the number of $\lambda$ nodes passed on the way up to its binder. Then $\lambda x.\, \lambda y.\, x$ becomes $\lambda\, \lambda\, 1$, and so does $\lambda y.\, \lambda z.\, y$. Two terms are α-equivalent exactly when they have the same tree of indices. The package stores terms this way, so it tests α-equivalence by comparing trees.

::: algorithm alg:lcalc-parse (Read a term)
Input: a string such as `\x y. x (y z)`, with `\` for $\lambda$, and a table of named terms. Output: the tree of the term, with de Bruijn indices for the bound variables.

1. split the string into names, `\`, `.`, and brackets
2. read a term as a list of atoms, joined by application from the left; an atom is a name, a bracketed term, or `\x1 ... xk.` followed by a term, which extends to the end of the enclosing bracket
3. keep the list of the names bound by the $\lambda$s around the current position, innermost first; inside `\x.` put $x$ in front
4. replace a name by its position in that list if it is there, by the term of the table if it is a named term such as `succ`, and by a free variable otherwise
:::

`Parse` in `parse.go` follows these steps, and `String` prints a tree back with names, renaming a bound variable with a prime when the name is taken, as in $\lambda y'.\, y$ below.

## Substitution

The result of applying $\lambda x.\, M$ to $N$ is $M$ with $N$ in place of $x$. This is the [[term-substitution|substitution]] of F2 (@def:fol-term-substitution), with the same danger. Put $y$ for $x$ in $\lambda y.\, x$: the naive answer $\lambda y.\, y$ is the identity, but $\lambda y.\, x$ was a constant function. The free $y$ has been captured, as in @fig:fol-capture of F2. The cure is to rename the bound variable first.

The substitution $M[N/x]$ of $N$ for the free occurrences of $x$ in $M$ is defined by recursion on $M$:
$$ x[N/x] = N, \quad y[N/x] = y, \quad (P Q)[N/x] = P[N/x]\, Q[N/x], \quad (\lambda y.\, P)[N/x] = \lambda y.\, P[N/x], $$ {#eq:lcalc-subst}
where $y \ne x$, and in the last case $y$ is chosen, by renaming, outside $\operatorname{FV}(N) \cup \{ x \}$. So $(\lambda y.\, x)[y/x] = \lambda y'.\, y$. With de Bruijn indices no renaming is needed: `inst` in `term.go` raises the indices of $N$ by the number of $\lambda$s it passes.

::: proposition prop:lcalc-substitution (Substitution lemma)
Let $x \ne y$ and $x \notin \operatorname{FV}(P)$. Then
$$ M[N/x][P/y] = M[P/y]\, [\, N[P/y]/x \,]. $$
:::

::: proof
By induction on $M$. If $M = x$, both sides are $N[P/y]$. If $M = y$, the left side is $P$, and the right side is $P[N[P/y]/x] = P$, since $x \notin \operatorname{FV}(P)$. Neither side changes any other variable. For an application, both sides split into the two parts and the claim follows from the induction hypothesis. For $M = \lambda z.\, Q$, rename $z$ so that it is not $x$ or $y$ and is not free in $N$ or $P$. Then both substitutions pass under $\lambda z$, and the claim follows for $Q$.
:::

The lemma says that two substitutions commute in the way that two function applications do. It is the step on which the proof of the Church-Rosser theorem turns.

::: check chk:lcalc-terms
1. Put in all brackets in $\lambda x.\, x y \lambda z.\, z x$, and give its free variables.
2. Which of $\lambda x y.\, x y$, $\lambda y x.\, y x$ and $\lambda x y.\, y x$ are α-equivalent?
3. Compute $(\lambda x.\, y x)[x z/y]$.
:::
