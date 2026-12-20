---
title: Solutions
---

## Check yourself

::: answer chk:dept-why
1. `Fin 3` holds the term `3`, and in `(n : Nat) → Fin (n + 1)` the result type depends on the argument `n`. `Nat → Nat` has no dependence, and `(α : Type) → α → α` depends on a type, as in System F.
2. $\mathrm{cons}\,\mathrm{zero} : \mathrm{Nat} \to \mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: answer chk:dept-pi
1. $\Pi\mathrm{E}$ with $\mathrm{zero}$ gives $\mathrm{cons}\,\mathrm{zero} : \mathrm{Nat} \to \mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$. Two uses of the arrow case, with $\mathrm{zero} : \mathrm{Nat}$ and $\mathrm{nil} : \mathrm{Vec}\,\mathrm{zero}$, give $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
2. No. The variable $n$ is free in $\mathrm{Vec}\,n \to \mathrm{Nat}$. The inner type $\mathrm{Vec}\,n \to \mathrm{Nat}$ is an arrow.
3. The type $\mathrm{Vec}\,n$ names $n$ before $n$ is declared, so it is not a type in the context before it.
:::

::: answer chk:dept-sigma
1. $\mathrm{fst}\,(\mathrm{zero}, \mathrm{nil}) : \mathrm{Nat}$ and $\mathrm{snd}\,(\mathrm{zero}, \mathrm{nil}) : \mathrm{Vec}\,(\mathrm{fst}\,(\mathrm{zero}, \mathrm{nil}))$, which is convertible with $\mathrm{Vec}\,\mathrm{zero}$.
2. `PSigma`, `Subtype` and `Exists`. In each of them the first part has a type in any sort `Sort u`, which may be `Prop`. `Sigma` needs both parts in `Type`.
:::

::: answer chk:dept-cube
1. The kind $\mathrm{Nat} \to *$ is a Π over a type into a kind, so it needs $(*, \square)$. The corners $\lambda P$, $\lambda P2$, $\lambda P\underline{\omega}$ and $\lambda C$ have it.
2. The type is $(* \to *) \to *$, and both $* \to *$ and this type need the rule $(\square, \square)$, and no other rule. So the term has a type in $\lambda\underline{\omega}$, $\lambda\omega$, $\lambda P\underline{\omega}$ and $\lambda C$.
3. A sort has a type only if an axiom $s : s'$ gives one. The only axiom is $* : \square$, which has $*$ on the left.
:::

::: answer chk:dept-coc
1. Of sort $*$. In $\lambda C$ the rules are $(s_1, s_2, s_2)$, and the body $P$ has the sort $*$, so the rule $(\square, *)$ makes the product a type. This is the impredicativity of $*$.
2. $A \vee B := \Pi C{:}*.\,(A \to C) \to (B \to C) \to C$.
3. $\mathrm{Eq}\,A : A \to A \to *$, and both products in this kind go from a type to a kind, by the rule $(*, \square)$.
:::

::: answer chk:dept-checking
1. Its conclusion has the same term as its premise, so the form of the term does not say when to use it.
2. $x\,y$, if $x$ has a Π-type in the context, and the annotated term, which infers $A \to A$. A bare λ can only be checked.
3. It calls the closure on a fresh variable, $x'$, and returns $\lambda x'.\,x'$.
:::

::: answer chk:dept-lean
1. $\Pi \alpha{:}\mathrm{Type}\,u.\,\Pi n{:}\mathrm{Nat}.\,\Pi m{:}\mathrm{Nat}.\,\mathrm{Vector}\,\alpha\,n \to \mathrm{Vector}\,\alpha\,m \to \mathrm{Vector}\,\alpha\,(n + m)$.
2. It solves for the metavariables ${?}\alpha$, ${?}n$ and ${?}m$, and gets $\mathrm{Nat}$, $2$ and $3$. The kernel checks the term with the solutions in place.
3. Yes. `n + 1 + 0` computes to `n + 1`, so the conversion rule applies.
:::

## Solutions

