---
title: Solutions
---

## Check yourself

::: answer chk:cutel-sequents
1. $\mathrm{R}{\to}$ twice over the axiom: $p, q \Rightarrow p$ by $\mathrm{Ax}$, then $p \Rightarrow q \to p$ and $\Rightarrow p \to (q \to p)$ by $\mathrm{R}{\to}$.
2. $\mathrm{L}{\vee}$ on $p \vee q$, $\mathrm{R}{\vee}_1$ and $\mathrm{R}{\vee}_2$. Only $\mathrm{L}{\vee}$ leads to a derivation: its premises $p \Rightarrow q \vee p$ and $q \Rightarrow q \vee p$ follow by $\mathrm{R}{\vee}_2$ and $\mathrm{R}{\vee}_1$ over axioms. The premise $p \vee q \Rightarrow q$ of $\mathrm{R}{\vee}_1$ is not derivable, since its only rule $\mathrm{L}{\vee}$ needs $p \Rightarrow q$, and $p \vee q \Rightarrow p$ fails in the same way.
3. No: the left sides are different multisets, one with two copies of $p$. Neither is derivable, since each needs $\Rightarrow q$ with only copies of $p$ on the left, and no rule ends in $p, \ldots, p \Rightarrow q$.
:::

::: answer chk:cutel-structural
1. Every sequent of the derivation gets $r$ on the left; the rules and the height stay the same: $p \wedge q, r \Rightarrow q \wedge p$ by $\mathrm{L}{\wedge}$ from $p, q, r \Rightarrow q \wedge p$, by $\mathrm{R}{\wedge}$ from the axioms $p, q, r \Rightarrow q$ and $p, q, r \Rightarrow p$.
2. The derivation is $\mathrm{L}{\to}$ on $p \to q$ with the premises $p \to q, p \Rightarrow p$ and $p, q \Rightarrow q$, both axioms. Part 3 replaces $p \to q$ by $q$ and gives $p, q \Rightarrow q$, the right premise.
3. In the case $A = B \to D$ of contraction, the right premise $\Gamma, A, D \Rightarrow C$ has one copy of $A$ that must be replaced by $D$, and part 3 does this. The left premise keeps both copies of $A$, so the induction hypothesis applies to it directly. A form of part 3 for the left premise would say that $\Gamma, A \to B \Rightarrow C$ gives $\Gamma, A \to B \Rightarrow A$, which is false: $p \to q \Rightarrow p \to q$ is derivable and $p \to q \Rightarrow p$ is not.
:::

::: answer chk:cutel-translation
1. None. Every elimination in the term has a variable as its major part: $x$ in $x z$ and $y$ in $y (x z)$. The argument $x z$ is not a major part.
2. $\mathrm{L}{\wedge}$ on $x_1$ with the premise term $\langle x_3, x_2 \rangle$ in the context $x_2 : p, x_3 : q$, with the substitution of $\operatorname{fst} x_1$ for $x_2$ and $\operatorname{snd} x_1$ for $x_3$: the term is $\langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$.
3. If the left premise has the closed term $N$ and the right premise has the term $P$ in $x : p \to p$, the redex is $(\lambda x{:}p \to p.P) N$.
:::

::: answer chk:cutel-hauptsatz
1. Case 1, since $d_1$ ends with an axiom. The cut formula $p$ is then in $\Gamma$, and the cut becomes a contraction of $p$ in the right premise.
2. A cut on $q$ between the premise $\Gamma \Rightarrow q$ of $\mathrm{R}{\vee}_2$ and the right premise $\Gamma, q \Rightarrow C$ of $\mathrm{L}{\vee}$.
3. $10 \cdot 2^{11} - 9 = 20471$, the value that `seq -growth 11` prints.
:::

::: answer chk:cutel-consequences
1. Its last rule would be a right rule for $\vee$, with the premise $\Rightarrow p$ or $\Rightarrow q$. Neither is derivable: the left side is empty, the right side is an atom, and no rule of LJ has such a conclusion.
2. $q$. The left part gives $q$ by $\mathrm{L}{\wedge}$, and $q \Rightarrow q \vee r$ by $\mathrm{R}{\vee}_1$. The atom $q$ is the only one common to $p \wedge q$ and $q \vee r$. The program gives the same.
3. The subformulas are $p \to p$ and $p$, so $s = 2$ and the bound is $2 \cdot 2^2 = 8$. The derivation of least height has height $2$.
:::

