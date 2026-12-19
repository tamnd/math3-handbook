---
title: Formulas as types
---

This section matches the derivations of natural deduction with the typed terms of Chapter 2, first for implication, where the match is already complete, and proves that the two systems derive the same formulas. @sec:cuho-connectives adds the other connectives.

## Two systems side by side

Here are the rules for implication in F2 and the typing rules for $\lambda$ and application in Chapter 2:
$$ \dfrac{\begin{matrix} [A]^{n} \\ \vdots \\ B \end{matrix}}{A \to B}\ {\to}\mathrm{I}^{n} \qquad \dfrac{A \to B \quad A}{B}\ {\to}\mathrm{E} \qquad\qquad \dfrac{\Gamma, x : A \vdash M : B}{\Gamma \vdash \lambda x{:}A.M : A \to B}\ {\to}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : A \to B \quad \Gamma \vdash N : A}{\Gamma \vdash M N : B}\ {\to}\mathrm{E} $$
If we erase the terms and the contexts from the typing rules, we get the rules of logic. The terms record what the derivation does. A variable $x$ in the context is an assumption, and the rule var, which derives $\Gamma \vdash x : A$ when $x : A$ is in $\Gamma$, is the leaf $A$ of a derivation. The rule ${\to}\mathrm{I}$ removes $x$ from the context, and the $\lambda$ binds it: this is the discharge of the assumptions with the label $n$. The rule ${\to}\mathrm{E}$ is modus ponens, and the application $M N$ records which derivation of $A \to B$ and which derivation of $A$ it combines.

The name of a variable plays the part of a label. Two assumptions of the same formula with different labels can be discharged by different rules, and the variables keep them apart. The formula $p \to p \to p$ has two derivations that differ only in their labels: in one, the rule ${\to}\mathrm{I}^{1}$ at the bottom discharges the leaf $p$; in the other, the upper rule ${\to}\mathrm{I}^{2}$ discharges it. They are the terms $\lambda x{:}p.\lambda y{:}p.x$ and $\lambda x{:}p.\lambda y{:}p.y$, which are different functions.

## Proof terms

::: definition def:cuho-proof-term (Proof term)
A [[proof-term|proof term]] is a term in the style of Church of Chapter 2 whose types are formulas, built by the grammar
$$ M ::= x \mid \lambda x{:}A.M \mid M N \mid \langle M, N \rangle \mid \operatorname{fst} M \mid \operatorname{snd} M \mid \operatorname{inl}_B M \mid \operatorname{inr}_A M \mid \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \mid \operatorname{abort}_A M. $$
The typing rules are var, ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ of @def:stlc-typing, the rules of @sec:stlc-rules for products and sums with $A \wedge B$ written for $A \times B$ and $A \vee B$ for $A + B$, and one rule for $\bot$:
$$ \dfrac{\Gamma \vdash M : \bot}{\Gamma \vdash \operatorname{abort}_A M : A}\ {\bot}\mathrm{E} $$
A proof term of $A$ in the context $\Gamma$ is a term $M$ with $\Gamma \vdash M : A$.
:::

The context $\Gamma$ is a list of distinct variables with formulas, as in @def:stlc-context. A term in which only $\lambda$ and application occur is a term of the implicational fragment; the rest of this section is about these terms, and @sec:cuho-connectives treats the others. Since each term former has one typing rule, each term has at most one type in a given context, and the derivation of $\Gamma \vdash M : A$ is determined by $M$, as for @prop:stlc-unique-type.

## From derivations to terms and back

The map from derivations to terms reads the derivation from the conclusion upwards. Each assumption with the label $n$ becomes the variable $x_n$; an assumption that no rule discharges keeps its variable in the context.

::: algorithm alg:cuho-extract (Proof terms of derivations)
Input: an intuitionistic derivation $D$ in the format of @alg:pnd-check. Output: a proof term $M$ and a context $\Delta$ of the open assumptions with $\Delta \vdash M : A$, where $A$ is the conclusion of $D$.

1. If $D$ is an assumption of $B$ with the label $n$, then $M = x_n$. If no rule below discharges the label $n$, add $x_n : B$ to $\Delta$, unless it is there. If $n = 0$, or if $x_n$ is in $\Delta$ with another formula, use a new variable $u_k$ for $B$ in place of $x_n$, one for each formula.
2. If $D$ ends with ${\to}\mathrm{I}^{n}$ with the conclusion $B \to C$ and the premise derivation $D_1$, then $M = \lambda x_n{:}B.M_1$, where $M_1$ is the term of $D_1$.
3. If $D$ ends with ${\to}\mathrm{E}$ with the premise derivations $D_1$ of $B \to C$ and $D_2$ of $B$, then $M = M_1 M_2$.
4. For the other rules, use the term former that the table in @sec:cuho-connectives gives, in the same way.
5. If $D$ uses RAA, fail: the derivation is not intuitionistic.

