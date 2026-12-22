---
title: Exercises
---

::: exercise exr:sysf-derive {level=1}
Give the derivations of $\vdash \mathrm{id}\,[\mathrm{Bool}]\,\mathrm{true} : \mathrm{Bool}$ and of $\vdash \mathrm{comp} : \forall X.\forall Y.\forall Z.(Y \to Z) \to (X \to Y) \to X \to Z$, with $\mathrm{comp}$ as in @sec:sysf-why. Name the rule at each step, and compare with `sysf -check`.
:::

::: exercise exr:sysf-typable {level=1}
For each term, give its type, or the rule at which every attempt fails and the reason.

1. $\Lambda X.\lambda x{:}X.\lambda f{:}X \to X.f\,(f\,x)$
2. $\lambda x{:}\forall X.X \to X.x\,x$
3. $\Lambda X.\lambda x{:}X.x\,[X]$
:::

::: exercise exr:sysf-bool-ops {level=1}
Write $\mathrm{or} : \mathrm{Bool} \to \mathrm{Bool} \to \mathrm{Bool}$ with one instance of its first argument. Reduce $\mathrm{or}\,\mathrm{false}\,\mathrm{true}$ by hand in normal order, count the $\beta$- and $\beta\forall$-steps, and compare with `sysf -norm`.
:::

::: exercise exr:sysf-exp {level=2}
Let $\mathrm{exp}_1 = \lambda m{:}\mathrm{Nat}.\lambda n{:}\mathrm{Nat}.n\,[\mathrm{Nat}]\,(\mathrm{mul}\,m)\,\overline{1}$ and $\mathrm{exp}_2 = \lambda m{:}\mathrm{Nat}.\lambda n{:}\mathrm{Nat}.\Lambda X.n\,[X \to X]\,(m\,[X])$.

1. Show that both have the type $\mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat}$, and that both send $\overline{m}$, $\overline{n}$ to a term β-equal to $\overline{m^n}$ when $n \ge 1$. What does $\mathrm{exp}_2$ give for $n = 0$?
2. Count the steps of both on $\overline{2}$, $\overline{3}$ with `sysf -norm`, and explain the difference.
3. Which of the two can be typed in the simply typed λ-calculus, with $\mathrm{Nat}$ replaced by $N_A$ for one fixed $A$?
:::

::: exercise exr:sysf-sum-swap {level=2}
Write a closed term $\mathrm{swap} : \forall A.\forall B.A + B \to B + A$ with the library of @sec:sysf-encodings, and show that $\mathrm{swap}\,[A]\,[B]\,(\mathrm{inl}\,[A]\,[B]\,a) =_\beta \mathrm{inr}\,[B]\,[A]\,a$. Check the case $A = \mathrm{Nat}$, $B = \mathrm{Bool}$, $a = \overline{2}$ with `sysf -norm`.
:::

::: exercise exr:sysf-two-points {level=2}
Let $\vdash M : \mathrm{Bool}$. With @thm:sysf-abstraction and the relation $R : \mathrm{Bool} \leftrightarrow B$ of the pairs $(u, v)$ with $u\,[B]\,b\,c =_\beta v$, show that $M\,[B]\,b\,c =_\beta M\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}\,[B]\,b\,c$ for every closed type $B$ and closed terms $b$, $c$ of the type $B$. Do not use normalization.
:::

::: exercise exr:sysf-exists {level=2}
Let $T = \exists Y.Y \times (Y \to \mathrm{Bool})$, a type of objects with a hidden state and one method.

1. Show that $\mathrm{pack} = \Lambda X.\lambda k{:}(\forall Y.Y \times (Y \to \mathrm{Bool}) \to X).k\,[\mathrm{Bool}]\,(\mathrm{pair}\,[\mathrm{Bool}]\,[\mathrm{Bool} \to \mathrm{Bool}]\,\mathrm{true}\,\mathrm{not})$ has the type $T$, with part 4 of @prop:sysf-connectives.
2. Write a closed term $\mathrm{run} : T \to \mathrm{Bool}$ that applies the method to the state, and reduce $\mathrm{run}\,\mathrm{pack}$ with `sysf -norm`.
3. Why does the elimination of $\exists$ not let a program take the state out of a term of the type $T$?
:::

