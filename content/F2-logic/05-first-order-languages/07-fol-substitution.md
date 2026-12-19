---
title: Substitution
---

From "each $x$ has the property $\varphi$" we may infer that the object named by a term $t$ has it. To state this rule, we must put $t$ in place of $x$ in $\varphi$. Chapter 1 substituted formulas for propositional variables, and nothing went wrong (@def:plf-substitution). Here something can go wrong: a variable of $t$ can fall into the scope of a quantifier and change its meaning. This section defines substitution, finds the condition that keeps the meaning, and proves the substitution lemma that the rules of Chapter 6 rest on.

## Substitution of a term

::: definition def:fol-term-substitution (Substitution of a term)
Let $t$ be a term and $x$ a variable. For a term $u$, the term $u[t/x]$ is $u$ with each occurrence of $x$ replaced by $t$. For a formula $\varphi$, the formula $\varphi[t/x]$ is defined by recursion on $\varphi$:

1. for an atomic formula, replace $x$ by $t$ in each of its terms, so that $R(u_1, \dots, u_n)[t/x] = R(u_1[t/x], \dots, u_n[t/x])$ and $(u_1 = u_2)[t/x] = (u_1[t/x] = u_2[t/x])$, and $\bot[t/x] = \bot$;
2. $(\neg \psi)[t/x] = \neg \psi[t/x]$ and $(\psi \circ \chi)[t/x] = (\psi[t/x] \circ \chi[t/x])$;
3. $(\forall y \, \psi)[t/x] = \forall y \, \psi$ when $y = x$, and $(\forall y \, \psi)[t/x] = \forall y \, \psi[t/x]$ when $y \neq x$; the same for $\exists$.

This operation is the **substitution** of $t$ for $x$.
:::

So $\varphi[t/x]$ replaces exactly the free occurrences of $x$: clause 3 stops at a quantifier on $x$. If $x \notin \operatorname{FV}(\varphi)$, then $\varphi[t/x] = \varphi$, by induction on $\varphi$. When we write $\varphi(x)$ for a formula, we write $\varphi(t)$ for $\varphi[t/x]$, as in F1, where a predicate $P(x)$ gave the statement $P(a)$.

For example, let $\varphi$ be $\exists y \, (x < y)$, which says in an order that $x$ is not the greatest element. Then $\varphi[S(z)/x]$ is $\exists y \, (S(z) < y)$, and it says that $S(z)$ is not the greatest element, as we expect. But $\varphi[y/x]$ is $\exists y \, (y < y)$, and this says something else: that some element is below itself. The new $y$ was *captured* by the quantifier $\exists y$. @fig:fol-capture shows the two cases.

::: figure fig:fol-capture {fig=f2-fol-capture width=0.95}
Capture. Left: in $\exists y \, (x < y)$ the free $x$ is replaced by the term $y$, and the new $y$ falls under the quantifier $\exists y$, which binds it; the result $\exists y \, (y < y)$ is false in each strict order. Right: first rename the bound $y$ to a new variable $z$, then replace; the result $\exists z \, (y < z)$ says that $y$ is not the greatest element, as intended.
:::

## Substitutable terms

::: definition def:fol-substitutable (Substitutable term)
A term $t$ is **substitutable** for $x$ in $\varphi$ when this holds, by recursion on $\varphi$:

1. $\varphi$ is atomic; or
2. $\varphi$ is $\neg \psi$ or $(\psi \circ \chi)$, and $t$ is substitutable for $x$ in $\psi$ and in $\chi$; or
3. $\varphi$ is $\forall y \, \psi$ or $\exists y \, \psi$, and either $x \notin \operatorname{FV}(\varphi)$, or $y \notin \operatorname{var}(t)$ and $t$ is substitutable for $x$ in $\psi$.
:::

In words, $t$ is substitutable for $x$ in $\varphi$ when no free occurrence of $x$ in $\varphi$ lies in the scope of a quantifier $\forall y$ or $\exists y$ with $y$ a variable of $t$. Two cases are always safe. A closed term is substitutable for each variable in each formula, and so is a variable that does not occur in $\varphi$. The term $y$ is not substitutable for $x$ in $\exists y \, (x < y)$, by clause 3.

We need a lemma about terms first. The value of $u[t/x]$ is the value of $u$ with $x$ given the value of $t$.

::: lemma lem:fol-term-substitution (Substitution in terms)
For each structure $\mathfrak{A}$, assignment $s$, and terms $u$ and $t$:
$$
(u[t/x])^{\mathfrak{A}}[s] = u^{\mathfrak{A}}[s(x \mid t^{\mathfrak{A}}[s])] .
$$
:::

::: proof
Let $b = t^{\mathfrak{A}}[s]$, and use induction on $u$. If $u = x$, both sides are $b$. If $u$ is another variable $y$, both sides are $s(y)$. If $u$ is a constant symbol $c$, both sides are $c^{\mathfrak{A}}$. If $u = f(u_1, \dots, u_n)$, then $u[t/x] = f(u_1[t/x], \dots, u_n[t/x])$, and the claim follows from the induction hypothesis for each $u_i$ and clause 3 of @prop:fol-term-value.
:::

