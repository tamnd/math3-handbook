---
title: Other proof systems
---

Natural deduction has many rules and one axiom, the assumption. The older style of proof system has many axioms and one rule. G. Frege's *Begriffsschrift* of 1879 derived formulas from a list of axioms by modus ponens [@frege1879], and systems of this kind are named after D. Hilbert. This section gives a small one, proves its deduction theorem, and shows that it derives the same formulas as natural deduction.

## A Hilbert system

::: definition def:pnd-hilbert-system (Hilbert system)
In this section the formulas are built from the variables and $\bot$ with $\to$ only, and $\neg \varphi$ stands for $\varphi \to \bot$. The axioms are all instances of the three schemes
$$ \begin{aligned} &\mathrm{H1} \quad \varphi \to (\psi \to \varphi) \\ &\mathrm{H2} \quad (\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi)) \\ &\mathrm{H3} \quad \neg \neg \varphi \to \varphi \end{aligned} $$
and the one rule is modus ponens: from $\varphi \to \psi$ and $\varphi$, infer $\psi$. A Hilbert derivation from a set $\Gamma$ is a finite list of formulas $\varphi_1, \dots, \varphi_m$. Each $\varphi_i$ in it is a member of $\Gamma$, an axiom, or follows by modus ponens from $\varphi_j$ and $\varphi_k$ with $j, k < i$. Here modus ponens means that $\varphi_j = \varphi_k \to \varphi_i$. We write $\Gamma \vdash_{\mathrm{H}} \varphi$ if some Hilbert derivation from $\Gamma$ ends with $\varphi$. This is a **Hilbert system**.
:::

::: lean def:pnd-hilbert-system
:::

A Hilbert derivation is a list, not a tree, and nothing is ever discharged. A line may be used many times without being copied. The price is that the derivations are hard to find, even for small formulas.

::: example ex:pnd-hilbert-identity (The identity)
$\vdash_{\mathrm{H}} \varphi \to \varphi$, by the five lines of @fig:pnd-hilbert. Line 1 is H2 with $\psi = \varphi \to \varphi$ and $\chi = \varphi$. Line 2 is H1 with $\psi = \varphi \to \varphi$. Modus ponens gives line 3, line 4 is H1 with $\psi = \varphi$, and modus ponens gives line 5. In natural deduction the same formula takes one step.
:::

::: figure fig:pnd-hilbert {fig=f2-pnd-hilbert width=0.95}
The formula $\varphi \to \varphi$ in the Hilbert system (left), in five lines with their reasons, and in natural deduction (right), in one step of ${\to}\mathrm{I}$. The program of the figure checks each axiom line against its scheme and each line of modus ponens against the two lines that it cites.
:::

## The deduction theorem

The rule ${\to}\mathrm{I}$ turns a derivation from the assumption $\varphi$ into a derivation of $\varphi \to \psi$. The Hilbert system has no such rule, but it gets the same effect by a theorem about all its derivations, the **deduction theorem**.

::: theorem thm:pnd-deduction (Deduction theorem)
For each set $\Gamma$ of formulas and all formulas $\varphi$ and $\psi$: $\Gamma \cup \{\varphi\} \vdash_{\mathrm{H}} \psi$ if and only if $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$.
:::

::: proof
If $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$, add the lines $\varphi$ and $\psi$ to a derivation of $\varphi \to \psi$; the second follows by modus ponens. This gives $\Gamma \cup \{\varphi\} \vdash_{\mathrm{H}} \psi$.

Conversely, let $\psi_1, \dots, \psi_m$ be a Hilbert derivation from $\Gamma \cup \{\varphi\}$. We show by strong induction on $i$ that $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi_i$ for each $i$. There are three cases.