::: exercise exr:sysf-lean-connectives {level=2 lean=true}
In the style of @sec:sysf-logic, define in Lean `ImpOr (A B : Prop) : Prop` and `ImpEx {α : Type} (P : α → Prop) : Prop` by the impredicative definitions of $\vee$ and $\exists$, prove `ImpOr A B ↔ A ∨ B` and `ImpEx P ↔ ∃ a, P a`, and check with `#print axioms` that the proofs use no axiom.
:::

::: lean exr:sysf-lean-connectives
:::

::: exercise exr:sysf-erasure {level=3}
1. Show that $|M[x := N]| = |M|[x := |N|]$ and $|M[X := B]| = |M|$.
2. Show that a $\beta$-step $M \to_\beta N$ gives $|M| \to_\beta |N|$, and that a $\beta\forall$-step gives $|M| = |N|$.
3. Show that every reduction that uses only $\beta\forall$-steps is finite.
4. Conclude that $M$ is strongly normalizing if $|M|$ is.
:::

::: exercise exr:sysf-numeral-free {level=3}
Let $\vdash M : \mathrm{Nat}$, and let $h : B \to C$, $k : B \to B$, $k' : C \to C$ and $b : B$ be closed terms with $h\,(k\,u) =_\beta k'\,(h\,u)$ for every closed $u$ of the type $B$. Show that $h\,(M\,[B]\,k\,b) =_\beta M\,[C]\,k'\,(h\,b)$. What does this say for $M = \overline{n}$, and what for $M = \Lambda X.\lambda f{:}X \to X.f$?
:::

::: exercise exr:sysf-identity-extension {level=3}
Show that $(b, b\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}) \in [\![\mathrm{Bool}]\!]$ for every closed term $b$ of the type $\mathrm{Bool}$, without normalization. Use @thm:sysf-abstraction for $b$ and, for given $R : B \leftrightarrow C$ and $(u, u'), (v, v') \in R$, the relation $R'' : B \leftrightarrow \mathrm{Bool}$ of the pairs $(x, y)$ with $(x, y\,[C]\,u'\,v') \in R$.
:::

::: exercise exr:sysf-filter {level=3}
State and prove the free theorem of the type $\forall X.(X \to \mathrm{Bool}) \to \mathrm{List}\,X \to \mathrm{List}\,X$, in the form of @prop:sysf-map. For a term $s$ of this type, closed $f : B \to C$ and $p : C \to \mathrm{Bool}$, and standard lists $l$ and $l'$ as there, relate $\mathrm{map}\,[B]\,[C]\,f\,(s\,[B]\,(\lambda u{:}B.p\,(f\,u))\,l)$ to $s\,[C]\,p\,l'$. What does it say about a function that filters a list?
:::

::: exercise exr:sysf-wadler1989 {level=4 source=wadler1989b}
Let $\vdash m : \forall X.\forall Y.(X \to Y) \to \mathrm{List}\,X \to \mathrm{List}\,Y$, let $f : B \to C$ be closed and $l = [b_1, \dots, b_n]_B$. Show that
$$ m\,[B]\,[C]\,f\,l\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C]) =_\beta \mathrm{map}\,[B]\,[C]\,f\,(m\,[B]\,[B]\,(\lambda x{:}B.x)\,l). $$
So a term of the type of $\mathrm{map}$ is fixed, up to the rebuild, by what it does with the identity function. Use @thm:sysf-abstraction with $X$ sent to β-equality on $B$ and $Y$ sent to the graph of $f$.
:::

::: exercise exr:sysf-reynolds1984 {level=4 source=reynolds1984}
Let $D$ be a set with at least two elements, and let $F(S) = (S \to D) \to D$ for sets $S$, where $S \to D$ is the set of all functions. For $g \colon S \to S'$ let $F(g)(\varphi) = \lambda q.\varphi(q \circ g)$.

1. Show that $F$ is a functor from $\mathsf{Set}$ to $\mathsf{Set}$.
2. An $F$-algebra is a set $T$ with a function $\mathrm{in} \colon F(T) \to T$, and it is initial if for each algebra $(S, a)$ there is exactly one $h \colon T \to S$ with $h \circ \mathrm{in} = a \circ F(h)$. Show that $\mathrm{in}$ is then a bijection.
3. Show by Cantor's theorem that there is no injection from $F(S)$ into $S$ for any set $S$.
4. Let a model be as in @thm:sysf-reynolds, and let $D$ be the set of $\mathrm{Bool}$. The hard step of the proof builds, from the set of the type $\forall X.(F(X) \to X) \to X$, an initial $F$-algebra. Take this step as given, and finish the proof.
:::
