---
title: Natural deduction and sequents
---

This section translates the proof terms of Chapter 3, that is the derivations of natural deduction, into derivations of LJ + Cut, and back. The two calculi derive the same sequents. The translation also shows where cuts come from: an elimination whose major premise is not an assumption becomes a cut, and a detour becomes a cut on a formula that a right rule introduced in the step before.

Throughout, $\Gamma = A_1, \ldots, A_n$ and $g$ is a context $x_1 : A_1, \ldots, x_n : A_n$ of distinct variables, so that the proof terms $M$ with $g \vdash M : C$ are the derivations of $C$ from the assumptions $\Gamma$ (@thm:cuho-curry-howard).

## From terms to sequents

An introduction becomes the right rule for its connective. An elimination $E[N]$ with the major part $N$ of type $A$ (in the notation of @sec:cuho-normalization) becomes the left rule for $A$. If $N$ is a variable $y$, then $A$ is on the left side already and the left rule acts on it. Otherwise the derivation of $N$ gives $\Gamma \Rightarrow A$, and a cut on $A$ puts $A$ on the left.

::: theorem thm:cutel-translation (Natural deduction and LJ)
1. If $g \vdash M : C$, then $\Gamma \Rightarrow C$ has a derivation in LJ + Cut with one cut for each elimination of $M$ whose major part is not a variable.
2. If $\Gamma \Rightarrow C$ has a derivation in LJ + Cut, then $g \vdash M : C$ for a proof term $M$, and if the derivation has no cut, $M$ is normal.

So $\Gamma \Rightarrow C$ is derivable in LJ + Cut if and only if $C$ has an intuitionistic derivation from $\Gamma$.
:::

::: proof
Part 1, by induction on $M$. A variable of type $C$ gives $\Gamma \Rightarrow C$ with $C$ in $\Gamma$, which @lem:cutel-identity derives. If $M = \lambda x{:}A.N$, the induction hypothesis gives $\Gamma, A \Rightarrow B$ from $N$, and $\mathrm{R}{\to}$ gives $\Gamma \Rightarrow A \to B$. Pairs and injections go the same way, by $\mathrm{R}{\wedge}$, $\mathrm{R}{\vee}_1$ and $\mathrm{R}{\vee}_2$.

Let $M = E[N]$ be an elimination whose major part $N$ is a variable $y : A$, so that $\Gamma = \Gamma', A$. If $M = y P$ with $A = B \to C$, the induction hypothesis gives $\Gamma \Rightarrow B$ from $P$, @lem:cutel-identity gives $\Gamma', C \Rightarrow C$, and $\mathrm{L}{\to}$ gives $\Gamma \Rightarrow C$. If $M = \operatorname{fst} y$ with $A = C \wedge B$, then $\mathrm{L}{\wedge}$ on the identity $\Gamma', C, B \Rightarrow C$ gives $\Gamma \Rightarrow C$, and $\operatorname{snd} y$ is the same. If $M = \operatorname{abort}_C y$, then $A = \bot$ and $\mathrm{L}{\bot}$ gives $\Gamma \Rightarrow C$. If $M = \operatorname{case} y \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} z \Rightarrow N_2$ with $A = B_1 \vee B_2$, the induction hypothesis gives $\Gamma, B_1 \Rightarrow C$ and $\Gamma, B_2 \Rightarrow C$; then $\mathrm{L}{\vee}$ gives $\Gamma, A \Rightarrow C$, with two copies of $A$, and contraction (@thm:cutel-admissible) gives $\Gamma \Rightarrow C$.

If the major part $N$ is not a variable, the induction hypothesis gives $\Gamma \Rightarrow A$ from $N$. The construction of the previous paragraph, with a new copy of $A$ in place of $y$, gives $\Gamma, A \Rightarrow C$; the derivations it takes from the other parts of $M$ get the extra $A$ by weakening (@lem:cutel-weaken). A cut on $A$ gives $\Gamma \Rightarrow C$. This is the only place where a cut is made. The proof uses contraction and weakening, which @thm:cutel-admissible and @lem:cutel-weaken give for LJ; the same proofs work in LJ with the cut rule, since the cut rule has the same context in its premises and its conclusion.