The map back, from a proof term $M$ with $\Delta \vdash M : A$ to a derivation, gives the variables of $\Delta$ the labels $1, 2, \dots$ in order and each $\lambda$ the next free label, from the outside in, and reverses steps 1 to 4.
:::

The function `Extract` of the package is the first map. It calls `TypeOf` at the end, which checks the term by the typing rules, so that a fault in the derivation that the steps miss would show as a type error.

```go file=examples/F7/cuho/check.go region=cuho-extract
// Extract turns an intuitionistic derivation of examples/F2/nd into a proof term. The assumption with the label n
// becomes the variable xn, and each rule becomes its term former. An open assumption with the label 0, or with a
// label that an open assumption of another formula has, becomes a variable un instead, one for each formula.
// Extract also gives the context of the open assumptions.
func Extract(d *nd.Derivation) (*Term, Context, error) {
    var open Context
    var ext func(d *nd.Derivation, bound map[int]bool) (*Term, error)
    ext = func(d *nd.Derivation, bound map[int]bool) (*Term, error) {
        a := FromF2(d.Concl)
        x := func(i int) string { return fmt.Sprintf("x%d", d.Labels[i]) }
        with := func(ls ...int) map[int]bool {
            b := map[int]bool{}
            for k := range bound {
                b[k] = true
            }
            for _, l := range ls {
                b[l] = true
            }
            return b
        }
        var ms []*Term
        for k, s := range d.Sub {
            b := bound
            if d.Rule == "impI" {
                b = with(d.Labels[0])
            } else if d.Rule == "orE" && k > 0 {
                b = with(d.Labels[k-1])
            }
            m, err := ext(s, b)
            if err != nil {
                return nil, err
            }
            ms = append(ms, m)
        }
        switch d.Rule {
        case "hyp":
            if bound[d.Labels[0]] {
                return Va(x(0)), nil
            }
            for _, b := range open {
                if b.Type.String() == a.String() && (b.Name == x(0) || d.Labels[0] == 0 && b.Name[0] == 'u') {
                    return Va(b.Name), nil
                }
            }
            name := x(0)
            if _, used := open.lookup(name); used || d.Labels[0] == 0 {
                name = fmt.Sprintf("u%d", len(open)+1)
            }
            open = append(open, Binding{name, a})
            return Va(name), nil
        case "impI":
            return La(x(0), a.A, ms[0]), nil
        case "impE":
            return Ap(ms[0], ms[1]), nil
        case "andI":
            return &Term{Kind: Pair, M: ms[0], N: ms[1]}, nil
        case "andE1":
            return &Term{Kind: Fst, M: ms[0]}, nil
        case "andE2":
            return &Term{Kind: Snd, M: ms[0]}, nil
        case "orI1":
            return &Term{Kind: Inl, T: a.B, M: ms[0]}, nil
        case "orI2":
            return &Term{Kind: Inr, T: a.A, M: ms[0]}, nil
        case "orE":
            return &Term{Kind: Case, M: ms[0], X: x(0), N: ms[1], Y: x(1), P: ms[2]}, nil
        case "botE":
            return &Term{Kind: Abort, T: a, M: ms[0]}, nil
        }
        return nil, fmt.Errorf("the rule %s has no proof term: the derivation is not intuitionistic", d.Rule)
    }
    m, err := ext(d, map[int]bool{})
    if err != nil {
        return nil, nil, err
    }
    if _, err := TypeOf(open, m); err != nil {
        return nil, nil, err
    }
    return m, open, nil
}
```

The function `Derive` is the map back, and `Show` prints a derivation with each premise one step further in than its conclusion, the rule and its label first. `ExampleExtract` runs both maps on a derivation of the contrapositive $(p \to q) \to (\neg q \to \neg p)$ in the format of F2. Its top part is the derivation of $\neg p$ from $p \to q$ and $\neg q$ in @sec:pnd-or-negation, and three rules ${\to}\mathrm{I}$ with the labels $1$, $2$, $3$ from the top discharge its assumptions:

```text
(impI 3 {(p → q) → (¬q → ¬p)} (impI 2 {¬q → ¬p} (impI 1 {¬p}
  (impE {⊥} (hyp 2 {¬q}) (impE {q} (hyp 3 {p → q}) (hyp 1 {p}))))))
```

The program prints the term with its type, and then the derivation that `Derive` builds from the term:

```text
λx3:p → q.λx2:¬q.λx1:p.x2 (x3 x1) : (p → q) → ¬q → ¬p
→I 1  (p → q) → ¬q → ¬p
  →I 2  ¬q → ¬p
    →I 3  ¬p
      →E  ⊥
        [2]  ¬q
        →E  q
          [1]  p → q
          [3]  p
```

The term says the proof in one line: given $x_3 : p \to q$, $x_2 : \neg q$ and $x_1 : p$, apply $x_3$ to $x_1$ to get $q$, and $x_2$ to that to get $\bot$. The derivation that `Derive` builds is the input with the labels numbered from the bottom, and the checker of F2 accepts it with no open assumptions. The test `TestExtractDerive` takes 300 random formulas, and for each closed term that the search of @sec:cuho-inhabitation finds, it checks that `Extract` after `Derive` gives a term with the same derivation.

