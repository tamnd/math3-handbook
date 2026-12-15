---
title: Exercises
---

::: exercise exr:pnd-derive-basic {level=1}
Give a derivation for each claim.

1. $\vdash (p \wedge q) \to (p \vee q)$
2. $p \to (q \to r) \vdash q \to (p \to r)$
3. $\vdash (p \to q) \to ((q \to r) \to (p \to r))$
4. $p \vee p \vdash p$
:::

::: exercise exr:pnd-find-fault {level=1}
None of these trees is a derivation of its last formula from no assumptions. Find the fault in each, and say whether the tree is a derivation from some set of assumptions.

1. $\dfrac{\dfrac{[p]^1}{p \vee q}\ {\vee}\mathrm{I}}{q \to (p \vee q)}\ {\to}\mathrm{I}^1$
2. $\dfrac{p \to q \quad q}{p}\ {\to}\mathrm{E}$
3. $\dfrac{p \vee q \quad [p]^1 \quad \dfrac{[q]^2}{p \vee q}\ {\vee}\mathrm{I}}{p}\ {\vee}\mathrm{E}^{1, 2}$
4. $\dfrac{\dfrac{[p]^1}{p \to p}\ {\to}\mathrm{I}^1 \qquad [p]^1}{(p \to p) \wedge p}\ {\wedge}\mathrm{I}$
:::

::: exercise exr:pnd-open-assumptions {level=1}
Find the open assumptions of each derivation, and the claim $\Gamma \vdash \varphi$ that it shows with the smallest $\Gamma$.

1. $\dfrac{\dfrac{p \wedge q}{p}\ {\wedge}\mathrm{E} \qquad \dfrac{r}{r \vee s}\ {\vee}\mathrm{I}}{p \wedge (r \vee s)}\ {\wedge}\mathrm{I}$, with the label 1 on the leaf $r$.
2. $\dfrac{p \vee q \quad \dfrac{p}{q \vee p}\ {\vee}\mathrm{I} \quad \dfrac{q}{q \vee p}\ {\vee}\mathrm{I}}{q \vee p}\ {\vee}\mathrm{E}^{1, 2}$, with the label 1 on the leaves $p \vee q$ and $p$, and the label 2 on the leaf $q$.
3. The tree of @ex:pnd-curry without its last step.
:::

::: exercise exr:pnd-negation {level=1}
Give intuitionistic derivations.

1. $\varphi \to \psi \vdash_{\mathrm{i}} \neg \neg \varphi \to \neg \neg \psi$
2. $\vdash_{\mathrm{i}} \neg (\varphi \leftrightarrow \neg \varphi)$
3. $\varphi \vee \psi \vdash_{\mathrm{i}} \neg (\neg \varphi \wedge \neg \psi)$
:::

::: exercise exr:pnd-distributive {level=2}
Give intuitionistic derivations of the four claims.

1. $\varphi \wedge (\psi \vee \chi) \vdash_{\mathrm{i}} (\varphi \wedge \psi) \vee (\varphi \wedge \chi)$, and the converse.
2. $\varphi \vee (\psi \wedge \chi) \vdash_{\mathrm{i}} (\varphi \vee \psi) \wedge (\varphi \vee \chi)$, and the converse.
:::

::: exercise exr:pnd-linear {level=2}
1. Prove $\vdash (\varphi \to \psi) \vee (\psi \to \varphi)$. Use @prop:pnd-excluded-middle for $\varphi$ and @prop:pnd-cut.
2. Give a second derivation that starts with the assumption $\neg ((\varphi \to \psi) \vee (\psi \to \varphi))$ and ends with RAA.
3. Read the formula as a statement about two propositions. Why is it surprising at first sight?
:::

::: exercise exr:pnd-iff {level=2}
Recall that $\varphi \leftrightarrow \psi$ stands for $(\varphi \to \psi) \wedge (\psi \to \varphi)$. Derive:

1. $\vdash (\varphi \leftrightarrow \psi) \to (\psi \leftrightarrow \varphi)$;
2. $\varphi \leftrightarrow \psi, \psi \leftrightarrow \chi \vdash \varphi \leftrightarrow \chi$;
3. $\varphi \leftrightarrow \psi \vdash \neg \varphi \leftrightarrow \neg \psi$, without RAA.
:::

::: exercise exr:pnd-fitch-to-tree {level=2}
Here is a derivation as lines with boxes. The box of line 1 runs to line 8, and the box of line 2 runs to line 7.

