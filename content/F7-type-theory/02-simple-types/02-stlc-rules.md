---
title: The simply typed λ-calculus
---

This section defines the simple types, the typing contexts and the typing judgement, with the three rules that derive it. It gives the rules in two styles, with a type on each bound variable after Church and with untyped terms after Curry, and it ends with products and sums.

## Types and contexts

::: definition def:stlc-type (Simple type)
Fix a set of base types $o, o', o'', \dots$ and a set of type variables $\alpha, \beta, \gamma, \dots$; both are atoms. The **simple types** are the expressions built by these two rules.

1. Every atom is a simple type.
2. If $A$ and $B$ are simple types, then $A \to B$ is a simple type.

$A \to B$ is the type of the functions from $A$ to $B$. The arrow groups to the right: $A \to B \to C$ is $A \to (B \to C)$, the type of the functions that take an argument of type $A$ and give a function of type $B \to C$.
:::

::: lean def:stlc-type
:::

The simple types are built as the formulas of propositional logic are, with the atoms as the propositional variables and the arrow as the one connective. So a statement about all types is proved by [[induction-on-formulas|induction on formulas]]. A type is a tree, and two types are equal when they are the same tree. The base types stand for given sets, as the type `Nat` of Lean, and the type variables stand for any type; they are needed in @sec:stlc-inference, where the type of a term is computed.

::: definition def:stlc-context (Typing context)
A **typing context** is a finite list $\Gamma = x_1 : A_1, \dots, x_n : A_n$ of variables with types, in which the variables $x_1, \dots, x_n$ are different. The set $\{ x_1, \dots, x_n \}$ is the domain $\operatorname{dom}(\Gamma)$ of $\Gamma$. For a variable $x \notin \operatorname{dom}(\Gamma)$, the context $\Gamma, x : A$ is $\Gamma$ with $x : A$ added at the end. The empty context is written as nothing: $\vdash M : A$ means $\emptyset \vdash M : A$.
:::

::: lean def:stlc-context
:::

A context lists the types of the free variables of a term, as the hypotheses of a natural deduction proof list the formulas that the proof assumes. The order of the list does not matter for the rules below, since each variable occurs once.

## The rules

The terms in the style of Church are the pure λ-terms of @def:ulc-term with a type on each bound variable:
$$ M, N ::= x \mid \lambda x{:}A.M \mid M N. $$
The free variables, α-equivalence, substitution and β-reduction are as in Chapter 1, and the type on a $\lambda$ stays where it is: $(\lambda x{:}A.M)N \to_\beta M[x := N]$. Renaming a bound variable keeps its type, so $\lambda x{:}A.x =_\alpha \lambda y{:}A.y$. The terms in the style of Curry are the pure λ-terms of Chapter 1 themselves.

::: definition def:stlc-typing (Typing judgement)
A **typing judgement** is a statement $\Gamma \vdash M : A$, read "$M$ has the type $A$ in the context $\Gamma$". A judgement is derivable in the **simply typed λ-calculus** in the style of Church if it is the conclusion of a finite tree built with the three rules
$$ \begin{gathered} \dfrac{}{\Gamma \vdash x : A}\ \mathrm{var}\ (x : A \text{ in } \Gamma) \qquad \dfrac{\Gamma, x : A \vdash M : B}{\Gamma \vdash \lambda x{:}A.M : A \to B}\ {\to}\mathrm{I} \\[1ex] \dfrac{\Gamma \vdash M : A \to B \quad \Gamma \vdash N : A}{\Gamma \vdash M N : B}\ {\to}\mathrm{E} \end{gathered} $$
where in ${\to}\mathrm{I}$ the variable $x$ is not in $\operatorname{dom}(\Gamma)$. Such a tree is a typing derivation. In the style of Curry, $M$ and $N$ are pure λ-terms, and the rule ${\to}\mathrm{I}$ concludes $\Gamma \vdash \lambda x.M : A \to B$ from $\Gamma, x : A \vdash M : B$. A term $M$ is typable if $\Gamma \vdash M : A$ is derivable for some $\Gamma$ and $A$.
:::

::: lean def:stlc-typing
:::

