---
title: Classical sequents
---

Gentzen gave two calculi in [@gentzen1935]: LJ for intuitionistic logic and LK for classical logic. The difference is small. In LK a sequent has a multiset of formulas on the right as well, and the rules are those of LJ with the right side free. This section gives LK in the form of Kleene, called G3cp in [@troelstra2000], shows that a search in it decides classical truth, and draws from this a short proof of cut elimination for LK.

## The calculus LK

A sequent of LK is $\Gamma \Rightarrow \Delta$, with multisets $\Gamma$ and $\Delta$ of formulas. It holds under a truth assignment (@def:plf-truth-assignment) if some formula of $\Gamma$ is false or some formula of $\Delta$ is true: the conjunction of the left side implies the disjunction of the right side. The rules are
$$ \Gamma, p \Rightarrow \Delta, p\ \mathrm{Ax} \qquad \Gamma, \bot \Rightarrow \Delta\ \mathrm{L}{\bot} $$
$$ \dfrac{\Gamma, A, B \Rightarrow \Delta}{\Gamma, A \wedge B \Rightarrow \Delta}\ \mathrm{L}{\wedge} \qquad \dfrac{\Gamma \Rightarrow \Delta, A \qquad \Gamma \Rightarrow \Delta, B}{\Gamma \Rightarrow \Delta, A \wedge B}\ \mathrm{R}{\wedge} $$
$$ \dfrac{\Gamma, A \Rightarrow \Delta \qquad \Gamma, B \Rightarrow \Delta}{\Gamma, A \vee B \Rightarrow \Delta}\ \mathrm{L}{\vee} \qquad \dfrac{\Gamma \Rightarrow \Delta, A, B}{\Gamma \Rightarrow \Delta, A \vee B}\ \mathrm{R}{\vee} $$
$$ \dfrac{\Gamma \Rightarrow \Delta, A \qquad \Gamma, B \Rightarrow \Delta}{\Gamma, A \to B \Rightarrow \Delta}\ \mathrm{L}{\to} \qquad \dfrac{\Gamma, A \Rightarrow \Delta, B}{\Gamma \Rightarrow \Delta, A \to B}\ \mathrm{R}{\to} $$
where $p$ is an atom. There is one rule $\mathrm{R}{\vee}$, which keeps both parts, and the left premise of $\mathrm{L}{\to}$ does not keep $A \to B$. Gentzen's LJ is LK with at most one formula on the right of each sequent [@gentzen1935], and this restriction is what makes it intuitionistic. Under it, $\mathrm{R}{\vee}$ has to choose one part, as $\mathrm{R}{\vee}_1$ and $\mathrm{R}{\vee}_2$ do, and the left premise of $\mathrm{L}{\to}$, which has $A$ on the right, loses the formula on the right of the conclusion.

Here is Peirce's law in LK, as `seq -lk "((p → q) → p) → p"` prints it:

```text
R→   ⇒ ((p → q) → p) → p
  L→   (p → q) → p ⇒ p
    R→   ⇒ p, p → q
      Ax   p ⇒ p, q
    Ax   p ⇒ p
```

The step that LJ cannot make is the third line: the sequent $\Rightarrow p, p \to q$ keeps $p$ on the right while it proves $p \to q$, and the axiom above it uses this $p$. In LJ the right side of the left premise of $\mathrm{L}{\to}$ would have to be only $p \to q$, and $p \Rightarrow q$ is not derivable. The law $\neg\neg p \to p$ goes the same way:

```text
R→   ⇒ ¬¬p → p
  L→   ¬¬p ⇒ p
    R→   ⇒ p, ¬p
      Ax   p ⇒ p, ⊥
    L⊥   ⊥ ⇒ p
```

## Search decides classical truth

Every rule of LK has a property that LJ lacks: a truth assignment refutes the conclusion if and only if it refutes some premise. For $\mathrm{L}{\to}$, the conclusion fails under $v$ if all of $\Gamma$ and $A \to B$ are true and all of $\Delta$ false; then $A$ is false or $B$ is true, and so the left premise or the right premise fails. The other rules are checked in the same way. So the order of the rules does not matter, and a search never has to go back.

::: algorithm alg:cutel-lk (Search in LK)
Input: a sequent $\Gamma \Rightarrow \Delta$. Output: a derivation in LK, or a truth assignment that refutes the sequent.

1. If an atom of $\Delta$ is in $\Gamma$, or $\bot$ is in $\Gamma$, return the axiom or $\mathrm{L}{\bot}$.
2. If $\Gamma$ or $\Delta$ has a formula that is not an atom or $\bot$, apply the rule for it, the left side first, and search for each premise. If a premise gives an assignment, return it; else return the rule over the derivations of the premises.
3. Otherwise every formula is an atom or $\bot$, no atom is on both sides, and $\bot$ is not on the left. Return the assignment that makes the atoms of $\Gamma$ true and all others false.
:::

