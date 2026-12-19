---
title: A calculus without loops
---

A search in LJ can run for ever, and the proof of @prop:cutel-decidable stops it only with a bound that grows as $s \cdot 2^s$. This section gives the calculus G4ip of Dyckhoff [@dyckhoff1992], found also by Hudelmaier [@hudelmaier1993], in which every premise is smaller than its conclusion. A search in it stops on every sequent, with no bound and no check for loops, and it is the search that Lean's tactic `itauto` runs.

## Where LJ loops

Take the sequent $(p \to q) \to p \Rightarrow p$, the core of Peirce's law. It is not an axiom, and the only rule that applies is $\mathrm{L}{\to}$ on $(p \to q) \to p$. The right premise $p \Rightarrow p$ is an axiom, and the left premise is
$$ (p \to q) \to p \Rightarrow p \to q. $$
Two rules apply to it. The rule $\mathrm{R}{\to}$ gives $(p \to q) \to p, p \Rightarrow q$, on which $\mathrm{L}{\to}$ gives the left premise $(p \to q) \to p, p \Rightarrow p \to q$, and $\mathrm{R}{\to}$ again gives the same sequent with one more copy of $p$. The rule $\mathrm{L}{\to}$ gives as its left premise the sequent itself. @fig:cutel-loop draws both. A search that tries $\mathrm{L}{\to}$ first never returns, and a search that tries $\mathrm{R}{\to}$ first makes longer and longer sequents. In both cases the cause is the left premise of $\mathrm{L}{\to}$, which keeps its principal formula.

::: figure fig:cutel-loop {fig=f7-cutel-loop width=1.0}
Left, the search in LJ for $(p \to q) \to p \Rightarrow p$, from the bottom up. The left premise of $\mathrm{L}{\to}$ on $(p \to q) \to p \Rightarrow p \to q$ is the same sequent, which the arrow marks, and $\mathrm{R}{\to}$ adds copies of $p$ without end. Right, the search in G4ip for the same sequent. The rule $\mathrm{L}{\to}{\to}$ replaces $(p \to q) \to p$ by $q \to p$, and after three sequents no rule applies to $q \to p, p \Rightarrow q$, so the search stops with no derivation.
:::

The remedy is to look inside $A$ before $\mathrm{L}{\to}$ on $A \to E$ is applied, and to use a different rule for each form of $A$.

::: definition def:cutel-g4ip (G4ip)
The calculus G4ip has the axiom, $\mathrm{L}{\bot}$, the right rules and the rules $\mathrm{L}{\wedge}$ and $\mathrm{L}{\vee}$ of LJ (@def:cutel-lj). In place of $\mathrm{L}{\to}$ it has four rules, by the form of the formula on the left of the implication, where $p$ is an atom:
$$ \dfrac{\Gamma, p, E \Rightarrow C}{\Gamma, p, p \to E \Rightarrow C}\ \mathrm{L}0{\to} \qquad \dfrac{\Gamma, A \to (B \to E) \Rightarrow C}{\Gamma, (A \wedge B) \to E \Rightarrow C}\ \mathrm{L}{\wedge}{\to} $$
$$ \dfrac{\Gamma, A \to E, B \to E \Rightarrow C}{\Gamma, (A \vee B) \to E \Rightarrow C}\ \mathrm{L}{\vee}{\to} \qquad \dfrac{\Gamma, B \to E \Rightarrow A \to B \qquad \Gamma, E \Rightarrow C}{\Gamma, (A \to B) \to E \Rightarrow C}\ \mathrm{L}{\to}{\to} $$
:::

The calculus G4ip is a **contraction-free sequent calculus**: no premise of a rule has its principal formula again, so no rule has a hidden contraction. A formula $\bot \to E$ gets no rule; it is equivalent to $\top$, and it stays on the left without use. Each of the four rules is sound: the new left formulas of each premise follow from the left side of the conclusion in LJ, so the conclusion follows from the premises. In $\mathrm{L}0{\to}$, the atom $p$ and $p \to E$ give $E$; in $\mathrm{L}{\wedge}{\to}$ and $\mathrm{L}{\vee}{\to}$, the new formulas follow from the old one; and in $\mathrm{L}{\to}{\to}$, the formula $B \to E$ follows from $(A \to B) \to E$, and if $A \to B$ follows from it, then so does $E$.

