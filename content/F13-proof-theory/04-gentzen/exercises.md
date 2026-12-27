---
title: Exercises
---

::: exercise exr:gent-forall-exists {level=1}
Write a derivation of $\forall x \, \exists y \, (y = S(x))$ in the infinite calculus. Which height does it have? Why is there no derivation without cuts of a smaller height?
:::

::: exercise exr:gent-three-quantifiers {level=1}
Let $A$ be the sentence $\forall x \, \exists y \, \forall z \, \bigl( \neg (z < x) \vee z < y \bigr)$. Give the height that @thm:gent-omega-complete promises, and describe the derivation. Which number do you take for $y$?
:::

::: exercise exr:gent-omega-two {level=1}
Order the numbers such that all even numbers come before all odd numbers, and compare two even or two odd numbers as usual. Write a formula $y \sqsubset x$ for this order and the sentence $\mathrm{Prog}_\sqsubset(X)$. Compute the places $|6|$ and $|7|$ and the type of the order. Which numbers are in $M_\omega$, in the notation of @eq:gent-reach?
:::

::: exercise exr:gent-power-normal-form {level=1}
Write $2^{\omega \cdot 3 + 2}$ as a normal form. A derivation has the height $\omega \cdot 3 + 2$ and the cut rank 2. Which height does @thm:gent-cut-elimination give for a derivation without cuts?
:::

::: exercise exr:gent-inversion-proof {level=2}

1. Write out the proof of parts 2 and 4 of @lem:gent-inversion.
2. Is there an inversion for $\exists$? Let $\Gamma$ be the set with the one formula $\neg X(0) \wedge \neg X(1)$. Show that $\Gamma, \exists x \, X(x)$ is derivable without cuts, and that $\Gamma, X(n)$ is derivable for no $n$.
:::

::: exercise exr:gent-induction-rule {level=2}
Take the calculus of @def:focl-calculus for the language $\mathcal{L}_A(X)$, and let $J$ be the axiom of induction for $A(x)$ in the form @eq:gent-induction-nnf.

1. Derive $J$ with the rule of induction @eq:gent-induction-rule and without cuts.
2. Suppose that $J$ may be used as a premise. Show that the rule of induction can then be replaced by a derivation with one cut.
3. Add the rule of induction for all formulas to the calculus. Conclude that a sentence $A$ is a theorem of $\mathsf{PA}(X)$ if and only if $\neg B_1, \dots, \neg B_k, A$ is derivable for some axioms $B_i$ of $\mathsf{Q}$.
:::

::: exercise exr:gent-ti-height {level=2}
Let $y \sqsubset x$ be a formula without $X$ of the rank $r$ whose relation on $\mathbb{N}$ is well-founded. Let $P = \mathrm{Prog}_\sqsubset(X)$ and $c = r + 4$.

1. Show by induction on the place of $n$ that $\neg P, X(n)$ has a derivation without cuts of the height $c \cdot (|n| + 1)$.
2. Let $\sigma$ be the type of $\sqsubset$. Show that $\mathrm{TI}_\sqsubset(X)$ has a derivation without cuts of the height $c \cdot \sigma + 3$.
3. Compare this with @thm:gent-boundedness for the order of the codes. Which heights are possible for $\mathrm{TI}_{\prec_{\varepsilon_0}}(X)$ without cuts?
:::

::: exercise exr:gent-no-free-variable {level=2}
Somebody writes: "Let $A(x)$ be a formula without $X$. If $\neg \mathrm{Prog}_\sqsubset(A), A(n)$ has a derivation without cuts of the height $\alpha$, then $|n| < 2^\alpha$."

1. Give a counterexample with $\alpha = 0$ and an infinite place $|n|$.
2. Show that for each $A$ without $X$ and each formula $\sqsubset$ for a well-founded relation the sentence $\mathrm{TI}_\sqsubset(A)$ has a derivation without cuts of a finite height.
3. Where does the proof of @thm:gent-boundedness fail, if one puts $A$ in the place of $X$?
:::

::: exercise exr:gent-pairs {level=2}
Compare pairs of numbers by the first entry, and by the second entry if the first ones are equal: $(c, d) < (a, b)$ if $c < a$, or $c = a$ and $d < b$. This order has the type $\omega^2$. Let $A(x, y)$ be a formula. Prove in $\mathsf{PA}(X)$, without codes and without the jump:
$$ \forall a \, \forall b \, \bigl( \forall c \, \forall d \, ( (c, d) < (a, b) \rightarrow A(c, d) ) \rightarrow A(a, b) \bigr) \rightarrow \forall a \, \forall b \, A(a, b) . $$
Name each induction and its formula. How many inductions does the same method need for lists of $k$ numbers?
:::