::: answer chk:cutel-g4ip
1. $\mathrm{L}{\wedge}{\to}$, with the premise $p \to (q \to r), p, q \Rightarrow r$. Then $\mathrm{L}0{\to}$ twice and an axiom finish the derivation.
2. $w((p \vee q) \to r) = (1 + 1 + 1) + 1 + 1 = 5$, and $w(p \to r) = w(q \to r) = 3$. Both are smaller than $5$.
3. Each premise has a smaller weight than its conclusion in the order $\prec$, and $\prec$ is a strict order, so the weights on a branch go down strictly. Two equal sequents have the same weight.
:::

::: answer chk:cutel-lk
1. $\mathrm{R}{\vee}$ gives $\Rightarrow p, \neg p$, $\mathrm{R}{\to}$ gives $p \Rightarrow p, \bot$, and this is an axiom.
2. $p = 1$ and $q = 0$. The search applies $\mathrm{L}{\to}$ to $(p \to q) \to p$: the left premise $\Rightarrow q, p \to q$ becomes $p \Rightarrow q, q$ by $\mathrm{R}{\to}$, a sequent of atoms with no axiom, and the assignment makes $p$ true and $q$ false.
3. The proof needs every rule to be invertible, so that a refutation of a premise is a refutation of the conclusion and a failed search gives a refuting assignment. In LJ the rules $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ and the left premise of $\mathrm{L}{\to}$ are not invertible, and a sequent can hold under every assignment and still not be derivable, such as $\Rightarrow p \vee \neg p$. A failed search in LJ gives no refuting assignment; the countermodels for LJ are the Kripke models of Chapter 3.
:::

## Exercises

::: solution exr:cutel-swap
The last rule can be $\mathrm{L}{\wedge}$ on $(p \vee q) \wedge r$ or $\mathrm{R}{\wedge}$; both lead to derivations. The one that `seq -prove "(p ∨ q) ∧ r ⇒ r ∧ (q ∨ p)"` prints takes $\mathrm{L}{\wedge}$ first:

```text
L∧   (p ∨ q) ∧ r ⇒ r ∧ (q ∨ p)
  L∨   p ∨ q, r ⇒ r ∧ (q ∨ p)
    R∧   r, p ⇒ r ∧ (q ∨ p)
      Ax   r, p ⇒ r
      R∨2  r, p ⇒ q ∨ p
        Ax   r, p ⇒ p
    R∧   r, q ⇒ r ∧ (q ∨ p)
      Ax   r, q ⇒ r
      R∨1  r, q ⇒ q ∨ p
        Ax   r, q ⇒ q
rules 10, sequents tried 11
```

A derivation that ends with $\mathrm{R}{\wedge}$ has the premises $(p \vee q) \wedge r \Rightarrow r$, by $\mathrm{L}{\wedge}$ over an axiom, and $(p \vee q) \wedge r \Rightarrow q \vee p$, by $\mathrm{L}{\wedge}$ and $\mathrm{L}{\vee}$ as above.
:::

::: solution exr:cutel-last-rule
1. $\mathrm{L}{\wedge}$ on $p \wedge q$, $\mathrm{R}{\vee}_1$ and $\mathrm{R}{\vee}_2$. All three can end a derivation: for example $\mathrm{R}{\vee}_1$ over $\mathrm{L}{\wedge}$ over the axiom $p, q \Rightarrow p$.
2. Only $\mathrm{L}{\to}$ on $p \to q$; the axiom needs $q$ on the left. It ends a derivation, with the axioms $p \to q, p \Rightarrow p$ and $p, q \Rightarrow q$ as premises.
3. $\mathrm{L}{\bot}$ and $\mathrm{R}{\wedge}$. Both end derivations: $\mathrm{L}{\bot}$ at once, and $\mathrm{R}{\wedge}$ with $\mathrm{L}{\bot}$ for each premise.
:::