The rule $\mathrm{L}{\to}{\to}$ is the one that removes the loop. It reads: to use $(A \to B) \to E$, prove $A \to B$, but with the weaker $B \to E$ in place of $(A \to B) \to E$. This is enough, since the assumption $(A \to B) \to E$ is only of use in a proof of $A \to B$ once $A$ is in hand, and then $A \to B$ is the same as $B$, so $B \to E$ does the same work.

## The search stops

We give each formula a weight:
$$ w(p) = w(\bot) = 1, \quad w(A \wedge B) = w(A) + w(B) + 2, \quad w(A \vee B) = w(A) + w(B) + 1, \quad w(A \to B) = w(A) + w(B) + 1. $$
For two finite multisets $M$ and $N$ of numbers, we write $N \prec M$ if $N$ comes from $M$ by the removal of at least one element, and the addition, for each removed element, of finitely many elements smaller than it. The *weight* of a sequent $\Gamma \Rightarrow C$ is the multiset of the weights of the formulas of $\Gamma$ and of $C$.

::: theorem thm:cutel-g4ip-terminates (G4ip terminates)
For every rule of G4ip, the weight of each premise is smaller in $\prec$ than the weight of the conclusion. So every branch of a derivation in G4ip, and every branch of a search for one, is finite, and the search for a derivation of a sequent in G4ip stops.
:::

::: proof
For each rule, we name the formulas that a premise loses and the ones that it gains, and check that each gain is lighter than a loss.

The right rules lose $C$ and gain its parts, and $\mathrm{L}{\wedge}$ and $\mathrm{L}{\vee}$ lose the principal formula and gain its parts. Every part is lighter than the whole. The rule $\mathrm{L}0{\to}$ loses $p \to E$ and gains $E$. The rule $\mathrm{L}{\wedge}{\to}$ loses $(A \wedge B) \to E$, of weight $w(A) + w(B) + w(E) + 3$, and gains $A \to (B \to E)$, of weight $w(A) + w(B) + w(E) + 2$; this is the place where the $2$ in the weight of $\wedge$ is needed. The rule $\mathrm{L}{\vee}{\to}$ loses $(A \vee B) \to E$, of weight $w(A) + w(B) + w(E) + 2$, and gains $A \to E$ and $B \to E$, each lighter. The left premise of $\mathrm{L}{\to}{\to}$ loses $(A \to B) \to E$, of weight $w(A) + w(B) + w(E) + 2$, and $C$, and gains $B \to E$ and $A \to B$, each lighter than $(A \to B) \to E$; the right premise loses $(A \to B) \to E$ and gains $E$.

The relation $\prec$ is well-founded on the weights of sequents. All weights in a search from a sequent $S$ are at most the largest weight $n$ in $S$, since each gain is lighter than a loss. Map a multiset $M$ of numbers in $\{1, \ldots, n\}$ to the vector $(c_n, c_{n-1}, \ldots, c_1)$, where $c_k$ is the number of copies of $k$ in $M$. If $N \prec M$ and $k$ is the largest removed element, then $N$ has fewer copies of $k$ than $M$ and the same number of each larger element, so the vector of $N$ is smaller in the lexicographic order. The lexicographic order on vectors of $n$ natural numbers has no infinite descending chain, by induction on $n$: in such a chain the first entry never goes up, so from some point on it stays the same, and from that point the other entries form an infinite descending chain of vectors of $n - 1$ numbers. So a branch has no infinite descending chain of weights.

The search tree of a sequent branches finitely: at each node there are finitely many rules and principal formulas to try. Each branch is finite, so by König's lemma (@thm:psc-konig) the tree is finite, and the search stops.
:::

::: proposition prop:cutel-g4ip-equivalent (G4ip and LJ)
A sequent is derivable in G4ip if and only if it is derivable in LJ.
:::

