---
title: Cut elimination
---

This section proves Gentzen's Hauptsatz, the main theorem of his paper [@gentzen1935]: every sequent that LJ + Cut derives, LJ derives without the cut. The proof is a program that takes cuts out of a derivation one at a time, and the program shows the cost: a derivation can grow exponentially when its cuts are removed.

::: theorem thm:cutel-hauptsatz (Hauptsatz, Gentzen)
If a sequent is derivable in LJ + Cut, it is derivable in LJ.
:::

The theorem is **cut elimination**. Its heart is a lemma about one cut whose premises have no cut. We measure a formula $D$ by its number $|D|$ of connectives, and a derivation $d$ by its height $h(d)$ (@def:cutel-height).

::: lemma lem:cutel-cut (One cut)
If $d_1$ derives $\Gamma \Rightarrow D$ and $d_2$ derives $\Gamma, D \Rightarrow C$ in LJ, then $\Gamma \Rightarrow C$ is derivable in LJ.
:::

::: proof
Induction on the pair $(|D|, h(d_1) + h(d_2))$ in the lexicographic order: the claim may be used for a cut formula with fewer connectives and any heights, and for the same cut formula with a smaller sum of heights. There are three cases.

*Case 1: $d_1$ ends with an axiom or a left rule.* Then $D$ plays no part in the last rule of $d_1$, and the cut moves up into $d_1$. If $d_1$ is the axiom $\Gamma', p \Rightarrow p$, then $D = p$ is in $\Gamma$, and contraction (@thm:cutel-admissible) turns $\Gamma, D \Rightarrow C$ into $\Gamma \Rightarrow C$. If $d_1$ is $\mathrm{L}{\bot}$, then $\bot$ is in $\Gamma$ and $\Gamma \Rightarrow C$ is an instance of $\mathrm{L}{\bot}$. If $d_1$ ends with $\mathrm{L}{\wedge}$ on $A \wedge B$, with $\Gamma = \Gamma', A \wedge B$, its premise derives $\Gamma', A, B \Rightarrow D$, and inversion (@prop:cutel-inversion) turns $d_2$ into a derivation of $\Gamma', A, B, D \Rightarrow C$ that is no higher. The induction hypothesis, with a smaller sum of heights, gives $\Gamma', A, B \Rightarrow C$, and $\mathrm{L}{\wedge}$ gives $\Gamma \Rightarrow C$. The rules $\mathrm{L}{\vee}$ and $\mathrm{L}{\to}$ go the same way: cut each premise whose right side is $D$ against $d_2$ inverted to match, and keep the left premise of $\mathrm{L}{\to}$ as it is.

*Case 2: $d_1$ ends with a right rule, and $d_2$ does not end with a left rule that acts on $D$.* Now $D$ is compound, and the cut moves up into $d_2$. If $d_2$ is an axiom, its atom $C$ is in $\Gamma, D$ and is not $D$, so it is in $\Gamma$ and $\Gamma \Rightarrow C$ is an axiom; $\mathrm{L}{\bot}$ is the same. If $d_2$ ends with a right rule, cut $d_1$ against each premise, after weakening $d_1$ by $A$ for the premise $\Gamma, D, A \Rightarrow B$ of $\mathrm{R}{\to}$, and apply the rule. If $d_2$ ends with a left rule on a formula $E$ of $\Gamma$, each premise still has $D$ on the left; cut it against $d_1$ inverted to the left side of that premise (or $d_1$ itself, for the left premise of $\mathrm{L}{\to}$), and apply the rule. In each of these cuts the cut formula is $D$, the derivation from $d_1$ is no higher than $d_1$, and the premise of $d_2$ is lower than $d_2$.

*Case 3: $d_1$ ends with the right rule for $D$ and $d_2$ ends with the left rule for $D$.* The cut is *principal*, and we replace it by cuts on the parts of $D$.

