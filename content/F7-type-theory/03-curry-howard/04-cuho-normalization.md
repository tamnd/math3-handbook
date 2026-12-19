---
title: Normalization of proofs
---

A derivation can prove a formula by a roundabout way: it introduces a connective and then at once takes it apart again. This section calls such a step a detour, shows that removing a detour is a step of reduction of the proof term, and uses the normalization theorems of Chapter 2 to prove that every derivation can be made free of detours. A derivation without detours uses only subformulas of what it proves, and three facts follow: intuitionistic logic is consistent, it has the disjunction property, and the search of @sec:cuho-inhabitation can look at normal terms only.

## Detours

Look at a derivation that ends with ${\to}\mathrm{E}$ whose major premise $A \to B$ was derived by ${\to}\mathrm{I}$. On the left is a derivation $D$ of $B$ from the assumption $A$ with the label $n$, made into a derivation of $A \to B$; on the right is a derivation $E$ of $A$. The rule ${\to}\mathrm{E}$ then gives $B$. But the same $B$ can be derived without the two rules: take $D$, and in place of each leaf $A$ with the label $n$ put a copy of $E$. The result is a derivation of $B$ in which this occurrence of $A \to B$ is gone. On terms, the first derivation is $(\lambda x_n{:}A.M) N$ and the second is $M[x_n := N]$, so the change is a $\beta$-step.

The same happens with the other connectives. A pair that is taken apart at once, $\operatorname{fst} \langle M, N \rangle$, is a derivation of $A$ that derives $A \wedge B$ only to forget $B$; the derivation $M$ of $A$ does the same without the detour. A case on an injection, $\operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$, derives $A \vee B$ from $A$ and then reasons by cases; the first branch with the derivation $M$ of $A$ for $x$ does the same.

There are two more kinds, which come from $\bot$ and $\vee$. In the notation of terms, an *elimination* is a term of one of the forms $M N$, $\operatorname{fst} M$, $\operatorname{snd} M$, $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$ and $\operatorname{abort}_A M$, and $M$ is its *major part*; it is the term of the major premise of the rule. An *introduction* is a term of one of the forms $\lambda x{:}A.M$, $\langle M, N \rangle$, $\operatorname{inl}_B M$ and $\operatorname{inr}_A M$. An elimination $E[M]$ with the major part $M$ says what the elimination does to $M$: for example, $E[M] = M N$ or $E[M] = \operatorname{fst} M$.

::: definition def:cuho-detour (Detour)
A **detour** in a proof term is a subterm of one of three kinds, and each kind has a reduct.

1. An elimination whose major part is an introduction of the same connective. The reducts are
$$ (\lambda x{:}A.M) N \to M[x := N], \qquad \operatorname{fst} \langle M, N \rangle \to M, \qquad \operatorname{snd} \langle M, N \rangle \to N, $$
$$ \operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \to N_1[x := M], $$
and the same for $\operatorname{inr}_A M$ with $N_2[y := M]$. We call them detours of the kinds $\to$, $\wedge$ and $\vee$.
2. An elimination $E[\operatorname{abort}_B M]$ whose major part is an abort, of the kind $\bot$. If $E[\operatorname{abort}_B M]$ has the type $C$, its reduct is $\operatorname{abort}_C M$.
3. An elimination $E[\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2]$ whose major part is a case, of the kind $\vee\mathrm{c}$. Its reduct is $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow E[N_1] \mid \operatorname{inr} y \Rightarrow E[N_2]$, with $x$ and $y$ renamed first if $E$ has them free.

A step $M \to M'$ replaces one detour in $M$ by its reduct. A proof term is *normal* if it has no detour. A derivation has a detour, or is normal, if its proof term has a detour, or is normal.
:::