::: proof
If a sequent is derivable in G4ip, replace each rule of G4ip that is not a rule of LJ by a piece of a derivation in LJ + Cut. The rule $\mathrm{L}0{\to}$ is $\mathrm{L}{\to}$ with the axiom $\Gamma, p, p \to E \Rightarrow p$ as its left premise. For each of the other three, LJ derives the new formulas from the principal formula, and a cut on each new formula brings in the premise of G4ip, weakened by the principal formula. For example, for $\mathrm{L}{\to}{\to}$, LJ derives $\Gamma, (A \to B) \to E \Rightarrow B \to E$, since $B$ gives $A \to B$; a cut on $B \to E$ with the left premise gives $\Gamma, (A \to B) \to E \Rightarrow A \to B$, and $\mathrm{L}{\to}$ with the right premise gives the conclusion. Then @thm:cutel-hauptsatz removes the cuts.

The converse is the main theorem of [@dyckhoff1992], and we do not prove it here. @exr:cutel-dyckhoff1992 shows why the simpler remedy, a rule $\mathrm{L}{\to}$ whose left premise drops $A \to B$, loses derivable sequents, and how G4ip keeps them.
:::

The function `ToLJ` is the first half of the proof, and `Eliminate` then makes a derivation in LJ. For the second half we give evidence and not a proof. The test `TestG4ip` takes $3000$ random formulas in the atoms $p$, $q$ and $r$. The prover of G4ip derives $674$ of them. For each of the other $2326$, the program of Chapter 3 finds a Kripke countermodel with at most five worlds, so by soundness (@prop:cuho-kripke-sound) LJ does not derive it either. The test also checks each of the $674$ derivations, turns it into LJ, removes the cuts, and checks that the term has the formula as its type.

## The prover

The prover tries the rules in an order that saves work. A rule is *invertible* if its premises are derivable whenever its conclusion is; then the search can apply it and never go back. In G4ip, every rule is invertible except $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ and $\mathrm{L}{\to}{\to}$, and the right premise of $\mathrm{L}{\to}{\to}$ is derivable whenever its conclusion is [@dyckhoff1992]. So only these three rules need a second try.

::: algorithm alg:cutel-g4ip (Search in G4ip)
Input: a sequent $\Gamma \Rightarrow C$. Output: a derivation in G4ip, or a branch on which the search failed.

1. If $C$ is an atom in $\Gamma$, or $\bot$ is in $\Gamma$, return the axiom or $\mathrm{L}{\bot}$.
2. If $\Gamma$ has a formula to which $\mathrm{L}{\wedge}$, $\mathrm{L}{\vee}$, $\mathrm{L}0{\to}$, $\mathrm{L}{\wedge}{\to}$ or $\mathrm{L}{\vee}{\to}$ applies, apply it to the first such formula, search for its premises, and return the result.
3. If $C$ is $A \wedge B$ or $A \to B$, apply $\mathrm{R}{\wedge}$ or $\mathrm{R}{\to}$ and search for its premises.
4. If $C$ is $A \vee B$, search for $\Gamma \Rightarrow A$ and then for $\Gamma \Rightarrow B$, and return the first derivation found.
5. For each $(A \to B) \to E$ in $\Gamma$, search for the two premises of $\mathrm{L}{\to}{\to}$, and return the first derivation found.
6. Return failure, with the first failed branch.
:::

By @thm:cutel-g4ip-terminates, the recursion stops. The program counts the sequents that it tries.

