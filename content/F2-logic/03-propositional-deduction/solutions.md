---
title: Solutions
---

## Check yourself

::: answer chk:pnd-why
1. $2^{30}$ rows, more than $10^9$. Reason: if the conjunction is true, then each of its parts is true, and $p_1$ is one of them.
2. Only $p \to q$. The other two are claims about formulas, in the metalanguage.
3. Property 3 fails: the system proves $\bot$ from no assumptions, and $\bot$ is not a consequence of $\emptyset$. Properties 1, 2 and 4 can hold, for example for a system with the one rule "infer any formula from no premises".
:::

::: answer chk:pnd-trees
1. Yes, by step 1 of @def:pnd-derivation. It shows $p \vdash p$, and $\Gamma \vdash p$ for each $\Gamma$ that contains $p$.
2. It shows $\Gamma \vdash p \wedge q$ for each $\Gamma$ that contains $p$ and $q$.
3. No. The rule ${\to}\mathrm{I}^1$ discharges $p$, and its premise has the open pair $(q, 1)$ with $q \neq p$, so the condition of step 2 fails.
:::

::: answer chk:pnd-and-implies
1. Assume $[\varphi]^1$ and $[\psi]^2$. ${\wedge}\mathrm{I}$ gives $\varphi \wedge \psi$, and ${\to}\mathrm{E}$ with $(\varphi \wedge \psi) \to \chi$ gives $\chi$. Then ${\to}\mathrm{I}^2$ gives $\psi \to \chi$, and ${\to}\mathrm{I}^1$ gives $\varphi \to (\psi \to \chi)$.
2. From $[\varphi \wedge \psi]^1$, ${\wedge}\mathrm{E}$ gives $\varphi$, and ${\to}\mathrm{I}^1$ gives the first formula. From two leaves $[\varphi]^1$, ${\wedge}\mathrm{I}$ gives $\varphi \wedge \varphi$, and ${\to}\mathrm{I}^1$ discharges both leaves.
3. ${\wedge}\mathrm{E}$ (both forms), with the major premise $\varphi \wedge \psi$; ${\to}\mathrm{E}$, with the major premise $\varphi \to \psi$ (the minor premise is $\varphi$); ${\vee}\mathrm{E}$, with the major premise $\varphi \vee \psi$; and ${\bot}\mathrm{E}$, with the major premise $\bot$. RAA is in the row of $\bot$, but it is neither.
:::

::: answer chk:pnd-or-negation
1. Assume $[\neg (p \vee q)]^1$. From $p$, ${\vee}\mathrm{I}$ gives $p \vee q$, and ${\to}\mathrm{E}$ gives $\bot$. Then ${\to}\mathrm{I}^1$ gives $\neg \neg (p \vee q)$.
2. Use ${\vee}\mathrm{E}^{1, 2}$ on $\varphi \vee \psi$. In the case $[\varphi]^1$, ${\to}\mathrm{E}$ with $\neg \varphi$ gives $\bot$, and ${\bot}\mathrm{E}$ gives $\psi$. The case $[\psi]^2$ is the leaf $\psi$. The rule ${\bot}\mathrm{E}$ handles the case $\varphi$.
3. Yes. The condition of step 2 is checked in each premise on its own: the label 1 discharges $\varphi$ in the first case and $\psi$ in the second.
:::

::: answer chk:pnd-classical
1. Assume $[\neg \neg \neg \varphi]^1$ and $[\varphi]^2$. From $[\neg \varphi]^3$ and $\varphi$ get $\bot$, and ${\to}\mathrm{I}^3$ gives $\neg \neg \varphi$. With $\neg \neg \neg \varphi$, ${\to}\mathrm{E}$ gives $\bot$. Then ${\to}\mathrm{I}^2$ gives $\neg \varphi$, and ${\to}\mathrm{I}^1$ the formula.
2. Assume $[\neg \psi]^1$ and $[\neg \varphi]^2$. ${\to}\mathrm{E}$ with $\neg \varphi \to \psi$ gives $\psi$, and with $\neg \psi$ it gives $\bot$. $\mathrm{RAA}^2$ gives $\varphi$, and ${\to}\mathrm{I}^1$ gives $\neg \psi \to \varphi$. The step $\mathrm{RAA}^2$ needs RAA; ${\to}\mathrm{I}^2$ in its place would give only $\neg \neg \varphi$.
3. Yes. By @def:pnd-intuitionistic only RAA is left out, and ${\bot}\mathrm{E}$ is one of the nine rules of intuitionistic logic.
:::