::: lean lem:fol-term-substitution
:::

::: theorem thm:fol-substitution (Substitution lemma)
Let $t$ be substitutable for $x$ in $\varphi$. For each structure $\mathfrak{A}$ and each assignment $s$,
$$
\mathfrak{A} \models \varphi[t/x][s] \quad \text{if and only if} \quad \mathfrak{A} \models \varphi[s(x \mid t^{\mathfrak{A}}[s])] .
$$
:::

::: proof
By induction on $\varphi$, for all assignments $s$ at once. Write $b_s = t^{\mathfrak{A}}[s]$.

If $\varphi$ is atomic, say $R(u_1, \dots, u_n)$, then $\varphi[t/x] = R(u_1[t/x], \dots, u_n[t/x])$. By @lem:fol-term-substitution the value of $u_i[t/x]$ under $s$ is the value of $u_i$ under $s(x \mid b_s)$, for each $i$. So both sides say that the same tuple is in $R^{\mathfrak{A}}$. The formulas $u_1 = u_2$ and $\bot$ are similar. For $\neg \psi$ and $(\psi \circ \chi)$, the term $t$ is substitutable for $x$ in $\psi$ and $\chi$, and the claim follows from the induction hypothesis.

Let $\varphi = \forall y \, \psi$. There are two cases.

Case 1: $x \notin \operatorname{FV}(\varphi)$. Then $\varphi[t/x] = \varphi$. The assignments $s$ and $s(x \mid b_s)$ agree on $\operatorname{FV}(\varphi)$, so both sides hold or fail together by @thm:fol-coincidence.

Case 2: $x \in \operatorname{FV}(\varphi)$. Then $y \neq x$, and since $t$ is substitutable, $y \notin \operatorname{var}(t)$ and $t$ is substitutable for $x$ in $\psi$. Now $\varphi[t/x] = \forall y \, \psi[t/x]$, and for each $a \in A$:

- since $y \notin \operatorname{var}(t)$, the assignments $s(y \mid a)$ and $s$ agree on $\operatorname{var}(t)$, so $b_{s(y \mid a)} = b_s$ by the coincidence lemma for terms;
- since $x \neq y$, $s(y \mid a)(x \mid b_s) = s(x \mid b_s)(y \mid a)$.

So $\mathfrak{A} \models \varphi[t/x][s]$ holds when, for each $a$, $\mathfrak{A} \models \psi[t/x][s(y \mid a)]$. By the induction hypothesis this means $\mathfrak{A} \models \psi[s(y \mid a)(x \mid b_{s(y \mid a)})]$, and by the two facts it means $\mathfrak{A} \models \psi[s(x \mid b_s)(y \mid a)]$, for each $a$. That is $\mathfrak{A} \models \forall y \, \psi[s(x \mid b_s)]$. The case $\exists y \, \psi$ is the same with "for some $a$".
:::

::: lean thm:fol-substitution
:::

The proof uses the hypothesis at one place: $b_{s(y \mid a)} = b_s$ needs $y \notin \operatorname{var}(t)$. In the example of capture, $t = y$, and the value of $t$ changes with $a$, which is exactly the failure.

::: corollary cor:fol-instance (Instances)
If $t$ is substitutable for $x$ in $\varphi$, then $\forall x \, \varphi \to \varphi[t/x]$ and $\varphi[t/x] \to \exists x \, \varphi$ are valid.
:::

::: proof
Let $\mathfrak{A} \models \forall x \, \varphi[s]$. Then $\mathfrak{A} \models \varphi[s(x \mid a)]$ for each $a$, in particular for $a = t^{\mathfrak{A}}[s]$. By @thm:fol-substitution this is $\mathfrak{A} \models \varphi[t/x][s]$. For the second formula, if $\mathfrak{A} \models \varphi[t/x][s]$, then $\mathfrak{A} \models \varphi[s(x \mid t^{\mathfrak{A}}[s])]$, so $t^{\mathfrak{A}}[s]$ is a witness for $\exists x \, \varphi$.
:::

So $\forall x \, R(x) \to R(c)$ is valid. Without the hypothesis the corollary fails: $\forall x \, \exists y \, (x < y) \to \exists y \, (y < y)$, the case $t = y$ for $\varphi = \exists y \, (x < y)$, has a true premise and a false conclusion in $(\mathbb{N}, <)$.

## Renaming bound variables

The meaning of a formula does not depend on the names of its bound variables. To substitute $t$ for $x$ when $t$ is not substitutable, we first rename.

::: proposition prop:fol-renaming (Renaming a bound variable)
Let $y$ be a variable that does not occur in $\varphi$. Then $\forall x \, \varphi$ is logically equivalent to $\forall y \, \varphi[y/x]$, and $\exists x \, \varphi$ is logically equivalent to $\exists y \, \varphi[y/x]$.
:::