The steps of the third kind are the *commuting conversions*. A derivation with ${\vee}\mathrm{E}$ derives $C$ twice, once in each branch, and then eliminates $C$ below the rule; the conversion moves the elimination up into the two branches, where it may meet the introduction of $C$ and form a detour of the first kind. Without these steps, a normal term could still introduce a connective in a branch of a case and eliminate it below the case, and the subformula property below would fail. The second kind does the same for ${\bot}\mathrm{E}$: a derivation that derives $B$ from $\bot$ and then eliminates $B$ can derive the result from $\bot$ at once.

Each step keeps the type: for the first kind the proof is that of @thm:stlc-subject-reduction with the substitution lemma @prop:stlc-substitution, and for the other two kinds the reduct is typed by the same rules as the term, in the other order. So a step turns a proof term of $A$ into a proof term of $A$, and by @thm:cuho-curry-howard a derivation of $A$ into another derivation of $A$ from the same open assumptions or fewer.

@fig:cuho-detour shows a detour of the kind $\wedge$. The derivation forms the pair $\langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$ of $q \wedge p$ and takes its first half, which is $\operatorname{snd} x_1$. The normal derivation takes the second half of $x_1$ at once.

::: figure fig:cuho-detour {fig=f7-cuho-detour width=1.0}
A detour and its removal. On the left, the derivation of $p \wedge q \to q$ with the proof term $\lambda x_1{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$: the rule ${\wedge}\mathrm{I}$ forms $q \wedge p$, and the rule ${\wedge}\mathrm{E}$ under it takes $q$ out again. The two rules of the detour are marked. On the right, the normal derivation after one step, with the proof term $\lambda x_1{:}p \wedge q.\operatorname{snd} x_1$; the branch that derived $p$ is gone.
:::

## The normalizer

The normalizer contracts the leftmost outermost detour until no detour is left, as the reducer of Chapter 1 does with $\beta$-redexes, and it prints the kind of each detour.

::: algorithm alg:cuho-normalize (Normalize a proof term)
Input: a proof term $M$ with $\Gamma \vdash M : A$, and a limit on the number of steps. Output: the terms of a reduction from $M$, with the kind of each step.

1. If $M$ is a detour, replace it by its reduct, as in @def:cuho-detour; the reduct of the kind $\bot$ uses the type of $M$, which the context $\Gamma$ gives.
2. Otherwise, find the leftmost outermost detour in the parts of $M$, with $\Gamma$ extended by the bound variable when the search goes under a $\lambda$ or into a branch of a case, and replace it.
3. Repeat until there is no detour, or until the limit is reached.
:::

```go file=examples/F7/cuho/normalize.go region=cuho-detour
// contract gives the reduct of m if m is a detour, with the kind of the detour: an introduction followed by the
// elimination of the same connective (→, ∧, ∨), an elimination of the conclusion of ⊥E (⊥), or an elimination of
// the conclusion of ∨E (∨c, a commuting conversion). The context g gives the types of the free variables.
func contract(g Context, m *Term) (*Term, string) {
    if !elim(m) {
        return nil, ""
    }
    p := m.M
    switch {
    case m.Kind == App && p.Kind == Lam:
        return Subst(p.M, p.X, m.N), "→"
    case m.Kind == Fst && p.Kind == Pair:
        return p.M, "∧"
    case m.Kind == Snd && p.Kind == Pair:
        return p.N, "∧"
    case m.Kind == Case && p.Kind == Inl:
        return Subst(m.N, m.X, p.M), "∨"
    case m.Kind == Case && p.Kind == Inr:
        return Subst(m.P, m.Y, p.M), "∨"
    case p.Kind == Abort:
        a, err := TypeOf(g, m)
        if err != nil {
            panic(err)
        }
        return &Term{Kind: Abort, T: a, M: p.M}, "⊥"
    case p.Kind == Case:
        // E[case M of inl x ⇒ N | inr y ⇒ P] becomes case M of inl x ⇒ E[N] | inr y ⇒ E[P]; x and y are renamed
        // first if E has them free.
        avoid := FreeVars(m)
        c := *p
        if avoid[c.X] {
            z := fresh(c.X, avoid)
            c.N, c.X = Subst(c.N, c.X, Va(z)), z
        }
        if avoid[c.Y] {
            z := fresh(c.Y, avoid)
            c.P, c.Y = Subst(c.P, c.Y, Va(z)), z
        }
        e1, e2 := *m, *m
        e1.M, e2.M = c.N, c.P
        c.N, c.P = &e1, &e2
        return &c, "∨c"
    }
    return nil, ""
}

// Step contracts the leftmost outermost detour of m. It gives the reduct, the kind of the detour and its path, a
// string of 1, 2 and 3 for the parts M, N and P; ok is false if m is normal.
func Step(g Context, m *Term) (r *Term, kind, path string, ok bool) {
    if r, kind := contract(g, m); r != nil {
        return r, kind, "", true
    }
    parts := []**Term{&m.M, &m.N, &m.P}
    for i, q := range parts {
        if *q == nil {
            continue
        }
        h := g
        switch {
        case m.Kind == Lam && i == 0:
            h = g.extend(m.X, m.T)
        case m.Kind == Case && i > 0:
            s, err := TypeOf(g, m.M)
            if err != nil {
                panic(err)
            }
            if i == 1 {
                h = g.extend(m.X, s.A)
            } else {
                h = g.extend(m.Y, s.B)
            }
        }
        if s, kind, path, ok := Step(h, *q); ok {
            c := *m
            *([]**Term{&c.M, &c.N, &c.P}[i]) = s
            return &c, kind, fmt.Sprint(i+1) + path, true
        }
    }
    return m, "", "", false
}

// Normalize contracts detours, leftmost outermost first, until none is left or limit steps are done. It gives the
// terms of the reduction and the kinds of the steps.
func Normalize(g Context, m *Term, limit int) ([]*Term, []string, bool) {
    terms, kinds := []*Term{m}, []string{}
    for len(kinds) < limit {
        r, kind, _, ok := Step(g, m)
        if !ok {
            return terms, kinds, true
        }
        m = r
        terms, kinds = append(terms, m), append(kinds, kind)
    }
    return terms, kinds, false
}
```

`ExampleTrace` prints two reductions. The first has a detour of the kind $\to$ and one of the kind $\wedge$; the second starts with a commuting conversion, which makes two detours of the kind $\to$ out of one application of a case:

```text
0  → detour   λz:p ∧ (p → q).(λx:p.snd z x) (fst ⟨fst z, snd z⟩)
1  ∧ detour   λz:p ∧ (p → q).snd z (fst ⟨fst z, snd z⟩)
2  normal     λz:p ∧ (p → q).snd z (fst z)
0  ∨c detour  λz:p ∨ p.λw:q.(case z of inl x ⇒ λv:q.⟨x, v⟩ | inr y ⇒ λv:q.⟨y, w⟩) w
1  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ (λv:q.⟨x, v⟩) w | inr y ⇒ (λv:q.⟨y, w⟩) w
2  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ (λv:q.⟨y, w⟩) w
3  normal     λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ ⟨y, w⟩
```

In the first, the normal term says: apply the second half of $z$, a proof of $p \to q$, to the first half. The detour formed a pair of the two halves of $z$ and took it apart again. The command `cuho -normalize` prints the same trace for any closed term; with the term $\lambda f{:}\bot.\operatorname{fst} (\operatorname{abort}_{p \wedge q} f)$ it makes one step of the kind $\bot$ to $\lambda f{:}\bot.\operatorname{abort}_p f$.

## Normalization

::: theorem thm:cuho-normalization (Normalization of proofs)
1. In the fragment without $\vee$, every proof term is strongly normalizing: there is no infinite sequence of steps from it.
2. Every proof term has a normal form: some sequence of steps from it ends in a normal term [@prawitz1965].
:::

So every intuitionistic derivation can be turned into a normal derivation of the same formula from the same open assumptions or fewer. We prove part 1 and take part 2 from Prawitz.

::: proof
Part 1 is Tait's proof of @thm:stlc-strong-normalization with the products of @exr:stlc-products, and with two changes for $\bot$. Let $\mathrm{Red}_\bot = \mathrm{SN}$, as for an atom, and call a term *neutral* if it is not an abstraction, not a pair and not an abort. The proofs of CR1 to CR3 for $A \to B$ and for $A \wedge B$ then go through as before: in the case of CR3, an application $M N$ or a projection $\operatorname{fst} M$ of a neutral $M$ has no step at the root, since only an introduction or an abort at the head makes a detour at the root. The variables are neutral and so reducible, as before. It remains to add the case ${\bot}\mathrm{E}$ to @thm:stlc-tait: if $M = \operatorname{abort}_A P$ with $\Gamma \vdash P : \bot$, then $P[\vec{x} := \vec{N}] \in \mathrm{Red}_\bot = \mathrm{SN}$ by the induction hypothesis, and @lem:cuho-abort gives $M[\vec{x} := \vec{N}] \in \mathrm{Red}_A$. Then every term is reducible, and so in SN by CR1.

Part 2 is the normalization theorem of Prawitz for intuitionistic natural deduction, which includes the commuting conversions. Prawitz removes at each stage a detour of the largest degree, as in Turing's proof of @thm:stlc-weak-normalization, and to count the commuting conversions he measures chains of conclusions of ${\vee}\mathrm{E}$, called segments, in place of single formulas [@prawitz1965].
:::

::: lemma lem:cuho-abort (An abort of a normalizing term is reducible)
In the fragment without $\vee$, if $P \in \mathrm{SN}$ has the type $\bot$, then $\operatorname{abort}_A P \in \mathrm{Red}_A$ for every formula $A$.
:::

::: proof
By induction on $A$. A one-step reduct of $\operatorname{abort}_A P$ is $\operatorname{abort}_A P'$ with $P \to P'$, or $\operatorname{abort}_A Q$ if $P = \operatorname{abort}_\bot Q$, a detour of the kind $\bot$ at the root. In both cases the new term $P'$ or $Q$ has a smaller pair $(\nu, |\cdot|)$ in the order of first $\nu$ and then the size, since $\nu(Q) \le \nu(P)$ and $Q$ is smaller than $P$.

If $A$ is an atom or $\bot$, we must show $\operatorname{abort}_A P \in \mathrm{SN}$. By induction on the pair of $P$, each one-step reduct is in SN, so $\operatorname{abort}_A P$ is in SN.

If $A = B \to C$, let $N \in \mathrm{Red}_B$; we show $(\operatorname{abort}_A P) N \in \mathrm{Red}_C$ by CR3 for $C$, since this application is neutral. Here $N \in \mathrm{SN}$ by CR1, and we use induction on $\nu(N)$ and the pair of $P$. Its one-step reducts are: the reduct $\operatorname{abort}_C P$ of the detour at the root, which is in $\mathrm{Red}_C$ by the induction hypothesis on the type; and the terms $(\operatorname{abort}_A P') N$, $(\operatorname{abort}_A Q) N$ and $(\operatorname{abort}_A P) N'$, which are in $\mathrm{Red}_C$ by the induction on $\nu(N)$ and the pair of $P$, with CR2 for $N'$. If $A = B \wedge C$, the same argument applies to $\operatorname{fst} (\operatorname{abort}_A P)$ and $\operatorname{snd} (\operatorname{abort}_A P)$.
:::

The commuting conversions are the reason for the split in the theorem. Strong normalization also holds with them, but the proof needs more than Tait's method as Chapter 2 gives it: the reducible terms of $A \vee B$ must be defined through the case terms that take them apart, and Girard gives the proof in this form [@girard1989]. The tests of the package check the theorem on examples without $\vee$: `TestNormalize` takes 400 random formulas without $\vee$, builds a detour from the term of each one that has a term, reduces it to a normal form, and checks that each step keeps the type. The formulas have no $\vee$, so the test does not reach the commuting conversions of part 2.

## The shape of a normal term

Write $S$ for a *spine*, a variable with a list of eliminations that are not cases and not aborts:
$$ S ::= x \mid S N \mid \operatorname{fst} S \mid \operatorname{snd} S. $$
In $S = x\,E_1 \cdots E_k$, the variable $x$ is the *head* of the spine.

::: lemma lem:cuho-normal-shape (Shape of normal terms)
Every normal proof term is of one of the forms
$$ N ::= \lambda x{:}A.N \mid \langle N, N \rangle \mid \operatorname{inl}_B N \mid \operatorname{inr}_A N \mid S \mid \operatorname{abort}_A S \mid \operatorname{case} S \operatorname{of} \operatorname{inl} x \Rightarrow N \mid \operatorname{inr} y \Rightarrow N, $$
where the arguments $N$ in the spines are normal too.
:::

::: proof
By induction on the normal term $M$. If $M$ is a variable or an introduction, it has one of the forms, and its parts are normal. If $M$ is an elimination, its major part $P$ is normal. It is not an introduction, since then $M$ would be a detour of the first kind (a typed term cannot eliminate an introduction of another connective). It is not an abort or a case, since then $M$ would be a detour of the second or third kind. So by the induction hypothesis $P$ is a spine, and $M$ is a longer spine, or $\operatorname{abort}_A P$, or a case on $P$.
:::

The lemma says that a normal term is built in two layers. Below, from the outside in, come introductions and cases; above them, at the leaves, come spines, which start from a variable and only take apart. In a derivation, the spine is a path from an assumption down through elimination rules, and the introductions come below it. Prawitz called such a path a branch, and the lemma says that on each branch all the eliminations come before all the introductions.

## The subformula property

::: theorem thm:cuho-subformula (Subformula property)
Let $\Gamma \vdash N : A$ with $N$ normal. Then the type of each subterm of $N$, in the context in which it occurs, is a subformula of $A$ or of a formula of $\Gamma$. In particular each formula in a normal derivation of $A$ is a subformula of $A$ or of an open assumption.
:::

So normal terms have the **subformula property**: a normal derivation uses no formula that is not a part of its conclusion or of its open assumptions. The [[subformula|subformulas]] are those of F2: the set $\operatorname{Sub}(A)$ contains $A$ and, if $A$ is $B \wedge C$, $B \vee C$ or $B \to C$, the sets $\operatorname{Sub}(B)$ and $\operatorname{Sub}(C)$.

::: proof
We first prove, for a spine $S$ with $\Gamma \vdash S : B$, that $B$ is a subformula of the type of the head of $S$. This is by induction on $S$: the type of $S N$ is the right side of the type of $S$, and the type of $\operatorname{fst} S$ or $\operatorname{snd} S$ is a half of the type of $S$.

Now we prove the theorem by induction on $N$, using the forms of @lem:cuho-normal-shape. If $N = \lambda x{:}B.N_1$ with $A = B \to C$, the types in $N_1$ are, by the induction hypothesis, subformulas of $C$, of $B$ or of $\Gamma$, and $B$ and $C$ are subformulas of $A$. Pairs and injections are the same. If $N$ is a spine $x\,E_1 \cdots E_k$, the head has the type $\Gamma(x)$, and each prefix $x\,E_1 \cdots E_i$ has a subformula of $\Gamma(x)$ as its type. An argument $N_i$ in $E_i$ has as its type the left side $D$ of the type $D \to D'$ of the prefix before it, so by the induction hypothesis the types in $N_i$ are subformulas of $D$ or of $\Gamma$, and $D$ is a subformula of $\Gamma(x)$. If $N = \operatorname{abort}_A S$, the types in $S$ are subformulas of $\Gamma$ by the case of the spine, and the type of $N$ is $A$ itself. If $N = \operatorname{case} S \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$, then $S$ has a type $B \vee C$ in $\operatorname{Sub}$ of a formula of $\Gamma$, and the types in $N_1$ are subformulas of $A$, of $B$ or of $\Gamma$ by the induction hypothesis; $B$ is a subformula of $B \vee C$. The same holds for $N_2$.
:::

The proof uses the shape of normal terms in one place: in the case of the spine, the type comes from the head, not from the conclusion. Without the commuting conversions the proof fails at this place, since the major part of an elimination could be a case whose type is not a subformula of anything. The derivation of @fig:cuho-detour shows the failure for a detour of the first kind: $q \wedge p$ is not a subformula of $p \wedge q \to q$, though $p$ and $q$ are.

## Consistency and the disjunction property

::: proposition prop:cuho-consistency (Consistency)
There is no closed proof term of $\bot$. So $\nvdash_{\mathrm{i}} \bot$: intuitionistic logic is consistent.
:::

::: proof
Let $\vdash M : \bot$. By @thm:cuho-normalization, $M$ has a normal form $N$, and $\vdash N : \bot$. By @lem:cuho-normal-shape, $N$ is an introduction, a spine, an abort of a spine or a case on a spine. It is not an introduction, since no introduction has the type $\bot$. In the other three forms, $N$ is $S$, $\operatorname{abort}_\bot S$ or a case on $S$, for a spine $S$ that is not inside a $\lambda$ or a branch of $N$. The head of $S$ is a variable, and since $S$ is not under any binder of $N$, the head is free in $N$. So $N$ is not closed, which is a contradiction.
:::

::: proposition prop:cuho-disjunction (Disjunction property)
If $\vdash_{\mathrm{i}} A \vee B$, then $\vdash_{\mathrm{i}} A$ or $\vdash_{\mathrm{i}} B$.
:::

::: proof
Take a closed term of $A \vee B$ and its normal form $N$. As in the last proof, $N$ is not a spine, an abort or a case, since these have a free variable. So $N$ is an introduction of the type $A \vee B$, that is, $\operatorname{inl}_B N_1$ with $\vdash N_1 : A$ or $\operatorname{inr}_A N_2$ with $\vdash N_2 : B$. By @thm:cuho-curry-howard, $\vdash_{\mathrm{i}} A$ in the first case and $\vdash_{\mathrm{i}} B$ in the second.
:::

The **disjunction property** is the BHK reading of $\vee$ come true: a proof of $A \vee B$ tells which side holds, and the normal form of the proof shows which. Classical logic does not have it: $\vdash p \vee \neg p$ classically, but neither $p$ nor $\neg p$ is derivable, since each is false under one valuation. So the proposition gives one more proof that $\nvdash_{\mathrm{i}} p \vee \neg p$.

The proof also gives a method. To find which side of a closed proof of $A \vee B$ holds, normalize it and look at the outermost constructor. The term $(\lambda x{:}p \to p.\operatorname{inl}_q x)(\lambda y{:}p.y)$ has the type $(p \to p) \vee q$, and one step of the kind $\to$ gives $\operatorname{inl}_q (\lambda y{:}p.y)$, so the left side holds and $\lambda y{:}p.y$ proves it.

::: check chk:cuho-normalization
1. Which kind of detour is $\operatorname{snd} (\operatorname{abort}_{p \wedge q} f)$, and what is its reduct?
2. Normalize $\lambda a{:}p.\lambda b{:}q.(\lambda x{:}p \wedge q.\langle \operatorname{snd} x, \operatorname{fst} x \rangle) \langle a, b \rangle$, and give the kind of each step.
3. Is the term $\lambda x{:}p \vee q.\operatorname{case} x \operatorname{of} \operatorname{inl} y \Rightarrow \operatorname{inr}_q y \mid \operatorname{inr} z \Rightarrow \operatorname{inl}_p z$ normal? Is $\operatorname{case} x \operatorname{of} \operatorname{inl} y \Rightarrow y \mid \operatorname{inr} z \Rightarrow z$ in the context $x : p \vee p$ normal?
:::