If $D = A \wedge B$, the premises of $d_1$ derive $\Gamma \Rightarrow A$ and $\Gamma \Rightarrow B$, and the premise of $d_2$ derives $\Gamma, A, B \Rightarrow C$. A cut on $A$, between $\Gamma, B \Rightarrow A$ (weakening) and $\Gamma, B, A \Rightarrow C$, gives $\Gamma, B \Rightarrow C$, and a cut on $B$ with $\Gamma \Rightarrow B$ gives $\Gamma \Rightarrow C$. Both cut formulas have fewer connectives than $D$.

If $D = A \vee B$ and $d_1$ ends with $\mathrm{R}{\vee}_1$, its premise derives $\Gamma \Rightarrow A$, and a cut on $A$ with the left premise $\Gamma, A \Rightarrow C$ of $d_2$ gives $\Gamma \Rightarrow C$. The rule $\mathrm{R}{\vee}_2$ is the same with $B$.

If $D = A \to B$, the premise of $d_1$ derives $\Gamma, A \Rightarrow B$, and the premises of $d_2$ derive $\Gamma, A \to B \Rightarrow A$ and $\Gamma, B \Rightarrow C$. Three cuts replace the one on $D$:

1. a cut on $D$ between $d_1$ and the left premise of $d_2$ gives $\Gamma \Rightarrow A$; the cut formula is the same, but the premise of $d_2$ is lower than $d_2$;
2. a cut on $A$ between this derivation of $\Gamma \Rightarrow A$ and the premise $\Gamma, A \Rightarrow B$ of $d_1$ gives $\Gamma \Rightarrow B$;
3. a cut on $B$ between $\Gamma \Rightarrow B$ and the right premise $\Gamma, B \Rightarrow C$ of $d_2$ gives $\Gamma \Rightarrow C$.

The second and third cuts have premises of any height, which the induction allows since $|A| < |D|$ and $|B| < |D|$. The induction hypothesis removes each cut in turn.
:::

@fig:cutel-principal draws the case of an implication. It is the step of the proof in which the cut formula becomes smaller. Like cases 1 and 2, it can make the derivation larger: the derivation $d_1$ is used twice, once in the first new cut and once, through its premise, in the second.

::: figure fig:cutel-principal {fig=f7-cutel-principal width=1.0}
The principal cut on $A \to B$. Top, the cut: its left premise $d_1$ ends with $\mathrm{R}{\to}$ from a derivation $f_1$ of $\Gamma, A \Rightarrow B$, and its right premise $d_2$ ends with $\mathrm{L}{\to}$ from derivations $e_1$ of $\Gamma, A \to B \Rightarrow A$ and $e_2$ of $\Gamma, B \Rightarrow C$. Bottom, the three cuts of the proof of @lem:cutel-cut that replace it: the cut on $A \to B$ again, but against the lower premise $e_1$; then a cut on $A$ with $f_1$; then a cut on $B$ with $e_2$. Each cut has its cut formula next to its name.
:::

::: proof (of @thm:cutel-hauptsatz)
Induction on the number of cuts. If a derivation has a cut, take a cut with no cut above it. Its premises are derivations in LJ, so @lem:cutel-cut replaces the cut and the derivations above it by a derivation in LJ with the same end sequent. The new derivation has one cut less.
:::

## The program

The proof of the lemma is the function `elim`, with the same three cases. Each call is one step, and the steps are counted.