::: proof
The variable $y$ does not occur in $\varphi$, so no quantifier of $\varphi$ binds $y$, and $y$ is substitutable for $x$ in $\varphi$. For each $a$, the substitution lemma gives $\mathfrak{A} \models \varphi[y/x][s(y \mid a)]$ if and only if $\mathfrak{A} \models \varphi[s(y \mid a)(x \mid a)]$. The assignments $s(y \mid a)(x \mid a)$ and $s(x \mid a)$ agree on $\operatorname{FV}(\varphi)$, since $y \notin \operatorname{FV}(\varphi)$. So, by @thm:fol-coincidence, $\mathfrak{A} \models \varphi[y/x][s(y \mid a)]$ holds exactly when $\mathfrak{A} \models \varphi[s(x \mid a)]$. Take "for each $a$" or "for some $a$" on both sides.
:::

Renaming works inside a formula too, because logical equivalence is kept when one part of a formula is replaced by an equivalent part.

::: lemma lem:fol-replacement (Replacement)
Let $\psi$ and $\psi'$ be logically equivalent, and let $\varphi'$ be the result of replacing one occurrence of the subformula $\psi$ in $\varphi$ with $\psi'$. Then $\varphi$ and $\varphi'$ are logically equivalent.
:::

::: proof
By induction on $\varphi$, as in @prop:plf-replacement. If the occurrence is $\varphi$ itself, the claim is the hypothesis. Otherwise the occurrence lies in a part of $\varphi$, and the induction hypothesis says that the part and its replacement are satisfied by the same structures and assignments. Then so are $\varphi$ and $\varphi'$, by the clause of @def:fol-satisfaction for the outer connective or quantifier. For a quantifier the hypothesis is used under each assignment $s(x \mid a)$, and this is why logical equivalence is defined with all assignments and not only for sentences.
:::

With @prop:fol-renaming and @lem:fol-replacement, each formula is logically equivalent to one in which no variable is both free and bound, and each quantifier binds a different variable. And for a given term $t$, we can rename each bound variable of $\varphi$ that occurs in $t$ to a new variable. In the result, $t$ is substitutable for each variable.

## Substitution by program

The program substitutes and renames in one pass. At a quantifier $\forall y$ or $\exists y$ whose scope has a free $x$, it checks whether $y$ is a variable of $t$; if so, it renames $y$ to a new variable $z$ before it goes on.

::: algorithm alg:fol-substitute (Substitution with renaming)
Input: a formula $\varphi$, a variable $x$, a term $t$. Output: the formula $\varphi[t/x]$, computed after the renaming of each bound variable that would capture a variable of $t$.

1. if $\varphi$ is atomic, replace $x$ by $t$ in its terms
2. if $\varphi$ is $\neg \psi$ or $(\psi \circ \chi)$, substitute in $\psi$ and $\chi$
3. if $\varphi$ is $Q y \, \psi$ for a quantifier $Q$, and $y = x$ or $x \notin \operatorname{FV}(\psi)$, return $\varphi$
4. if $y \in \operatorname{var}(t)$, choose a variable $z$ that is not in $\operatorname{var}(t)$, not in $\psi$, and not $x$; set $\psi \gets \psi[z/y]$ and $y \gets z$
5. return $Q y \, \psi'$, where $\psi'$ is the result of the algorithm on $\psi$, $x$ and $t$
:::

```go file=examples/F2/fol/subst.go region=subst
switch {
case f.Kind == Atom || f.Kind == Eq || f.Kind == Bot:
    return SubstNaive(f, x, t)
case f.Kind == Not:
    return Neg(Subst(f.A, x, t))
case f.Kind.IsBinary():
    return Binary(f.Kind, Subst(f.A, x, t), Subst(f.B, x, t))
}
y, body := f.Var, f.A // f is ∀y body or ∃y body
if y == x || !body.IsFree(x) {
    return f // no free occurrence of x: nothing to replace
}
if slices.Contains(t.Vars(), y) { // y would capture a variable of t
    z := Fresh(append(append(t.Vars(), body.Vars()...), x))
    body = Subst(body, y, V(z)) // rename the bound variable y to z
    y = z
}
return &Formula{Kind: f.Kind, Var: y, A: Subst(body, x, t)}
```

In step 4, $z$ does not occur in $\psi$, so $\psi[z/y]$ is a renaming as in @prop:fol-renaming. And $z$ is not a variable of $t$, so the new quantifier cannot capture $t$. On $\exists y \, (x < y)$ with $t = y$, the function `Subst` returns $\exists z \, (y < z)$, and the naive function `SubstNaive`, which never renames, returns $\exists y \, (y < y)$.

::: check chk:fol-substitution
1. Compute $(\forall x \, R(x, y) \wedge \exists y \, R(y, x))[f(x)/y]$ by the definition. Is $f(x)$ substitutable for $y$ in this formula?
2. Is $f(z)$ substitutable for $x$ in $\forall y \, (R(x, y) \to \exists z \, R(z, x))$?
3. Find a formula $\varphi$ and a term $t$ such that $\exists x \, \varphi \to \varphi[t/x]$ is not valid, even though $t$ is substitutable for $x$ in $\varphi$.
:::