::: solution exr:dept-replicate
The type is $\mathrm{replicate} : \Pi n{:}\mathrm{Nat}.\,\mathrm{Nat} \to \mathrm{Vec}\,n$. Since $\mathrm{succ}\,\mathrm{zero} : \mathrm{Nat}$, the rule $\Pi\mathrm{E}$ gives $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero}) : (\mathrm{Nat} \to \mathrm{Vec}\,n)[n := \mathrm{succ}\,\mathrm{zero}]$, which is $\mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$. A second use with $\mathrm{zero} : \mathrm{Nat}$, where the bound variable is not free in the codomain, gives $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero} : \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: solution exr:dept-arrow
By @prop:dept-arrow, $\Pi x{:}A.B$ is an arrow when $x$ is not free in $B$.

1. Not an arrow: $n$ is free in $\mathrm{Vec}\,n$.
2. An arrow: $\mathrm{Nat} \to \mathrm{Nat}$.
3. An arrow: $\mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
4. Not an arrow: $A$ is free in $A \to A$. The inner type $A \to A$ is an arrow.
:::

::: solution exr:dept-pair-projections
By $\Sigma\mathrm{E}_1$, $\mathrm{fst}\,p : \mathrm{Nat}$. By $\Sigma\mathrm{E}_2$, $\mathrm{snd}\,p : (\mathrm{Vec}\,n)[n := \mathrm{fst}\,p] = \mathrm{Vec}\,(\mathrm{fst}\,p)$. The rule $\mathrm{fst}\,(a, b) \to a$ gives $\mathrm{fst}\,p \to \mathrm{succ}\,\mathrm{zero}$, and conversion is a congruence, so $\mathrm{Vec}\,(\mathrm{fst}\,p) \equiv \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: solution exr:dept-corner
1. $F\,(F\,X) : *$. The abstraction over $X : *$ gives the type $* \to *$ by the rule $(\square, \square)$, and the abstraction over $F$ gives $(* \to *) \to * \to *$ by the same rule. The smallest corner is $\lambda\underline{\omega}$.
2. $P\,x \to P\,x : *$ by $(*, *)$. The abstraction over $x : A$ gives $A \to *$, by $(*, \square)$. The domain $A \to *$ has the sort $\square$, so the abstraction over $P$ gives $(A \to *) \to A \to *$ by $(\square, \square)$. The smallest corner is $\lambda P\underline{\omega}$.
3. $\Pi Z{:}*.\,(X \to Y \to Z) \to Z : *$ by $(\square, *)$, and the two abstractions give $* \to * \to *$ by $(\square, \square)$. The smallest corner is $\lambda\omega$.
:::

::: solution exr:dept-elim-from-proj
Let $\Gamma, z : \Sigma x{:}A.B \vdash C : s$, let $\Gamma, x : A, y : B \vdash c : C[z := (x, y)]$, and let $\Gamma \vdash p : \Sigma x{:}A.B$. The projections give $\mathrm{fst}\,p : A$ and $\mathrm{snd}\,p : B[x := \mathrm{fst}\,p]$. Substitution for $x$ and then for $y$ (@lem:dept-pts-basic) gives
$$ \Gamma \vdash c[x := \mathrm{fst}\,p, y := \mathrm{snd}\,p] : C[z := (\mathrm{fst}\,p, \mathrm{snd}\,p)]. $$
By the η-rule and congruence, $C[z := (\mathrm{fst}\,p, \mathrm{snd}\,p)] \equiv C[z := p]$. Substitution in the premise for $C$ gives $\Gamma \vdash C[z := p] : s$, so conversion gives the type $C[z := p]$ of $\Sigma\mathrm{E}$. On a pair $p = (a, b)$ the term reduces to $c[x := a, y := b]$ by the two rules for projections, which is the computation rule of the eliminator.

Without the η-rule the type fails. Take a family $P$ on the Σ-type, $C = P\,z$, and a variable $p$. Then $P\,(\mathrm{fst}\,p, \mathrm{snd}\,p)$ and $P\,p$ are distinct normal forms, so they are not convertible by @thm:dept-decidable.
:::