::: answer chk:pnd-derived-rules
1. $$ \dfrac{\dfrac{\neg \psi \quad \dfrac{\varphi \to \psi \quad [\varphi]^1}{\psi}\ {\to}\mathrm{E}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1 $$
2. Apply the direction from left to right of @prop:pnd-move-assumption twice: $\varphi, \psi \vdash \varphi \wedge \psi$ gives $\varphi \vdash \psi \to \varphi \wedge \psi$, and this gives $\vdash \varphi \to (\psi \to \varphi \wedge \psi)$.
3. No. Let $\Gamma = \{p_1, p_2, \dots\}$ and $\varphi = p_1 \wedge \dots \wedge p_{11}$. Ten steps of ${\wedge}\mathrm{I}$ give $\Gamma \vdash \varphi$. A subset $\Gamma_0$ of ten formulas misses some $p_i$ with $i \leq 11$. The assignment that makes $p_i$ false and the other variables true satisfies $\Gamma_0$ and not $\varphi$, so $\Gamma_0 \nvdash \varphi$ by the soundness theorem of Chapter 4.
:::

::: answer chk:pnd-hilbert
1. H1, with $\varphi = p \to q$ and $\psi = r$.
2. From $\varphi \to \psi$, $\psi \to \chi$ and $\varphi$, the lines $\varphi$, $\varphi \to \psi$, $\psi$, $\psi \to \chi$, $\chi$ are a Hilbert derivation, with modus ponens on lines 3 and 5. @thm:pnd-deduction moves $\varphi$ to the right.
3. No. In the proof of @thm:pnd-hilbert-equivalent, a Hilbert derivation with H1, H2 and modus ponens becomes a natural deduction derivation that uses @ex:pnd-h1, @ex:pnd-h2 and ${\to}\mathrm{E}$, with no RAA. So $\vdash_{\mathrm{i}} \neg \neg p \to p$ would follow, and @sec:pnd-classical states that this is false.
:::

::: answer chk:pnd-checking
1. `(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))`, the text of @sec:pnd-checking.
2. A fault: the assumption $q$ has the label 1, which discharges $p$.
3. No. Line 3 lies in the box of lines 2 and 3, and that box ends before line 4 opens a new one. Line 5 lies outside it, and a line may cite only lines of its own box or of an enclosing box.
:::

## Exercises

::: solution exr:pnd-derive-basic
1. From $[p \wedge q]^1$, ${\wedge}\mathrm{E}$ gives $p$, ${\vee}\mathrm{I}$ gives $p \vee q$, and ${\to}\mathrm{I}^1$ gives the formula.
2. Assume $[q]^1$ and $[p]^2$. ${\to}\mathrm{E}$ on $p \to (q \to r)$ and $p$ gives $q \to r$, and with $q$ it gives $r$. Then ${\to}\mathrm{I}^2$ gives $p \to r$, and ${\to}\mathrm{I}^1$ gives $q \to (p \to r)$.
3. Assume $[p \to q]^1$, $[q \to r]^2$ and $[p]^3$. Two steps of ${\to}\mathrm{E}$ give $q$ and then $r$. Then ${\to}\mathrm{I}^3$, ${\to}\mathrm{I}^2$ and ${\to}\mathrm{I}^1$ give the formula.
4. ${\vee}\mathrm{E}^{1, 2}$ with the major premise $p \vee p$ and the two cases $[p]^1$ and $[p]^2$, each a one-node derivation of $p$:
$$ \dfrac{p \vee p \quad [p]^1 \quad [p]^2}{p}\ {\vee}\mathrm{E}^{1, 2} $$
:::

::: solution exr:pnd-find-fault
1. ${\to}\mathrm{I}^1$ discharges $q$, but its premise has the open pair $(p, 1)$, so the condition of step 2 fails. The tree is not a derivation. With the label 0 on the leaf $p$, it is a derivation of $q \to (p \vee q)$ from $p$.
2. This is not an instance of ${\to}\mathrm{E}$, which from $p \to q$ and $p$ gives $q$. The step is the fallacy of affirming the consequent, and the tree is not a derivation. The assignment $p = 0$, $q = 1$ shows $p \to q, q \nvDash p$.
3. In ${\vee}\mathrm{E}$ both cases must end with the conclusion of the rule. The case $[q]^2$ ends with $p \vee q$, not $p$, so the tree is not an instance of the rule and not a derivation.
4. The right leaf $p$ lies outside the premise of ${\to}\mathrm{I}^1$, so no rule discharges it, and the brackets are wrong. As a tree with the right leaf open, it is a derivation with the open assumptions $\{(p, 1)\}$. It shows $p \vdash (p \to p) \wedge p$, not $\vdash (p \to p) \wedge p$.
:::

::: solution exr:pnd-open-assumptions
1. No rule discharges, so the open assumptions are $(p \wedge q, 0)$ and $(r, 1)$, and the tree shows $p \wedge q, r \vdash p \wedge (r \vee s)$.
2. ${\vee}\mathrm{E}^{1, 2}$ discharges the label 1 only in the first case and the label 2 only in the second. The major premise $p \vee q$ lies in neither, so $(p \vee q, 1)$ stays open, and the tree shows $p \vee q \vdash q \vee p$.
3. Without ${\to}\mathrm{I}^1$ the two leaves $\varphi \wedge \psi$ are open: the open assumptions are $(\varphi \to (\psi \to \chi), 0)$ and $(\varphi \wedge \psi, 1)$, and the tree shows $\varphi \to (\psi \to \chi), \varphi \wedge \psi \vdash \chi$.
:::

::: solution exr:pnd-negation
1. Assume $[\neg \neg \varphi]^1$ and $[\neg \psi]^2$. From $[\varphi]^3$ and $\varphi \to \psi$ get $\psi$, and with $\neg \psi$ get $\bot$; ${\to}\mathrm{I}^3$ gives $\neg \varphi$. With $\neg \neg \varphi$, ${\to}\mathrm{E}$ gives $\bot$. Then ${\to}\mathrm{I}^2$ gives $\neg \neg \psi$, and ${\to}\mathrm{I}^1$ the formula.
2. Assume $[\varphi \leftrightarrow \neg \varphi]^1$, and get $\varphi \to \neg \varphi$ and $\neg \varphi \to \varphi$ by ${\wedge}\mathrm{E}$. From $[\varphi]^2$, $\varphi \to \neg \varphi$ gives $\neg \varphi$, and with $\varphi$ we get $\bot$; ${\to}\mathrm{I}^2$ gives $\neg \varphi$. Then $\neg \varphi \to \varphi$ gives $\varphi$, and a second copy of the derivation of $\neg \varphi$ gives $\bot$. ${\to}\mathrm{I}^1$ gives $\neg (\varphi \leftrightarrow \neg \varphi)$.
3. Assume $[\neg \varphi \wedge \neg \psi]^1$. Use ${\vee}\mathrm{E}^{2, 3}$ on $\varphi \vee \psi$: in the case $[\varphi]^2$, ${\wedge}\mathrm{E}$ gives $\neg \varphi$ and ${\to}\mathrm{E}$ gives $\bot$; the case $[\psi]^3$ is the same with $\neg \psi$. Then ${\to}\mathrm{I}^1$ gives $\neg (\neg \varphi \wedge \neg \psi)$.

No derivation uses RAA.
:::

::: solution exr:pnd-distributive
1. From $\varphi \wedge (\psi \vee \chi)$, ${\wedge}\mathrm{E}$ gives $\varphi$ and $\psi \vee \chi$. Use ${\vee}\mathrm{E}^{1, 2}$ on $\psi \vee \chi$: from $[\psi]^1$, ${\wedge}\mathrm{I}$ with $\varphi$ gives $\varphi \wedge \psi$ and ${\vee}\mathrm{I}$ gives the disjunction; the case $[\chi]^2$ is the same. Conversely, use ${\vee}\mathrm{E}^{1, 2}$ on $(\varphi \wedge \psi) \vee (\varphi \wedge \chi)$: from $[\varphi \wedge \psi]^1$, ${\wedge}\mathrm{E}$ gives $\varphi$ and $\psi$, ${\vee}\mathrm{I}$ gives $\psi \vee \chi$, and ${\wedge}\mathrm{I}$ gives $\varphi \wedge (\psi \vee \chi)$; the case $[\varphi \wedge \chi]^2$ is the same.
2. Use ${\vee}\mathrm{E}^{1, 2}$ on $\varphi \vee (\psi \wedge \chi)$. From $[\varphi]^1$, ${\vee}\mathrm{I}$ gives $\varphi \vee \psi$ and $\varphi \vee \chi$, and ${\wedge}\mathrm{I}$ joins them. From $[\psi \wedge \chi]^2$, ${\wedge}\mathrm{E}$ and ${\vee}\mathrm{I}$ give the same two formulas. Conversely, ${\wedge}\mathrm{E}$ gives $\varphi \vee \psi$ and $\varphi \vee \chi$. Use ${\vee}\mathrm{E}^{1, 2}$ on $\varphi \vee \psi$. In the case $[\varphi]^1$, ${\vee}\mathrm{I}$ gives $\varphi \vee (\psi \wedge \chi)$. In the case $[\psi]^2$, use ${\vee}\mathrm{E}^{3, 4}$ on $\varphi \vee \chi$: from $[\varphi]^3$, ${\vee}\mathrm{I}$; from $[\chi]^4$, ${\wedge}\mathrm{I}$ with $[\psi]^2$ gives $\psi \wedge \chi$, and ${\vee}\mathrm{I}$ the goal.
:::

::: solution exr:pnd-linear
Write $\theta = (\varphi \to \psi) \vee (\psi \to \varphi)$.

1. Use ${\vee}\mathrm{E}^{1, 2}$ on $\varphi \vee \neg \varphi$. In the case $[\varphi]^1$, ${\to}\mathrm{I}^3$ gives $\psi \to \varphi$ with no discharge, and ${\vee}\mathrm{I}$ gives $\theta$. In the case $[\neg \varphi]^2$, from $[\varphi]^4$ get $\bot$, then $\psi$ by ${\bot}\mathrm{E}$, then $\varphi \to \psi$ by ${\to}\mathrm{I}^4$, and ${\vee}\mathrm{I}$ gives $\theta$. This shows $\varphi \vee \neg \varphi \vdash \theta$, and @prop:pnd-cut with @prop:pnd-excluded-middle gives $\vdash \theta$.
2. Assume $[\neg \theta]^1$. From $[\varphi]^2$, ${\to}\mathrm{I}^3$ gives $\psi \to \varphi$, ${\vee}\mathrm{I}$ gives $\theta$, and with $\neg \theta$ we get $\bot$; ${\to}\mathrm{I}^2$ gives $\neg \varphi$. From $[\varphi]^4$ and $\neg \varphi$ get $\bot$, then $\psi$ by ${\bot}\mathrm{E}$, and $\varphi \to \psi$ by ${\to}\mathrm{I}^4$. ${\vee}\mathrm{I}$ gives $\theta$, and with $\neg \theta$ we get $\bot$. $\mathrm{RAA}^1$ gives $\theta$.
3. It says that of any two propositions one implies the other, even of two with no relation, such as "it rains" and "7 is prime". In logic, $\varphi \to \psi$ is true whenever $\psi$ is true, and $\psi \to \varphi$ whenever $\psi$ is false. The implication of this chapter does not ask for a connection between its parts.
:::

::: solution exr:pnd-iff
1. From $[\varphi \leftrightarrow \psi]^1$, ${\wedge}\mathrm{E}$ gives $\varphi \to \psi$ and $\psi \to \varphi$, ${\wedge}\mathrm{I}$ joins them in the other order, and ${\to}\mathrm{I}^1$ gives the formula.
2. ${\wedge}\mathrm{E}$ gives the four implications. From $[\varphi]^1$, two steps of ${\to}\mathrm{E}$ give $\psi$ and $\chi$, and ${\to}\mathrm{I}^1$ gives $\varphi \to \chi$. In the same way $\chi \to \varphi$, and ${\wedge}\mathrm{I}$ joins them.
3. For $\neg \varphi \to \neg \psi$: assume $[\neg \varphi]^1$ and $[\psi]^2$; $\psi \to \varphi$ gives $\varphi$, and $\neg \varphi$ gives $\bot$; ${\to}\mathrm{I}^2$ gives $\neg \psi$ and ${\to}\mathrm{I}^1$ the implication. For $\neg \psi \to \neg \varphi$ use $\varphi \to \psi$ in the same way, and join with ${\wedge}\mathrm{I}$. No step uses RAA.
:::

::: solution exr:pnd-fitch-to-tree
1. The tree shows $\vdash ((p \to q) \wedge (p \to r)) \to (p \to (q \wedge r))$. Write $\alpha = (p \to q) \wedge (p \to r)$. Above ${\wedge}\mathrm{I}$ the two branches are
$$ \dfrac{\dfrac{[\alpha]^1}{p \to q}\ {\wedge}\mathrm{E} \quad [p]^2}{q}\ {\to}\mathrm{E} \qquad \dfrac{\dfrac{[\alpha]^1}{p \to r}\ {\wedge}\mathrm{E} \quad [p]^2}{r}\ {\to}\mathrm{E} $$
and below $q \wedge r$ come ${\to}\mathrm{I}^2$ and ${\to}\mathrm{I}^1$. The tree has 11 nodes for 9 lines, since lines 1 and 2 are each cited twice and give two leaves each.
2. Seven lines: 1 $\varphi \to (\psi \to \chi)$, assume; 2 $\varphi \wedge \psi$, assume; 3 $\varphi$, ${\wedge}\mathrm{E}$ 2; 4 $\psi \to \chi$, ${\to}\mathrm{E}$ 1, 3; 5 $\psi$, ${\wedge}\mathrm{E}$ 2; 6 $\chi$, ${\to}\mathrm{E}$ 4, 5; 7 $(\varphi \wedge \psi) \to \chi$, ${\to}\mathrm{I}$ [2, 6]. The box of line 1 is never closed, since its assumption stays open. The tree has 8 nodes, since line 2 is cited twice.
:::

::: solution exr:pnd-labels
1. Let $D'$ be the result. We prove by induction on $D$, for all pairs at once, that $D'$ is a derivation with the conclusion of $D$ whose open assumptions are those of $D$ with $(\varphi, n)$ replaced by $(\varphi, 0)$. For a one-node tree the claim holds by step 1. Let $D$ end with a rule $R$ and the premises $D_i$. If $R$ discharges $\varphi$ with the label $n$ in the premise $i$, the leaves $(\varphi, n)$ of $D_i$ are not open in $D$, and $D_i$ stays. In each other premise the leaves $(\varphi, n)$ that are open in $D$ are open in $D_i$, and the hypothesis of the induction applies. The condition of step 2 still holds: no rule has the label $0$, so the new pairs $(\varphi, 0)$ meet no condition, and the other pairs are unchanged.
2. The proof of part 1 works for any new label $m$ in place of $0$, if $m$ occurs nowhere in $D$. Now let $L$ be the labels larger than all labels of $D$. By induction on $D$, we relabel $D$ with rule labels from $L$, all different, and leave the open leaves as they are. At a rule $R$ with the premises $D_i$, split $L$ into infinite disjoint sets $L_0, L_1, \dots, L_k$, and relabel each $D_i$ with labels from $L_i$. Then choose new labels from $L_0$ for $R$, two different ones for ${\vee}\mathrm{E}$. If $R$ discharged $\psi$ with the label $n$ in the premise $i$, change the label of the open leaves $(\psi, n)$ of $D_i$ to the new label of $R$, by part 1 with that label. The result is a derivation with the same conclusion and the same open assumptions.
3. Let $R$ be the rule with the label $n$, and let a leaf $(\varphi, n)$ lie in the premise that $R$ names for $n$. No other rule has the label $n$, so no rule between the leaf and $R$ removes the pair, and $R$ removes it. Conversely, only a rule with the label $n$ removes the pair $(\varphi, n)$, and only in the premise that it names, so it must be $R$.
:::

::: solution exr:pnd-compute
1. The texts of the three derivations are below. The checker returns the open assumptions $p \vee q$, none, and $p \to (q \to r)$.
2. With the label 0 on the open leaves and `orI2` for the step from $q$ to $p \vee q$, the checker rejects trees 1 to 3. Its messages are "the assumption p has label 1, which discharges q", "the rule impE does not give p" and "the rule orE does not give p". It accepts tree 4, with the open assumption $p$, and `Derives` with the empty list reports "the open assumption p is not in the list".
3. 18 nodes. Line 1 is an instance of H2 and becomes the tree of @ex:pnd-h2 with 10 nodes. Lines 2 and 4 are instances of H1 and become trees of 3 nodes each. Lines 3 and 5 add one node of ${\to}\mathrm{E}$ each. The direct derivation, $[\varphi]^1$ and ${\to}\mathrm{I}^1$, has 2 nodes.

```text
(orE 1 2 {q ∨ p} (hyp 0 {p ∨ q})
  (orI2 {q ∨ p} (hyp 1 {p})) (orI1 {q ∨ p} (hyp 2 {q})))

(impI 1 {((p → q) → p) → p} (raa 2 {p} (impE {⊥} (hyp 2 {¬p})
  (impE {p} (hyp 1 {(p → q) → p})
    (impI 3 {p → q} (botE {q} (impE {⊥} (hyp 2 {¬p}) (hyp 3 {p}))))))))

(impI 1 {(p ∧ q) → r} (impE {r}
  (impE {q → r} (hyp 0 {p → (q → r)}) (andE1 {p} (hyp 1 {p ∧ q})))
  (andE2 {q} (hyp 1 {p ∧ q}))))
```
:::

::: solution exr:pnd-deduce-bound
1. Case 2 and case 3 add three lines for each line of the given derivation. Case 1 adds five lines the first time and none after, since the line $\varphi \to \varphi$ can be cited again. If $c$ lines are the assumption $\varphi$, the result has $3(m - c) + 5 \leq 3m + 2$ lines when $c \geq 1$, and $3m$ lines when $c = 0$. The bound is reached when exactly one line is the assumption $\varphi$.
2. Seventeen lines, $3 \cdot 5 + 2$. Lines 1 to 5 are the derivation of $p \to p$ of @ex:pnd-hilbert-identity. Lines 6 to 8 are $p \to q$, the H1 instance $(p \to q) \to (p \to (p \to q))$ and $p \to (p \to q)$. Lines 9 to 11 are the H2 instance $(p \to (p \to q)) \to ((p \to p) \to (p \to q))$, $(p \to p) \to (p \to q)$ and $p \to q$. Lines 12 to 14 are $q \to r$, $(q \to r) \to (p \to (q \to r))$ and $p \to (q \to r)$. Lines 15 to 17 are $(p \to (q \to r)) \to ((p \to q) \to (p \to r))$, $(p \to q) \to (p \to r)$ and $p \to r$. The program `Deduce` gives the same lines.
3. If $m_j$ is the length after $j$ steps, then $m_j + 1 \leq 3 (m_{j-1} + 1)$, so $m_k \leq 3^k (m + 1) - 1$.
:::

::: solution exr:pnd-hilbert-all
1. The proof of @thm:pnd-deduction uses only H1, H2 and modus ponens, and it treats each axiom in case 2. The new axioms are axioms, so the same proof works.
2. If $\Gamma \vdash_{\mathrm{H}} \varphi$, replace each axiom by a natural deduction derivation of it and each step of modus ponens by ${\to}\mathrm{E}$, as in @thm:pnd-hilbert-equivalent. The new axioms have short intuitionistic derivations; for the last, assume $[\varphi \to \chi]^1$, $[\psi \to \chi]^2$, $[\varphi \vee \psi]^3$, use ${\vee}\mathrm{E}$ on $\varphi \vee \psi$ with ${\to}\mathrm{E}$ in each case, and discharge the three assumptions. Conversely, extend the induction of the proof of @thm:pnd-hilbert-equivalent by four cases. ${\wedge}\mathrm{I}$: from $\Delta \vdash_{\mathrm{H}} \varphi$ and $\Delta \vdash_{\mathrm{H}} \psi$, the axiom $\varphi \to (\psi \to \varphi \wedge \psi)$ and two steps of modus ponens. ${\wedge}\mathrm{E}$ and ${\vee}\mathrm{I}$: one axiom and one step. ${\vee}\mathrm{E}$: we have $\Delta \vdash_{\mathrm{H}} \varphi \vee \psi$, $\Delta \cup \{\varphi\} \vdash_{\mathrm{H}} \chi$ and $\Delta \cup \{\psi\} \vdash_{\mathrm{H}} \chi$. Part 1 gives $\varphi \to \chi$ and $\psi \to \chi$ from $\Delta$, and the last axiom with three steps gives $\chi$.
:::

::: solution exr:pnd-cut-size
1. Each of the $k$ leaves becomes a copy of $D$, so the result has $e - k + k d$ nodes.
2. $E_i$ is ${\to}\mathrm{E}$ on $\alpha_i$ and $p_{i-1}$, which gives $p_{i-1} \to p_i$, then ${\to}\mathrm{E}$ with a second leaf $p_{i-1}$; it has 5 nodes and two leaves $p_{i-1}$. Let $N_i$ be the size of the derivation of $p_i$. Then $N_1 = 5$ and $N_i = 5 - 2 + 2 N_{i-1} = 2 N_{i-1} + 3$, so $N_n + 3 = 2 (N_{n-1} + 3)$ and $N_n = 2^{n+2} - 3$.
3. First derive $p_{i-1} \to p_i$ from $\alpha_i$ with no other open assumption: from $\alpha_i$ and $[p_{i-1}]^1$ get $p_{i-1} \to p_i$, with a second $[p_{i-1}]^1$ get $p_i$, and ${\to}\mathrm{I}^1$ gives $p_{i-1} \to p_i$, in 6 nodes. Then one step of ${\to}\mathrm{E}$ with the derivation of $p_{i-1}$ gives $p_i$. Each step adds 7 nodes, and the derivation of $p_n$ has $7n + 1$ nodes. Putting the twice-used formula behind an implication keeps one copy of the derivation of $p_{i-1}$.
:::

::: solution exr:pnd-peirce-em
1. Assume $[(\varphi \to \psi) \to \varphi]^1$, and use ${\vee}\mathrm{E}^{2, 3}$ on $\varphi \vee \neg \varphi$. The case $[\varphi]^2$ is the leaf $\varphi$. In the case $[\neg \varphi]^3$, from $[\varphi]^4$ get $\bot$, then $\psi$ by ${\bot}\mathrm{E}$ and $\varphi \to \psi$ by ${\to}\mathrm{I}^4$, and assumption 1 gives $\varphi$. Then ${\to}\mathrm{I}^1$.
2. Assume $[\neg \neg \varphi]^1$, and use ${\vee}\mathrm{E}^{2, 3}$ on $\varphi \vee \neg \varphi$. The case $[\varphi]^2$ is the leaf. In the case $[\neg \varphi]^3$, ${\to}\mathrm{E}$ gives $\bot$ and ${\bot}\mathrm{E}$ gives $\varphi$. Then ${\to}\mathrm{I}^1$.
3. If $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$, then $\Gamma \cup \mathrm{EM} \vdash \varphi$, and @prop:pnd-excluded-middle with @prop:pnd-cut removes the finitely many members of $\mathrm{EM}$ that the derivation uses. Conversely, replace each step $\mathrm{RAA}^n$ of a derivation, from a derivation $D$ of $\bot$ to $\psi$, by ${\vee}\mathrm{E}$ with the labels $m$ and $n$, where $m$ is new:
$$ \dfrac{\psi \vee \neg \psi \qquad [\psi]^m \qquad \dfrac{D}{\psi}\ {\bot}\mathrm{E}}{\psi}\ {\vee}\mathrm{E}^{m, n} $$
The rule discharges in $D$ the same leaves $\neg \psi$ as $\mathrm{RAA}^n$, and the leaf $\psi \vee \neg \psi$ stays open. By induction on derivations, the result is an intuitionistic derivation of $\varphi$ from $\Gamma \cup \mathrm{EM}$.
:::

::: solution exr:pnd-glivenko-one
1. Assume $[\neg (\neg \neg \varphi \to \varphi)]^1$. From $[\varphi]^2$, ${\to}\mathrm{I}^3$ gives $\neg \neg \varphi \to \varphi$ with no discharge, and with assumption 1 we get $\bot$; ${\to}\mathrm{I}^2$ gives $\neg \varphi$. From $[\neg \neg \varphi]^4$ and $\neg \varphi$ get $\bot$, then $\varphi$ by ${\bot}\mathrm{E}$, and $\neg \neg \varphi \to \varphi$ by ${\to}\mathrm{I}^4$. With assumption 1 we get $\bot$, and ${\to}\mathrm{I}^1$ gives the formula.
2. Let $P$ be Peirce's formula, and assume $[\neg P]^1$. From $[\varphi]^2$, ${\to}\mathrm{I}^3$ gives $P$ with no discharge, so we get $\bot$, and ${\to}\mathrm{I}^2$ gives $\neg \varphi$. Now derive $P$ as in the proof of @prop:pnd-peirce, with this $\neg \varphi$ in place of the assumption $[\neg \varphi]^2$: from $[(\varphi \to \psi) \to \varphi]^4$ and $\varphi \to \psi$, which comes from $\neg \varphi$ by ${\bot}\mathrm{E}$ and ${\to}\mathrm{I}$, get $\varphi$; ${\to}\mathrm{I}^4$ gives $P$. With $\neg P$ we get $\bot$, and ${\to}\mathrm{I}^1$ gives $\neg \neg P$.
3. Take the derivation of part 2 of @exr:pnd-linear, and replace its last step $\mathrm{RAA}^1$ by ${\to}\mathrm{I}^1$.

In each part the trick is the same: derive $\neg \varphi$ from the negated goal, and then use $\neg \varphi$ where the classical derivation used RAA.
:::

::: solution exr:pnd-gentzen
1. In NJ with $\neg$ as a connective: from $[\neg \varphi]^1$ and $[\varphi]^2$, ${\neg}\mathrm{E}$ gives $\bot$, and ${\to}\mathrm{I}^2$, ${\to}\mathrm{I}^1$ give $\neg \varphi \to (\varphi \to \bot)$. From $[\varphi \to \bot]^1$ and $[\varphi]^2$, ${\to}\mathrm{E}$ gives $\bot$, ${\neg}\mathrm{I}^2$ gives $\neg \varphi$, and ${\to}\mathrm{I}^1$ gives $(\varphi \to \bot) \to \neg \varphi$. So $\neg \varphi$ and $\varphi \to \bot$ can replace each other, and ${\neg}\mathrm{I}$ and ${\neg}\mathrm{E}$ become ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ for $\varphi \to \bot$. The other rules of NJ are those of this chapter without RAA.
2. By part 1, NK derives $\varphi$ from $\Gamma$ exactly when $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$. By part 3 of @exr:pnd-peirce-em, this holds exactly when $\Gamma \vdash \varphi$.
3. From the axiom $p \Rightarrow p$, the rule for $\neg$ gives $\Rightarrow p, \neg p$. The rule for $\vee$ on $\neg p$ gives $\Rightarrow p, p \vee \neg p$, and on $p$ it gives $\Rightarrow p \vee \neg p, p \vee \neg p$. Contraction gives $\Rightarrow p \vee \neg p$. The step for $\neg$ moves $p$ to the right side, where it must stay beside $\neg p$ until the rule for $\vee$ joins them. With at most one formula on the right, which is Gentzen's intuitionistic calculus LJ, the derivation fails at its second step.
:::

::: solution exr:pnd-frege
1. From $d \to (b \to a)$, $b$ and $d$, the lines $d$, $d \to (b \to a)$, $b \to a$, $b$, $a$ are a Hilbert derivation with two steps of modus ponens. @thm:pnd-deduction, applied three times, gives $\vdash_{\mathrm{H}} (d \to (b \to a)) \to (b \to (d \to a))$. Its proof uses only H1, H2 and modus ponens.
2. From $b \to a$, $a \to \bot$ and $b$, two steps of modus ponens give $a$ and then $\bot$. Three uses of @thm:pnd-deduction give $(b \to a) \to ((a \to \bot) \to (b \to \bot))$, which is the fourth axiom with $\neg$ read as $\cdot \to \bot$. From $a$ and $a \to \bot$, one step gives $\bot$, and two uses give $a \to ((a \to \bot) \to \bot)$, which is $a \to \neg \neg a$.
3. Each of the six axioms is derivable in the Hilbert system: the first, second and fifth are instances of H1, H2 and H3, and the other three are parts 1 and 2. In a derivation with Frege's axioms, replace each axiom line by its Hilbert derivation, and keep the steps of modus ponens.
:::

::: solution exr:pnd-glivenko
1. For the first claim, assume $[\neg \beta]^1$. From $[\alpha \to \beta]^2$ and $[\alpha]^3$ get $\beta$ and then $\bot$; ${\to}\mathrm{I}^3$ gives $\neg \alpha$, and $\neg \neg \alpha$ gives $\bot$. ${\to}\mathrm{I}^2$ gives $\neg (\alpha \to \beta)$, and $\neg \neg (\alpha \to \beta)$ gives $\bot$. Then ${\to}\mathrm{I}^1$. For the second, assume $[\neg (\alpha \wedge \beta)]^1$; from $[\alpha]^2$ and $[\beta]^3$ get $\alpha \wedge \beta$ and $\bot$; ${\to}\mathrm{I}^3$ and $\neg \neg \beta$ give $\bot$; ${\to}\mathrm{I}^2$ and $\neg \neg \alpha$ give $\bot$; then ${\to}\mathrm{I}^1$. For the third, ${\to}\mathrm{I}^1$ on $[\bot]^1$ gives $\bot \to \bot$, which is $\neg \bot$, and $\neg \neg \bot$ gives $\bot$.
2. Write $\Gamma^{*} = \{\neg \neg \gamma : \gamma \in \Gamma\}$, and prove the claim for the set of the open formulas of $D$, by induction on $D$. A leaf $\psi$ gives $\neg \neg \psi \vdash_{\mathrm{i}} \neg \neg \psi$. For ${\to}\mathrm{E}$ and ${\wedge}\mathrm{I}$ use part 1. For ${\wedge}\mathrm{E}$ and ${\vee}\mathrm{I}$, the same method gives $\neg \neg (\alpha \wedge \beta) \vdash_{\mathrm{i}} \neg \neg \alpha$ and $\neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg (\alpha \vee \beta)$. For ${\bot}\mathrm{E}$, the third claim of part 1 gives $\bot$, and ${\bot}\mathrm{E}$ gives $\neg \neg \psi$. For ${\to}\mathrm{I}$ with the premise $\beta$ and the discharged $\alpha$, the hypothesis gives $\Gamma^{*}, \neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg \beta$, so $\Gamma^{*} \vdash_{\mathrm{i}} \neg \neg \alpha \to \neg \neg \beta$. To get $\neg \neg (\alpha \to \beta)$, assume $[\neg (\alpha \to \beta)]^1$. From $[\beta]^2$, ${\to}\mathrm{I}$ gives $\alpha \to \beta$ and so $\bot$, and ${\to}\mathrm{I}^2$ gives $\neg \beta$. From $[\neg \alpha]^4$ and $[\alpha]^5$ get $\bot$, then $\beta$, then $\alpha \to \beta$ by ${\to}\mathrm{I}^5$, and $\bot$; ${\to}\mathrm{I}^4$ gives $\neg \neg \alpha$. Then $\neg \neg \beta$, and with $\neg \beta$ we get $\bot$; ${\to}\mathrm{I}^1$ ends. For ${\vee}\mathrm{E}$ on $\alpha \vee \beta$ with the conclusion $\chi$, the hypothesis gives $\neg \neg (\alpha \vee \beta)$, $\neg \neg \alpha \to \neg \neg \chi$ and $\neg \neg \beta \to \neg \neg \chi$. Assume $[\neg \chi]^1$; in each case of $[\alpha \vee \beta]^2$, $\alpha$ gives $\neg \neg \alpha$ by @ex:pnd-negation, then $\neg \neg \chi$ and $\bot$; so $\neg (\alpha \vee \beta)$, and $\bot$, and ${\to}\mathrm{I}^1$ gives $\neg \neg \chi$. For $\mathrm{RAA}$ with the discharged $\neg \psi$, the hypothesis and part 1 give $\Gamma^{*}, \neg \neg \neg \psi \vdash_{\mathrm{i}} \bot$, so $\Gamma^{*} \vdash_{\mathrm{i}} \neg \neg \neg \neg \psi$. Part 1 of @chk:pnd-classical, for the formula $\neg \psi$, gives $\neg \neg \psi$.
3. With $\Gamma = \emptyset$, part 2 gives: if $\vdash \varphi$, then $\vdash_{\mathrm{i}} \neg \neg \varphi$. For $p \vee \neg p$ it gives $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$, the right tree of @fig:pnd-raa. @sec:pnd-classical states that $p \vee \neg p$ itself is not derivable without RAA, so the two negations cannot be removed in general.
:::
