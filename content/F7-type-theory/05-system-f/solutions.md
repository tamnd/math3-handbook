---
title: Solutions
---

## Check yourself

::: answer chk:sysf-rules
1. $\mathrm{id} = \Lambda X.\lambda x{:}X.x$ has the type $\forall X.X \to X$ by var, ${\to}\mathrm{I}$ and ${\forall}\mathrm{I}$. Then ${\forall}\mathrm{E}$ with $B = \forall X.X \to X$ gives $\vdash \mathrm{id}\,[\forall X.X \to X] : (\forall X.X \to X) \to \forall X.X \to X$, and ${\to}\mathrm{E}$ with the second copy of $\mathrm{id}$ gives the type $\forall X.X \to X$. `sysf -check` prints the same tree with $\mathrm{id}$ as a leaf.
2. $\forall W.X \to W \to Y$: the bound $Y$ is renamed, so that the substituted $Y$ is not captured.
3. A $\beta\forall$-step to $(\lambda x{:}A.x)\,N$, then a $\beta$-step to $N$. The erasures are $(\lambda x.x)\,|N|$, again $(\lambda x.x)\,|N|$, and $|N|$.
:::

::: answer chk:sysf-encodings
1. $\mathrm{and} = \lambda a{:}\mathrm{Bool}.\lambda b{:}\mathrm{Bool}.a\,[\mathrm{Bool}]\,b\,\mathrm{false}$.
2. It does not have the form $\Lambda X.\lambda f.\lambda x.f^n x$, since it has no $\lambda x$. Applied to $[A]$, $f$ and $a$ it gives $f\,a$, as $\overline{1}$ does; its η-expansion is $\overline{1}$.
3. $\mathrm{cons}\,[A]\,a\,(\mathrm{cons}\,[A]\,b\,(\mathrm{nil}\,[A]))$. The append is $\Lambda X.\lambda c{:}A \to X \to X.\lambda n{:}X.c\,a\,(c\,b\,n)$, the normal form of $[a, b]$; `sysf -norm` finds it in $26$ steps for $a = \overline{1}$, $b = \overline{2}$.
:::

::: answer chk:sysf-logic
1. $\lambda p{:}A \wedge B.\Lambda X.\lambda k{:}B \to A \to X.p\,[X]\,(\lambda a{:}A.\lambda b{:}B.k\,b\,a)$.
2. $\Lambda X.\lambda k{:}(\forall Y.Y \to X).k\,[\forall Z.Z \to Z]\,\mathrm{id}$, by part 4 of @prop:sysf-connectives with $B = \forall Z.Z \to Z$ and $M = \mathrm{id}$. The formula says that some proposition holds, and $\forall Z.Z \to Z$ is one that does.
3. Otherwise the rule proves too much. With $A = Y$, $C = Y$ and $N = y$ it would turn a closed proof of $\exists Y.Y$ into a proof of $Y$ with no open assumption, and ${\forall}\mathrm{I}$ would then give a closed proof of $\bot$. In terms, $P\,[Y]$ expects an argument of the type $\forall Y'.Y' \to Y$, after the renaming of the bound variable, and $\Lambda Y.\lambda y{:}Y.y$ does not have this type.
:::

::: answer chk:sysf-parametricity
1. For all closed types $B$, $C$, all $R : B \leftrightarrow C$ and all $(b, c), (b', c') \in R$: $(f\,[B]\,b\,b', g\,[C]\,c\,c') \in R$.
2. If $u =_\beta b$ and $u =_\beta u'$, then $u' =_\beta b$, since $=_\beta$ is an equivalence; the same holds for $v$.
3. Both sides are β-equal to $\mathrm{nil}\,[C]$: the map of the empty list is empty. The proposition says nothing more for this $r$.
:::

## Solutions

::: solution exr:sysf-derive
For $\mathrm{id}\,[\mathrm{Bool}]\,\mathrm{true}$: ${\to}\mathrm{E}$ with the premises $\vdash \mathrm{id}\,[\mathrm{Bool}] : \mathrm{Bool} \to \mathrm{Bool}$, by ${\forall}\mathrm{E}$ from $\vdash \mathrm{id} : \forall X.X \to X$, and $\vdash \mathrm{true} : \mathrm{Bool}$, by ${\forall}\mathrm{I}$ over two ${\to}\mathrm{I}$ over the var $x : X, y : X \vdash x : X$. For $\mathrm{comp}$: in the context $g : Y \to Z, f : X \to Y, x : X$, ${\to}\mathrm{E}$ gives $f\,x : Y$ and then $g\,(f\,x) : Z$; three ${\to}\mathrm{I}$ give $(Y \to Z) \to (X \to Y) \to X \to Z$ in the empty context, and three ${\forall}\mathrm{I}$, whose side conditions hold since the context is empty, give the type. `sysf -check` prints $\mathrm{id}$ and $\mathrm{true}$ as def leaves.
:::