```go file=examples/F7/seq/cut.go region=cutel-elim
// elim takes cut-free derivations d1 of Γ ⇒ D and d2 of Γ, D ⇒ C and gives a cut-free derivation of Γ ⇒ C, by the
// cases of the proof of lem:cutel-cut: d1 does not end with a rule for D (the cut moves up into d1); d2 does
// not end with a rule for D (the cut moves up into d2); or both do, and the cut is replaced by cuts on the parts
// of D. Each call is one step; steps counts them.
func elim(d1, d2 *Deriv, steps *int) *Deriv {
    *steps++
    g, dd, c := d1.Seq.Gamma, d1.Seq.C, d2.Seq.C
    switch d1.Rule {
    case Ax: // D is an atom of Γ: contract the two copies in d2
        return Contract(d2, dd)
    case LBot:
        return mk(g, c, LBot, nil)
    case LAnd:
        return mk(g, c, LAnd, d1.Main, elim(d1.Prem[0], InvAnd(d2, d1.Main), steps))
    case LOr:
        r0 := elim(d1.Prem[0], InvOr(d2, d1.Main, 0), steps)
        r1 := elim(d1.Prem[1], InvOr(d2, d1.Main, 1), steps)
        return mk(g, c, LOr, d1.Main, r0, r1)
    case LImp:
        return mk(g, c, LImp, d1.Main, d1.Prem[0], elim(d1.Prem[1], InvImpL(d2, d1.Main), steps))
    }
    // d1 ends with the right rule for D
    if !acts(d2, dd) {
        switch d2.Rule {
        case Ax:
            return mk(g, c, Ax, c)
        case LBot:
            return mk(g, c, LBot, nil)
        case RAnd, ROr1, ROr2:
            prem := make([]*Deriv, len(d2.Prem))
            for i, p := range d2.Prem {
                prem[i] = elim(d1, p, steps)
            }
            return mk(g, c, d2.Rule, nil, prem...)
        case RImp:
            return mk(g, c, RImp, nil, elim(Weaken(d1, c.A), d2.Prem[0], steps))
        case LAnd:
            return mk(g, c, LAnd, d2.Main, elim(InvAnd(d1, d2.Main), d2.Prem[0], steps))
        case LOr:
            r0 := elim(InvOr(d1, d2.Main, 0), d2.Prem[0], steps)
            r1 := elim(InvOr(d1, d2.Main, 1), d2.Prem[1], steps)
            return mk(g, c, LOr, d2.Main, r0, r1)
        }
        // L→ on a formula M of Γ: the left premise keeps Γ, the right one has B for M
        r0 := elim(d1, d2.Prem[0], steps)
        r1 := elim(InvImpL(d1, d2.Main), d2.Prem[1], steps)
        return mk(g, c, LImp, d2.Main, r0, r1)
    }
    // both premises end with a rule for D: cut on the parts of D
    switch dd.Kind {
    case cuho.And: // Γ ⇒ A and Γ ⇒ B against Γ, A, B ⇒ C
        r := elim(Weaken(d1.Prem[0], dd.B), d2.Prem[0], steps) // Γ, B ⇒ C
        return elim(d1.Prem[1], r, steps)
    case cuho.Or: // Γ ⇒ A against Γ, A ⇒ C, or Γ ⇒ B against Γ, B ⇒ C
        side := 0
        if d1.Rule == ROr2 {
            side = 1
        }
        return elim(d1.Prem[0], d2.Prem[side], steps)
    }
    // Γ, A ⇒ B against Γ, A → B ⇒ A and Γ, B ⇒ C
    a := elim(d1, d2.Prem[0], steps)  // Γ ⇒ A, a cut on D with a lower d2
    b := elim(a, d1.Prem[0], steps)   // Γ ⇒ B, a cut on A
    return elim(b, d2.Prem[1], steps) // Γ ⇒ C, a cut on B
}
```

::: algorithm alg:cutel-eliminate (Eliminate the cuts)
Input: a derivation $d$ in LJ + Cut. Output: a derivation in LJ of the same end sequent, and a record of each cut.

1. Replace the derivation of each premise of the last rule of $d$ by its result under this algorithm, so that the premises have no cut.
2. If the last rule is not a cut, return $d$ with the new premises.
3. If it is a cut, apply the procedure of @lem:cutel-cut (the function `elim`) to the two premises, record the cut formula, the sizes of the premises, the number of steps and the size of the result, and return the result.
:::