::: exercise exr:gent-jump-quantifiers {level=2}
A $\Pi_n$ formula begins with $n$ blocks of equal quantifiers, the first of them $\forall$, and then has only bounded quantifiers. For $\Sigma_n$ the first block is $\exists$. You can use that $\mathsf{PA}$ proves $\zeta \prec \eta$ to be equivalent to a $\Sigma_1$ formula and to a $\Pi_1$ formula.

1. Let $A$ be a $\Pi_n$ formula with $n \ge 1$. Show that the jump $A'$ is equivalent in $\mathsf{PA}$ to a $\Pi_{n + 1}$ formula.
2. Let $A$ be a $\Pi_1$ formula. For which formulas does the proof of $\mathrm{TI}(e_k, A)$ in @thm:gent-lower use ordinary induction? Give a class $\Pi_m$ that is large enough.
:::

::: exercise exr:gent-true-pi-one {level=2}
Let $B = \forall x \, C(x)$ be a true sentence of arithmetic, where $C(x)$ has only bounded quantifiers. Let $T$ be the theory $\mathsf{PA}(X)$ with the axiom $B$.

1. Show that each theorem of $T$ has an infinite derivation of a height $\omega + m$ with a finite cut rank.
2. Go through @cor:gent-below-epsilon and @thm:gent-ordinal, and show that the ordinal of $T$ is $\varepsilon_0$.
3. Take for $B$ the sentence $\mathrm{Con}_{\mathsf{PA}}$ in the language of arithmetic. Does $T$ prove $\mathrm{TI}(\varepsilon_0, X)$? What does the example say about the claim "the ordinal measures the strength of a theory"?
:::

::: exercise exr:gent-true-any {level=2}
Let $T$ be the theory $\mathsf{PA}(X)$ with *all* true sentences of $\mathcal{L}_A$ as axioms.

1. Show that the ordinal of $T$ is $\varepsilon_0$.
2. Show that $T$ proves $\mathrm{TI}(\varepsilon_0, A)$ for each formula $A(x)$ without $X$ and with no other free variables.
3. By @prop:gent-substitution a theorem about $X$ gives a theorem about each $A$. Why can one not go back from part 2 to $\mathrm{TI}(\varepsilon_0, X)$?
:::

::: exercise exr:gent-next-epsilon {level=3}
Let $T$ be $\mathsf{PA}(X)$ with the axioms $\mathrm{TI}(\varepsilon_0, A)$ for all formulas $A(x)$ of $\mathcal{L}_A(X)$, closed by quantifiers in front. Let $\varepsilon_1$ be the supremum of $\varepsilon_0 + 1, \; \omega^{\varepsilon_0 + 1}, \; \omega^{\omega^{\varepsilon_0 + 1}}, \dots$ This is the next ordinal after $\varepsilon_0$ with $\omega^\varepsilon = \varepsilon$.

1. Put a formula $A(x)$ in the place of $X$ in @exr:gent-ti-height. Show that each new axiom has a derivation without cuts of a height $\varepsilon_0 + m$ with a natural number $m$.
2. Show that the ordinal of $T$ is at most $\varepsilon_1$. The lemmas of Section 4.5 hold for all ordinals.
3. Make codes for the ordinals below $\varepsilon_1$, with one new sign for $\varepsilon_0$, and show that the ordinal of $T$ is $\varepsilon_1$. You can use that $\mathsf{PRA}$ proves the laws of @prop:onot-arithmetization for them.
:::

::: exercise exr:gent-other-bases {level=3}
In @def:gent-names we have $o(\mathsf{E} h) = \omega^{o(h)}$.

1. Find a name $h$ such that $o(\mathsf{E} h) = 2^{o(h)}$ would make part 3 of @thm:gent-names false.
2. Let $3^\alpha = \omega^\beta \cdot 3^n$ for $\alpha = \omega \cdot \beta + n$. Show that this is the power of ordinals, and that $3^\alpha \oplus 3^\delta < 3^\gamma$ whenever $\alpha, \delta < \gamma$.
3. Show that @thm:gent-names stays true with $o(\mathsf{E} h) = 3^{o(h)}$. Which ordinals do $\mathsf{E} h$ and $\mathsf{E}\mathsf{E} h$ have then, for the name $h$ in @eq:gent-small-name?
:::