## The correspondence

::: proposition prop:cuho-proof-to-term (Derivations and terms)
1. If $D$ is an intuitionistic derivation of $A$, then @alg:cuho-extract gives a term $M$ and a context $\Delta$ with $\Delta \vdash M : A$, and the formulas of $\Delta$ are the formulas of the open assumptions of $D$.
2. If $\Delta \vdash M : A$, then the map back gives an intuitionistic derivation of $A$ whose open assumptions have formulas in $\Delta$.
3. The two maps are inverse to each other, up to the names of the bound variables and the numbers of the labels.
:::

::: proof
Part 1 is by induction on $D$, and we give the cases for implication. If $D$ is an assumption of $B$, then $M$ is a variable that $\Delta$ gives the type $B$, and the rule var derives $\Delta \vdash M : B$. If $D$ ends with ${\to}\mathrm{I}^{n}$ with the conclusion $B \to C$, the premise derivation $D_1$ of $C$ has the term $M_1$ with $\Delta_1 \vdash M_1 : C$ by the induction hypothesis, where $\Delta_1$ lists the open assumptions of $D_1$. Its open assumptions with the label $n$ have the formula $B$ by the side condition of ${\to}\mathrm{I}$, so $\Delta_1$ is $\Delta$ with $x_n : B$ added (or $\Delta$ itself, if $D_1$ has no such assumption, and then weakening, @prop:stlc-weakening, adds it). The rule ${\to}\mathrm{I}$ gives $\Delta \vdash \lambda x_n{:}B.M_1 : B \to C$. If $D$ ends with ${\to}\mathrm{E}$, the two premise derivations give $\Delta_1 \vdash M_1 : B \to C$ and $\Delta_2 \vdash M_2 : B$, both contexts are parts of $\Delta$, and weakening and ${\to}\mathrm{E}$ give $\Delta \vdash M_1 M_2 : C$. The step that gives two open assumptions of different formulas different variables keeps $\Delta$ a context.

Part 2 is by induction on the derivation of $\Delta \vdash M : A$, and each typing rule becomes the rule of logic of the same name: var a leaf with the label of the variable, ${\to}\mathrm{I}$ for $\lambda x{:}B.M_1$ the rule ${\to}\mathrm{I}$ with the label of $x$, which discharges the leaves of $x$ and no others, since the labels of different variables differ, and ${\to}\mathrm{E}$ the rule ${\to}\mathrm{E}$. Part 3 holds because each step of one map undoes one step of the other.
:::

::: theorem thm:cuho-curry-howard (Curry-Howard correspondence)
Let $\Gamma = B_1, \dots, B_k$ be formulas. Then $\Gamma \vdash_{\mathrm{i}} A$ if and only if there is a proof term $M$ with $x_1 : B_1, \dots, x_k : B_k \vdash M : A$. In particular $\vdash_{\mathrm{i}} A$ if and only if $A$, read as a type, has a closed term.
:::

::: proof
If $\Gamma \vdash_{\mathrm{i}} A$, take an intuitionistic derivation $D$ of $A$ with open assumptions in $\Gamma$. Part 1 of @prop:cuho-proof-to-term gives $\Delta \vdash M : A$ with the formulas of $\Delta$ in $\Gamma$. Replace each variable of $\Delta$ of the formula $B_i$ by $x_i$; two variables of the same formula become one, which keeps the type of $M$. Weakening adds the $x_i$ that do not occur. Conversely, part 2 turns a term into an intuitionistic derivation of $A$ whose open assumptions have formulas among $B_1, \dots, B_k$.
:::

The correspondence holds for each connective: @sec:cuho-connectives gives the cases of the proof for $\wedge$, $\vee$ and $\bot$. It is the **Curry-Howard correspondence**: formulas are types, intuitionistic derivations are proof terms, and the derivable formulas are the types that have closed terms. Curry saw in 1934 that the types of the combinators $K$ and $S$ are the axioms of the implicational logic of Hilbert [@curry1934], and Howard extended the match to natural deduction with all the connectives in a note of 1969 [@howard1980].

The correspondence turns questions about proofs into questions about terms. @thm:stlc-strong-normalization becomes a theorem about derivations in @sec:cuho-normalization. The question "is $A$ derivable?" becomes "does the type $A$ have a closed term?", the inhabitation problem of @sec:cuho-inhabitation. And Lean, in which a proof of a proposition is a term of the proposition as a type (@def:typ-propositions-as-types), is a system in which this reading is the definition.

::: check chk:cuho-correspondence
1. Give the proof term of the derivation of $p \to (q \to p)$ in the format of F2: `(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))`.
2. Give the derivation of the term $\lambda f{:}p \to q.\lambda x{:}p.f(f x)$, or the rule that fails.
3. How many closed terms of the type $p \to p \to p \to p$ have no redex? How many derivations of the formula that use only ${\to}\mathrm{I}$ and assumptions?
:::