::: solution exr:dept-place
System F is $\lambda 2$, with the rules $(*, *)$ and $(\square, *)$. The term $\lambda X{:}*.\,\lambda x{:}X.\,x$ needs $(\square, *)$, so it has no type in $\lambda{\to}$. The system $F\omega$ is $\lambda\omega$, with $(*, *)$, $(\square, *)$ and $(\square, \square)$. The term $\lambda X{:}*.\,\lambda Y{:}*.\,\Pi Z{:}*.\,(X \to Y \to Z) \to Z$ of part 3 of @exr:dept-corner needs both $(\square, *)$ and $(\square, \square)$, so it has no type in $\lambda 2$ or in $\lambda\underline{\omega}$. LF is $\lambda P$, with $(*, *)$ and $(*, \square)$. In the context $A : *$, the term $\lambda x{:}A.\,A$ has the type $A \to *$, which needs $(*, \square)$, so it has no type in $\lambda{\to}$. The run of @alg:dept-pts in @sec:dept-cube confirms the first and the last.
:::

::: solution exr:dept-conversion
Types are kept in normal form, so the given type becomes $\mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero}))$ by one β-step. The term is not a λ or a pair, so the change of mode applies, and the checker infers its type. The rule for constants gives $\mathrm{cons} \Rightarrow \Pi n{:}\mathrm{Nat}.\,\mathrm{Nat} \to \mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n)$. The rule of application checks $\mathrm{succ}\,\mathrm{zero} \Leftarrow \mathrm{Nat}$ and infers
$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero}) \Rightarrow \mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero}) \to \mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})). $$
Two more applications check $\mathrm{zero} \Leftarrow \mathrm{Nat}$ and $\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil} \Leftarrow \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$, the last as in @fig:dept-conversion. The term infers $\mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero}))$. The outer change of mode compares it with the given type. As written, the given type holds the redex and the inferred type does not, so this is the use of the conversion rule with two types that differ. All other changes of mode compare equal terms.
:::

::: solution exr:dept-exists-snd
1. A second projection would be a term $\mathrm{snd}' : \Pi h{:}(\exists n{:}\mathrm{Nat}.\,P\,n).\,P\,(w\,h)$ for a term $w$ of the type $(\exists n{:}\mathrm{Nat}.\,P\,n) \to \mathrm{Nat}$. It is to give a proof of $P$ at the witness of $h$, so $w$ must return the witness: $w\,\langle n, q\rangle = n$. Thus $w$ is a first projection. For $P\,n := \mathrm{True}$, @prop:dept-exists shows that no $w$ has $w\,\langle n, \mathrm{trivial}\rangle = n$. So the type of a second projection cannot be formed.
2. The message says that the recursor `Exists.casesOn` can only eliminate into `Prop`. It enforces the restriction of `Exists` in @sec:dept-sigma: its eliminator gives terms only of a type $C$ that is a proposition. Here $C$ is `Nat`, which is not a proposition.
3. The proof is `fun ⟨n, hn⟩ => ⟨n, by omega⟩`. The witness is used to build a proof of a proposition, which the eliminator allows.
:::

::: solution exr:dept-leibniz
Let
$$ \mathrm{sym} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda y{:}A.\,\lambda h{:}\mathrm{Eq}\,A\,x\,y.\ h\,(\lambda z{:}A.\,\mathrm{Eq}\,A\,z\,x)\,(\mathrm{refl}\,A\,x). $$
In the context $A : *, x : A, y : A$, the type $\mathrm{Eq}\,A\,x\,y$ converts to $\Pi P{:}A \to *.\,P\,x \to P\,y$. The property $Q := \lambda z{:}A.\,\mathrm{Eq}\,A\,z\,x$ has the type $A \to *$. So $h\,Q : Q\,x \to Q\,y$, which converts by β to $\mathrm{Eq}\,A\,x\,x \to \mathrm{Eq}\,A\,y\,x$. Since $\mathrm{refl}\,A\,x : \mathrm{Eq}\,A\,x\,x$, the body has the type $\mathrm{Eq}\,A\,y\,x$, and the abstractions give the type of the exercise. In Lean the same term is `fun h => h (fun z => Leibniz z x) (Leibniz.refl x)`.
:::

