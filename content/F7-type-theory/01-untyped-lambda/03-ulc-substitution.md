---
title: Substitution
---

The rule β puts the argument of a function for its bound variable. This section defines that operation, substitution, for all terms. The difficulty is the one that F2 met for formulas: a free variable of the argument can fall under a $\lambda$ and be bound by it. Here the remedy is to rename the $\lambda$ first.

## Capture

Take the function $\lambda x.\lambda y.x y$, which applies its first argument to its second, and apply it to the variable $y$. The result should be the function that applies $y$ to its argument. A plain copy of $y$ for $x$ in the body $\lambda y.x y$ gives $\lambda y.y y$, which applies its argument to itself. The $y$ that was free in the argument is now bound by $\lambda y$: it has been captured. The bound $y$ of the body is a local name, and we may rename it first: $\lambda y.x y = \lambda y'.x y'$, and the copy into this term gives $\lambda y'.y y'$, the right answer. @fig:ulc-capture shows the three trees. F2 met the same problem for a formula $\exists y\,(x < y)$ (@fig:fol-capture), and its rules use $\varphi[t/x]$ only when $t$ is [[substitutable-term|substitutable]] for $x$ in $\varphi$ (@def:fol-substitutable). A calculus of functions cannot refuse a step of β, so it renames instead.

::: figure fig:ulc-capture {fig=f7-ulc-capture width=0.9}
Capture in the step $(\lambda x.\lambda y.x y)\,y \to {?}$. Left: the body $\lambda y.x y$, in which $y$ is to be put for $x$. Middle: a plain copy gives $\lambda y.y y$, and the new $y$ is bound by $\lambda y$. Right: renaming $\lambda y$ to $\lambda y'$ first gives $\lambda y'.y y'$, in which $y$ stays free.
:::

## The definition

::: definition def:ulc-substitution (Capture-avoiding substitution)
Let $x$ be a variable and $N$ a term. For each term $M$ the term $M[x := N]$ is defined by recursion on the size of $M$:

1. $x[x := N] = N$, and $y[x := N] = y$ for each variable $y \neq x$;
2. $(P Q)[x := N] = P[x := N]\; Q[x := N]$;
3. $(\lambda y.P)[x := N] = \lambda y.P$ if $y = x$ or $x \notin \operatorname{FV}(P)$;
4. $(\lambda y.P)[x := N] = \lambda y.(P[x := N])$ if $y \neq x$, $x \in \operatorname{FV}(P)$ and $y \notin \operatorname{FV}(N)$;
5. $(\lambda y.P)[x := N] = \lambda z.(P[y := z][x := N])$ if $y \neq x$, $x \in \operatorname{FV}(P)$ and $y \in \operatorname{FV}(N)$, where $z$ is the first of $y', y'', y''', \dots$ that is not $x$ and is not in $\operatorname{FV}(P) \cup \operatorname{FV}(N)$.

This operation is **capture-avoiding substitution**.
:::

The definition follows Curry and Feys [@curry1958]. Clause 3 stops at a $\lambda$ that binds $x$, so only the free occurrences of $x$ are replaced, as in clause 3 of @def:fol-term-substitution. Clause 5 is the renaming. In clause 5 the term $P[y := z]$ has the same size as $P$, since a variable replaces a variable, so the recursion is on terms of smaller size and it ends. The new name $z$ is not free in $N$, so no free variable of $N$ is captured, and it is not free in $P$, so no free variable of $P$ is captured either. A different choice of $z$ gives an α-equivalent result, and, with the convention of @sec:ulc-terms, the bound variables of $M$ can be chosen outside $\operatorname{FV}(N) \cup \{ x \}$, so that only clauses 1 to 4 are needed.

The function `SubstNamed` of the package is this definition, clause by clause, and it logs each renaming of clause 5.

```go file=examples/F7/ulc/subst.go region=named
// SubstNamed is the substitution M[x := N] on named terms, after Curry. When
// M is λy.P and the λy would capture a free y of N, it first renames y to z,
// the first name of y with one, two, three, ... primes that is not x and is
// free in neither P nor N. The renamings are written to the log, when the log
// is not nil.
func SubstNamed(m *Named, x string, n *Named, log *[]string) *Named {
    switch m.Kind {
    case Var:
        if m.Name == x {
            return n
        }
        return m
    case App:
        return NApp(SubstNamed(m.Fun, x, n, log), SubstNamed(m.Arg, x, n, log))
    }
    y := m.Name
    if y == x || !contains(FreeNames(m), x) {
        return m // x is not free in m, so nothing changes
    }
    if !contains(FreeNames(n), y) {
        return NLam(y, SubstNamed(m.Body, x, n, log))
    }
    z := y + "'"
    for contains(FreeNames(m.Body), z) || contains(FreeNames(n), z) || z == x {
        z += "'"
    }
    if log != nil {
        *log = append(*log, fmt.Sprintf("rename λ%s to λ%s", y, z))
    }
    body := SubstNamed(m.Body, y, NVar(z), log)
    return NLam(z, SubstNamed(body, x, n, log))
}

```