::: solution exr:cutel-cut-formula
The term is an application whose function $\lambda x{:}p \to p.x$ is not a variable, so the translation proves the type of the function first and cuts it in. The cut formula is that type, $(p \to p) \to p \to p$. The derivation has $13$ rules. Removing the cut matches the step $(\lambda x{:}p \to p.x)(\lambda y{:}p.y) \to_\beta \lambda y{:}p.y$; the program reports `cut on (p → p) → p → p: premises of 5 and 7 rules, 13 steps, 2 rules after`, and the cut-free derivation has the term $\lambda x_1{:}p.x_1$, the reduct up to the name of the variable.
:::

::: solution exr:cutel-translate
The two abstractions give $\mathrm{R}{\to}$ twice. The application $x\,(\operatorname{snd} y)$ has the variable $x$ as its major part, so it becomes $\mathrm{L}{\to}$ on $q \to r$. Its left premise proves the argument $\operatorname{snd} y$, whose major part is the variable $y$, so it becomes $\mathrm{L}{\wedge}$ on $p \wedge q$ over an axiom. There is no cut. `seq -cut` prints

```text
R→   ⇒ (q → r) → p ∧ q → r
  R→   q → r ⇒ p ∧ q → r
    L→   q → r, p ∧ q ⇒ r
      L∧   q → r, p ∧ q ⇒ q
        Ax   q → r, p, q ⇒ q
      Ax   p ∧ q, r ⇒ r
rules 6, cuts 0
```

and reads back the term $\lambda x_1{:}q \to r.\lambda x_2{:}p \wedge q.x_1\,(\operatorname{snd} x_2)$, the same term up to the names of the variables.
:::

::: solution exr:cutel-eliminate-hand
Step 1: the left premise ends with $\mathrm{R}{\wedge}$ and the right premise with $\mathrm{L}{\wedge}$ on $p \wedge p$, so case 3 applies. The cut becomes a cut on $p$ between $p, p \Rightarrow p$ (the first premise of $\mathrm{R}{\wedge}$, weakened by $p$) and the premise $p, p, p \Rightarrow p$ of $\mathrm{L}{\wedge}$. Then comes a cut on $p$ between the second premise $p \Rightarrow p$ of $\mathrm{R}{\wedge}$ and the result.

Step 2: the first new cut has an axiom on the left, case 1. It becomes a contraction of $p$ in $p, p, p \Rightarrow p$, which gives the axiom $p, p \Rightarrow p$.

Step 3: the second cut has the axiom $p \Rightarrow p$ on the left, case 1 again, and contraction gives the axiom $p \Rightarrow p$.

Three steps leave one rule. With the $\mathrm{R}{\to}$ below it, the derivation is $\mathrm{R}{\to}$ over the axiom $p \Rightarrow p$, of the term $\lambda x_1{:}p.x_1$. The program prints `cut on p ∧ p: premises of 3 and 2 rules, 3 steps, 1 rules after`.
:::

::: solution exr:cutel-not-invertible
1. Take $(p \to q) \to r \Rightarrow (p \to q) \to r$. It is derivable in G4ip; `seq -prove` gives

```text
R→   (p → q) → r ⇒ (p → q) → r
  L→→  (p → q) → r, p → q ⇒ r
    R→   p → q, q → r ⇒ p → q
      L0→  p → q, q → r, p ⇒ q
        Ax   q → r, p, q ⇒ q
    Ax   p → q, r ⇒ r
rules 6, sequents tried 6
```

The rule $\mathrm{L}{\to}{\to}$ on $(p \to q) \to r$ applies to the end sequent itself, with the left premise $q \to r \Rightarrow p \to q$, and `seq -prove "q → r ⇒ p → q"` finds no derivation, with the failed branch $q \to r \Rightarrow p \to q$, $q \to r, p \Rightarrow q$.

2. The algorithm applies $\mathrm{R}{\to}$ before $\mathrm{L}{\to}{\to}$, since $\mathrm{R}{\to}$ is invertible. After it, $p \to q$ is on the left, and the left premise of $\mathrm{L}{\to}{\to}$ is derivable.
:::

::: solution exr:cutel-interpolant
1. $q$. The left part gives $p$ and $p \to q$, so $q$; with $q$, the right part gives $r \wedge s$ and so $r$. The common atoms of $p \wedge (p \to q)$ and of $q \to r \wedge s$, $r$ are only $q$.
2. $q$, as in @chk:cutel-consequences.
3. The sequent is derivable, so the theorem gives an interpolant. Its atoms must occur in $p$ and in $q \to q$, and there is no such atom. The formula $\top$ is an interpolant: $p \Rightarrow \top$ and $\top \Rightarrow q \to q$ are derivable.
:::