1. $\psi_i = \varphi$. Then $\varphi \to \psi_i$ is $\varphi \to \varphi$, which @ex:pnd-hilbert-identity derives from no assumptions.
2. $\psi_i$ is an axiom or a member of $\Gamma$. The three lines $\psi_i$, then $\psi_i \to (\varphi \to \psi_i)$ by H1, then $\varphi \to \psi_i$ by modus ponens, derive $\varphi \to \psi_i$ from $\Gamma$.
3. $\psi_i$ follows from $\psi_j = \psi_k \to \psi_i$ and $\psi_k$ with $j, k < i$. By the hypothesis of the induction, $\Gamma \vdash_{\mathrm{H}} \varphi \to (\psi_k \to \psi_i)$ and $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi_k$. Write the two derivations one after the other, and add the instance $(\varphi \to (\psi_k \to \psi_i)) \to ((\varphi \to \psi_k) \to (\varphi \to \psi_i))$ of H2 and two steps of modus ponens. The last line is $\varphi \to \psi_i$.

For $i = m$ this gives $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$.
:::

::: lean thm:pnd-deduction
:::

The proof is an algorithm: it turns a derivation of $m$ lines from $\Gamma \cup \{\varphi\}$ into one of $\varphi \to \psi$ from $\Gamma$, and the function `Deduce` of examples/F2/nd carries it out. Cases 2 and 3 add three lines for each line, and case 1 adds five lines once, so the result has at most $3m + 2$ lines (@exr:pnd-deduce-bound). The deduction theorem is the reason why H1 and H2 are the axioms: case 2 needs H1, case 3 needs H2, and case 1 needs both.

## The two systems agree

We compare the Hilbert system with the part of natural deduction that has the same formulas. A derivation in which each formula is built from variables and $\bot$ with $\to$ can use only the rules ${\to}\mathrm{I}$, ${\to}\mathrm{E}$, ${\bot}\mathrm{E}$ and RAA. In one direction the translation is an algorithm.

::: algorithm alg:pnd-hilbert-to-nd (From a Hilbert derivation to a tree)
Input: a Hilbert derivation $\varphi_1, \dots, \varphi_m$ from $\Gamma$, with the reason of each line. Output: a tree $T_i$ for each line.

1. for $i = 1, \dots, m$:
2. if $\varphi_i \in \Gamma$: let $T_i$ be the leaf $\varphi_i$ with the label $0$
3. if $\varphi_i$ is an axiom: let $T_i$ be the derivation of @ex:pnd-h1, @ex:pnd-h2 or @prop:pnd-double-negation for it
4. if $\varphi_i$ follows from $\varphi_j = \varphi_k \to \varphi_i$ and $\varphi_k$: let $T_i$ be ${\to}\mathrm{E}$ with the premises $T_j$ and $T_k$
5. return $T_m$
:::

The program follows the algorithm line by line. The function `axiomND` builds the three derivations of step 3.

```go file=examples/F2/nd/hilbert.go region=hilbert-to-nd
nd := make([]*Derivation, len(lines))
for i, l := range lines {
    switch l.Why {
    case "hyp":
        nd[i] = &Derivation{Rule: "hyp", Labels: []int{0}, Concl: l.F}
    case "mp":
        nd[i] = &Derivation{Rule: "impE", Concl: l.F, Sub: []*Derivation{nd[l.From[0]], nd[l.From[1]]}}
    default:
        nd[i] = axiomND(Norm(l.F), l.Why)
    }
}
return nd[len(nd)-1]
```

::: theorem thm:pnd-hilbert-equivalent (The two systems agree)
Let $\Gamma$ and $\varphi$ be built from variables and $\bot$ with $\to$. Then $\Gamma \vdash_{\mathrm{H}} \varphi$ if and only if there is a derivation of $\varphi$ in natural deduction, with all its formulas built in the same way, whose open assumptions have their formulas in $\Gamma$.
:::

::: proof
Let $\varphi_1, \dots, \varphi_m$ be a Hilbert derivation from $\Gamma$. We show by strong induction on $i$ that the tree $T_i$ of @alg:pnd-hilbert-to-nd is a derivation of $\varphi_i$ whose open assumptions are pairs $(\gamma, 0)$ with $\gamma \in \Gamma$. For a member of $\Gamma$ this is clear. For an axiom, $T_i$ is a derivation with no open assumptions. For modus ponens, $T_j$ and $T_k$ are derivations by the hypothesis of the induction, ${\to}\mathrm{E}$ discharges nothing, and the open assumptions of $T_i$ are those of $T_j$ and $T_k$. The formulas of $T_i$ are built from those of the axioms and of $\Gamma$, so from variables and $\bot$ with $\to$.

