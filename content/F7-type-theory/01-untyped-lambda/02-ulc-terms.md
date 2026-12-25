---
title: Pure λ-terms
---

This section defines the terms, draws them as trees, and defines their free and bound variables. It ends with the convention that treats two terms that differ only in the names of their bound variables as equal.

## Terms and trees

::: definition def:ulc-term (Pure λ-term)
Fix an infinite set of variables $x, y, z, x', y', \dots$. The **pure λ-terms** are defined by these rules:

1. each variable $x$ is a pure λ-term;
2. if $M$ and $N$ are pure λ-terms, then the application $(M N)$ is one;
3. if $x$ is a variable and $M$ is a pure λ-term, then the abstraction $(\lambda x.M)$ is one.

There are no other pure λ-terms. In this chapter "term" means pure λ-term.
:::

::: lean def:ulc-term
:::

Brackets are left out by three conventions. Outer brackets are dropped. Application groups to the left, so $M N P$ is $((M N) P)$. The body of a $\lambda$ goes as far to the right as it can, so $\lambda x.M N$ is $\lambda x.(M N)$ and not $(\lambda x.M) N$. We also write $\lambda x y.M$ for $\lambda x.\lambda y.M$. For example, $\lambda x.x(\lambda y.yx)z$ is $(\lambda x.((x (\lambda y.(y x))) z))$.

A term is a tree. A variable is a leaf. An application is a node with two children, the function on the left and the argument on the right. An abstraction $\lambda x.M$ is a node with one child, the body $M$. @fig:ulc-tree draws the tree of $\lambda x.x(\lambda y.yx)z$. Since the terms are built by rules, we prove things about all terms by induction on these rules, and we define functions on terms by recursion on them ([[recursive-definition|recursive definitions]]). The size of a term is the number of nodes of its tree. A variable has size $1$, the term $M N$ has size $1$ plus the sizes of $M$ and $N$, and $\lambda x.M$ has size $1$ plus the size of $M$. The term of @fig:ulc-tree has size $9$.

::: figure fig:ulc-tree {fig=f7-ulc-tree width=0.8}
The tree of $\lambda x.x(\lambda y.yx)z$. An application node @ has the function on the left and the argument on the right. A dashed arc joins each bound occurrence of a variable to the $\lambda$ that binds it, the nearest $\lambda$ above it with the same name. The variable $z$, in the second colour, is free.
:::

## Free and bound variables

An occurrence of $x$ in a term is bound when it lies in the body of some $\lambda x$ above it in the tree, and it is free otherwise. The $\lambda x$ that binds it is the nearest one above it. This is the [[bound-variable|bound variable]] of F1 for a new binder, and the [[free-occurrence|free occurrence]] of F2.

::: definition def:ulc-free-variables (Free variables)
The set $\operatorname{FV}(M)$ of the free variables of a term $M$ is defined by recursion on $M$:
$$ \operatorname{FV}(x) = \{ x \}, \qquad \operatorname{FV}(M N) = \operatorname{FV}(M) \cup \operatorname{FV}(N), \qquad \operatorname{FV}(\lambda x.M) = \operatorname{FV}(M) \setminus \{ x \}. $$
A term $M$ is closed when $\operatorname{FV}(M) = \varnothing$.
:::

::: lean def:ulc-free-variables
:::

For the term of @fig:ulc-tree, $\operatorname{FV}(\lambda y.yx) = \{ x \}$ and $\operatorname{FV}(\lambda x.x(\lambda y.yx)z) = \{ z \}$. A variable can occur both free and bound in one term: in $x(\lambda x.x)$ the first $x$ is free and the second is bound.

## Renaming bound variables

The terms $\lambda x.x$ and $\lambda y.y$ are different trees, but both denote the identity function, as $\int_0^1 t^2 \, dt$ and $\int_0^1 s^2 \, ds$ are one number. Renaming a bound variable is safe when the new name does not occur in the body. We write $M\{y/x\}$ for $M$ with each free occurrence of $x$ replaced by $y$; this is a plain replacement of one variable by another, with no renaming.

::: definition def:ulc-alpha (α-equivalence)
The relation $M =_\alpha N$ is defined by recursion on the size of $M$:

1. $x =_\alpha x$ for each variable $x$;
2. $M N =_\alpha M' N'$ when $M =_\alpha M'$ and $N =_\alpha N'$;
3. $\lambda x.M =_\alpha \lambda y.N$ when $M\{z/x\} =_\alpha N\{z/y\}$ for a variable $z$ that occurs in neither $M$ nor $N$.