| Line | Formula | Reason |
| --- | --- | --- |
| 1 | $(p \to q) \wedge (p \to r)$ | assume |
| 2 | $p$ | assume |
| 3 | $p \to q$ | ${\wedge}\mathrm{E}\ 1$ |
| 4 | $q$ | ${\to}\mathrm{E}\ 3, 2$ |
| 5 | $p \to r$ | ${\wedge}\mathrm{E}\ 1$ |
| 6 | $r$ | ${\to}\mathrm{E}\ 5, 2$ |
| 7 | $q \wedge r$ | ${\wedge}\mathrm{I}\ 4, 6$ |
| 8 | $p \to (q \wedge r)$ | ${\to}\mathrm{I}\ [2, 7]$ |
| 9 | $((p \to q) \wedge (p \to r)) \to (p \to (q \wedge r))$ | ${\to}\mathrm{I}\ [1, 8]$ |

1. Turn the lines into a tree. How many nodes has the tree, and why is it larger than the list of lines?
2. Write the derivation of @ex:pnd-curry as lines with boxes. How many lines does it have, and how many nodes has the tree?
:::

::: exercise exr:pnd-labels {level=2}
1. Prove the remark of @sec:pnd-derived-rules by induction on derivations. Let $(\varphi, n)$ be an open assumption of $D$. If each leaf of $D$ that carries this pair and is open gets the label $0$, the result is a derivation with the same conclusion.
2. Prove that each derivation can be relabelled so that no two discharging rules have the same label and the two labels of each ${\vee}\mathrm{E}$ differ, with the same conclusion and the same open assumptions.
3. After the relabelling of part 2, show that an assumption with the label $n \geq 1$ is discharged exactly when the rule with the label $n$ lies below it, in the premise that the rule names.
:::

::: exercise exr:pnd-compute {level=2 compute=true}
Use the package examples/F2/nd, or write your own checker that follows @alg:pnd-check.

1. Write the derivations of @ex:pnd-or-commute, @prop:pnd-peirce and @ex:pnd-curry, with $p$, $q$ and $r$ for the letters, in the text format, and check them.
2. Write the trees of @exr:pnd-find-fault in the text format, and compare the messages of the checker with your answers.
3. Turn the five lines of @ex:pnd-hilbert-identity into a tree with `ToND`. How many nodes has the tree, and why?
:::

::: exercise exr:pnd-deduce-bound {level=3}
1. Prove that the proof of @thm:pnd-deduction turns a Hilbert derivation of $m$ lines into one of at most $3m + 2$ lines, if the five lines of case 1 are written only once. When is the bound reached?
2. Apply the proof by hand to the derivation $p$, $p \to q$, $q$, $q \to r$, $r$ from $\{p, p \to q, q \to r\}$, with $\varphi = p$. How many lines does the result have?
3. Apply @thm:pnd-deduction $k$ times to a derivation of $m$ lines from $\{\varphi_1, \dots, \varphi_k\}$. Give an upper bound for the number of lines of the result.
:::

::: exercise exr:pnd-hilbert-all {level=3}
Extend the Hilbert system of @def:pnd-hilbert-system to all formulas in $\wedge$, $\vee$, $\to$ and $\bot$ by the axiom schemes $\varphi \wedge \psi \to \varphi$, $\varphi \wedge \psi \to \psi$, $\varphi \to (\psi \to \varphi \wedge \psi)$, $\varphi \to \varphi \vee \psi$, $\psi \to \varphi \vee \psi$ and $(\varphi \to \chi) \to ((\psi \to \chi) \to (\varphi \vee \psi \to \chi))$.

1. Show that @thm:pnd-deduction holds for the extended system.
2. Show that $\Gamma \vdash_{\mathrm{H}} \varphi$ in the extended system if and only if $\Gamma \vdash \varphi$, for all formulas.
:::

::: exercise exr:pnd-cut-size {level=3}
1. Let $D$ have $d$ nodes, and let $E$ have $e$ nodes, $k$ of them open leaves $\varphi$. How many nodes has the derivation of @prop:pnd-cut?
2. Let $\alpha_i = p_{i-1} \to (p_{i-1} \to p_i)$. Give a derivation $E_i$ of $p_i$ from $\alpha_i$ and $p_{i-1}$ with two leaves $p_{i-1}$. Cut $E_1$ into $E_2$, the result into $E_3$, and so on. How many nodes has the derivation of $p_n$ from $\alpha_1, \dots, \alpha_n, p_0$ that you get?
3. Find a derivation of $p_n$ from the same assumptions whose number of nodes is linear in $n$.
:::

::: exercise exr:pnd-peirce-em {level=3}
Let $\mathrm{EM}$ be the set of all formulas $\alpha \vee \neg \alpha$.