::: solution exr:cutel-de-morgan
The prover derives the first three, with $9$, $8$ and $10$ rules, and fails on $\neg(p \wedge q) \to \neg p \vee \neg q$:

```text
no derivation, 8 sequents tried; a failed branch:
0  ⇒ ¬(p ∧ q) → ¬p ∨ ¬q
1  ¬(p ∧ q) ⇒ ¬p ∨ ¬q
2  p → ¬q ⇒ ¬p ∨ ¬q
3  p → ¬q ⇒ ¬p
4  p → ¬q, p ⇒ ⊥
5  p, ¬q ⇒ ⊥
```

The rule $\mathrm{L}{\wedge}{\to}$ turns $\neg(p \wedge q)$ into $p \to \neg q$, and then the search must choose a side of the disjunction. The branch for $\neg p$ needs $\bot$ from $p$ and $\neg q$, which is not possible without $q$; the branch for $\neg q$ fails in the same way. The failure reflects the disjunction property: a proof would have to decide which of $\neg p$ and $\neg q$ holds from only $\neg(p \wedge q)$. A Kripke model of Chapter 3 with a root where nothing holds and two worlds above it, one with $p$ and one with $q$, refutes the law. In LK, `seq -lk` derives it:

```text
R→   ⇒ ¬(p ∧ q) → ¬p ∨ ¬q
  L→   ¬(p ∧ q) ⇒ ¬p ∨ ¬q
    R∨   ⇒ ¬p ∨ ¬q, p ∧ q
      R∧   ⇒ p ∧ q, ¬p, ¬q
        R→   ⇒ ¬p, ¬q, p
          Ax   p ⇒ ¬q, p, ⊥
        R→   ⇒ ¬p, ¬q, q
          R→   p ⇒ ¬q, q, ⊥
            Ax   p, q ⇒ q, ⊥, ⊥
    L⊥   ⊥ ⇒ ¬p ∨ ¬q
```

Each line shows the conclusion of its rule, with the formulas in the order that the program keeps.
:::

::: solution exr:cutel-growth-g4ip
`seq -growth 12` gives the column $1$, $9$, $27$, $75$, $195$, $483$, $1155$, $2691$, $6147$, $13827$, $30723$, $67587$, $147459$. The quotients $(g_n - 3)/2^n = 3n$ suggest
$$ g_n = 3n \cdot 2^n + 3 \qquad (n \geq 1), $$
and it holds for every $n$ from $1$ to $12$: for example $g_{12} = 36 \cdot 4096 + 3 = 147459$. It does not hold for $n = 0$, where the derivation is one axiom. The ratio $g_n / (10 \cdot 2^n - 9)$ tends to infinity like $3n/10$, so the prover's derivations are larger than the cut-free derivations of @prop:cutel-growth by a factor that grows with $n$. This is a measurement of one prover on one family; we do not prove the formula.
:::

::: solution exr:cutel-lean-term
```lean
import Mathlib.Tactic.ITauto

theorem f16 (A : Prop) : ¬¬(¬¬A → A) := by itauto
#print axioms f16  -- does not depend on any axioms

theorem f16term (A : Prop) : ¬¬(¬¬A → A) :=
  fun h => h (fun nna => (nna (fun a => h (fun _ => a))).elim)
#print axioms f16term  -- does not depend on any axioms
```

In the term, $h$ refutes $\neg\neg A \to A$. To reach $\bot$, apply $h$ to a function that takes $nna : \neg\neg A$ to a proof of $A$. That proof applies $nna$ to a refutation of $A$: given $a : A$, the constant function to $a$ is a proof of $\neg\neg A \to A$, and $h$ refutes it. The result is a proof of $\bot$, and `.elim` turns it into a proof of $A$.

On formula 20, `itauto` fails with the message `itauto failed` and the goal `h0 : (A → B) → B, h1 : B → A ⊢ A`. The formula has no intuitionistic proof: @prop:cutel-g4ip-equivalent with the table of @sec:cutel-g4ip, or a Kripke countermodel of Chapter 3, shows it. It is a classical tautology, and `seq -lk` derives it.
:::