```go file=examples/F7/seq/cut.go region=cutel-eliminate
// Eliminate removes every cut of d, the upper cuts first, and records each one.
func Eliminate(d *Deriv) (*Deriv, []CutStep) {
    var log []CutStep
    var walk func(d *Deriv) *Deriv
    walk = func(d *Deriv) *Deriv {
        prem := make([]*Deriv, len(d.Prem))
        for i, p := range d.Prem {
            prem[i] = walk(p)
        }
        if d.Rule != Cut {
            return mk(d.Seq.Gamma, d.Seq.C, d.Rule, d.Main, prem...)
        }
        steps := 0
        r := elim(prem[0], prem[1], &steps)
        r = mk(d.Seq.Gamma, d.Seq.C, r.Rule, r.Main, r.Prem...)
        log = append(log, CutStep{d.Main, prem[0].Size(), prem[1].Size(), r.Size(), steps})
        return r
    }
    return walk(d), log
}
```

On the derivation of @sec:cutel-translation, `seq -cut` goes on after the derivation with the record of the cut, the cut-free derivation and its term:

```text
cut on q ∧ p: premises of 5 and 2 rules, 5 steps, 2 rules after
cut-free: rules 3
R→   ⇒ p ∧ q → q
  L∧   p ∧ q ⇒ q
    Ax   p, q ⇒ q
term: λx1:p ∧ q.snd x1
```

The steps are these. The left premise ends with $\mathrm{R}{\wedge}$ and the right one with $\mathrm{L}{\wedge}$ on $q \wedge p$, so the cut is principal (case 3). It becomes a cut on $q$ and then a cut on $p$. The cut on $q$ has a left premise that ends with $\mathrm{L}{\wedge}$ on $p \wedge q$, so it moves up into it (case 1) and meets the axiom $p, q \Rightarrow q$, which becomes a contraction. The cut on $p$ goes the same way. Five calls in all leave $\mathrm{L}{\wedge}$ over an axiom, and the term is the normal form that the reduction of Chapter 3 gives, $\lambda x_1{:}p \wedge q.\operatorname{snd} x_1$. @fig:cutel-opening draws the two derivations.

## The cost of removing cuts

A cut is a lemma, and removing it means proving the lemma again at each place where it is used. If a lemma is used in two branches, its proof is copied, and if the proof of a lemma uses another lemma twice, the copies multiply. Here is a family of sequents where this happens at every level.

For $n \geq 0$, let $\Gamma_n$ be the multiset with $q_0$ and, for $i = 1, \ldots, n$, the formulas
$$ a_i \vee b_i, \qquad q_{i-1} \to a_i \to q_i, \qquad q_{i-1} \to b_i \to q_i, $$
all with distinct atoms. The sequent $\Gamma_n \Rightarrow q_n$ is derivable: from $q_{i-1}$, a case split on $a_i \vee b_i$ gives $q_i$ in both cases. The derivation $D_n$ of the function `Family` proves each $q_i$ once, as a lemma, and cuts it in:
$$ \dfrac{L_1 \qquad \dfrac{L_2 \qquad \dfrac{\vdots}{\Gamma_n, q_1, q_2 \Rightarrow q_n}}{\Gamma_n, q_1 \Rightarrow q_n}\ \mathrm{Cut}}{\Gamma_n \Rightarrow q_n}\ \mathrm{Cut} $$
where $L_i$ derives $\Gamma_n, q_1, \ldots, q_{i-1} \Rightarrow q_i$ with $\mathrm{L}{\vee}$ on $a_i \vee b_i$, and in the branch of $a_i$ with $\mathrm{L}{\to}$ on $q_{i-1} \to a_i \to q_i$ and on $a_i \to q_i$, over three axioms; the branch of $b_i$ is the same. The top of the right column is the axiom $\Gamma_n, q_1, \ldots, q_n \Rightarrow q_n$.

::: proposition prop:cutel-growth (Growth of cut elimination)
The derivation $D_n$ has $n$ cuts and $12n + 1$ rules. The cut-free derivation that @alg:cutel-eliminate makes from it has $10 \cdot 2^n - 9$ rules.
:::

