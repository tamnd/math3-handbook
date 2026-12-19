---
title: Soundness
---

Each rule of natural deduction was chosen to agree with the truth tables. In this section we turn that remark into a theorem, and we use the theorem to prove that some formulas are not derivable.

## The soundness theorem

As in Chapter 3, a derivation reads $\neg \varphi$ as $\varphi \to \bot$ and $\varphi \leftrightarrow \psi$ as $(\varphi \to \psi) \wedge (\psi \to \varphi)$. These forms have the same values under each assignment, since $\max(1 - a, 0) = 1 - a$. So the reading changes no value, and we may treat only the connectives $\wedge$, $\vee$, $\to$ and the constant $\bot$.

::: theorem thm:psc-soundness (Soundness)
For each set $\Gamma$ of formulas and each formula $\varphi$: if $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$.
:::

The **soundness theorem** says that derivations never lead from true assumptions to a false conclusion. Its proof needs a stronger claim, about each derivation and its open assumptions. The open assumptions of a derivation can change from a premise to the conclusion, and the induction must follow them.

::: proof
For a derivation $D$ with the conclusion $\varphi$ and the set $A$ of open assumptions, let $P(D)$ say: each truth assignment $v$ that satisfies the formulas of all pairs in $A$ satisfies $\varphi$. We prove $P(D)$ for each $D$ by induction on derivations (@lem:pnd-induction-derivations). Then the theorem follows: if $D$ derives $\varphi$ from $\Gamma$, the formulas of $A$ lie in $\Gamma$, so each $v$ that satisfies $\Gamma$ satisfies them, and so $\overline{v}(\varphi) = 1$.

A derivation with one node $\varphi$ has $A = \{(\varphi, n)\}$, and $P$ holds. Now let $D$ end with a rule, let $D_1, \dots, D_k$ be the derivations of its premises with the open assumptions $A_1, \dots, A_k$, and suppose that $P$ holds for each $D_i$. Fix an assignment $v$ that satisfies the formulas of $A$. For each premise in which the rule discharges nothing, $A_i \subseteq A$, so $v$ satisfies the formulas of $A_i$ and the premise is true under $v$. We check each rule.

1. ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$, ${\vee}\mathrm{I}$ and ${\to}\mathrm{E}$ discharge nothing. Their premises are true under $v$, and the truth tables give the conclusion: $\min(a, b) = 1$ when $a = b = 1$; $a = 1$ when $\min(a, b) = 1$; $\max(a, b) = 1$ when $a = 1$; and $b = 1$ when $a = 1$ and $\max(1 - a, b) = 1$.
2. ${\bot}\mathrm{E}$. Its premise $\bot$ would be true under $v$, which is impossible. So no $v$ satisfies the formulas of $A$, and $P(D)$ holds.
3. ${\to}\mathrm{I}^n$, with the conclusion $\varphi \to \psi$. If $\overline{v}(\varphi) = 0$, then $\overline{v}(\varphi \to \psi) = 1$. If $\overline{v}(\varphi) = 1$, then $v$ satisfies the formulas of $A_1$, because $A_1 \subseteq A \cup \{(\varphi, n)\}$. By $P(D_1)$, $\overline{v}(\psi) = 1$, so $\overline{v}(\varphi \to \psi) = 1$.
4. ${\vee}\mathrm{E}^{m, n}$, with the premises $\varphi \vee \psi$, $\chi$ and $\chi$. The first premise discharges nothing, so $\overline{v}(\varphi \vee \psi) = 1$. Say $\overline{v}(\varphi) = 1$. Then $v$ satisfies the formulas of $A_2 \subseteq A \cup \{(\varphi, m)\}$, and $P(D_2)$ gives $\overline{v}(\chi) = 1$. The case $\overline{v}(\psi) = 1$ uses $D_3$ in the same way.
5. $\mathrm{RAA}^n$, with the conclusion $\varphi$. If $\overline{v}(\varphi) = 0$, then $\overline{v}(\neg \varphi) = 1$, and $v$ satisfies the formulas of $A_1 \subseteq A \cup \{(\neg \varphi, n)\}$. By $P(D_1)$, $\overline{v}(\bot) = 1$, which is impossible. So $\overline{v}(\varphi) = 1$.

So $P(D)$ holds in each case.
:::

::: lean thm:psc-soundness
:::

The case of ${\to}\mathrm{I}$ shows why the claim must speak of the open assumptions and not only of $\Gamma$. Inside the derivation, the premise $\psi$ depends on the extra assumption $\varphi$, and it need not be true under $v$. The induction follows the assumption from the leaf down to the rule that discharges it.

## Showing that a formula is not derivable