`ExampleSubstNamed` prints five substitutions, each with the list of its renamings, which is empty when clause 5 is not used. On the step of @fig:ulc-capture it renames once, and on a term with two binders that both capture it renames twice:

```text
(λy.xy)[x := y] = λy'.yy' [rename λy to λy']
(λy.λy'.xyy')[x := yy'] = λy''.λy'''.yy'y''y''' [rename λy to λy'' rename λy' to λy''']
(λy.yx)[x := z] = λy.yz []
(λx.yx)[x := z] = λx.yx []
(λz.xz)[x := y] = λz.yz []
```

In the second line the first new name $y'$ is free in $N = y y'$, so clause 5 takes $y''$ for $\lambda y$. For the inner $\lambda y'$ the candidates are $y''$, $y'''$, and so on; $y''$ is now free in the body, so clause 5 takes $y'''$. The last three lines need no renaming. In the third and fifth lines the bound variable is not free in $N$, and in the fourth line $x$ is bound, so clause 3 leaves the term as it is.

## The substitution lemma

Two substitutions done one after the other can be exchanged, if the second is pushed into the first. The lemma is about syntax only, unlike the substitution lemma of F2, which is about the values of formulas. The proofs of confluence below rest on it.

::: theorem thm:ulc-substitution-lemma (Substitution lemma)
Let $x \neq y$ be variables with $x \notin \operatorname{FV}(L)$. Then for all terms $M$ and $N$,
$$ M[x := N][y := L] = M[y := L][x := N[y := L]]. $$ {#eq:ulc-substitution-lemma}
:::

::: proof
Two facts come first, each by induction on the size of $M$. If $x \notin \operatorname{FV}(M)$, then $M[x := N] = M$. And if $M =_\alpha M'$, then $M[x := N] =_\alpha M'[x := N]$, so substitution is well defined on terms up to α (@exr:ulc-substitution-alpha).

By the second fact, both sides change only up to α when $M$ is replaced by an α-equivalent term, so by the convention of @sec:ulc-terms we may take the bound variables of $M$ different from $x$ and $y$ and not free in $N$ or $L$. For such a bound variable $z$, for $u$ equal to $x$ or $y$, and for each term $Q$ in which $z$ is not free,
$$ (\lambda z.P)[u := Q] = \lambda z.(P[u := Q]), $$ {#eq:ulc-under-lambda}
by clause 4 of @def:ulc-substitution if $u \in \operatorname{FV}(P)$, and by clause 3 and the first fact if $u \notin \operatorname{FV}(P)$. So clause 5 is not needed at a $\lambda$ of $M$.

Now induct on the size of $M$.

If $M = x$, both sides are $N[y := L]$. If $M = y$, the left side is $y[y := L] = L$, since $y \neq x$, and the right side is $L[x := N[y := L]] = L$, by the first fact, since $x \notin \operatorname{FV}(L)$. If $M$ is another variable $z$, both sides are $z$. If $M = P Q$, both sides split by clause 2, and the induction hypothesis for $P$ and for $Q$ gives the result. If $M = \lambda z.P$, then $z$ is not free in $N$, $L$ or $N[y := L]$, so @eq:ulc-under-lambda takes both substitutions on each side inside the $\lambda$:
$$ (\lambda z.P)[x := N][y := L] = \lambda z.P[x := N][y := L] = \lambda z.P[y := L][x := N[y := L]], $$
by the induction hypothesis for $P$ and clause 3 of @def:ulc-alpha, and the right side is $(\lambda z.P)[y := L][x := N[y := L]]$.
:::

The condition $x \notin \operatorname{FV}(L)$ cannot be dropped (@exr:ulc-substitution-lemma-fails). The test `TestSubstitutionLemma` of the package checks @eq:ulc-substitution-lemma on all terms $M$ up to size $5$ with free variables among $x$, $y$ and $z$, for three choices of $N$ and two of $L$.

::: check chk:ulc-substitution
1. Compute $(\lambda z.x z)[x := z w]$.
2. Compute $(x(\lambda x.x))[x := y]$.
3. Which clause of @def:ulc-substitution applies to $(\lambda y.y)[x := y]$, and what is the result?
:::
