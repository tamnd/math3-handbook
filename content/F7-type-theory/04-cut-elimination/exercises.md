---
title: Exercises
---

::: exercise exr:cutel-swap {level=1}
Find a derivation in LJ of $(p \vee q) \wedge r \Rightarrow r \wedge (q \vee p)$ by hand. Which rules can be the last rule of a derivation of this sequent? Check your derivation with `seq -prove`.
:::

::: exercise exr:cutel-last-rule {level=1}
For each sequent, list the rules of LJ that have a conclusion of this form, with the principal formula of each, and say which of them can end a derivation of it.

1. $p \wedge q \Rightarrow p \vee q$
2. $p \to q, p \Rightarrow q$
3. $\bot \Rightarrow p \wedge q$
:::

::: exercise exr:cutel-cut-formula {level=1}
The command `seq -cut "(λx:p → p.x) (λy:p.y)"` prints a derivation with one cut. Without running it, say what the cut formula is and why, by the proof of @thm:cutel-translation. Which reduction step of Chapter 2 does the removal of this cut match?
:::

::: exercise exr:cutel-translate {level=2}
Translate the term $\lambda x{:}q \to r.\lambda y{:}p \wedge q.x\,(\operatorname{snd} y)$ into a derivation in LJ by the proof of @thm:cutel-translation. How many cuts does it have? Then read the term back from your derivation. Check both with `seq -cut`.
:::

::: exercise exr:cutel-eliminate-hand {level=2}
The term $\lambda x{:}p.\operatorname{fst}\langle x, x \rangle$ translates into a derivation with one cut, on $p \wedge p$, between a derivation of $p \Rightarrow p \wedge p$ by $\mathrm{R}{\wedge}$ over two axioms and a derivation of $p, p \wedge p \Rightarrow p$ by $\mathrm{L}{\wedge}$ over the axiom $p, p, p \Rightarrow p$. Remove the cut by hand with the cases of the proof of @lem:cutel-cut. Name the case of each step, count the steps, and give the result. Compare with `seq -cut "λx:p.fst ⟨x, x⟩"`.
:::

::: exercise exr:cutel-not-invertible {level=2}
1. Show that the left premise of $\mathrm{L}{\to}{\to}$ in G4ip is not determined by the conclusion: find a sequent $\Gamma, (A \to B) \to E \Rightarrow C$ derivable in G4ip whose left premise $\Gamma, B \to E \Rightarrow A \to B$ is not derivable. Use `seq -prove` on both.
2. Why does @alg:cutel-g4ip still find a derivation of your sequent?
:::

::: exercise exr:cutel-interpolant {level=2}
Find interpolants by hand, and check them with `seq -interpolate`.

1. $p \wedge (p \to q) \mid q \to r \wedge s \Rightarrow r$.
2. $p \wedge q \mid \; \Rightarrow q \vee r$.
3. Show that $p \Rightarrow q \to q$ has an interpolant, and that every interpolant of it has no atom. Give one.
:::

::: exercise exr:cutel-de-morgan {level=2 compute=true}
Use `seq -prove` on the four laws of De Morgan $\neg(p \vee q) \to \neg p \wedge \neg q$, $\neg p \wedge \neg q \to \neg(p \vee q)$, $\neg p \vee \neg q \to \neg(p \wedge q)$ and $\neg(p \wedge q) \to \neg p \vee \neg q$. Which ones does it derive? For the one that fails, read the failed branch, and use it to explain why the law has no intuitionistic proof. Then derive the same law in LK with `seq -lk`.
:::

::: exercise exr:cutel-growth-g4ip {level=2 compute=true}
The last column of the table of @sec:cutel-hauptsatz gives the sizes $g_n$ of the derivations that G4ip finds for $\Gamma_n \Rightarrow q_n$. Run `seq -growth 12`, find a closed form for $g_n$ with $n \geq 1$, and check it on all the values. Compare its growth with the $10 \cdot 2^n - 9$ of @prop:cutel-growth.
:::

::: exercise exr:cutel-lean-term {level=2 lean=true}
In Lean with Mathlib, prove $\neg\neg(\neg\neg A \to A)$ (formula 16 of the twenty) with `itauto`, and print its axioms. Then write a proof term for it by hand, and check it with `#print axioms` as well. Run `itauto` on formula 20, $((A \to B) \to B) \to (B \to A) \to A$, and say why it fails.
:::

