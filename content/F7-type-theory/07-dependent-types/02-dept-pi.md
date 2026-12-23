---
title: "Π-types"
---

With dependent types a type can contain variables, so besides $\Gamma \vdash t : A$ (@def:stlc-typing) a judgement $\Gamma \vdash A : \mathrm{Type}$ says that $A$ is a type in the context $\Gamma$. A context $x_1 : A_1, \dots, x_n : A_n$ declares each variable once, and each $A_i$ is a type in the context before it, so $A_i$ can contain $x_1, \dots, x_{i-1}$.

::: definition def:dept-pi (Π-type)
Let $\Gamma \vdash A : \mathrm{Type}$, and let $B$ be a type in the context $\Gamma, x : A$. The **Π-type** $\Pi x{:}A.B$ is the type of the functions that send each $a : A$ to a term of $B[x := a]$. Its rules of formation, introduction and elimination are
$$ \begin{gathered} \dfrac{\Gamma \vdash A : \mathrm{Type} \quad \Gamma, x : A \vdash B : \mathrm{Type}}{\Gamma \vdash \Pi x{:}A.B : \mathrm{Type}}\ \Pi\mathrm{F} \qquad \dfrac{\Gamma, x : A \vdash b : B}{\Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \Pi\mathrm{I} \\[8pt] \dfrac{\Gamma \vdash f : \Pi x{:}A.B \quad \Gamma \vdash a : A}{\Gamma \vdash f\,a : B[x := a]}\ \Pi\mathrm{E} \end{gathered} $$
and its rule of computation is the β-rule $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$. The variable $x$ is bound in $B$ and in $b$.
:::

::: lean def:dept-pi
:::

@fig:dept-pi puts the four rules side by side. In $\Pi\mathrm{E}$ the type of $f\,a$ depends on the argument $a$, not only on its type. For $\mathrm{cons}$ and the argument $\mathrm{succ}\,\mathrm{zero}$, it gives
$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero}) : \mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero}) \to \mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})). $$

::: figure fig:dept-pi {fig=f7-dept-pi width=1.0}
The rules of formation, introduction, elimination and computation of the Π-type. The strip below shows the case where $x$ is not free in $B$: the Π-type is the arrow, with the rules of the simply typed calculus.
:::

The order of a context matters: in $n : \mathrm{Nat}, v : \mathrm{Vec}\,n$ the declarations cannot change places. Until @sec:dept-cube states the conversion rule, types that are equal up to computation count as the same type.

::: proposition prop:dept-arrow (The arrow is a Π-type)
Let $x$ be a variable that is not free in $B$, and write $A \to B$ for $\Pi x{:}A.B$. Then the rules $\Pi\mathrm{F}$, $\Pi\mathrm{I}$ and $\Pi\mathrm{E}$ for $A \to B$ are the rules for the function type, and the rules $\to\mathrm{I}$ and $\to\mathrm{E}$ of the simply typed calculus are their instances.
:::

::: proof
Since $x$ is not free in $B$, the substitution $B[x := a]$ is $B$. So $\Pi\mathrm{E}$ infers $f\,a : B$ from $f : A \to B$ and $a : A$, which is $\to\mathrm{E}$. The rule $\Pi\mathrm{I}$ infers $\lambda x{:}A.b : A \to B$ from $\Gamma, x : A \vdash b : B$, which is $\to\mathrm{I}$. In $\Pi\mathrm{F}$ the type $B$ does not use $x$, so the premise $\Gamma, x : A \vdash B : \mathrm{Type}$ holds exactly when $\Gamma \vdash B : \mathrm{Type}$ does. This uses weakening and strengthening, the deletion of an unused declaration, which hold in all the systems of this chapter [@barendregt1992].
:::

::: lean prop:dept-arrow
:::

In Lean, `(x : A) → B x` is $\Pi x{:}A.B$, and `∀ n : Nat, P n` is the same term as `(n : Nat) → P n` (@sec:typ-dependent):

```lean
example : (∀ n : Nat, n + 0 = n) = ((n : Nat) → n + 0 = n) := rfl
example (P : Nat → Prop) (h : ∀ n, P n) : P 3 := h 3
```

So under propositions as types (@def:typ-propositions-as-types) the universal quantifier is a Π-type into `Prop`.

::: proposition prop:dept-forall-rules (The rules for ∀ are the rules for Π)
Let $A$ be a type, and let $P$ be a family of propositions over $A$, so that $\Gamma, x : A \vdash P\,x : \mathrm{Prop}$. Read $\forall x{:}A.\,P\,x$ as $\Pi x{:}A.\,P\,x$, and a proof as a term of the proposition. Then the rule ${\forall}\mathrm{E}$ of @def:fnd-forall-rules is $\Pi\mathrm{E}$, and the rule ${\forall}\mathrm{I}$, with its eigenvariable condition (@def:fnd-eigenvariable), is $\Pi\mathrm{I}$.
:::

::: proof
For $f : \Pi x{:}A.\,P\,x$ and $a : A$, the rule $\Pi\mathrm{E}$ gives $f\,a : P\,a$, which is ${\forall}\mathrm{E}$. Substitution avoids capture (@sec:ulc-substitution), so the term is always substitutable.

For ${\forall}\mathrm{I}$, let $b$ be a proof of $P\,x$ in the context $\Gamma, x : A$. Its open assumptions are proof variables $h : C$ in $\Gamma$, and $x$ comes after all of $\Gamma$, so $x$ is not free in any $C$: this is the eigenvariable condition. Then $\Pi\mathrm{I}$ gives $\lambda x{:}A.b : \Pi x{:}A.\,P\,x$. Conversely, if $x$ is free in an open assumption $h : C$, then $x$ is declared before $h$, and $\Pi\mathrm{I}$ binds only the last variable of the context. So the rule cannot bind $x$, as the eigenvariable condition demands.
:::

::: lean prop:dept-forall-rules
:::

::: check chk:dept-pi
1. Give the type of $\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}$, with each use of $\Pi\mathrm{E}$.
2. Is $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n \to \mathrm{Nat}$ an arrow type?
3. Why can the context $v : \mathrm{Vec}\,n, n : \mathrm{Nat}$ not occur?
:::