Conversely, we show by induction on derivations (@lem:pnd-induction-derivations) that for each such derivation $D$ of $\psi$, and each set $\Delta$ that contains the formulas of the open assumptions of $D$, $\Delta \vdash_{\mathrm{H}} \psi$.

1. $D$ is a leaf $\psi$. Then $\psi \in \Delta$, and the one line $\psi$ is a Hilbert derivation.
2. $D$ ends with ${\to}\mathrm{E}$ from $\alpha \to \psi$ and $\alpha$. The open assumptions of both premises lie in $\Delta$, so $\Delta \vdash_{\mathrm{H}} \alpha \to \psi$ and $\Delta \vdash_{\mathrm{H}} \alpha$, and modus ponens gives $\psi$.
3. $D$ ends with ${\to}\mathrm{I}^n$, $\psi = \alpha \to \beta$. The open assumptions of the premise lie in $\Delta \cup \{\alpha\}$, since only the pairs $(\alpha, n)$ are discharged. So $\Delta \cup \{\alpha\} \vdash_{\mathrm{H}} \beta$, and @thm:pnd-deduction gives $\Delta \vdash_{\mathrm{H}} \alpha \to \beta$.
4. $D$ ends with ${\bot}\mathrm{E}$. Then $\Delta \vdash_{\mathrm{H}} \bot$. Add the instance $\bot \to (\neg \psi \to \bot)$ of H1, which is $\bot \to \neg \neg \psi$; modus ponens gives $\neg \neg \psi$, and H3 with modus ponens gives $\psi$.
5. $D$ ends with $\mathrm{RAA}^n$. As in case 3, $\Delta \cup \{\neg \psi\} \vdash_{\mathrm{H}} \bot$, so $\Delta \vdash_{\mathrm{H}} \neg \psi \to \bot$, which is $\neg \neg \psi$. Then H3 and modus ponens give $\psi$.

For $\Delta = \Gamma$ and $D$ a derivation of $\varphi$ this gives $\Gamma \vdash_{\mathrm{H}} \varphi$.
:::

::: lean thm:pnd-hilbert-equivalent
:::

The translation of @alg:pnd-hilbert-to-nd can make the tree much larger than the list of lines, since a line that is used twice is copied twice. The converse direction, through the deduction theorem, can also make the list longer: each use of ${\to}\mathrm{I}$ triples it. @exr:pnd-hilbert-all extends the Hilbert system to $\wedge$ and $\vee$ by more axioms.

## Sequents

In the same work as natural deduction, G. Gentzen introduced a third form of proof system, the calculus of sequents [@gentzen1935]. A sequent $\Gamma \Rightarrow \Delta$ is a pair of finite lists of formulas, read "if all formulas of $\Gamma$ hold, then some formula of $\Delta$ holds". Its rules act on both sides: each connective has a rule that introduces it on the left and one that introduces it on the right, and no rule removes a connective. One rule, cut, does remove a formula: from $\Gamma \Rightarrow \Delta, \varphi$ and $\varphi, \Gamma \Rightarrow \Delta$ it gives $\Gamma \Rightarrow \Delta$, as @prop:pnd-cut does for natural deduction. Gentzen proved that each derivation can be rewritten without cut. Then each formula in a derivation is a subformula of a formula of the conclusion, which makes the search for derivations finite in propositional logic. F13 returns to this theorem.

::: check chk:pnd-hilbert
1. Which scheme does $(p \to q) \to (r \to (p \to q))$ match?
2. Use @thm:pnd-deduction to show $\varphi \to \psi, \psi \to \chi \vdash_{\mathrm{H}} \varphi \to \chi$.
3. Is $\neg \neg p \to p$ derivable in the Hilbert system without H3, by @thm:pnd-hilbert-equivalent and @sec:pnd-classical?
:::
