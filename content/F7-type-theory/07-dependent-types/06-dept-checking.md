---
title: Type checking with dependent types
---

With dependent types a type can hold a term that computes, so a checker cannot compare types by syntax. It must decide what Lean calls definitional equality (@def:typ-definitional-equality).

::: definition def:dept-conversion (Conversion)
Fix a signature of constants and definitions $c := d$. Conversion $A \equiv B$ is the least congruence on terms that contains the β-rule, the rules $\mathrm{fst}\,(a, b) \to a$ and $\mathrm{snd}\,(a, b) \to b$, the erasure $(t : A) \to t$ of an annotation (defined below), and the δ-rule $c \to d$ for each definition. Write $\twoheadrightarrow$ for the reflexive and transitive closure of these steps. The **conversion rule** is
$$ \dfrac{\Gamma \vdash t : A \quad \Gamma \vdash B : s \quad A \equiv B}{\Gamma \vdash t : B}\ \mathrm{conversion} $$
:::

::: lean def:dept-conversion
:::

With no Σ-types and no definitions, $\equiv$ is β-equality, and this is the conversion rule of @def:dept-pts. @fig:dept-conversion shows a judgement that needs it.

::: figure fig:dept-conversion {fig=f7-dept-conversion width=1.0}
A judgement that needs the conversion rule. The expected type is normalized by a β-step, the type of the term is inferred, and the two normal forms are equal up to the names of bound variables.
:::