Soundness turns a question about all derivations into a question about one assignment. To prove $\Gamma \nvdash \varphi$, we cannot list the derivations, since there are infinitely many. But if we find an assignment $v$ that satisfies $\Gamma$ and gives $\varphi$ the value $0$, then $\Gamma \not\models \varphi$, and soundness gives $\Gamma \nvdash \varphi$. Such a $v$ is a *countermodel*.

::: example ex:psc-converse (A converse is not derivable)
Is $p$ derivable from $p \to q$ and $q$? Read in English, this is the step "if it rains, the street is wet; the street is wet; so it rains", which is not valid. The assignment $v(p) = 0$, $v(q) = 1$ gives $p \to q$ and $q$ the value $1$ and $p$ the value $0$. So $p \to q, q \not\models p$, and by soundness $p \to q, q \nvdash p$. @fig:psc-countermodel shows the table, with the countermodel in the third row.
:::

::: figure fig:psc-countermodel {fig=f2-psc-countermodel width=0.7}
The table of the two assumptions $p \to q$ and $q$ and the conclusion $p$. In the rows where both assumptions have the value $1$, the conclusion must have the value $1$ for a consequence. The marked row $p = 0$, $q = 1$ breaks this. It is a countermodel, and by soundness no derivation of $p$ from $p \to q$ and $q$ exists.
:::

The same method proves that the rules of Chapter 3 cannot derive $\bot$ from no assumptions: each assignment gives $\bot$ the value $0$. A countermodel is a short certificate of non-derivability, in the same way as a derivation is a certificate of derivability. A program finds a countermodel by search. It asks whether $\Gamma \cup \{\neg \varphi\}$ is satisfiable (@prop:plf-consequence-unsat), with the tools of Chapter 2.

::: algorithm alg:psc-countermodel (Search for a countermodel)
Input: a finite set $\Gamma$ of formulas and a formula $\varphi$. Output: an assignment $v$ that satisfies $\Gamma$ with $\overline{v}(\varphi) = 0$, or the answer that $\Gamma \models \varphi$.

1. $C \gets$ the clauses of the Tseitin transformation of each formula of $\Gamma$ and of $\neg \varphi$, with new variables that differ from formula to formula
2. run DPLL on $C$; if it reports that $C$ is unsatisfiable, return "$\Gamma \models \varphi$"
3. otherwise, return the values of the satisfying assignment on the variables of $\Gamma$ and $\varphi$
:::

The Tseitin transformation keeps satisfiability (@prop:bool-tseitin), and the clauses of different formulas share only the variables of the formulas. So $C$ is satisfiable exactly when $\Gamma \cup \{\neg \varphi\}$ is. The package examples/F2/sat carries out the algorithm with the functions `Tseitin` and `DPLL` of Chapter 2:

```go file=examples/F2/sat/countermodel.go region=countermodel
var vs Vars
var c CNF
for _, g := range gamma {
    c = append(c, Tseitin(g, &vs)...)
}
c = append(c, Tseitin(formula.Neg(phi), &vs)...)
v, ok := DPLL(c, len(vs.Names), &Stats{})
if !ok {
    return nil, false // Γ ∪ {¬φ} is unsatisfiable, so Γ ⊨ φ
}
a := formula.Assignment{}
for k, name := range vs.Names {
    if name[0] != '_' { // skip the new variables of the Tseitin transformation
        a[name] = v[k+1]
    }
}
return a, true
```

The tests of the package run `Countermodel` on the tautologies of F1, Chapter 1, where it finds no countermodel, and on random pairs $\Gamma$, $\varphi$, where it agrees with the truth table. When it returns "$\Gamma \models \varphi$", @sec:psc-completeness shows that a derivation exists. The program does not build it.

## A table of three values

Chapter 3 claimed that each derivation of Peirce's law uses RAA (@prop:pnd-peirce), and that $p \vee \neg p$ has no intuitionistic derivation. Soundness with the values $0$ and $1$ cannot show this, since these formulas are tautologies. We change the values. Take the three values $0 < \tfrac{1}{2} < 1$, and define functions on them:
$$ a \wedge b = \min(a, b), \qquad a \vee b = \max(a, b), \qquad a \to b = \begin{cases} 1 & \text{if } a \leq b, \\ b & \text{if } a > b, \end{cases} \qquad \bot = 0. $$
On $0$ and $1$ these are the truth tables of Chapter 1. With $\neg a = a \to 0$ we get $\neg 0 = 1$ and $\neg \tfrac{1}{2} = \neg 1 = 0$. A three-valued assignment $w$ gives each variable one of the three values, and it extends to all formulas by these functions, as in @thm:plf-valuation-extension. We write $\overline{w}(\varphi)$ for the value of $\varphi$.