The judgement $\Gamma \vdash M : A$ uses the sign $\vdash$ of F2, where $\Gamma \vdash \varphi$ says that $\varphi$ is derivable from $\Gamma$. The match is not a pun. If the terms are erased from a typing derivation, the rules become the rules of F2 for implication: var is an assumption, ${\to}\mathrm{I}$ is the introduction of $\to$ and ${\to}\mathrm{E}$ is modus ponens. The names of the rules come from there, and Chapter 3 is about this match.

The condition $x \notin \operatorname{dom}(\Gamma)$ in ${\to}\mathrm{I}$ costs nothing, since terms are taken up to α-equivalence: the bound variable of $\lambda x{:}A.M$ can be renamed to a variable outside $\operatorname{dom}(\Gamma)$ before the rule is applied. So $x : o \vdash \lambda x{:}o \to o.x : (o \to o) \to o \to o$ is derived as the judgement for $\lambda x'{:}o \to o.x'$.

@fig:stlc-rules sets out the three rules. Each rule has one form of term below the line, so the last rule of a derivation of $\Gamma \vdash M : A$ is fixed by the form of $M$. The rules are syntax-directed. This is what makes the checker of F4 an algorithm. To find the type of $M$, apply the one rule that fits $M$, and find the types of the parts of $M$ in the same way.

::: figure fig:stlc-rules {fig=f7-stlc-rules width=1.0}
The three rules of the simply typed λ-calculus. Each box has the premises above the line and the conclusion below it. The form of the term in the conclusion, a variable, a $\lambda$ or an application, picks the rule; the type of the conclusion is built from the types of the premises.
:::

Here is the derivation of $\vdash \lambda f{:}o \to o.\lambda x{:}o.f(f x) : (o \to o) \to o \to o$, with $\Gamma$ for the context $f : o \to o, x : o$:
$$ \dfrac{\dfrac{\dfrac{\dfrac{}{\Gamma \vdash f : o \to o}\ \mathrm{var} \qquad \dfrac{\dfrac{}{\Gamma \vdash f : o \to o}\ \mathrm{var} \quad \dfrac{}{\Gamma \vdash x : o}\ \mathrm{var}}{\Gamma \vdash f x : o}\ {\to}\mathrm{E}}{\Gamma \vdash f(f x) : o}\ {\to}\mathrm{E}}{f : o \to o \vdash \lambda x{:}o.f(f x) : o \to o}\ {\to}\mathrm{I}}{\vdash \lambda f{:}o \to o.\lambda x{:}o.f(f x) : (o \to o) \to o \to o}\ {\to}\mathrm{I} $$
Read from the bottom, each step takes the one rule that fits the term. The rule ${\to}\mathrm{I}$ is used twice for the two $\lambda$, which moves $f$ and $x$ into the context, then ${\to}\mathrm{E}$ for each application and var for each variable. The derivation has the shape of the tree of the term, as @fig:stlc-opening shows.

::: algorithm alg:stlc-check (Type checking in the style of Church)
Input: a context $\Gamma$ and a term $M$ in the style of Church. Output: a derivation of $\Gamma \vdash M : A$ for some $A$, or the rule that fails.

1. If $M$ is a variable $x$, look up $x$ in $\Gamma$. If $x : A$ is in $\Gamma$, the derivation is the rule var with the conclusion $\Gamma \vdash x : A$; otherwise fail at var.
2. If $M = \lambda x{:}A.P$, find a derivation of $\Gamma, x : A \vdash P : B$ by this algorithm, renaming $x$ first if it is in $\operatorname{dom}(\Gamma)$. Add the rule ${\to}\mathrm{I}$ below it, with the conclusion $\Gamma \vdash M : A \to B$.
3. If $M = P Q$, find derivations of $\Gamma \vdash P : C$ and $\Gamma \vdash Q : A$. If $C$ is not an arrow type, or $C = A' \to B$ with $A' \ne A$, fail at ${\to}\mathrm{E}$. Otherwise put the two derivations above the rule ${\to}\mathrm{E}$, with the conclusion $\Gamma \vdash P Q : B$.
:::

::: lean alg:stlc-check
:::