A pure type system is functional if $s : s'$ and $s : s''$ give $s' = s''$, and rules $(s_1, s_2, s_3)$ and $(s_1, s_2, s_3')$ give $s_3 = s_3'$. The conclusion of the conversion rule has the same term as its premise, so a checker must know where to use it, and it must decide $A \equiv B$. The theorem below solves the second problem, and bidirectional checking the first.

::: theorem thm:dept-decidable (Deciding conversion) {lean="none: the proof needs the confluence of beta reduction on all terms and the normalization of typed terms, which are long"}
1. The steps of @def:dept-conversion are confluent, and $A \equiv B$ holds exactly when $A$ and $B$ reduce to a common term.
2. If $A$ and $B$ are strongly normalizing, then $A \equiv B$ holds exactly when their normal forms are equal up to the names of bound variables. So conversion is decidable on strongly normalizing terms.
3. In a functional pure type system whose typed terms are strongly normalizing, such as each corner of the λ-cube, the judgement $\Gamma \vdash t : A$ is decidable.
:::

::: proof
For part 1, no two left sides of the steps overlap, and no left side uses a variable twice. So the method of parallel reduction of Chapter 1 carries over (@lem:ulc-parallel, @thm:ulc-church-rosser): parallel reduction contracts any set of β-redexes, projections of pairs and constants at once, and its complete development has the triangle property. So $\twoheadrightarrow$ is confluent. If $A \equiv B$ by a chain of steps forward or back, induction on its length with confluence gives a common reduct. The converse is immediate.

For part 2, the normal forms $A'$ and $B'$ exist, and they are unique by confluence (@prop:ulc-unique-normal-form). If $A \equiv B$, part 1 gives a common reduct $C$, and the normal form of $C$ is a normal form of $A$ and of $B$, so $A' = B'$ up to bound names. The converse holds since $A \equiv A' = B' \equiv B$. Any strategy reaches the normal forms, so the test terminates.

For part 3, run @alg:dept-pts with $\equiv$ in place of β-equality. Each step is a case of generation (@lem:dept-pts-basic), so the algorithm returns a type of $t$ when $t$ has one. It normalizes only types of typed terms, which are typed, so it terminates by part 2. In a functional system each term has one type up to $\equiv$ [@barendregt1992], so $\Gamma \vdash t : A$ holds exactly when $A$ is a sort or a typed term and the type found is convertible with $A$. The corners of the λ-cube are functional and strongly normalizing by @thm:dept-coc-sn.
:::

The checker of this chapter is $\lambda C$, with sorts $\mathrm{Type} : \mathrm{Kind}$, and Σ-types on $\mathrm{Type}$. The proof of part 3 of @thm:dept-decidable carries over to it only if its typed terms are strongly normalizing, and we do not prove that here.

::: remark rem:dept-sn-hypothesis (Hypothesis of strong normalization)
In this section we take as a hypothesis that every typed term of $\lambda C$ with Σ-types on $\mathrm{Type}$ is strongly normalizing. Without the Σ-types this is @thm:dept-coc-sn [@coquand1988]. Luo proves strong normalization for the extended calculus of constructions, which adds Σ-types to $\lambda C$ on a tower of predicative universes above the impredicative sort [@luo1994]. Our Σ-types live on the impredicative sort $\mathrm{Type}$ itself, a case that his theorem does not cover. So the decidability of type checking and the termination of the checker below rest on this hypothesis.
:::

## Checking and inference

Part 3 of @thm:dept-decidable needs the domain of each λ. **Bidirectional type checking** has two judgements: in inference, $\Gamma \vdash t \Rightarrow A$, the type comes out of the term, and in checking, $\Gamma \vdash t \Leftarrow A$, the type is given. A λ and a pair are checked, so they need no domain. The checkable terms $c$ and the inferable terms $e$ are
$$ c ::= \lambda x.\,c \mid (c, c) \mid e, \qquad e ::= x \mid e\,c \mid \mathrm{fst}\,e \mid \mathrm{snd}\,e \mid (c : e) \mid \mathrm{Type} \mid \Pi x{:}e.\,e \mid \Sigma x{:}e.\,e. $$
The term $(c : A)$ is an annotation. The rules are
$$ \begin{gathered} \dfrac{x : A \in \Gamma}{\Gamma \vdash x \Rightarrow A} \qquad \dfrac{\Gamma \vdash A \Rightarrow s \quad \Gamma \vdash c \Leftarrow A}{\Gamma \vdash (c : A) \Rightarrow A} \\[8pt] \dfrac{\Gamma \vdash e \Rightarrow \Pi x{:}A.B \quad \Gamma \vdash c \Leftarrow A}{\Gamma \vdash e\,c \Rightarrow B[x := c]} \qquad \dfrac{\Gamma \vdash e \Rightarrow \Sigma x{:}A.B}{\Gamma \vdash \mathrm{snd}\,e \Rightarrow B[x := \mathrm{fst}\,e]} \end{gathered} $$ {#eq:dept-infer}
for inference, with the rule for $\mathrm{fst}$ like the last and the rules for $\mathrm{Type}$ and Π as in @def:dept-pts and for Σ as in @def:dept-sigma, and
$$ \dfrac{\Gamma, x : A \vdash c \Leftarrow B}{\Gamma \vdash \lambda x.\,c \Leftarrow \Pi x{:}A.B} \qquad \dfrac{\Gamma \vdash c_1 \Leftarrow A \quad \Gamma \vdash c_2 \Leftarrow B[x := c_1]}{\Gamma \vdash (c_1, c_2) \Leftarrow \Sigma x{:}A.B} \qquad \dfrac{\Gamma \vdash e \Rightarrow A' \quad A' \equiv A}{\Gamma \vdash e \Leftarrow A} $$ {#eq:dept-check}
for checking. Types are kept in normal form, so the premise $e \Rightarrow \Pi x{:}A.B$ means that the type found for $e$ normalizes to a Π-type. @fig:dept-modes draws the rules.

::: figure fig:dept-modes {fig=f7-dept-modes width=1.0}
The bidirectional rules. The last rule changes the mode: it infers a type, compares it with the given one, and is the only use of the conversion rule.
:::

For $c$ checked against $A$, write $c^A$ for the term in which each λ gets the domain of the Π-type it is checked against, and each annotation $(c : A)$ becomes $c$.

::: theorem thm:dept-bidirectional (Bidirectional checking is sound and complete) {lean="none: this library has only soundness, not completeness"}
1. Soundness: if $\Gamma \vdash e \Rightarrow A$, then $\Gamma \vdash e^* : A$, and if $\Gamma \vdash c \Leftarrow A$ with $A$ a type, then $\Gamma \vdash c^A : A$. Here $e^*$ is $e$ with the domains filled in by the derivation, and in a type a checkable term $c$ stands for $c^A$.
2. Completeness: let $t$ be a term in normal form with $\Gamma \vdash t : A$, and let $t^\circ$ be $t$ with the domains of its λ removed. Then $\Gamma \vdash t^\circ \Leftarrow A'$ for each $A' \equiv A$.
:::

::: proof
Part 1 is by induction on the derivation. A variable uses start and weakening. For λ, the induction hypothesis gives $\Gamma, x : A \vdash c^B : B$, and abstraction gives $\Gamma \vdash \lambda x{:}A.\,c^B : \Pi x{:}A.B$. For an application, conversion turns the type of $e^*$ into $\Pi x{:}A.B$, and the application rule gives $\Gamma \vdash e^*\,c^A : B[x := c^A]$. An annotation is immediate. The change of mode is the conversion rule. For a pair, the induction hypotheses and $\Sigma\mathrm{I}$ give the type $\Sigma x{:}A.B$. A projection is like an application.

For part 2, a normal term is a λ, a pair, a sort, a Π-type, a Σ-type, or a neutral term. A neutral term is $h\,u_1 \cdots u_n$ with $h$ a variable and each $u_i$ an argument or a projection. By induction on $t$ we prove also that a neutral $t$ with $\Gamma \vdash t : A$ infers a type $A'' \equiv A$. For a variable, generation gives $x : B \in \Gamma$ with $B \equiv A$, and the rule for variables infers $B$. For a neutral $f\,u$, the induction hypothesis infers a type $C$ for $f$, and generation gives $C \equiv \Pi x{:}D.E$ with $\Gamma \vdash u : D$ and $A \equiv E[x := u]$. A common reduct of $C$ and $\Pi x{:}D.E$ (@thm:dept-decidable) is a Π-type, so $C$ normalizes to some $\Pi x{:}D'.E'$, and injectivity gives $D' \equiv D$ and $E' \equiv E$. The induction hypothesis checks $u^\circ \Leftarrow D'$, so the rule of application infers $E'[x := u]$, which is convertible with $A$. For $t = \lambda x{:}B.b$, generation gives $A' \equiv A \equiv \Pi x{:}B.E$ with $\Gamma, x : B \vdash b : E$, so as before the normal form of $A'$ is $\Pi x{:}B'.E'$ with $B' \equiv B$ and $E' \equiv E$. Conversion in the context gives $\Gamma, x : B' \vdash b : E$, the induction hypothesis gives $b^\circ \Leftarrow E'$ there, and the rule of λ applies. A neutral term infers a type $A''$ with $A'' \equiv A \equiv A'$, and the change of mode applies. Generation and injectivity hold for Σ-types with the same proofs, so a pair is like a λ, and a projection is like an application. Sorts, Π-types and Σ-types are like neutral terms.
:::

A term that is not normal needs annotations: in $(\lambda x.\,x)\,\mathrm{zero}$ the head λ can only be checked, but $(\lambda x.\,x : \mathrm{Nat} \to \mathrm{Nat})\,\mathrm{zero}$ infers $\mathrm{Nat}$.

::: algorithm alg:dept-check (Bidirectional checking for Π and Σ) {lean="none: the terms in Lean have no Sigma types, no pairs and no signature"}
Input: a signature, a context, and $c$ with a type $A$, or $e$. Output: success or the type of $e$, with a log of the modes, or the first rule that fails.

1. To check $c \Leftarrow A$: if $c$ is a λ and $A$ a Π-type, or $c$ a pair and $A$ a Σ-type, use the rule of @eq:dept-check. Otherwise infer $c \Rightarrow A'$ and test $A' \equiv A$.
2. To infer $e \Rightarrow {?}$: use the rule of @eq:dept-infer for the outer form of $e$, and fail if $e$ is a λ or a pair.
3. To test $A' \equiv A$: compute both normal forms with @alg:dept-nbe and compare them up to the names of bound variables.
:::

The check mode of `check.go` keeps types as values of @alg:dept-nbe; `conv` reads two values back and compares them with `Alpha`.

```go file=examples/F7/dept/check.go region=dept-check
// Check is the mode ⇐: it tests t against the type a. A λ goes under a Π
// and a pair goes into a Σ; any other term changes mode, and its inferred
// type must be convertible with a.
func (k *Checker) Check(t Term, a Value) error {
    k.Log = append(k.Log, fmt.Sprintf("%scheck %s ⇐ %s", strings.Repeat("  ", k.depth), Show(t), k.show(a)))
    k.depth++
    defer func() { k.depth-- }()
    switch t := t.(type) {
    case *Lam:
        pi, ok := a.(*VPi)
        if ok && t.A == nil {
            x, done := k.bind(t.X, pi.A)
            defer done()
            return k.Check(t.Body, pi.B(x))
        }
    case *Pair:
        if sg, ok := a.(*VSigma); ok {
            if err := k.Check(t.L, sg.A); err != nil {
                return err
            }
            return k.Check(t.R, sg.B(k.eval(t.L)))
        }
    }
    b, err := k.Infer(t)
    if err != nil {
        return err
    }
    return k.conv(b, a)
}

```

A pair whose second part has the wrong length fails at the change of mode:

```text
check (zero, nil) ⇐ Σ(n : Nat). Vec (succ n)
  check zero ⇐ Nat
    infer zero ⇒ Nat
    conv Nat ≡ Nat
  check nil ⇐ Vec (succ zero)
    infer nil ⇒ Vec zero
    conv Vec zero ≢ Vec (succ zero)
dept: Vec zero and Vec (succ zero) are not convertible
```

## Normalization by evaluation

**Normalization by evaluation** gives a term a meaning in the host language and reads it back as a normal term. A λ becomes a Go closure, so the host language does each β-step. A value is a closure, a pair, a sort, a Π-type or Σ-type, or a neutral value with a variable at its head.

::: algorithm alg:dept-nbe (Normalization by evaluation) {lean="none: the evaluation into closures needs a domain of values, which is not yet defined in Lean"}
Input: a term $t$ and a value for each free variable. Output: the normal form of $t$.

1. Evaluate. A variable gets its value, and a defined constant the value of its definition. A λ becomes a closure that evaluates the body with its argument added. For $f\,a$, call the closure of $f$ on the value of $a$, or build a neutral application if $f$ gives no closure. Projections are alike, and an annotation $(c : A)$ evaluates as $c$.
2. Read back. For a closure, call it on a fresh neutral variable $y$, read back the result $N$, and return $\lambda y.\,N$; Π-types and Σ-types are alike. Other values are read back part by part.
:::

The main cases of evaluation are

```go file=examples/F7/dept/nbe.go region=dept-eval
case *Lam:
    var a Value
    if t.A != nil {
        a = Eval(env, t.A)
    }
    return &VLam{t.X, a, func(v Value) Value { return Eval(env.Extend(t.X, v), t.Body) }}
case *App:
    return Apply(Eval(env, t.F), Eval(env, t.Arg))
```

where `Apply` calls the closure of a `VLam` and builds an `NApp` on any other value. The read back `Quote` keeps the set `used` of the names in use, and the cases for closures and applications are

```go file=examples/F7/dept/nbe.go region=dept-quote
under := func(x string, f func(Value) Value) (string, Term) {
    y := Fresh(used, x)
    used[y] = true
    defer delete(used, y)
    return y, Quote(used, f(&NVar{y}))
}
switch v := v.(type) {
case *VLam:
    var a Term
    if v.A != nil {
        a = Quote(used, v.A)
    }
    y, b := under(v.X, v.F)
    return &Lam{y, a, b}
case *NApp:
    return &App{Quote(used, v.F), Quote(used, v.Arg)}
```

and `Normalize` evaluates and then reads back. @fig:dept-nbe follows the first of these four terms; the third shows a renaming that avoids capture:

```text
(λf x. f (f x)) (λy. succ y)  ⇝  λx. succ (succ x)
λp. (snd p, fst p)  ⇝  λp. (snd p, fst p)
(λx y. x) y  ⇝  λy'. y
fst ((λz. z), w) a  ⇝  a
```

::: figure fig:dept-nbe {fig=f7-dept-nbe width=1.0}
Normalization by evaluation of $(\lambda f\,x.\,f\,(f\,x))\,(\lambda y.\,\mathrm{succ}\,y)$. Evaluation gives a closure. The read back calls it on a fresh variable $x$, which gives the neutral value $\mathrm{succ}\,(\mathrm{succ}\,x)$, and reads that back under $\lambda x$.
:::

::: proposition prop:dept-nbe (Normalization by evaluation is correct) {lean="none: the proof needs a model of normalization by evaluation, which is long"}
Let $t$ be a strongly normalizing term. Then @alg:dept-nbe on $t$, with each free variable sent to itself as a neutral value, terminates and returns the normal form of $t$ up to the names of bound variables.
:::

::: proof
Read each value $v$ as a term $\lceil v \rceil$. A closure that evaluates $b$ in $\rho$ extended by $x$ is $(\lambda x.\,b)[\rho]$, where $[\rho]$ puts the term of $\rho(y)$ for each free $y$, and other values are read part by part. First, if the evaluation of $u$ in $\rho$ gives $v$, then $u[\rho] \twoheadrightarrow \lceil v \rceil$. The proof is by induction on the evaluation, and its main case is $u = f\,a$ where $f$ gives a closure of $\lambda x.\,b$ in $\sigma$, $a$ gives $w$, and the call gives $v$. Then $u[\rho] \twoheadrightarrow ((\lambda x.\,b)[\sigma])\,\lceil w \rceil$, one β-step gives $b[\sigma, x := \lceil w \rceil]$, and the induction hypothesis gives $\twoheadrightarrow \lceil v \rceil$. For $u = (c : A)$ one erasure step gives $c[\rho]$. Second, the read back $N$ of $v$ has $\lceil v \rceil \twoheadrightarrow N$: for a closure this is the first claim under $\lambda y$, since $(\lambda x.\,b)[\rho] = \lambda y.\,b[\rho, x := y]$ up to bound names. And $N$ is normal, since a neutral value has a variable at its head. Thus $t \twoheadrightarrow N$ with $N$ normal, and $N$ is the normal form of $t$ by confluence. For termination, the calls of closures, the projections of pairs, the erased annotations and the unfolded constants of one run form a reduction sequence from $t$, which is finite. Between two of these steps the run does a bounded number of other steps.
:::

Strong normalization is needed: evaluation computes each argument first, so on $(\lambda x.\,y)\,\Omega$ it does not stop (@prop:ulc-omega). The checker normalizes only typed terms, which are strongly normalizing by @rem:dept-sn-hypothesis, so `conv` decides conversion by part 2 of @thm:dept-decidable.

::: check chk:dept-checking
1. Why is the conversion rule not syntax directed?
2. Which of $\lambda x.\,x$, $x\,y$ and $(\lambda x.\,x : A \to A)$ can be inferred?
3. What does the read back of the value of $\lambda x.\,x$ return, if the name $x$ is in use?
:::