1. Show $\varphi \vee \neg \varphi \vdash_{\mathrm{i}} ((\varphi \to \psi) \to \varphi) \to \varphi$.
2. Show $\varphi \vee \neg \varphi \vdash_{\mathrm{i}} \neg \neg \varphi \to \varphi$.
3. Prove that $\Gamma \vdash \varphi$ if and only if $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$. Replace each step of RAA by a step of ${\vee}\mathrm{E}$.
:::

::: exercise exr:pnd-glivenko-one {level=3}
Give intuitionistic derivations of the double negations of three classical laws:

1. $\vdash_{\mathrm{i}} \neg \neg (\neg \neg \varphi \to \varphi)$;
2. $\vdash_{\mathrm{i}} \neg \neg (((\varphi \to \psi) \to \varphi) \to \varphi)$;
3. $\vdash_{\mathrm{i}} \neg \neg ((\varphi \to \psi) \vee (\psi \to \varphi))$.
:::

::: exercise exr:pnd-gentzen {level=4 source=gentzen1935}
G. Gentzen's calculus NJ has the rules of this chapter without RAA, but it treats $\neg$ as a connective of its own. Its rules for $\neg$ are ${\neg}\mathrm{I}$ (from a derivation of $\bot$ from $[\varphi]$, infer $\neg \varphi$) and ${\neg}\mathrm{E}$ (from $\varphi$ and $\neg \varphi$, infer $\bot$). His classical calculus NK adds the formulas $\varphi \vee \neg \varphi$ as assumptions that need no discharge.

1. Show that with $\neg$ as a connective, NJ derives $\neg \varphi \to (\varphi \to \bot)$ and $(\varphi \to \bot) \to \neg \varphi$. So NJ agrees with the system of this chapter without RAA.
2. Use @exr:pnd-peirce-em to show that NK and our natural deduction derive the same formulas.
3. In the calculus of sequents, the order of the formulas on each side of a sequent does not matter. A sequent $\Gamma \Rightarrow \Delta$ is derivable from the axioms $\varphi \Rightarrow \varphi$ by rules that include these three. From $\varphi, \Gamma \Rightarrow \Delta$ infer $\Gamma \Rightarrow \Delta, \neg \varphi$. From $\Gamma \Rightarrow \Delta, \varphi$ infer $\Gamma \Rightarrow \Delta, \varphi \vee \psi$, and the same with $\psi \vee \varphi$. From $\Gamma \Rightarrow \Delta, \chi, \chi$ infer $\Gamma \Rightarrow \Delta, \chi$. Derive $\Rightarrow p \vee \neg p$. Why does the derivation need two formulas on the right?
:::

::: exercise exr:pnd-frege {level=4 source=frege1879}
@exr:plf-frege lists the six propositional axioms of Frege's *Begriffsschrift*, in the letters $a$, $b$, $c$, $d$. Read $\neg$ as $\cdot \to \bot$.

1. Frege's first two axioms are H1 and H2 up to the names of the letters. Show that his third axiom, $(d \to (b \to a)) \to (b \to (d \to a))$, is derivable in the Hilbert system from H1 and H2, without H3. Use @thm:pnd-deduction.
2. Show that his fourth and sixth axioms, $(b \to a) \to (\neg a \to \neg b)$ and $a \to \neg \neg a$, are derivable from H1 and H2.
3. His fifth axiom is H3. Conclude that each formula that Frege's axioms derive by modus ponens is derivable in the Hilbert system of @def:pnd-hilbert-system.
:::

::: exercise exr:pnd-glivenko {level=4 source=vandalen2013}
Prove Glivenko's theorem: if $\vdash \varphi$, then $\vdash_{\mathrm{i}} \neg \neg \varphi$.

1. Show $\neg \neg (\alpha \to \beta), \neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg \beta$, and $\neg \neg \alpha, \neg \neg \beta \vdash_{\mathrm{i}} \neg \neg (\alpha \wedge \beta)$, and $\neg \neg \bot \vdash_{\mathrm{i}} \bot$.
2. Show by induction on derivations: if $D$ derives $\psi$ from $\Gamma$, then $\{\neg \neg \gamma : \gamma \in \Gamma\} \vdash_{\mathrm{i}} \neg \neg \psi$. For ${\to}\mathrm{I}$, show first that $\neg \neg \alpha \to \neg \neg \beta \vdash_{\mathrm{i}} \neg \neg (\alpha \to \beta)$. For RAA, use part 1 of @chk:pnd-classical.
3. Conclude the theorem. What does it give for $p \vee \neg p$, and how does this compare with @sec:pnd-classical?
:::