The function `Check` of the package is this algorithm. It keeps the context as a list in which a later entry hides an earlier one with the same name, which has the effect of the renaming in step 2. So a printed context can repeat a name, and the later entry is the one that counts. Each error names the rule that fails and the types that do not fit.

```go file=examples/F7/stlc/check.go region=stlc-check
// Check finds the type of m in the context g and returns its derivation, or
// an error that names the first rule that cannot be applied.
func Check(g Context, m *Term) (*Deriv, error) {
    d := &Deriv{Ctx: g, Term: m}
    switch m.Kind {
    case Var:
        a, ok := g.lookup(m.Name)
        if !ok {
            return nil, fmt.Errorf("(var) %s is not in the context", m.Name)
        }
        d.Rule, d.Type = "var", a
    case Lam:
        p, err := Check(g.extend(m.Name, m.Ann), m.M)
        if err != nil {
            return nil, err
        }
        d.Rule, d.Type, d.Premises = "→I", Fn(m.Ann, p.Type), []*Deriv{p}
    case App:
        p, err := Check(g, m.M)
        if err != nil {
            return nil, err
        }
        q, err := Check(g, m.N)
        if err != nil {
            return nil, err
        }
        if p.Type.Kind != Arrow {
            return nil, fmt.Errorf("(→E) %s has type %s, not a function type", m.M, p.Type)
        }
        if !TEqual(p.Type.L, q.Type) {
            return nil, fmt.Errorf("(→E) %s needs an argument of type %s, but %s has type %s",
                m.M, p.Type.L, m.N, q.Type)
        }
        d.Rule, d.Type, d.Premises = "→E", p.Type.R, []*Deriv{p, q}
```

`ExampleCheck` checks the term of @fig:stlc-opening and two terms with no type. The derivation is printed with the conclusion first and each premise below its conclusion, one step further in, and the rule in brackets at the start of each line:

```text
(→I) ⊢ λf:o → o.λx:o.f(fx) : (o → o) → o → o
  (→I) f:o → o ⊢ λx:o.f(fx) : o → o
    (→E) f:o → o, x:o ⊢ f(fx) : o
      (var) f:o → o, x:o ⊢ f : o → o
      (→E) f:o → o, x:o ⊢ fx : o
        (var) f:o → o, x:o ⊢ f : o → o
        (var) f:o → o, x:o ⊢ x : o
 <nil>
(→E) x has type o, not a function type
(→E) x needs an argument of type o, but x has type o → o
```

The line `<nil>` is the empty error of the first term. The last two lines are the errors for $\lambda x{:}o.x x$ and $\lambda x{:}o \to o.x x$. Whatever type $x$ is given, one of these two errors occurs, as @sec:stlc-why argued. The command `stlc` of the package runs the checker on a term typed by the reader, so `go run ./F7/stlc/cmd/stlc 'λf:o->o.λx:o.f(fx)'`, run in `examples`, prints the derivation above.

## Church and Curry

In the style of Church a term carries the types of its bound variables, and @prop:stlc-unique-type in the next section proves that it has at most one type in a given context. In the style of Curry a term can have many types. The erasure $|M|$ of a Church-style term $M$ is the pure term with the types removed: $|x| = x$, $|\lambda x{:}A.M| = \lambda x.|M|$ and $|M N| = |M|\,|N|$. A derivation in the style of Church becomes a derivation in the style of Curry when every term in it is erased, since the rules match one to one. Conversely, a Curry-style derivation of $\Gamma \vdash P : A$ gives a Church-style term $M$ with $|M| = P$ and $\Gamma \vdash M : A$: write on each $\lambda x$ of $P$ the type that the rule ${\to}\mathrm{I}$ of the derivation gives to $x$. So the Curry-style judgements are the erasures of the Church-style ones.

@fig:stlc-church-curry shows one term in both styles. The Curry-style term has the type $\alpha \to \beta \to \alpha$, with type variables, and every type that it has is of the form $A \to B \to A$. Lean works in the style of Church: in `fun (x : Nat) => x` the type of the bound variable is part of the term. But Lean also lets the user leave the type out, as in `fun x => x + 1`, and then the elaborator finds the type, as @sec:stlc-inference does for Curry-style terms. Chapter 5 adds the types $\forall \alpha.\,A$ that let one Church-style term stand for all the types $A \to A$ of the identity at once.