::: solution exr:sysf-typable
1. $\forall X.X \to (X \to X) \to X$.
2. It fails at ${\to}\mathrm{E}$: $x$ has the type $\forall X.X \to X$, which is not an arrow. The term needs an instance, as in $x\,[\forall X.X \to X]\,x$.
3. It fails at ${\forall}\mathrm{E}$: $x$ has the type $X$, which is not a type $\forall X.A$.
:::

::: solution exr:sysf-bool-ops
$\mathrm{or} = \lambda a{:}\mathrm{Bool}.\lambda b{:}\mathrm{Bool}.a\,[\mathrm{Bool}]\,\mathrm{true}\,b$. In normal order, $\mathrm{or}\,\mathrm{false}\,\mathrm{true}$ takes two $\beta$-steps to $\mathrm{false}\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{true}$, a $\beta\forall$-step to $(\lambda x{:}\mathrm{Bool}.\lambda y{:}\mathrm{Bool}.y)\,\mathrm{true}\,\mathrm{true}$, and two $\beta$-steps to $\mathrm{true}$: $4$ $\beta$-steps and $1$ $\beta\forall$-step, as `sysf -norm` prints.
:::

::: solution exr:sysf-exp
1. In $\mathrm{exp}_1$, $n\,[\mathrm{Nat}] : (\mathrm{Nat} \to \mathrm{Nat}) \to \mathrm{Nat} \to \mathrm{Nat}$ and $\mathrm{mul}\,m : \mathrm{Nat} \to \mathrm{Nat}$. In $\mathrm{exp}_2$, $m\,[X] : (X \to X) \to X \to X$, which is $(X \to X) \to (X \to X)$, so $n\,[X \to X]\,(m\,[X]) : (X \to X) \to X \to X$, and ${\forall}\mathrm{I}$ gives $\mathrm{Nat}$. By @prop:sysf-numerals, $\mathrm{exp}_1\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta (\mathrm{mul}\,\overline{m})^n\,\overline{1} \twoheadrightarrow_\beta \overline{m^n}$. For $\mathrm{exp}_2$, $\overline{m}\,[X]\,f \twoheadrightarrow_\beta \lambda x{:}X.f^m x$ and $\overline{m}\,[X]\,(\lambda x{:}X.f^j x) \twoheadrightarrow_\beta \lambda x{:}X.f^{jm} x$. So by induction on $n \ge 1$ the $n$-fold application of $\overline{m}\,[X]$ to $f$ gives $\lambda x{:}X.f^{m^n} x$, and $\mathrm{exp}_2\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m^n}$. For $n = 0$ the $0$-fold application gives $f$, so $\mathrm{exp}_2\,\overline{m}\,\overline{0} \twoheadrightarrow_\beta \Lambda X.\lambda f{:}X \to X.f$, the extra normal term of @prop:sysf-booleans. It is a normal form other than $\overline{1}$, so by @thm:sysf-church-rosser it is not β-equal to $\overline{1}$, though $\overline{1}$ is its η-expansion.
2. On $\overline{2}$, $\overline{3}$: $\mathrm{exp}_1$ takes $206$ steps ($160$ $\beta$, $46$ $\beta\forall$), and $\mathrm{exp}_2$ takes $24$ ($16$ $\beta$, $8$ $\beta\forall$). The first builds each power as a numeral by repeated addition; the second composes iterators, and the numeral $\overline{8}$ appears only in the normal form.
3. Neither, with one $N_A$ for all. The erasure $\lambda m.\lambda n.n\,(\mathrm{mul}\,m)\,\overline{1}$ needs $n : N_{N_A}$, and the erasure $\lambda m.\lambda n.n\,m$ of $\mathrm{exp}_2$ needs $m : N_A$ and $n : N_{A \to A}$. In System F one numeral is used at both types.
:::

::: solution exr:sysf-sum-swap
$\mathrm{swap} = \Lambda A.\Lambda B.\lambda s{:}A + B.s\,[B + A]\,(\mathrm{inr}\,[B]\,[A])\,(\mathrm{inl}\,[B]\,[A])$; the first function has the type $A \to B + A$ and the second $B \to B + A$. Then $\mathrm{swap}\,[A]\,[B]\,(\mathrm{inl}\,[A]\,[B]\,a) \twoheadrightarrow_\beta \mathrm{inl}\,[A]\,[B]\,a\,[B + A]\,(\mathrm{inr}\,[B]\,[A])\,(\mathrm{inl}\,[B]\,[A]) \twoheadrightarrow_\beta \mathrm{inr}\,[B]\,[A]\,a$. For $\overline{2}$, `sysf -norm` takes $12$ steps ($5$ $\beta$, $7$ $\beta\forall$) to the normal form of $\mathrm{inr}\,[\mathrm{Bool}]\,[\mathrm{Nat}]\,\overline{2}$.
:::