::: proof
Each lemma $L_i$ has $11$ rules: $\mathrm{L}{\vee}$ and two branches of $5$. With its cut, each level has $12$ rules, and the axiom at the top makes $12n + 1$.

Let $r_i$ be the size of the cut-free derivation that the algorithm makes from the part of $D_n$ above the cut on $q_{i-1}$, the part that starts with the cut on $q_i$; so $r_{n+1} = 1$, for the top axiom, and the answer is $r_1$. The algorithm removes the upper cuts first, so the cut on $q_i$ is applied to $L_i$ and to a cut-free derivation $R$ of size $r_{i+1}$. No rule of $R$ acts on a formula of level $i$ or on $q_i$, so inversion on these formulas and contraction of $q_i$ change only the left sides of $R$ and not its size. Now $L_i$ ends with $\mathrm{L}{\vee}$, a left rule (case 1), so the cut moves into both branches, against two inverted copies of $R$. In each branch, the cut passes $\mathrm{L}{\to}$ twice, keeping the axiom of the left premise each time, and meets the axiom $q_i \Rightarrow q_i$, which becomes a contraction of $R$. Each branch gives $2 + 2 + r_{i+1}$ rules, and with $\mathrm{L}{\vee}$,
$$ r_i = 2 r_{i+1} + 9. $$
So $r_i + 9 = 2 (r_{i+1} + 9)$, and $r_1 + 9 = 2^n (r_{n+1} + 9) = 10 \cdot 2^n$.
:::

The command `seq -growth 10` builds $D_n$ for $n = 0, \ldots, 10$, removes its cuts, and also runs the prover of @sec:cutel-g4ip on $\Gamma_n \Rightarrow q_n$:

```text
n  cuts  rules  cut-free  G4ip
0  0     1      1         1
1  1     13     11        9
2  2     25     31        27
3  3     37     71        75
4  4     49     151       195
5  5     61     311       483
6  6     73     631       1155
7  7     85     1271      2691
8  8     97     2551      6147
9  9     109    5111      13827
10 10    121    10231     30723
```

@fig:cutel-growth plots the three columns. The proposition is about the output of one algorithm. It does not say that every cut-free derivation of $\Gamma_n \Rightarrow q_n$ is large, and we do not prove that here. From $n = 3$ on, the derivations that G4ip finds are larger still, and the ratio to the cut-free column grows with $n$ (@exr:cutel-growth-g4ip), since the prover splits on the disjunctions without lemmas. Each cut in $D_n$ has an atom as its cut formula, so the growth comes from copying and not from the principal case. With compound cut formulas, and in predicate logic, the growth can be much larger; [@troelstra2000] gives the bounds.

::: figure fig:cutel-growth {fig=f7-cutel-growth width=0.8}
The sizes of three derivations of $\Gamma_n \Rightarrow q_n$, on a logarithmic scale, for $n = 0, \ldots, 10$: the derivation $D_n$ with $n$ cuts ($12n + 1$ rules), the cut-free derivation made from it by @alg:cutel-eliminate ($10 \cdot 2^n - 9$ rules), and the derivation found by the prover G4ip. The values are those printed by `seq -growth 10`.
:::

The proof of @lem:cutel-cut also shows why its induction is on the pair. A cut on $D$ can create cuts on the same formula $D$ (cases 1 and 2), but with lower premises, and the principal case creates cuts on smaller formulas, but with premises of any height.

::: check chk:cutel-hauptsatz
1. In the proof of @lem:cutel-cut, which case applies to a cut whose left premise is the axiom $p \Rightarrow p$? What does it become?
2. A principal cut on $p \vee q$ has a left premise that ends with $\mathrm{R}{\vee}_2$. Which cut replaces it?
3. What is the size of the cut-free derivation for $n = 11$, by @prop:cutel-growth?
:::