::: figure fig:stlc-church-curry {fig=f7-stlc-church-curry width=1.0}
One term in two styles. Left, in the style of Church, $\lambda x{:}o.\lambda y{:}o \to o.x$ has exactly one type, $o \to (o \to o) \to o$. Right, its erasure $\lambda x.\lambda y.x$ in the style of Curry has the most general type $\alpha \to \beta \to \alpha$, its principal type in the sense of @sec:stlc-inference. Each of its types is obtained by putting types for $\alpha$ and $\beta$. The Church type on the left is the case $\alpha := o$, $\beta := o \to o$.
:::

## Products and sums

Two more forms of type, $A \times B$ and $A + B$, add pairs and the choice between two cases. They are the types `A × B` and `A ⊕ B` of Lean (`Prod` and `Sum`), and in Chapter 3 they become the conjunction and the disjunction. The terms are
$$ M ::= \dots \mid \langle M, N \rangle \mid \operatorname{fst} M \mid \operatorname{snd} M \mid \operatorname{inl}_B M \mid \operatorname{inr}_A M \mid \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2, $$
where in the last form $x$ is bound in $N_1$ and $y$ in $N_2$. The rules are
$$ \dfrac{\Gamma \vdash M : A \quad \Gamma \vdash N : B}{\Gamma \vdash \langle M, N \rangle : A \times B}\ {\times}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : A \times B}{\Gamma \vdash \operatorname{fst} M : A}\ {\times}\mathrm{E}_1 \qquad \dfrac{\Gamma \vdash M : A \times B}{\Gamma \vdash \operatorname{snd} M : B}\ {\times}\mathrm{E}_2 $$
$$ \begin{gathered} \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \operatorname{inl}_B M : A + B}\ {+}\mathrm{I}_1 \qquad \dfrac{\Gamma \vdash M : B}{\Gamma \vdash \operatorname{inr}_A M : A + B}\ {+}\mathrm{I}_2 \\[8pt] \dfrac{\Gamma \vdash M : A + B \quad \Gamma, x : A \vdash N_1 : C \quad \Gamma, y : B \vdash N_2 : C}{\Gamma \vdash \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 : C}\ {+}\mathrm{E} \end{gathered} $$
and there are four more steps of reduction, one for each way to take apart what the introduction built:
$$ \begin{gathered} \operatorname{fst} \langle M, N \rangle \to M, \qquad \operatorname{snd} \langle M, N \rangle \to N, \\ \operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \to N_1[x := M], \end{gathered} $$
and the same with $\operatorname{inr}_A M$ and $N_2[y := M]$. The type $B$ on $\operatorname{inl}_B M$ is the other half of the sum, which the term $M$ does not show; with it, each Church-style term has at most one type again. The product binds more tightly than the sum, and both bind more tightly than the arrow, so $o \times o \to o + o$ is $(o \times o) \to (o + o)$.

The parser of the package reads these forms, with `inl[B] M` for $\operatorname{inl}_B M$, and `Check` has a case for each rule. `ExampleParse` checks the function that swaps the two halves of a pair and the function that swaps the two sides of a sum:

```text
λp:o × o.⟨snd p, fst p⟩ : o × o → o × o <nil>
λs:o + o.case s of inl x ⇒ inr[o] x | inr y ⇒ inl[o] y : o + o → o + o <nil>
```

The theorems of this chapter are stated and proved for the arrow only, which carries the ideas. @exr:stlc-products extends the proofs of @sec:stlc-properties and @sec:stlc-tait to products.

::: check chk:stlc-rules
1. Write the typing derivation of $\vdash \lambda x{:}o.\lambda y{:}o \to o.y x : o \to (o \to o) \to o$.
2. Which of the judgements $x : o \to o \vdash x x : o$, $\ f : o \to o \vdash \lambda x{:}o.f x : o \to o$ and $\ \vdash \lambda x{:}o.\lambda x{:}o \to o.x : o \to (o \to o) \to o$ are derivable?
3. Give a Church-style term $M$ with $|M| = \lambda x.x$ and $\vdash M : (o \to o) \to o \to o$.
:::