::: solution exr:dept-nbe-hand
The free variable $y$ is sent to the neutral value $y$. Evaluation of $\lambda x\,y.\,x$ gives a closure. Evaluation of the argument gives the neutral $y$, and the call evaluates the body $\lambda y.\,x$ with $x$ sent to the neutral $y$. The value is a closure $c$ for $\lambda y.\,x$ in which $x$ is the free $y$. The read back finds that $y$ is in use, so it takes the fresh name $y'$ and calls $c$ on the neutral $y'$. The body $x$ gives the neutral $y$, which reads back as $y$. The result is $\lambda y'.\,y$. With the name $y$ the result would be $\lambda y.\,y$, the identity: the bound variable would capture the free one (@def:ulc-substitution).
:::

::: solution exr:dept-compute
From the folder `examples` the commands are `go run ./F7/dept/cmd/dept -check "λn v. cons n zero v" -type "Π(n : Nat). Vec n → Vec (succ n)"` and the same with `-check "(one, cons zero zero nil)" -type "Σ(n : Nat). Vec n"`. The Π example prints 17 lines: 6 of checking, 7 of inference and 4 conversion steps. Its first lines are

```text
check λn. λv. cons n zero v ⇐ Π(n : Nat). Vec n → Vec (succ n)
  check λv. cons n zero v ⇐ Vec n → Vec (succ n)
    check cons n zero v ⇐ Vec (succ n)
      infer cons n zero v ⇒ Vec (succ n)
```

The Σ example prints 19 lines: 6 of checking, 8 of inference and 5 conversion steps. Its fifth and sixth lines are

```text
  check cons zero zero nil ⇐ Vec (succ zero)
    infer cons zero zero nil ⇒ Vec (succ zero)
```

The rule for pairs checks the second part against $(\mathrm{Vec}\,n)[n := \mathrm{one}] = \mathrm{Vec}\,\mathrm{one}$. The value of $\mathrm{one}$ is the value of its definition, so the type is printed as $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$, and the last conversion step compares it with the inferred type. The type changed by the δ-rule.
:::

::: solution exr:dept-sr-sigma
The proof uses three facts, with the proofs of @lem:dept-pts-basic. Generation: if $\Gamma \vdash (a, b) : C$, then $\Gamma \vdash a : A'$, $\Gamma \vdash b : B'[x := a]$ and $C \equiv \Sigma x{:}A'.B'$ for some $A'$ and $B'$; if $\Gamma \vdash \mathrm{fst}\,p : C$, then $\Gamma \vdash p : \Sigma x{:}A.B$ with $C \equiv A$; if $\Gamma \vdash \mathrm{snd}\,p : C$, the same with $C \equiv B[x := \mathrm{fst}\,p]$. Injectivity: $\Sigma x{:}A.B \equiv \Sigma x{:}A'.B'$ gives $A \equiv A'$ and $B \equiv B'$, since a common reduct of the two is a Σ-type by @thm:dept-decidable.

Let $\Gamma \vdash \mathrm{fst}\,(a, b) : C$. Generation gives $\Gamma \vdash (a, b) : \Sigma x{:}A.B$ with $C \equiv A$, and then $\Gamma \vdash a : A'$ with $\Sigma x{:}A'.B' \equiv \Sigma x{:}A.B$. Injectivity gives $A' \equiv A \equiv C$. The type $C$ is typed, as types are typed, so conversion gives $\Gamma \vdash a : C$.

Let $\Gamma \vdash \mathrm{snd}\,(a, b) : C$. As before, $\Gamma \vdash b : B'[x := a]$ with $B' \equiv B$ and $C \equiv B[x := \mathrm{fst}\,(a, b)]$. Since $\mathrm{fst}\,(a, b) \to a$ and $\equiv$ is a congruence, $B'[x := a] \equiv B[x := a] \equiv C$, and conversion gives $\Gamma \vdash b : C$. The steps inside a term are handled as in the proof of @thm:dept-subject-reduction, with $\equiv$ in place of β-equality.
:::