::: solution exr:cutel-lk-tautology
1. $\mathrm{R}{\vee}$ gives $\Rightarrow p \to q, q \to p$. $\mathrm{R}{\to}$ on $p \to q$ gives $p \Rightarrow q, q \to p$, and $\mathrm{R}{\to}$ on $q \to p$ gives $p, q \Rightarrow q, p$, an axiom. `seq -lk` prints the same four rules.
2. If LJ derived $\Rightarrow (p \to q) \vee (q \to p)$, then by @prop:cutel-disjunction it would derive $\Rightarrow p \to q$ or $\Rightarrow q \to p$. The assignment $p = 1$, $q = 0$ refutes the first, and $p = 0$, $q = 1$ the second. But LJ derives only sequents that hold under every assignment, since each rule of LJ takes premises that hold under an assignment to a conclusion that holds under it. So LJ does not derive the formula. `seq -prove` fails on it with the branch $\Rightarrow (p \to q) \vee (q \to p)$, $\Rightarrow p \to q$, $p \Rightarrow q$.
:::

::: solution exr:cutel-admissible-proof
1. Each part is by induction on the height $h$ of the given derivation $d$, as part 1. Suppose that the last rule of $d$ does not act on the formula in question. Then each premise contains it in the same place (a left rule removes only its principal formula, and the left premise of $\mathrm{L}{\to}$ removes nothing; a right rule keeps the left side). So the induction hypothesis applies to the premises, and the same rule finishes. An axiom or $\mathrm{L}{\bot}$ whose atom or $\bot$ is not the formula in question stays an axiom or $\mathrm{L}{\bot}$. The new cases:

   - Part 2: if the last rule is $\mathrm{L}{\vee}$ on $A \vee B$, its premises are the two sequents wanted.
   - Part 3: if the last rule is $\mathrm{L}{\to}$ on $A \to B$, its right premise is $\Gamma, B \Rightarrow C$.
   - Part 4: if the last rule is $\mathrm{R}{\to}$, its premise is $\Gamma, A \Rightarrow B$. If it is a left rule, use the induction hypothesis on the premises with $A \to B$ on the right. For the left premise of $\mathrm{L}{\to}$, weaken it by $A$ (@lem:cutel-weaken) instead. It cannot be an axiom, and with $\mathrm{L}{\bot}$, take $\mathrm{L}{\bot}$ with the new sequent.
   - Part 5: if the last rule is $\mathrm{R}{\wedge}$, its premises are the two sequents. A left rule goes as in part 4, with weakening not needed. It cannot be an axiom; with $\mathrm{L}{\bot}$, take $\mathrm{L}{\bot}$ with the new right side.

   In each case the new derivation is no higher than $d$.
2. If the last rule is $\mathrm{L}{\to}$ on a formula $E \to F$ of $\Gamma$, with $\Gamma = \Gamma', E \to F$, its premises are $\Gamma, A, A \Rightarrow E$ and $\Gamma', F, A, A \Rightarrow C$, both of height less than $h$. The induction hypothesis gives $\Gamma, A \Rightarrow E$ and $\Gamma', F, A \Rightarrow C$, and $\mathrm{L}{\to}$ gives $\Gamma, A \Rightarrow C$. If it is $\mathrm{R}{\to}$ with $C = E \to F$, its premise is $\Gamma, A, A, E \Rightarrow F$; the induction hypothesis gives $\Gamma, A, E \Rightarrow F$, and $\mathrm{R}{\to}$ gives $\Gamma, A \Rightarrow C$.
3. The right side of a sequent of LJ is one formula. Weakening on the right would make two formulas, and a contraction on the right has no two copies to contract.
:::

