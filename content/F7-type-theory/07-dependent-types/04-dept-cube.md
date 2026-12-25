---
title: "The λ-cube"
---

In $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$ a type depends on a term. In $\forall X.X \to X$ a term takes a type as its argument. And $\lambda X.X \to X$ is a type operator, a function from types to types. These three directions of dependence are three ways to form a Π-type. To state them with one set of rules, types and terms share one syntax, and sorts classify types: $*$ is the sort of types, and $\square$ is the sort of $*$.

::: definition def:dept-pts (Pure type system)
A **pure type system** is given by a set $\mathcal{S}$ of sorts, a set $\mathcal{A}$ of axioms $s_1 : s_2$ with $s_1, s_2 \in \mathcal{S}$, and a set $\mathcal{R}$ of rules $(s_1, s_2, s_3)$ with $s_1, s_2, s_3 \in \mathcal{S}$. Its terms are
$$ t ::= x \mid s \mid \Pi x{:}t.t \mid \lambda x{:}t.t \mid t\,t $$
with the β-rule $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$ and the β-equality $=_\beta$ of @def:ulc-beta-eta. Its typing rules are
$$ \dfrac{}{\vdash s_1 : s_2}\ \mathrm{axiom}\ (s_1 : s_2 \in \mathcal{A}) \qquad \dfrac{\Gamma \vdash A : s}{\Gamma, x : A \vdash x : A}\ \mathrm{start} \qquad \dfrac{\Gamma \vdash t : C \quad \Gamma \vdash A : s}{\Gamma, x : A \vdash t : C}\ \mathrm{weakening} $$
$$ \begin{gathered} \dfrac{\Gamma \vdash A : s_1 \quad \Gamma, x : A \vdash B : s_2}{\Gamma \vdash \Pi x{:}A.B : s_3}\ \mathrm{product}\ ((s_1, s_2, s_3) \in \mathcal{R}) \\[8pt] \dfrac{\Gamma, x : A \vdash b : B \quad \Gamma \vdash \Pi x{:}A.B : s}{\Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \mathrm{abstraction} \end{gathered} $$
$$ \dfrac{\Gamma \vdash f : \Pi x{:}A.B \quad \Gamma \vdash a : A}{\Gamma \vdash f\,a : B[x := a]}\ \mathrm{application} \qquad \dfrac{\Gamma \vdash t : A \quad \Gamma \vdash B : s \quad A =_\beta B}{\Gamma \vdash t : B}\ \mathrm{conversion} $$
where $s, s_1, s_2, s_3 \in \mathcal{S}$, and in start and weakening the variable $x$ is not declared in $\Gamma$. A rule $(s_1, s_2)$ stands for $(s_1, s_2, s_2)$.
:::

::: lean def:dept-pts
:::

The conversion rule is the rule that @sec:dept-pi took for granted. The **λ-cube** is the family of the eight pure type systems with $\mathcal{S} = \{*, \square\}$, the axiom $* : \square$, the rule $(*, *)$, and any subset of $(\square, *)$, $(*, \square)$ and $(\square, \square)$. The rule $(*, *)$ forms the types $A \to B$ of the simply typed calculus, and $(\square, *)$ forms the types $\Pi X{:}*.A$ of System F. The rule $(*, \square)$ forms the kind $\mathrm{Nat} \to *$ of a family such as $\mathrm{Vec}$, and $(\square, \square)$ forms the kind $* \to *$ of the type operators. @fig:dept-cube draws the eight corners.

::: figure fig:dept-cube {fig=f7-dept-cube width=1.0}
The λ-cube, with $\lambda{\to}$ at the front bottom left. Each arrow adds one rule: up $(\square, *)$, right $(*, \square)$, back $(\square, \square)$. System F is $\lambda 2$, System F$\omega$ (System F with type operators) is $\lambda\omega$, the Π-types of @sec:dept-pi give $\lambda P$, and $\lambda C$ has all four rules.
:::

@fig:dept-pts gives three systems as data. Lean is not a pure type system, but its sorts and Π-types follow the pattern.

::: figure fig:dept-pts {fig=f7-dept-pts width=1.0}
Three pure type systems as tables of sorts $\mathcal{S}$, axioms $\mathcal{A}$ and rules $\mathcal{R}$. The simply typed calculus and $\lambda C$ differ only in their rules. In Lean the sorts form a tower over $\mathrm{Prop}$, and the rule $(s, \mathrm{Prop}, \mathrm{Prop})$ keeps each Π-type into a proposition in $\mathrm{Prop}$.
:::

::: lemma lem:dept-pts-basic (Properties of every pure type system) {lean="none: this library has only generation for a Π-type, not for the other forms of a term, and not Π-injectivity"}
In every pure type system the following hold.

1. Substitution: if $\Gamma, x : A, \Delta \vdash t : C$ and $\Gamma \vdash a : A$, then $\Gamma, \Delta[x := a] \vdash t[x := a] : C[x := a]$.
2. Generation: if $\Gamma \vdash t : C$, then the premises of the axiom, start, product, abstraction or application rule for the outer form of $t$ hold for some sorts and types. The type $C$ is β-equal to the type in the conclusion of that rule.
3. Types are typed: if $\Gamma \vdash t : C$, then $C$ is a sort or $\Gamma \vdash C : s$ for some sort $s$.
4. Π-injectivity: if $\Pi x{:}A.B =_\beta \Pi x{:}A'.B'$, then $A =_\beta A'$ and $B =_\beta B'$.
:::

::: proof
For part 1, induct on the derivation. Each rule maps to the same rule after the substitution, and the start rule for $x$ itself is replaced by the derivation of $\Gamma \vdash a : A$, weakened by $\Delta[x := a]$.

For part 2, a derivation of $\Gamma \vdash t : C$ ends with the rule for the outer form of $t$ and then steps of weakening and conversion. Weakening moves to the premises, and conversion keeps $C$ β-equal.

For part 3, induct on the derivation. In the case of application, with $C = B[x := a]$, the induction hypothesis gives $\Gamma \vdash \Pi x{:}A.B : s$, generation gives $\Gamma, x : A \vdash B : s_2$, and substitution gives $\Gamma \vdash B[x := a] : s_2$.

For part 4, the Church-Rosser theorem (@thm:ulc-church-rosser) holds with the same proof, as $\Pi$ is one more binder. A reduction of $\Pi x{:}A.B$ stays inside $A$ and $B$, so the common reduct is $\Pi x{:}A_2.B_2$ with $A \twoheadrightarrow_\beta A_2$, $A' \twoheadrightarrow_\beta A_2$, $B \twoheadrightarrow_\beta B_2$ and $B' \twoheadrightarrow_\beta B_2$.
:::

::: theorem thm:dept-subject-reduction (Subject reduction) {lean="none: the proof needs the injectivity of Pi types, which needs the confluence of beta reduction, and the proof is long"}
In every pure type system, if $\Gamma \vdash t : C$ and $t \to_\beta t'$, then $\Gamma \vdash t' : C$.
:::

::: proof
By induction on the derivation, we prove also that a step $\Gamma \to_\beta \Gamma'$ in the context gives $\Gamma' \vdash t : C$. When the redex lies inside a premise or inside $\Gamma$, the induction hypothesis and the same rule apply, and a conversion step brings back the type of the conclusion if it changed.

The remaining case is the application rule when $t = (\lambda x{:}A.b)\,a$ is the redex and $t' = b[x := a]$. The premises are $\lambda x{:}A.b : \Pi x{:}A'.B'$ and $a : A'$, with $C = B'[x := a]$. Generation gives $\Gamma, x : A \vdash b : B$ and $\Gamma \vdash \Pi x{:}A.B : s$ with $\Pi x{:}A.B =_\beta \Pi x{:}A'.B'$. By Π-injectivity, $A =_\beta A'$ and $B =_\beta B'$. Generation gives $\Gamma \vdash A : s_1$, so conversion gives $\Gamma \vdash a : A$, and substitution gives $\Gamma \vdash b[x := a] : B[x := a]$. Parts 3, 2 and 1 for $\Pi x{:}A'.B'$ give $\Gamma \vdash C : s_2$, and $B[x := a] =_\beta C$, so conversion gives $\Gamma \vdash b[x := a] : C$.
:::

::: theorem thm:dept-cube (The λ-cube) {lean="none: this library has only the types of the three terms in the systems with the rule, not the claim that the eight systems differ"}
1. If two systems of the cube have rule sets $\mathcal{R} \subseteq \mathcal{R}'$, then each judgement derivable with $\mathcal{R}$ is derivable with $\mathcal{R}'$. So each arrow of @fig:dept-cube is an inclusion.
2. In the context $A : *$, the term $\lambda B{:}*.\,\lambda x{:}B.x$ has a type exactly in the systems with $(\square, *)$, the term $\lambda x{:}A.A$ exactly in those with $(*, \square)$, and the term $\lambda B{:}*.\,B \to B$ exactly in those with $(\square, \square)$. So the eight systems type eight different sets of terms.
:::

::: proof
Part 1 holds since a derivation with $\mathcal{R}$ uses only rules of $\mathcal{R}'$. For part 2 we treat the first term; the other two are alike. With $(\square, *)$ the term has the type $\Pi B{:}*.\,B \to B$, since $(*, *)$ gives $B \to B : *$ in the context $A : *, B : *$.

Conversely, let $A : * \vdash \lambda B{:}*.\,\lambda x{:}B.x : C$. Generation gives a type $D$ of $\lambda x{:}B.x$ in $\Gamma = A : *, B : *$ with $A : * \vdash \Pi B{:}*.D : s$, and then $A : * \vdash * : s_1$, $\Gamma \vdash D : s_2$ and a rule $(s_1, s_2, s_3)$. Generation for $*$ gives $s_1 =_\beta \square$, so $s_1 = \square$, as distinct normal terms are not β-equal. Generation for the inner λ gives $D =_\beta B \to B$, and by Church-Rosser and subject reduction $\Gamma \vdash B \to B : s_2$. Both parts of $B \to B$ have the sort $*$, and the only rule of the cube that starts with $(*, *)$ is $(*, *, *)$, so $s_2 = *$. So the rule $(\square, *)$ is in the system.
:::

::: algorithm alg:dept-pts (Type inference for a pure type system)
Input: the sorts, axioms and rules of a system, a context, and a term $t$. Output: a type of $t$, or the first rule that fails.

1. If $t$ is a sort $s$, return $s'$ with $s : s' \in \mathcal{A}$, or fail with "no axiom".
2. If $t$ is a variable, return its type in the context.
3. If $t = \Pi x{:}A.B$, infer the sort $s_1$ of $A$ and, with $x : A$ added, the sort $s_2$ of $B$, each up to normalization. Return $s_3$ if $(s_1, s_2, s_3) \in \mathcal{R}$, or fail with "no rule".
4. If $t = \lambda x{:}A.b$, add $x : A$, infer the type $B$ of $b$, check with step 3 that $\Pi x{:}A.B$ has a sort, and return $\Pi x{:}A.B$.
5. If $t = f\,a$, normalize the type of $f$ to $\Pi x{:}A.B$, infer the type $A'$ of $a$, compare the normal forms of $A$ and $A'$, and return $B[x := a]$.
:::

::: lean alg:dept-pts
:::

The steps follow generation, and normalization uses the method of @sec:dept-checking. Step 3 in `pts.go` reads:

```go file=examples/F7/dept/pts.go region=dept-pts
case *Pi:
    s1, err := r.sortOf(env, t.A)
    if err != nil {
        return nil, err
    }
    env2, done := r.bind(env, t.X, Eval(env, t.A))
    defer done()
    s2, err := r.sortOf(env2, t.B)
    if err != nil {
        return nil, err
    }
    if s3, ok := r.spec.Rules[[2]string{s1, s2}]; ok {
        return &VSort{s3}, nil
    }
    return nil, fmt.Errorf("no rule (%s, %s)", s1, s2)
```

The command `dept -cube` runs the three test terms of @thm:dept-cube, and the plain identity $\lambda x{:}A.x$ for $(*, *)$, on the eight corners. Here `λω_` stands for $\lambda\underline{\omega}$:

```text
rule  (*,*) (□,*) (*,□) (□,□)
λ→    yes   no    no    no
λ2    yes   yes   no    no
λω_   yes   no    no    yes
λω    yes   yes   no    yes
λP    yes   no    yes   no
λP2   yes   yes   yes   no
λPω_  yes   no    yes   yes
λC    yes   yes   yes   yes
```

In $\lambda{\to}$ the polymorphic identity fails at step 3 with `no rule (□, *)`.

::: proposition prop:dept-system-f (System F is λ2) {lean="none: the translation needs one sequence of indices for the type variables and the term variables of System F, and the proof is long"}
Translate the types and terms of System F (@def:sysf-typing) by $\forall X.A \mapsto \Pi X{:}*.A$, $A \to B \mapsto \Pi y{:}A.B$ with $y$ new, $\Lambda X.M \mapsto \lambda X{:}*.M$ and $M\,[A] \mapsto M\,A$, and write $M'$ for the translation of $M$. If $\Gamma \vdash M : A$ in System F, then $\Theta \vdash M' : A'$ in $\lambda 2$ for each context $\Theta$ that lists $\Gamma'$ and a declaration $X : *$ for each type variable free in $\Gamma$, $M$ or $A$, each before its first use.
:::

::: proof
First, if the free type variables of $A$ are declared in $\Theta$, then $\Theta \vdash A' : *$, by induction on $A$: a variable by start and weakening, an arrow by $(*, *)$, and $\forall X.A$ by $(\square, *)$.

Now induct on the derivation, for all such $\Theta$. The rules var, ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ map to start with weakening, abstraction and application. For ${\forall}\mathrm{I}$, let $\Gamma \vdash M : A$ with $X \notin \operatorname{FTV}(\Gamma)$. Then $\Theta, X : *$ is a context of the required form, since no type of $\Gamma'$ uses $X$. The induction hypothesis gives $\Theta, X : * \vdash M' : A'$, and abstraction gives $\Theta \vdash \lambda X{:}*.M' : \Pi X{:}*.A'$. For ${\forall}\mathrm{E}$, the first claim gives $\Theta \vdash B' : *$, and the application rule gives $\Theta \vdash M'\,B' : A'[X := B']$, and $A'[X := B']$ is the translation of $A[X := B]$.
:::

The converse holds too [@barendregt1992].

::: check chk:dept-cube
1. Which rule does the type $\mathrm{Nat} \to *$ need, and which corners have it?
2. In which corners does $\lambda F{:}* \to *.\,F\,A$ have a type, in the context $A : *$?
3. Why does the axiom $* : \square$ not give $\square$ a type?
:::