::: lean exr:cutel-lean-term
:::

::: exercise exr:cutel-lk-tautology {level=2}
1. Derive $(p \to q) \vee (q \to p)$ in LK by hand, with @alg:cutel-lk. Check with `seq -lk`.
2. Show that LJ does not derive it, with `seq -prove` and @prop:cutel-disjunction.
:::

::: exercise exr:cutel-admissible-proof {level=3}
1. Prove parts 2 to 5 of @prop:cutel-inversion.
2. In the proof of @thm:cutel-admissible, the case of a last rule that does not act on a copy of $A$ was done in one sentence. Write it out for $\mathrm{L}{\to}$ acting on a formula of $\Gamma$, and for $\mathrm{R}{\to}$.
3. Weakening and contraction of a formula on the right side make no sense in LJ. Why?
:::

::: exercise exr:cutel-hauptsatz-cases {level=3}
In the proof of @lem:cutel-cut, write out these cases in full, and in each new cut check that the pair $(|D|, h(d_1) + h(d_2))$ goes down.

1. Case 1, with $d_1$ ending in $\mathrm{L}{\to}$.
2. Case 2, with $d_2$ ending in $\mathrm{L}{\to}$ on a formula of $\Gamma$.
3. Case 3, with $D = A \vee B$.
:::

::: exercise exr:cutel-interpolation-proof {level=3}
1. In the proof of @thm:cutel-interpolation, check the condition on the atoms of $I$ in the cases of $\mathrm{L}{\vee}$ and of $\mathrm{L}{\to}$ in part 2.
2. In the case of $\mathrm{L}{\to}$ on $A \to B$ in part 1, the proof splits the left premise the other way. What goes wrong if it keeps the split?
3. Use the theorem to show: if $A \Rightarrow B$ is derivable in LJ and $A$ and $B$ have no atom in common, then $A \Rightarrow \bot$ or $\Rightarrow B$ is derivable.
:::

::: exercise exr:cutel-g4ip-terminates {level=3}
1. Give $\wedge$ the weight $w(A \wedge B) = w(A) + w(B) + 1$. Which rule of G4ip then has a premise that is not smaller than its conclusion?
2. Show that the sum of the weights of a sequent can go up under $\mathrm{L}{\vee}{\to}$. Why does the proof of @thm:cutel-g4ip-terminates use the multisets and not the sums?
3. Show that the rule $\mathrm{L}{\to}$ of LJ does not make the weight smaller, with the sequent of @fig:cutel-loop.
:::

::: exercise exr:cutel-gentzen1935 {level=4 source=gentzen1935}
Gentzen's LJ has contraction as a rule. He did not prove the admissibility of the cut directly, but of a rule that he called *mix*. From $\Gamma \Rightarrow D$ and $\Delta \Rightarrow C$, where $D$ occurs in $\Delta$, the mix gives $\Gamma, \Delta^* \Rightarrow C$, where $\Delta^*$ is $\Delta$ with every copy of $D$ removed.

1. In a calculus with contraction as a rule, let the right premise of a cut end with a contraction of two copies of $D$. Push the cut above the contraction, and show that the measure of @lem:cutel-cut does not go down.
2. Show that the mix has no such problem: a mix whose right premise ends with a contraction of $D$ becomes a mix with a lower right premise.
3. Show that cut and mix derive each other in the presence of weakening and contraction.
4. Our LJ has no contraction rule. Which result of @sec:cutel-structural takes the place of the mix in our proof?
:::

::: exercise exr:cutel-dyckhoff1992 {level=4 source=dyckhoff1992}
The rule $\mathrm{L}{\to}$ of LJ loops because its left premise keeps $A \to B$. Let LJ$^-$ be LJ with $\mathrm{L}{\to}$ replaced by
$$ \dfrac{\Gamma \Rightarrow A \qquad \Gamma, B \Rightarrow C}{\Gamma, A \to B \Rightarrow C}. $$

1. Show that every search in LJ$^-$ stops.
2. Show that LJ$^-$ does not derive $\Rightarrow \neg\neg(p \vee \neg p)$, which LJ derives.
3. Derive $\Rightarrow \neg\neg(p \vee \neg p)$ in G4ip by hand, and compare with `seq -prove`. Which rule of G4ip does the work that the second use of $\neg(p \vee \neg p)$ does in LJ?
:::
