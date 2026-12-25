---
title: Exercises
---

::: exercise exr:dept-replicate {level=1}
A function $\mathrm{replicate}$ takes $n$ and $a : \mathrm{Nat}$, and returns the vector of length $n$ with all entries $a$. Write its Π-type, and use $\Pi\mathrm{E}$ twice to find the type of $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero}$.
:::

::: exercise exr:dept-arrow {level=1}
Which of these Π-types are arrows? Write each arrow as $A \to B$.

1. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$.
2. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Nat}$.
3. $\Pi v{:}\mathrm{Vec}\,\mathrm{zero}.\,\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
4. $\Pi A{:}\mathrm{Type}.\,A \to A$.
:::

::: exercise exr:dept-pair-projections {level=1}
Let $p = (\mathrm{succ}\,\mathrm{zero}, \mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}) : \Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$. Find the types of $\mathrm{fst}\,p$ and $\mathrm{snd}\,p$, and show that the second is convertible with $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: exercise exr:dept-corner {level=1}
In the context $A : *$, give the type of each term and the smallest corner where it has one.

1. $\lambda F{:}* \to *.\,\lambda X{:}*.\,F\,(F\,X)$.
2. $\lambda P{:}A \to *.\,\lambda x{:}A.\,P\,x \to P\,x$.
3. $\lambda X{:}*.\,\lambda Y{:}*.\,\Pi Z{:}*.\,(X \to Y \to Z) \to Z$.
:::

::: exercise exr:dept-elim-from-proj {level=2}
Add the η-rule $p \equiv (\mathrm{fst}\,p, \mathrm{snd}\,p)$ to the strong sum. Show that $c[x := \mathrm{fst}\,p, y := \mathrm{snd}\,p]$ then has the type of $\Sigma\mathrm{E}$ and satisfies its computation rule. Why is the η-rule needed?
:::

::: exercise exr:dept-place {level=2}
Place System F, $F\omega$ (System F with type operators) and the logical framework LF in the λ-cube. For each, give a term that has a type there and in no corner below it.
:::

::: exercise exr:dept-conversion {level=2}
Show with the rules of @eq:dept-infer and @eq:dept-check that

$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero}\,(\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}) $$

checks against $\mathrm{Vec}\,((\lambda m.\,\mathrm{succ}\,m : \mathrm{Nat} \to \mathrm{Nat})\,(\mathrm{succ}\,\mathrm{zero}))$. At which change of mode do the two types differ as written?
:::

::: exercise exr:dept-exists-snd {level=2}
1. A second projection of $\exists x{:}A.\,P\,x$ would have the type $P\,w$ for a term $w$ of $A$ built from the proof $h$, with $w = n$ when $h$ is $\langle n, q\rangle$. Use @prop:dept-exists to show that for $A = \mathrm{Nat}$ there is no such $w$ in general.
2. In Lean, `fun h : ∃ n : Nat, n > 2 => match h with | ⟨n, _⟩ => n` is rejected. Which rule of @sec:dept-sigma does the message enforce?
3. Show that a use of the witness inside a proof is allowed: give a Lean proof of `(∃ n : Nat, n > 2) → ∃ n : Nat, n > 1`.
:::

::: exercise exr:dept-leibniz {level=2}
Prove symmetry of Leibniz equality: give a term of $\Pi A{:}*.\,\Pi x\,y{:}A.\,\mathrm{Eq}\,A\,x\,y \to \mathrm{Eq}\,A\,y\,x$, with $\mathrm{Eq}$ as in @eq:dept-leibniz, and check its type.
:::

::: exercise exr:dept-nbe-hand {level=2}
Run @alg:dept-nbe by hand on $(\lambda x\,y.\,x)\,y$, with $y$ free. Give the value, the call that the read back makes, and the result. Why must the bound variable be renamed?
:::

::: exercise exr:dept-compute {level=2}
Run the command `dept -check` of `examples/F7/dept` on the Π example $\lambda n\,v.\,\mathrm{cons}\,n\,\mathrm{zero}\,v$ against $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n)$ and on the Σ example $(\mathrm{one}, \mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil})$ against $\Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$. Count the lines of each mode. In which conversion step of the Σ example did the type change before the comparison, and by which rule?
:::

::: exercise exr:dept-sr-sigma {level=3}
Extend subject reduction (@thm:dept-subject-reduction) to the projection rules of the strong sum, in the system of the checker. State the cases of generation and injectivity for Σ that you use.
:::

::: exercise exr:dept-decidable-go {level=3}
Prove that `conv` answers yes on the values of two typed types $A$ and $B$ exactly when $A \equiv B$. Then give an untyped term with a normal form on which `Normalize` does not stop, and name the step of the proof that fails.
:::

::: exercise exr:dept-bidir-annotate {level=3}
Let $\Gamma \vdash t : A$ in the system of the checker, with $t$ not normal. Annotate each applied λ and each projected pair with its type, and remove the domains of all λ. Prove that the result checks against $A$.
:::

::: exercise exr:dept-fomega {level=3}
Extend @prop:dept-system-f to $F\omega$: translate its kinds, types and terms into $\lambda\omega$, and prove that typing is preserved.
:::

::: exercise exr:dept-coquand1988 {level=4 source=coquand1988}
After Coquand and Huet. Work in $\lambda C$ and use @thm:dept-coc-sn.

1. Show that no closed normal term has the type $\bot = \Pi C{:}*.\,C$, and conclude that $\lambda C$ is consistent.
2. Find all closed terms in normal form of the type $\Pi X{:}*.\,X \to X$.
:::

::: exercise exr:dept-barendregt1992 {level=4 source=barendregt1992}
After Barendregt. Define a map $|\cdot|$ from $\lambda P$ to $\lambda{\to}$ that deletes the dependence of types on terms. A variable $P$ of a kind becomes a type variable, $|P\,t| = |P|$, $|\lambda x{:}A.B| = |B|$ for a family, $|\Pi x{:}A.B| = |A| \to |B|$, and on terms $|\lambda x{:}A.t| = \lambda x{:}|A|.\,|t|$ and $|t\,u| = |t|\,|u|$.

1. Show that $A \equiv B$ for two types $A$ and $B$ gives $|A| = |B|$.
2. Show that $\Gamma \vdash t : A$ with $A$ a type gives $|\Gamma| \vdash |t| : |A|$, where $|\Gamma|$ keeps the term variables with erased types.
3. Show that a β-step on a redex of terms maps to one β-step, and give a β-step that maps to no step.
:::

::: exercise exr:dept-lean-sigma {level=2 lean=true}
Let `p : (n : Nat) × Fin (n + 1)` be `⟨3, 2⟩`. Prove in Lean by `rfl` that `p.fst = 3` and `p.snd = 2`. Why is the second statement well formed, and what type does the numeral `2` get?
:::

::: lean exr:dept-lean-sigma
:::