::: solution exr:dept-decidable-go
Let $A$ and $B$ be typed types with values $a$ and $b$. Evaluation sends each free variable to itself and each defined constant to the value of its definition, which is a δ-step, so @prop:dept-nbe holds with δ added: the proof treats a δ-step like a β-step. The terms $A$ and $B$ are strongly normalizing, by the assumption on the system of the checker. So `Quote` returns their normal forms. The set `used` holds every name in scope, so the fresh names cause no capture, and `Alpha` compares the results up to bound names. By part 2 of @thm:dept-decidable, `conv` answers yes exactly when $A \equiv B$.

For the second part, take $(\lambda x.\,y)\,\Omega$ with $\Omega = (\lambda x.\,x\,x)\,(\lambda x.\,x\,x)$. Its normal form is $y$, but `Eval` computes the argument $\Omega$ first, and that computation does not stop. The step that fails is termination in the proof of @prop:dept-nbe: the calls of closures form an infinite reduction from the term, which is possible since the term is not strongly normalizing.
:::

::: solution exr:dept-bidir-annotate
Write $t^\dagger$ for $t$ with the domains removed and with annotations added. Each applied λ or projected pair $u$ of type $T$ becomes $(u' : T')$, where $u'$ is $u$ with the same changes made inside it and $T'$ is the normal form of $T$. A type in normal form is never a λ or a pair, as these have Π-types and Σ-types and not sorts. So $T'$ is a sort, a Π-type, a Σ-type or a neutral term, and the proof of part 2 of @thm:dept-bidirectional shows that it infers its sort.

We prove by induction on $t$ that $\Gamma \vdash t : A$ gives $\Gamma \vdash t^\dagger \Leftarrow A'$ for each $A' \equiv A$. We also prove that if $t$ is not a λ or a pair, then $t^\dagger$ infers a type convertible with $A$. The cases of variables, λ, pairs, sorts, Π-types and Σ-types are those of the proof of part 2 of @thm:dept-bidirectional. For an application $f\,u$ where $f$ is not a λ, the induction hypothesis infers a type for $f^\dagger$, and the case goes as for a neutral term. If $f$ is a λ of type $T$, then $f^\dagger = (f' : T')$. Here $T'$ infers a sort, and the induction hypothesis checks $f' \Leftarrow T'$, since $T' \equiv T$. So the rule for annotations infers $T'$, which is a Π-type, and the rule of application applies as before. Projections of an annotated pair are the same with Σ-types. The change of mode then gives the claim for checking.
:::

::: solution exr:dept-fomega
The system $F\omega$ has kinds $K ::= * \mid K \to K$, types $A ::= X \mid A \to A \mid \forall X{:}K.\,A \mid \lambda X{:}K.\,A \mid A\,A$, and terms $x$, $\lambda x{:}A.\,t$, $t\,u$, $\Lambda X{:}K.\,t$ and $t\,A$. Define $|*| = *$ and $|K \to K'| = |K| \to |K'|$ on kinds; $|X| = X$, $|A \to B| = |A| \to |B|$, $|\forall X{:}K.\,A| = \Pi X{:}|K|.\,|A|$, $|\lambda X{:}K.\,A| = \lambda X{:}|K|.\,|A|$ and $|A\,B| = |A|\,|B|$ on types; and $|\Lambda X{:}K.\,t| = \lambda X{:}|K|.\,|t|$, $|t\,A| = |t|\,|A|$, with the same cases for variables, λ and application of terms. A context of $F\omega$ maps declaration by declaration.

By induction on derivations: $\vdash |K| : \square$, by the axiom and the rule $(\square, \square)$; $\Theta \vdash A : K$ gives $|\Theta| \vdash |A| : |K|$, with the rule $(\square, *)$ for $\forall$, the rule $(*, *)$ for $\to$, and $(\square, \square)$ for $\lambda X{:}K$; and $\Theta; \Gamma \vdash t : A$ gives $|\Theta|, |\Gamma| \vdash |t| : |A|$. The map commutes with substitution, $|A[X := B]| = |A|[X := |B|]$, so a β-step of types maps to a β-step. The rule of $F\omega$ that changes a type to a β-equal type thus maps to the conversion rule, and the case $t\,B$ gives $|t|\,|B| : |A|[X := |B|] = |A[X := B]|$ by the application rule.
:::