::: exercise exr:gent-pi-one-by-descent {level=3}
Let $d$ be the function of @thm:gent-consistency.

1. Let $\theta(x)$ be a formula of $\mathsf{PRA}$ without quantifiers such that $\mathsf{PA}$ proves its translation $\theta^{\circ}(x)$. Show that $\mathsf{PRA}$ with the descent principle for $d$ proves $\theta(x)$. @exr:hilp-pi-one-reflection helps.
2. Show that $\mathsf{PRA}$ proves the descent principle for $d$ from $\mathrm{Con}_{\mathsf{PA}}$. So the two sentences are equivalent in $\mathsf{PRA}$.
3. Does part 2 make @thm:gent-consistency worthless? Say what the theorem adds to the equivalence. Compare with @prop:onot-pathological.
:::

::: exercise exr:gent-finite-derivations {level=4 source=takeuti1987}
Gentzen's proof of 1938 has no infinite derivations. It gives an ordinal to each finite derivation. This exercise is a guide to it. We take the calculus of @def:focl-calculus with the rule of induction @eq:gent-induction-rule. As axioms we also allow each sequent of literals that is true for all numbers in the place of its variables. The *grade* of a cut or of an induction is the rank of its formula. The *level* of a line is the largest grade of a cut or an induction below it, and 0 if there is none. Suppose that there is a derivation of the sequent $0 = 1$. A proof of $0 = 1$ in $\mathsf{PA}$ gives one: derive the axioms of $\mathsf{PA}$ from these sequents and the rule of induction, and cut them (compare @exr:gent-induction-rule). Among the axioms of $\mathsf{Q}$ only Q3 and Q8 need the rule.

1. The *end part* consists of the lines from which one comes down to the last line only through cuts and inductions. Show that one can put 0 in the place of the free variables of the end part that are no variables of an induction.
2. Suppose that the end part has an induction, and take a lowest one. Its term $t$ is closed. Replace the induction by as many cuts as the value of $t$ says.
3. An axiom gets the ordinal 1. A rule for $\wedge$, $\vee$, $\forall$ or $\exists$ adds 1 to the natural sum of the ordinals of its premises. A cut whose premises have the level $l$ and whose conclusion has the level $k$ gets $\omega^{\cdot^{\cdot^{\omega^{\alpha \oplus \beta}}}}$ with $l - k$ signs $\omega$. Which ordinal must an induction get such that step 2 makes the ordinal smaller for each value of $t$?
4. Suppose that the end part has no induction. Show that it has a cut whose two cut formulas come from logical rules directly above the end part, or that the derivation can be made shorter. Replace this cut by one on a smaller formula, and find the place for the new cut where the level goes down.
5. Show that the ordinal falls. Which principle completes the proof, and which theory proves the rest?
:::

::: exercise exr:gent-twenty {level=2 compute=true}
Let $C = \forall x \, X(x)$, and let $h_n$ be the name @eq:gent-small-name with $n$ in the place of 3. The program has it as `Small(n)`.

1. Print the walk from $\mathsf{E}\mathsf{E} h_8$ with the first premise at each rule. Give the ordinals of the first twenty names.
2. How many names does the walk from $\mathsf{E}\mathsf{E} h_n$ have for $n = 1, \dots, 9$? Find a formula, and explain it with @ex:gent-names.
3. Choose the second premise at one of the steps for $\wedge$. What happens?
:::

::: exercise exr:gent-lean-induction {level=2 lean=true}
In Lean a formula with quantifiers can be given by its instances, as a function from numbers to formulas.

```lean
inductive Fm
  | pos (n : ℕ) | neg (n : ℕ)
  | and (A B : Fm) | or (A B : Fm)
  | all (A : ℕ → Fm) | ex (A : ℕ → Fm)
```

Define the negation `Fm.not`, and define the infinite calculus without cuts as an inductive predicate `Der : Set Fm → Prop`, with one constructor for each rule. The constructor for the ω-rule has a function as its argument. Prove weakening and @lem:gent-identity. Then prove that the axiom of induction is derivable for each `A : ℕ → Fm`.
:::