::: proposition prop:psc-peirce-not-intuitionistic (Three values and intuitionistic logic)
Let $D$ be an intuitionistic derivation with the conclusion $\varphi$ and the open assumptions $A$. For each three-valued assignment $w$, $\overline{w}(\varphi) \geq \min \{\overline{w}(\chi) : (\chi, n) \in A\}$, where the minimum of the empty set is $1$. In particular, if $\vdash_{\mathrm{i}} \varphi$, then $\overline{w}(\varphi) = 1$ for each $w$. So none of
$$ p \vee \neg p, \qquad \neg \neg p \to p, \qquad ((p \to q) \to p) \to p $$
is derivable without RAA.
:::

::: proof
Two facts about the three values carry the proof. First, for all $a$, $b$, $c$: $\min(c, a) \leq b$ if and only if $c \leq (a \to b)$. If $a \leq b$, both sides hold. If $a > b$, the right side says $c \leq b$, and $\min(c, a) \leq b$ holds exactly when $c \leq b$, since $a > b$. Second, $\min(c, \max(a, b)) = \max(\min(c, a), \min(c, b))$, as for any numbers.

Write $m(A)$ for the minimum of the values of the formulas of $A$. We prove $\overline{w}(\varphi) \geq m(A)$ by induction on $D$, as in the proof of @thm:psc-soundness. A derivation with one node is clear. For ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$ and ${\vee}\mathrm{I}$ the claim follows from the properties of $\min$ and $\max$. For ${\to}\mathrm{E}$, the first fact with $c = (a \to b)$ gives $\min(a \to b, a) \leq b$. For ${\bot}\mathrm{E}$, $m(A) \leq \overline{w}(\bot) = 0$, so $m(A) = 0$. For ${\to}\mathrm{I}^n$ with the conclusion $\varphi \to \psi$: $A_1 \subseteq A \cup \{(\varphi, n)\}$, so $\min(m(A), \overline{w}(\varphi)) \leq m(A_1) \leq \overline{w}(\psi)$, and the first fact gives $m(A) \leq \overline{w}(\varphi \to \psi)$. For ${\vee}\mathrm{E}$, let $m = m(A)$. Then $m \leq \max(\overline{w}(\varphi), \overline{w}(\psi))$, and $\min(m, \overline{w}(\varphi)) \leq \overline{w}(\chi)$ and $\min(m, \overline{w}(\psi)) \leq \overline{w}(\chi)$ by the two other premises. The second fact gives $m = \min(m, \max(\overline{w}(\varphi), \overline{w}(\psi))) \leq \overline{w}(\chi)$.

Now let $w(p) = \tfrac{1}{2}$ and $w(q) = 0$. Then $\overline{w}(p \vee \neg p) = \max(\tfrac{1}{2}, 0) = \tfrac{1}{2}$ and $\overline{w}(\neg \neg p \to p) = (1 \to \tfrac{1}{2}) = \tfrac{1}{2}$. For Peirce's law, $p \to q = 0$, so $(p \to q) \to p = 1$, and the whole formula has the value $1 \to \tfrac{1}{2} = \tfrac{1}{2}$. None of the three has the value $1$.
:::

::: lean prop:psc-peirce-not-intuitionistic
:::

The rule RAA is where the proof breaks, and it must break, since RAA derives all three formulas. In the derivation of $\neg \neg p \to p$, RAA derives $p$ from a derivation of $\bot$ from $\neg \neg p$ and $\neg p$. Under $w(p) = \tfrac{1}{2}$ the assumption $\neg p$ has the value $0$, so the claim for the premise only says $0 \geq 0$. But the conclusion $p$ has the one open assumption $\neg \neg p$, with the value $1$, and $p$ has the value $\tfrac{1}{2}$. @fig:psc-three-valued gives the computations. The three values form a small Heyting algebra, and the proof works for each Heyting algebra in place of these three values. Kripke models do the same work for all formulas that intuitionistic logic does not derive [@vandalen2013].

::: figure fig:psc-three-valued {fig=f2-psc-three-valued width=0.95}
Left: the table of $a \to b$ on the values $0$, $\tfrac{1}{2}$ and $1$. The four corner entries are the classical table. Right: the values of the three formulas of @prop:psc-peirce-not-intuitionistic under $w(p) = \tfrac{1}{2}$, $w(q) = 0$, computed from the inside out. Each formula ends with the value $\tfrac{1}{2}$, not $1$.
:::

::: check chk:psc-soundness
1. Find a countermodel that shows $p \vee q \nvdash p \wedge q$.
2. In the proof of @thm:psc-soundness, which case uses that $\bot$ is false under each assignment?
3. Compute the value of $\neg \neg (p \vee \neg p)$ under $w(p) = \tfrac{1}{2}$. Does the result agree with $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$ of Chapter 3?
:::