Two terms with $M =_\alpha N$ are α-equivalent.
:::

::: lean def:ulc-alpha
:::

Clause 3 compares the bodies after both bound variables are renamed to one new variable $z$; the renamed bodies are smaller than the abstractions, so the recursion ends. So $\lambda x.x =_\alpha \lambda y.y$, and $\lambda x.\lambda y.x y =_\alpha \lambda y.\lambda x.y x$: rename to $z$ and then to $w$, and both sides become $z w$. But $\lambda x.x y \neq_\alpha \lambda y.y y$, since the renamed bodies $z y$ and $z z$ differ. In clause 3 the choice of $z$ does not matter: if the bodies agree for one new variable, they agree for every variable that occurs in neither term, by induction on the size.

::: proposition prop:ulc-alpha (Properties of α-equivalence)
1. The relation $=_\alpha$ is an [[equivalence-relation|equivalence relation]].
2. If $M =_\alpha N$, then $\operatorname{FV}(M) = \operatorname{FV}(N)$.
3. For each term $M$ and each finite set $X$ of variables there is a term $N =_\alpha M$ whose bound variables are all different from each other and from the variables of $X$.
:::

::: proof
1. Reflexivity and symmetry follow by induction on the size, since clauses 1 to 3 are symmetric. For transitivity, let $M =_\alpha N$ and $N =_\alpha P$, and induct on the size of $M$. In clause 3, choose one variable $z$ that occurs in none of the three terms; it serves for both pairs, since the choice does not matter, and the induction hypothesis joins the renamed bodies.
2. By induction on the size of $M$. In clause 3, $\operatorname{FV}(\lambda x.M) = \operatorname{FV}(M\{z/x\}) \setminus \{ z \}$ because $z$ does not occur in $M$, and the same holds for $\lambda y.N$; the induction hypothesis gives $\operatorname{FV}(M\{z/x\}) = \operatorname{FV}(N\{z/y\})$.
3. First, if $A =_\alpha B$ and a variable $v$ occurs in neither $A$ nor $B$, then $A\{v/u\} =_\alpha B\{v/u\}$ for each variable $u$. The proof is by induction on the size of $A$, with a new variable in clause 3 that is different from $u$ and $v$. Now induct on the size of $M$. A variable has no bound variables. If $M = P Q$, the induction hypothesis gives $P' =_\alpha P$ for the set $X$, and then $Q' =_\alpha Q$ for $X$ with the variables of $P'$ added, and clause 2 gives $P' Q' =_\alpha P Q$. If $M = \lambda x.P$, take a variable $z$ that occurs neither in $M$ nor in $X$; there is one, since the set of variables is infinite. The term $P\{z/x\}$ has the size of $P$, so the induction hypothesis gives $P' =_\alpha P\{z/x\}$ whose bound variables differ from each other and from $X \cup \{ z \}$. Then $\lambda z.P' =_\alpha \lambda x.P$ by clause 3: for a variable $w$ that occurs in neither term, the fact at the start of this part gives $P'\{w/z\} =_\alpha P\{z/x\}\{w/z\} = P\{w/x\}$.
:::

::: lean prop:ulc-alpha
:::

From now on we treat α-equivalent terms as equal, and we write $M = N$ for $M =_\alpha N$. With part 3 of @prop:ulc-alpha we also follow the convention of Barendregt [@barendregt1984, Section 2.1]. In a proof or a definition that involves finitely many terms, their bound variables are chosen different from each other and from their free variables. Every definition below gives α-equivalent results on α-equivalent terms, so the convention is safe; @sec:ulc-de-bruijn makes this exact by a notation in which α-equivalent terms are the same.

Lean treats bound names in the same way. Its terms keep the names of bound variables only as hints for printing (@sec:ulc-de-bruijn), so two functions that differ in their bound names are the same term, and `rfl` proves them equal.

```lean
example : (fun x : Nat => x) = (fun y : Nat => y) := rfl
example : (fun (f : Nat → Nat) (x : Nat) => f x) = (fun (g : Nat → Nat) (y : Nat) => g y) := rfl
```

Lean accepts both lines with no message.

::: check chk:ulc-terms
1. Put in all brackets in $\lambda x y.x y x$, and give its size.
2. Find $\operatorname{FV}(\lambda x.x y(\lambda y.y z))$.
3. Are $\lambda x.x y$ and $\lambda y.y x$ α-equivalent? Are $\lambda x.\lambda y.y$ and $\lambda y.\lambda y.y$?
:::