Part 2, by induction on the derivation, with a term for each rule. $\mathrm{Ax}$ gives a variable of $g$ of the type $p$, and $\mathrm{L}{\bot}$ gives $\operatorname{abort}_C y$ for a variable $y : \bot$. The right rules give the introductions. For the left rules, let $y : A$ be a variable of $g$ for the principal formula, and $g'$ the context $g$ without it. If the premise of $\mathrm{L}{\wedge}$, with $A = B \wedge D$, has the term $N$ in $g', x_1 : B, x_2 : D$, take $N[x_1 := \operatorname{fst} y][x_2 := \operatorname{snd} y]$. If the premises of $\mathrm{L}{\vee}$ have the terms $N_1$ and $N_2$, take $\operatorname{case} y \operatorname{of} \operatorname{inl} x_1 \Rightarrow N_1 \mid \operatorname{inr} x_2 \Rightarrow N_2$. If the premises of $\mathrm{L}{\to}$, with $A = B \to D$, have the terms $S$ in $g$ and $N$ in $g', x : D$, take $N[x := y S]$. A cut on $D$ with the premise terms $N$ in $g$ and $P$ in $g, x : D$ gives $(\lambda x{:}D.P) N$. Each term has the type $C$ by the typing rules of Chapter 3 and the substitution lemma (@prop:stlc-substitution).

If the derivation has no cut, every elimination that this construction makes is $\operatorname{fst} y$, $\operatorname{snd} y$, $y S$, a case on $y$ or an abort of $y$, with a variable $y$ as its major part, and the substitutions put only terms $\operatorname{fst} y$, $\operatorname{snd} y$ and $y S$ in place of variables. So the major part of every elimination of $M$ is a variable or an elimination of the first three kinds, never an introduction, a case or an abort, and $M$ has no detour (@def:cuho-detour).

The last sentence of the theorem follows from parts 1 and 2 and @thm:cuho-curry-howard.
:::

The first part is the function `FromTerm`:

```go file=examples/F7/seq/translate.go region=cutel-from-nd
// FromTerm turns a proof term m of type C in the context g, a natural deduction derivation written as a term, into
// a derivation of Γ ⇒ C in LJ, where Γ lists the types of g. An introduction becomes a right rule, and an
// elimination becomes the left rule for its major premise. If the major premise is not a variable, a cut on its
// type comes first, so that every detour of m becomes a cut on a formula that a right rule made in the step before.
func FromTerm(g cuho.Context, m *cuho.Term) (*Deriv, error) {
    if _, err := cuho.TypeOf(g, m); err != nil {
        return nil, err
    }
    return fromTerm(g, m), nil
}

// fromTerm is FromTerm for a term that has a type in g, and so has each of its parts.
func fromTerm(g cuho.Context, m *cuho.Term) *Deriv {
    gamma := make([]*P, len(g))
    for i, b := range g {
        gamma[i] = b.Type
    }
    c, _ := cuho.TypeOf(g, m)
    ext := func(x string, a *P) cuho.Context {
        return append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: a})
    }
    switch m.Kind {
    case cuho.Var:
        return Id(without(gamma, c), c)
    case cuho.Lam:
        return mk(gamma, c, RImp, nil, fromTerm(ext(m.X, m.T), m.M))
    case cuho.Pair:
        return mk(gamma, c, RAnd, nil, fromTerm(g, m.M), fromTerm(g, m.N))
    case cuho.Inl:
        return mk(gamma, c, ROr1, nil, fromTerm(g, m.M))
    case cuho.Inr:
        return mk(gamma, c, ROr2, nil, fromTerm(g, m.M))
    }
    // an elimination: the left rule for its major premise, of type a. If the major premise is a variable, a is in Γ
    // and the left rule acts on it. Otherwise a cut on a comes first, whose right premise Γ, a ⇒ C ends with the
    // left rule.
    a, _ := cuho.TypeOf(g, m.M)
    if m.M.Kind == cuho.Var {
        return left(g, gamma, m, a, c, false)
    }
    return mk(gamma, c, Cut, a, fromTerm(g, m.M), left(g, with(gamma, a), m, a, c, true))
}

// left gives a derivation of Γ ⇒ C, with a in Γ, that ends with the left rule for a, for the elimination m whose
// major premise has the type a. Its other premises come from the parts of m. The left rules of LJ drop the formula
// they act on, except L→ in its left premise, so a case takes a second copy of a and contracts it afterwards. If
// cut is true, a is the cut formula, which g does not have, and the derivations of the parts are weakened by a.
func left(g cuho.Context, gamma []*P, m *cuho.Term, a, c *P, cut bool) *Deriv {
    rest := without(gamma, a)
    sub := func(x string, b *P, n *cuho.Term) *Deriv {
        h := g
        if x != "" {
            h = append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: b})
        }
        d := fromTerm(h, n)
        if cut {
            d = Weaken(d, a)
        }
        return d
    }
    switch m.Kind {
    case cuho.App: // L→ from Γ ⇒ A and Γ', C ⇒ C
        return mk(gamma, c, LImp, a, sub("", nil, m.N), Id(rest, c))
    case cuho.Fst: // L∧ from Γ', A, B ⇒ A
        return mk(gamma, c, LAnd, a, Weaken(Id(rest, a.A), a.B))
    case cuho.Snd:
        return mk(gamma, c, LAnd, a, Id(with(rest, a.A), a.B))
    case cuho.Case: // L∨ on a second copy of a, from Γ, A ⇒ C and Γ, B ⇒ C, then contraction
        d := mk(with(gamma, a), c, LOr, a, sub(m.X, a.A, m.N), sub(m.Y, a.B, m.P))
        return Contract(d, a)
    }
    return mk(gamma, c, LBot, nil) // abort
}
```