::: solution exr:cutel-hauptsatz-cases
1. $d_1$ ends with $\mathrm{L}{\to}$ on $A \to B$, with $\Gamma = \Gamma', A \to B$, so its premises derive $\Gamma \Rightarrow A$ and $\Gamma', B \Rightarrow D$. Part 3 of @prop:cutel-inversion turns $d_2$, a derivation of $\Gamma', A \to B, D \Rightarrow C$, into a derivation $d_2'$ of $\Gamma', B, D \Rightarrow C$ that is no higher. A cut on $D$ between the right premise of $d_1$ and $d_2'$ gives $\Gamma', B \Rightarrow C$. The cut formula is the same, and the sum of heights is less, since the premise is lower than $d_1$ and $d_2'$ is no higher than $d_2$. Then $\mathrm{L}{\to}$ with the left premise $\Gamma \Rightarrow A$ of $d_1$, unchanged, gives $\Gamma \Rightarrow C$.
2. $d_1$ ends with a right rule for $D$, and $d_2$ ends with $\mathrm{L}{\to}$ on $E \to F$ in $\Gamma = \Gamma', E \to F$. Its premises derive $\Gamma, D \Rightarrow E$ and $\Gamma', F, D \Rightarrow C$. A cut on $D$ between $d_1$ and the first gives $\Gamma \Rightarrow E$. Part 3 of @prop:cutel-inversion turns $d_1$ into a derivation of $\Gamma', F \Rightarrow D$ that is no higher, and a cut on $D$ with the second premise gives $\Gamma', F \Rightarrow C$. In both cuts the formula is $D$ and the right premise is lower than $d_2$. Then $\mathrm{L}{\to}$ on $E \to F$ gives $\Gamma \Rightarrow C$.
3. $d_1$ ends with $\mathrm{R}{\vee}_1$ or $\mathrm{R}{\vee}_2$ from $\Gamma \Rightarrow A$ or $\Gamma \Rightarrow B$, and $d_2$ ends with $\mathrm{L}{\vee}$ on $A \vee B$, with premises $\Gamma, A \Rightarrow C$ and $\Gamma, B \Rightarrow C$. For $\mathrm{R}{\vee}_1$, a cut on $A$ between $\Gamma \Rightarrow A$ and $\Gamma, A \Rightarrow C$ gives $\Gamma \Rightarrow C$, and $|A| < |A \vee B|$. The premise $\Gamma, B \Rightarrow C$ is not used. $\mathrm{R}{\vee}_2$ is the same with $B$.
:::

::: solution exr:cutel-interpolation-proof
1. $\mathrm{L}{\vee}$ on $A \vee B$ in part 2: the premises, with $A$ and $B$ in part 2, give $I_1$ and $I_2$ with atoms in $\Gamma_1$ and in $\Gamma_2', A, C$, and in $\Gamma_1$ and in $\Gamma_2', B, C$. So the atoms of $I_1 \wedge I_2$ occur in $\Gamma_1$ and in $\Gamma_2', A \vee B, C$. $\mathrm{L}{\to}$ on $A \to B$ in part 2: $J$ has its atoms in $\Gamma_1$ and in $\Gamma_2, A$, and $A$ occurs in $A \to B$, which is in $\Gamma_2$. The formula $K$ has its atoms in $\Gamma_1$ and in $\Gamma_2', B, C$, and $B$ occurs in $A \to B$. So the atoms of $J \wedge K$ occur in $\Gamma_1$ and in $\Gamma_2, C$.
2. With the same split, the left premise would give $J$ with $\Gamma_1 \Rightarrow J$ and $\Gamma_2, J \Rightarrow A$. The atoms of $J$ would occur in $\Gamma_2, A$, but $A$ comes from part 1, so $J$ could have atoms that are not in $\Gamma_2, C$. Also, the formula $A \to B$ is in part 1, so $\Gamma_2, J \Rightarrow A$ is of no use on the side of part 2, which cannot apply $\mathrm{L}{\to}$ to $A \to B$.
3. Let $I$ be an interpolant of $A \mid \; \Rightarrow B$. It has no atoms. By induction on $I$, every formula built from $\bot$ with $\wedge$, $\vee$ and $\to$ is equivalent in LJ to $\bot$ or to $\top$: for example $\top \to \bot$ is equivalent to $\bot$ and $\bot \to D$ to $\top$. If $I$ is equivalent to $\bot$, then $A \Rightarrow I$ and a cut give $A \Rightarrow \bot$. If $I$ is equivalent to $\top$, then $\Rightarrow I$ and a cut with $I \Rightarrow B$ give $\Rightarrow B$. By @thm:cutel-hauptsatz, the cuts can be removed.
:::