::: solution exr:sysf-two-points
$R$ is closed under conversion, $(\mathrm{true}, b) \in R$ since $\mathrm{true}\,[B]\,b\,c =_\beta b$, and $(\mathrm{false}, c) \in R$. By @thm:sysf-abstraction, $(M, M) \in [\![\forall X.X \to X \to X]\!]$. Clause 3 with $\mathrm{Bool}$, $B$ and $R$, and clause 2 twice, give $(M\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}, M\,[B]\,b\,c) \in R$, which is the claim.
:::

::: solution exr:sysf-exists
1. Take $A = Y \times (Y \to \mathrm{Bool})$, $B = \mathrm{Bool}$ and $M = \mathrm{pair}\,[\mathrm{Bool}]\,[\mathrm{Bool} \to \mathrm{Bool}]\,\mathrm{true}\,\mathrm{not}$, of the type $A[Y := \mathrm{Bool}]$.
2. $\mathrm{run} = \lambda p{:}T.p\,[\mathrm{Bool}]\,(\Lambda Y.\lambda q{:}Y \times (Y \to \mathrm{Bool}).\mathrm{snd}\,[Y]\,[Y \to \mathrm{Bool}]\,q\,(\mathrm{fst}\,[Y]\,[Y \to \mathrm{Bool}]\,q))$, the elimination with $C = \mathrm{Bool}$. `sysf -norm` takes $31$ steps ($18$ $\beta$, $13$ $\beta\forall$) to $\mathrm{false}$, the value of $\mathrm{not}\,\mathrm{true}$.
3. The state has the type $Y$. To return it, the elimination needs $C = Y$, and the side condition forbids $Y$ in $C$. A program can use the state only through the method. This is how a type $\exists Y.A$ hides the type of the data.
:::

::: solution exr:sysf-lean-connectives
```lean
def ImpOr (A B : Prop) : Prop := ∀ C : Prop, (A → C) → (B → C) → C
def ImpEx {α : Type} (P : α → Prop) : Prop := ∀ C : Prop, (∀ a, P a → C) → C

theorem impOr_iff (A B : Prop) : ImpOr A B ↔ A ∨ B :=
  Iff.intro (fun h => h (A ∨ B) Or.inl Or.inr) (fun h _ f g => h.elim f g)

theorem impEx_iff {α : Type} (P : α → Prop) : ImpEx P ↔ ∃ a, P a :=
  Iff.intro (fun h => h (∃ a, P a) (fun a p => ⟨a, p⟩)) (fun ⟨a, p⟩ _ k => k a p)

#print axioms impOr_iff  -- does not depend on any axioms
#print axioms impEx_iff  -- does not depend on any axioms
```
:::

::: solution exr:sysf-erasure
1. By induction on $M$; the erasure drops the types, and the substitution of a type changes only types.
2. At the root, $|(\lambda x{:}A.M)\,N| = (\lambda x.|M|)\,|N| \to_\beta |M|[x := |N|] = |M[x := N]|$ by part 1, and $|(\Lambda X.M)\,[B]| = |M| = |M[X := B]|$. A step inside a term gives a step at the same place of the erasure, or none if it is a $\beta\forall$-step.
3. A $\beta\forall$-step removes one $\Lambda$ and adds none, since $M[X := B]$ changes only types. So the number of $\Lambda$ in the term goes down.
4. By part 3 an infinite reduction of $M$ has infinitely many $\beta$-steps, and by part 2 its erasure is an infinite reduction of $|M|$.
:::

::: solution exr:sysf-numeral-free
Let $\rho X = R$, the relation of the pairs $(u, v)$ with $h\,u =_\beta v$. Then $(k, k') \in [\![X \to X]\!]\rho$: if $h\,u =_\beta v$, then $h\,(k\,u) =_\beta k'\,(h\,u) =_\beta k'\,v$. Also $(b, h\,b) \in R$. By @thm:sysf-abstraction and clauses 3 and 2, $(M\,[B]\,k\,b, M\,[C]\,k'\,(h\,b)) \in R$, the claim. For $\overline{n}$ it says $h\,(k^n b) =_\beta k'^n (h\,b)$. For $\Lambda X.\lambda f{:}X \to X.f$ it says $h\,(k\,b) =_\beta k'\,(h\,b)$, the case $n = 1$.
:::