The second part is the function `ToTerm` of the file `translate.go`, which follows the proof rule by rule and names the new variables $x_1$, $x_2$, ... in the order in which it meets them.

## A cut is a detour

Take the term $\lambda x{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x, \operatorname{fst} x \rangle$ of @fig:cuho-detour. Its elimination $\operatorname{fst}$ has the pair as its major part, so the translation makes one cut, on the type $q \wedge p$ of the pair. The command `seq -cut` translates a closed term and prints the derivation:

```text
R→   ⇒ p ∧ q → q
  Cut  p ∧ q ⇒ q   cut formula q ∧ p
    R∧   p ∧ q ⇒ q ∧ p
      L∧   p ∧ q ⇒ q
        Ax   p, q ⇒ q
      L∧   p ∧ q ⇒ p
        Ax   p, q ⇒ p
    L∧   p ∧ q, q ∧ p ⇒ q
      Ax   p ∧ q, q, p ⇒ q
rules 9, cuts 1
```

The left premise of the cut ends with $\mathrm{R}{\wedge}$, the introduction of $q \wedge p$, and the right premise ends with $\mathrm{L}{\wedge}$ acting on $q \wedge p$, the elimination. In general, a detour of the first kind (@def:cuho-detour) is an elimination whose major part is an introduction of the same connective, so its cut has a left premise that ends with the right rule for the cut formula and a right premise that ends with the left rule for it. @sec:cutel-hauptsatz calls such a cut *principal*, and removes it by cuts on the parts of the cut formula, as a reduction step removes the detour.

Not every cut is a detour. The term $\lambda x{:}(p \to q) \wedge (p \to r).\lambda y{:}p.\langle \operatorname{fst} x\, y, \operatorname{snd} x\, y \rangle$ is normal, but its two applications have the major parts $\operatorname{fst} x$ and $\operatorname{snd} x$, which are not variables, and `seq -cut` makes a derivation of $21$ rules with two cuts, on $p \to q$ and on $p \to r$. Their left premises end with $\mathrm{L}{\wedge}$, not with a right rule. Removing them gives a derivation of $11$ rules whose term is the same normal term. The left rules of the sequent calculus can only act on formulas of the left side, while an elimination of natural deduction can act on the conclusion of another elimination; the cuts of the translation make up for this difference.

In the other direction, part 2 of the theorem reads a cut on $D$ as the redex $(\lambda x{:}D.P) N$, a detour of the kind $\to$. So the cut-free derivations of LJ give the normal terms, and the cuts give the detours, up to the cuts that the translation makes for the reason above.

::: check chk:cutel-translation
1. How many cuts does the translation make for the term $\lambda x{:}p \to q.\lambda y{:}q \to r.\lambda z{:}p.y (x z)$? Why?
2. Which term does part 2 of @thm:cutel-translation give for the derivation of $p \wedge q \Rightarrow q \wedge p$ of @sec:cutel-sequents, with $x_1 : p \wedge q$?
3. A derivation ends with a cut on $p \to p$ whose premises derive $\Rightarrow p \to p$ and $p \to p \Rightarrow p \to p$. Which redex does part 2 give for it?
:::