::: solution exr:cutel-g4ip-terminates
1. $\mathrm{L}{\wedge}{\to}$. With the new weight, $w((A \wedge B) \to E) = w(A) + w(B) + w(E) + 2 = w(A \to (B \to E))$, so the premise has the same weight as the conclusion. The other rules are still decreasing.
2. Under $\mathrm{L}{\vee}{\to}$ the sum changes from $w(A) + w(B) + w(E) + 2$ to $w(A) + w(B) + 2w(E) + 2$, which is larger, since $w(E) \geq 1$. So the sum is not a measure that goes down, but each new formula is lighter than the removed one, and the multiset order sees this.
3. The rule $\mathrm{L}{\to}$ on $(p \to q) \to p$ has the left premise $(p \to q) \to p \Rightarrow p \to q$ when it is applied to that same sequent, so the premise and the conclusion are equal, and so are their weights.
:::

::: solution exr:cutel-gentzen1935
1. Let $d_2$ end with a contraction from $\Gamma, D, D \Rightarrow C$ to $\Gamma, D \Rightarrow C$. To push the cut up, cut $d_1$ (weakened by $D$) with the premise; this gives $\Gamma, D \Rightarrow C$ with a lower right premise. But one copy of $D$ is still there, and a second cut between $d_1$ and this result is needed. Its right premise is the output of the first cut elimination, whose height is not bounded by that of $d_2$. So the pair $(|D|, h(d_1) + h(d_2))$ need not go down.
2. A mix removes every copy of $D$ from the right premise at once. A mix of $d_1$ with $\Gamma, D, D \Rightarrow C$ gives the same conclusion as a mix with $\Gamma, D \Rightarrow C$, and the right premise is lower. No second step is needed.
3. A cut is a mix followed by weakenings that put back the copies of $D$ that the mix removed beyond the one that the cut removes. A mix is a series of contractions that reduce the copies of $D$ to one, followed by a cut.
4. Height-preserving contraction, @thm:cutel-admissible. Our LJ has no contraction rule, so the case of item 1 does not arise. Where the proof of @lem:cutel-cut meets two copies of $D$, in case 1 with an axiom, it contracts them by the theorem.
:::

::: solution exr:cutel-dyckhoff1992
1. Count the connectives of a sequent, on both sides. Each rule of LJ$^-$ has premises with fewer connectives than the conclusion. The right rules and $\mathrm{L}{\wedge}$, $\mathrm{L}{\vee}$ remove one, and the new rule replaces $A \to B$ and $C$ by $A$ in the left premise and $A \to B$ by $B$ in the right premise. So the length of every branch is at most the number of connectives of the end sequent, and the search stops.
2. A derivation of $\Rightarrow \neg\neg(p \vee \neg p)$ must end with $\mathrm{R}{\to}$, since the left side is empty, so it needs $\neg(p \vee \neg p) \Rightarrow \bot$. The only rule for this is the new rule on $(p \vee \neg p) \to \bot$, with the left premise $\Rightarrow p \vee \neg p$. That needs $\Rightarrow p$, which no rule gives, or $\Rightarrow \neg p$, which needs $p \Rightarrow \bot$, which no rule gives either. So LJ$^-$ does not derive the sequent. LJ derives it, since the formula has the closed term of Chapter 3 and @thm:cutel-translation applies.
3. `seq -prove "¬¬(p ∨ ¬p)"` gives

```text
R→   ⇒ ¬¬(p ∨ ¬p)
  L∨→  ¬(p ∨ ¬p) ⇒ ⊥
    L→→  ¬p, ¬¬p ⇒ ⊥
      R→   ¬p, ⊥ → ⊥ ⇒ ¬p
        L0→  ¬p, ⊥ → ⊥, p ⇒ ⊥
          L⊥   ⊥ → ⊥, p, ⊥ ⇒ ⊥
      L⊥   ¬p, ⊥ ⇒ ⊥
rules 7, sequents tried 7
```

In LJ, the proof uses $\neg(p \vee \neg p)$ twice: once to refute $\neg p$, and once inside, on $p$. In G4ip, the rule $\mathrm{L}{\vee}{\to}$ splits $\neg(p \vee \neg p)$ into $\neg p$ and $\neg\neg p$, and each is used once: $\mathrm{L}{\to}{\to}$ uses $\neg\neg p$, and $\mathrm{L}0{\to}$ uses $\neg p$ on $p$. So $\mathrm{L}{\vee}{\to}$ does the work of the second use.
:::