```go file=examples/F7/seq/lk.go region=cutel-lk
// ProveLK searches for a derivation of Γ ⇒ Δ in G3cp. Each rule of G3cp loses nothing, so the search takes the
// first formula that is not an atom and never goes back. If it gets stuck at a sequent of atoms, it gives the
// assignment that makes the atoms of the left side true and the others false, which refutes Γ ⇒ Δ.
func ProveLK(g, delta []*P) (*LK, map[string]bool) {
    for _, c := range delta {
        if c.Kind == cuho.Atom && index(g, c) >= 0 {
            return &LK{g, delta, Ax, c, nil}, nil
        }
    }
    if index(g, cuho.Falsum()) >= 0 {
        return &LK{g, delta, LBot, nil, nil}, nil
    }
    step := func(rule string, m *P, prem ...[2][]*P) (*LK, map[string]bool) {
        var ds []*LK
        for _, p := range prem {
            d, refute := ProveLK(p[0], p[1])
            if d == nil {
                return nil, refute
            }
            ds = append(ds, d)
        }
        return &LK{g, delta, rule, m, ds}, nil
    }
    for _, m := range g {
        rest := without(g, m)
        switch m.Kind {
        case cuho.And:
            return step(LAnd, m, [2][]*P{with(rest, m.A, m.B), delta})
        case cuho.Or:
            return step(LOr, m, [2][]*P{with(rest, m.A), delta}, [2][]*P{with(rest, m.B), delta})
        case cuho.Imp:
            return step(LImp, m, [2][]*P{rest, with(delta, m.A)}, [2][]*P{with(rest, m.B), delta})
        }
    }
    for _, m := range delta {
        rest := without(delta, m)
        switch m.Kind {
        case cuho.And:
            return step(RAnd, m, [2][]*P{g, with(rest, m.A)}, [2][]*P{g, with(rest, m.B)})
        case cuho.Or:
            return step("R∨", m, [2][]*P{g, with(rest, m.A, m.B)})
        case cuho.Imp:
            return step(RImp, m, [2][]*P{with(g, m.A), with(rest, m.B)})
        }
    }
    refute := map[string]bool{}
    for _, a := range g {
        if a.Kind == cuho.Atom {
            refute[a.Name] = true
        }
    }
    for _, a := range delta {
        if a.Kind == cuho.Atom {
            refute[a.Name] = false
        }
    }
    return nil, refute
}
```

::: theorem thm:cutel-lk (Cut-free completeness of LK)
A sequent $\Gamma \Rightarrow \Delta$ is derivable in LK if and only if it holds under every truth assignment. @alg:cutel-lk stops on every sequent, and it returns a derivation if the sequent holds under every assignment and a refuting assignment if not.
:::

::: proof
Each premise of a rule has one connective less than its conclusion, so the search stops. Each rule is sound, since a refutation of the conclusion refutes a premise, so a derivable sequent holds under every assignment. If the search ends at a sequent of atoms in step 3, the assignment refutes that sequent: it makes every atom on the left true and every atom on the right false, and $\bot$ is not on the left. A refutation of a premise is a refutation of the conclusion, so the assignment goes down the branch to $\Gamma \Rightarrow \Delta$. So if the sequent holds under every assignment, the search can return no assignment, and it returns a derivation.
:::

The test `TestLK` runs the search on $2000$ random formulas and checks that it derives exactly the tautologies of the truth table. On $p \to q$ it prints `no derivation; refuted by p = 1, q = 0`.

The theorem gives cut elimination for LK at once. Add to LK the cut rule
$$ \dfrac{\Gamma \Rightarrow \Delta, D \qquad \Gamma, D \Rightarrow \Delta}{\Gamma \Rightarrow \Delta}\ \mathrm{Cut}. $$
It is sound: if an assignment refutes the conclusion, it refutes the left premise or the right premise, by the value of $D$. So a sequent derivable in LK + Cut holds under every assignment, and by @thm:cutel-lk it is derivable in LK. This proof is short, but it gives no method to transform a derivation with cuts, and no bound on the size of the result. It also depends on the completeness theorem, which for predicate logic needs a proof of its own. Gentzen's proof for LK [@gentzen1935] has the cases of @lem:cutel-cut and works for predicate logic as well; in that setting the cost of removing cuts is far greater than in @prop:cutel-growth. F13, Proof Theory, takes this up.

::: check chk:cutel-lk
1. Use @alg:cutel-lk on $\Rightarrow p \vee \neg p$. Which rules does it use?
2. Which assignment does @alg:cutel-lk return for $(p \to q) \to p \Rightarrow q$?
3. Why does the proof of @thm:cutel-lk not work for LJ?
:::