```go file=examples/F7/seq/g4ip.go region=cutel-g4ip
// Prove searches for a derivation of Γ ⇒ C in G4ip. It first applies the rules that lose nothing (the axiom, L⊥,
// L∧, L∨, R∧, R→, L0→, L∧→ and L∨→), then tries R∨1, R∨2 and L→→ in turn. Every premise is smaller than its
// conclusion in the order of thm:cutel-g4ip-terminates, so the search stops. On failure it gives a failed branch:
// the sequents from Γ ⇒ C up to one at which no rule succeeds. Calls counts the sequents tried.
func Prove(g []*P, c *P) (d *Deriv, failed []Sequent, calls int) {
    var prove func(g []*P, c *P) (*Deriv, []Sequent)
    prove = func(g []*P, c *P) (*Deriv, []Sequent) {
        calls++
        s := Sequent{g, c}
        step := func(rule string, m *P, prem ...Sequent) (*Deriv, []Sequent) {
            ds := make([]*Deriv, len(prem))
            for i, p := range prem {
                d, f := prove(p.Gamma, p.C)
                if d == nil {
                    return nil, append([]Sequent{s}, f...)
                }
                ds[i] = d
            }
            return mk(g, c, rule, m, ds...), nil
        }
        if c.Kind == cuho.Atom && index(g, c) >= 0 {
            return mk(g, c, Ax, c), nil
        }
        if index(g, cuho.Falsum()) >= 0 {
            return mk(g, c, LBot, nil), nil
        }
        for _, m := range g {
            rest := without(g, m)
            switch {
            case m.Kind == cuho.And:
                return step(LAnd, m, Sequent{with(rest, m.A, m.B), c})
            case m.Kind == cuho.Or:
                return step(LOr, m, Sequent{with(rest, m.A), c}, Sequent{with(rest, m.B), c})
            case m.Kind != cuho.Imp:
            case m.A.Kind == cuho.Atom && index(rest, m.A) >= 0:
                return step(L0Imp, m, Sequent{with(rest, m.B), c})
            case m.A.Kind == cuho.And:
                return step(LAndImp, m, Sequent{with(rest, cuho.Im(m.A.A, cuho.Im(m.A.B, m.B))), c})
            case m.A.Kind == cuho.Or:
                return step(LOrImp, m, Sequent{with(rest, cuho.Im(m.A.A, m.B), cuho.Im(m.A.B, m.B)), c})
            }
        }
        switch c.Kind {
        case cuho.And:
            return step(RAnd, nil, Sequent{g, c.A}, Sequent{g, c.B})
        case cuho.Imp:
            return step(RImp, nil, Sequent{with(g, c.A), c.B})
        }
        var first []Sequent
        try := func(d *Deriv, f []Sequent) *Deriv {
            if d == nil && first == nil {
                first = f
            }
            return d
        }
        if c.Kind == cuho.Or {
            if d := try(step(ROr1, nil, Sequent{g, c.A})); d != nil {
                return d, nil
            }
            if d := try(step(ROr2, nil, Sequent{g, c.B})); d != nil {
                return d, nil
            }
        }
        for _, m := range g {
            if m.Kind == cuho.Imp && m.A.Kind == cuho.Imp {
                rest := without(g, m)
                p0 := Sequent{with(rest, cuho.Im(m.A.B, m.B)), m.A}
                if d := try(step(LImpImp, m, p0, Sequent{with(rest, m.B), c})); d != nil {
                    return d, nil
                }
            }
        }
        if first == nil {
            first = []Sequent{s}
        }
        return nil, first
    }
    d, failed = prove(g, c)
    return d, failed, calls
}
```

On Peirce's sequent, `seq -prove "(p → q) → p ⇒ p"` prints

```text
no derivation, 3 sequents tried; a failed branch:
0  (p → q) → p ⇒ p
1  q → p ⇒ p → q
2  q → p, p ⇒ q
```

which is the right half of @fig:cutel-loop. At the last sequent, $q \to p$ needs $q$, and nothing gives it. On a formula that has a derivation, `seq -prove "((p → q) → p) → (p → q) → q"` finds a derivation of $8$ rules after $8$ sequents:

```text
R→   ⇒ ((p → q) → p) → (p → q) → q
  R→   (p → q) → p ⇒ (p → q) → q
    L→→  (p → q) → p, p → q ⇒ q
      R→   p → q, q → p ⇒ p → q
        L0→  p → q, q → p, p ⇒ q
          Ax   q → p, p, q ⇒ q
      L0→  p → q, p ⇒ q
        Ax   p, q ⇒ q
rules 8, sequents tried 8
```

With the flag `-lj`, the command goes on: `ToLJ` makes the derivation in LJ, with $16$ rules and one cut on $q \to p$, and `Eliminate` (@alg:cutel-eliminate) removes the cut, which leaves $10$ rules. From this cut-free derivation, `ToTerm` (@sec:cutel-translation) reads off the term
$$ \lambda x_1{:}(p \to q) \to p.\,\lambda x_2{:}p \to q.\,x_2\,(x_1\,(\lambda x_3{:}p.\,x_2\,x_3)). $$