::: solution exr:dept-coquand1988
1. Let $t$ be closed and normal with $\vdash t : \bot$. It is not a variable or a neutral term, since it is closed. It is not a sort or a product, since their types are sorts, and $\bot$ is a normal form other than a sort. So $t = \lambda C{:}D.\,u$. Generation and Π-injectivity give $D \equiv *$ and $C : * \vdash u : C$, and $D = *$ as both are normal. Now $u$ is normal. It is not a λ, as $C$ is not convertible with a product. It is not a sort or a product, as $C$ is not a sort. So $u$ is neutral with head $C$, the only variable. As $C : *$ is not a product, $u = C$, and then $C : * \vdash C : C$ needs $* \equiv C$, which fails. If $\vdash t : \bot$ for any $t$, then $t$ has a normal form by @thm:dept-coc-sn, and the normal form has the type $\bot$ by @thm:dept-subject-reduction. So no closed term has the type $\bot$, and $\lambda C$ is consistent.
2. As in part 1, a closed normal $t$ of the type $\Pi X{:}*.\,X \to X$ is $\lambda X{:}*.\,u$ with $X : * \vdash u : X \to X$. A neutral $u$ would have the head $X$, of the type $*$, which is not convertible with $X \to X$. So $u = \lambda x{:}X.\,v$ with $X : *, x : X \vdash v : X$. The term $v$ is not a λ, a sort or a product, so it is neutral with head $X$ or $x$. Neither type is a product, so $v$ is $X$ or $x$, and only $x$ has the type $X$. The only closed normal term is $\lambda X{:}*.\,\lambda x{:}X.\,x$.
:::

::: solution exr:dept-barendregt1992
On kinds, $|K| = *$ for every kind $K$, so a variable $P : K$ becomes a type variable $P : *$. By induction on a type $B$, $|B[x := t]| = |B|$ for a term $t$, since the map deletes terms in types. On terms, $|t[x := u]| = |t|[x := |u|]$ by induction on $t$.

1. A β-step in a type contracts a redex of terms inside an argument of a family, which the map deletes, or a redex $(\lambda x{:}A.B)\,t \to B[x := t]$ of a family. In the second case both sides map to $|B|$ by the first fact. A step inside a part of a Π-type changes no part of $|A| \to |B|$, by induction. So a β-step leaves the image unchanged, and so does $\equiv$, which is generated by the steps.
2. By induction on the derivation, together with the claim that a type $A$ gives $|\Gamma| \vdash |A| : *$. For the abstraction rule with $\Gamma, x : A \vdash b : B$, the induction hypothesis gives $\lambda x{:}|A|.\,|b| : |A| \to |B|$. For the application rule with $f : \Pi x{:}A.B$ and $a : A$, it gives $|f|\,|a| : |B|$, and $|B[x := a]| = |B|$. The start rule and weakening keep the term variables with their erased types. For the conversion rule, part 1 gives $|A| = |B|$.
3. The step $(\lambda x{:}A.\,t)\,u \to t[x := u]$ maps to $(\lambda x{:}|A|.\,|t|)\,|u| \to |t|[x := |u|] = |t[x := u]|$. In the context $\mathrm{Nat} : *, \mathrm{Vec} : \mathrm{Nat} \to *, \mathrm{zero} : \mathrm{Nat}$, the step $\lambda v{:}(\lambda n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n)\,\mathrm{zero}.\,v \to \lambda v{:}\mathrm{Vec}\,\mathrm{zero}.\,v$ maps to no step: both sides map to $\lambda v{:}\mathrm{Vec}.\,v$.
:::

::: solution exr:dept-lean-sigma
```lean
def p : (n : Nat) × Fin (n + 1) := ⟨3, 2⟩
example : p.fst = 3 := rfl
example : p.snd = 2 := rfl
```

The term `p.snd` has the type `Fin (p.fst + 1)`, by the rule $\Sigma\mathrm{E}_2$. So the second statement is an equality in that type, and the numeral `2` is elaborated as a term of `Fin (p.fst + 1)`. Both proofs are `rfl`, so the kernel decides each by conversion. It unfolds `p` by the δ-rule and contracts the projection of the pair. Then `p.fst` becomes `3`, and the type of `2` becomes `Fin (3 + 1)`, which computes to `Fin 4`.
:::