::: solution exr:sysf-identity-extension
Let $b' = b\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}$, and let $B$, $C$, $R$ and $(u, u'), (v, v') \in R$ be given. We need $(b\,[B]\,u\,v, b'\,[C]\,u'\,v') \in R$. The relation $R''$ is closed under conversion. Since $\mathrm{true}\,[C]\,u'\,v' =_\beta u'$, $(u, \mathrm{true}) \in R''$, and in the same way $(v, \mathrm{false}) \in R''$. By @thm:sysf-abstraction, $(b, b) \in [\![\mathrm{Bool}]\!]$, so clause 3 with $B$, $\mathrm{Bool}$ and $R''$ gives $(b\,[B]\,u\,v, b') \in R''$, that is $(b\,[B]\,u\,v, b'\,[C]\,u'\,v') \in R$.
:::

::: solution exr:sysf-filter
The theorem: $\mathrm{map}\,[B]\,[C]\,f\,(s\,[B]\,(\lambda u{:}B.p\,(f\,u))\,l) =_\beta s\,[C]\,p\,l'\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C])$. Let $\rho X = R$ be the graph of $f$, as in the proof of @prop:sysf-map. By @thm:sysf-abstraction, $(t, t) \in [\![\mathrm{Bool}]\!]$ for each closed $t$ of the type $\mathrm{Bool}$, so by part 1 of @lem:sysf-relation every pair of β-equal closed terms of $\mathrm{Bool}$ is in $[\![\mathrm{Bool}]\!]$. Hence $(\lambda u{:}B.p\,(f\,u), p) \in [\![X \to \mathrm{Bool}]\!]\rho$: if $f\,u =_\beta v$, then $p\,(f\,u) =_\beta p\,v$. With $(l, l') \in [\![\mathrm{List}\,X]\!]\rho$ from that proof, $(s\,[B]\,(\lambda u.p\,(f\,u))\,l, s\,[C]\,p\,l') \in [\![\mathrm{List}\,X]\!]\rho$, and the end of that proof gives the theorem. For a filter it says that to map $f$ and then keep the entries that satisfy $p$ is the same as to keep the entries whose image satisfies $p$ and then map $f$.
:::

::: solution exr:sysf-wadler1989
Let $E : B \leftrightarrow B$ be β-equality, $G : B \leftrightarrow C$ the graph of $f$, and $\rho$ send $X$ to $E$ and $Y$ to $G$. By @thm:sysf-abstraction and clause 3 twice, $(m\,[B]\,[B], m\,[B]\,[C]) \in [\![(X \to Y) \to \mathrm{List}\,X \to \mathrm{List}\,Y]\!]\rho$. The pair $(\lambda x{:}B.x, f)$ is in $[\![X \to Y]\!]\rho$, since $u =_\beta u'$ gives $f\,((\lambda x.x)\,u) =_\beta f\,u'$. The first step of the proof of @prop:sysf-map, with the identity for $f$, gives $(l, l) \in [\![\mathrm{List}\,X]\!]\rho$. So $(m\,[B]\,[B]\,(\lambda x.x)\,l, m\,[B]\,[C]\,f\,l) \in [\![\mathrm{List}\,Y]\!]\rho$, and the end of that proof, with $c_1 = \lambda a.\lambda t.\mathrm{cons}\,[C]\,(f\,a)\,t$, $c_2 = \mathrm{cons}\,[C]$ and $\mathrm{nil}\,[C]$, gives the equation.
:::

::: solution exr:sysf-reynolds1984
1. $F(\mathrm{id})(\varphi) = \lambda q.\varphi(q) = \varphi$, and $F(g' \circ g)(\varphi) = \lambda q.\varphi(q \circ g' \circ g) = F(g')(F(g)(\varphi))$.
2. $(F(T), F(\mathrm{in}))$ is an algebra, so there is $h \colon T \to F(T)$ with $h \circ \mathrm{in} = F(\mathrm{in}) \circ F(h)$. Then $\mathrm{in} \circ h$ satisfies $(\mathrm{in} \circ h) \circ \mathrm{in} = \mathrm{in} \circ F(\mathrm{in} \circ h)$, as $\mathrm{id}_T$ does, so $\mathrm{in} \circ h = \mathrm{id}_T$ by uniqueness. And $h \circ \mathrm{in} = F(\mathrm{in} \circ h) = \mathrm{id}$.
3. Let $U = S \to D$ and $d_0 \ne d_1$ in $D$. By the diagonal argument there is no surjection from $U$ onto $U \to D = F(S)$: for $e \colon U \to F(S)$, the function $q \mapsto$ (an element other than $e(q)(q)$) is not a value of $e$. The map from $s$ to the function that is $d_1$ at $s$ and $d_0$ elsewhere is an injection $S \to U$. An injection $F(S) \to S$ would give an injection $F(S) \to U$, and since $F(S)$ is not empty, a surjection $U \to F(S)$.
4. By part 2 the initial algebra gives a bijection $\mathrm{in} \colon F(T) \to T$, which part 3 forbids, since $D$ has the two elements $\mathrm{true}$ and $\mathrm{false}$.
:::