The command `seq -twenty` runs the prover on the twenty formulas of Chapter 3 and compares the number of sequents that it tries with the number of nodes of the search for an inhabitant there (@alg:cuho-inhabit):

```text
1  p → p                                    G4ip true     2 sequents   search    2 nodes
2  p → q → p                                G4ip true     3 sequents   search    3 nodes
3  (p → q → r) → (p → q) → p → r            G4ip true     7 sequents   search    7 nodes
4  (p → q) → (q → r) → p → r                G4ip true     6 sequents   search    6 nodes
5  ((p → q) → p) → p                        G4ip false    4 sequents   search    4 nodes
6  ¬¬p → p                                  G4ip false    4 sequents   search    6 nodes
7  p → ¬¬p                                  G4ip true     4 sequents   search    5 nodes
8  ¬¬¬p → ¬p                                G4ip true     7 sequents   search    7 nodes
9  (p → q) → ¬q → ¬p                        G4ip true     6 sequents   search    7 nodes
10 (¬q → ¬p) → p → q                        G4ip false    5 sequents   search    7 nodes
11 p ∧ q → q ∧ p                            G4ip true     5 sequents   search    4 nodes
12 (p → q ∧ r) → (p → q) ∧ (p → r)          G4ip true    10 sequents   search    8 nodes
13 (p ∧ q → r) → p → q → r                  G4ip true     7 sequents   search    7 nodes
14 (p → q → r) → p ∧ q → r                  G4ip true     6 sequents   search    5 nodes
15 ¬(p ∧ ¬p)                                G4ip true     4 sequents   search    3 nodes
16 ¬¬(¬¬p → p)                              G4ip true     9 sequents   search   12 nodes
17 (¬¬p → ¬¬q) → ¬¬(p → q)                  G4ip true    17 sequents   search   15 nodes
18 ((p → q) → r) → q → r                    G4ip true     7 sequents   search    5 nodes
19 (¬p → p) → p                             G4ip false    4 sequents   search    4 nodes
20 ((p → q) → q) → (q → p) → p              G4ip false    5 sequents   search    8 nodes
```

The two procedures agree on every formula, and their costs are close on these small inputs. The search of Chapter 3 needs a check for repeated goals to stop, and it handles no $\vee$; the prover of G4ip needs neither check nor bound, and it handles all the connectives.

## Lean's itauto

Mathlib, the library of mathematics for Lean, has the tactic `itauto`, a decision procedure for intuitionistic propositional logic. Its documentation says that it implements G4ip and cites [@dyckhoff1992]. It returns a proof term, and the term uses no axiom, so it is an intuitionistic proof in the sense of Chapter 3. The tactic `tauto` of Mathlib proves classical tautologies and uses the axiom of choice. The file below was checked with Lean 4 and Mathlib:

```lean
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.ITauto

theorem g4ipTerm (A B : Prop) : ((A → B) → A) → (A → B) → B :=
  fun x1 x2 => x2 (x1 (fun x3 => x2 x3))
#print axioms g4ipTerm  -- does not depend on any axioms

theorem byITauto (A B : Prop) : ((A → B) → A) → (A → B) → B := by itauto
#print axioms byITauto  -- does not depend on any axioms

theorem byTauto (A B : Prop) : ((A → B) → A) → (A → B) → B := by tauto
#print axioms byTauto  -- [propext, Classical.choice, Quot.sound]

theorem nnem (A : Prop) : ¬¬(A ∨ ¬A) := by itauto
#print axioms nnem  -- does not depend on any axioms
```

The first theorem is the term that our program found, written in Lean. On Peirce's law $((A \to B) \to A) \to A$, `itauto` fails with the message `itauto failed` and the goal `h0 : (A → B) → A ⊢ A`, where the search of G4ip fails, while `tauto` proves it with the classical axioms.

::: check chk:cutel-g4ip
1. Which rule of G4ip applies to $(p \wedge q) \to r, p, q \Rightarrow r$, and what is its premise?
2. Compute the weights of $(p \vee q) \to r$ and of the formulas that $\mathrm{L}{\vee}{\to}$ puts in its place.
3. Why does a search in G4ip never meet the same sequent twice on a branch?
:::
