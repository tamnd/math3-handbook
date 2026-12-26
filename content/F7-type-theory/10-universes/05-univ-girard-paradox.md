---
title: "Girard's paradox"
---

This section keeps the promise of F4: a type theory with a type of all types is inconsistent (@prop:typ-no-type-in-type). We give the short term of Hurkens, check it by hand and by program, and show that it never reaches a normal form.

## The systems

The pure type system λ* has one sort $*$, the axiom $* : *$ and the rule $(*, *)$ (@def:dept-pts). It is Martin-Löf's theory of 1971 without its other types. **Girard's paradox** is the fact that λ* is inconsistent, or the term that proves it. Hurkens worked in a weaker system, λU⁻, with the sorts $*$, $\square$ and $\triangle$, the axioms $* : \square$ and $\square : \triangle$, and the rules $(*, *)$, $(\square, *)$, $(\square, \square)$ and $(\triangle, \square)$ [@hurkens1995]. No sort in λU⁻ is a term of itself. The rule $(\triangle, \square)$ is what the calculus of constructions lacks: it forms a kind that quantifies over all kinds.

Write $\bot = \Pi q{:}*.\,q$ and $\neg A = A \to \bot$, and for a kind $X$ write $\mathcal{P}X$ for $X \to *$, the predicates on $X$. Hurkens's term is built from the definitions
$$ U = \Pi X{:}\square.\,((\mathcal{P}\mathcal{P}X \to X) \to \mathcal{P}\mathcal{P}X), \qquad \sigma = \lambda s{:}U.\,s\,U\,\tau, $$
$$ \tau = \lambda t{:}\mathcal{P}\mathcal{P}U.\,\lambda X{:}\square.\,\lambda f{:}\mathcal{P}\mathcal{P}X \to X.\,\lambda p{:}\mathcal{P}X.\,t\,(\lambda x{:}U.\,p\,(f\,(x\,X\,f))), $$
$$ \Delta = \lambda y{:}U.\,\neg\,\Pi p{:}\mathcal{P}U.\,(\sigma\,y\,p \to p\,(\tau\,(\sigma\,y))), \qquad \Omega = \tau\,(\lambda p{:}\mathcal{P}U.\,\Pi x{:}U.\,(\sigma\,x\,p \to p\,x)). $$ {#eq:univ-hurkens-defs}
Here $U : \square$ by the rule $(\triangle, \square)$, while $\tau : \mathcal{P}\mathcal{P}U \to U$, $\sigma : U \to \mathcal{P}\mathcal{P}U$, $\Delta : \mathcal{P}U$ and $\Omega : U$. In λ* the same terms type with $*$ in place of $\square$.

## Reading the terms

Read an element of $U$ as a point, a predicate $p : \mathcal{P}U$ as a class of points, and $\sigma\,x$ as a class of classes. Say that $y$ is a predecessor of $x$ when $y$ lies in every class of $\sigma\,x$, and that a class $p$ is inductive when $\sigma\,x\,p$ implies $p\,x$ for every $x$. The point $\Omega$ is $\tau$ of the class of inductive classes, and $\Delta$ holds the points $y$ of which $\tau\,(\sigma\,y)$ is not a predecessor.

The map $\sigma$ is almost a retraction of $U$ onto $\mathcal{P}\mathcal{P}U$, with $\tau$ as its section. One β-step gives $\sigma\,(\tau\,t) \to \tau\,t\,U\,\tau$, and three more give $\lambda p{:}\mathcal{P}U.\,t\,(\lambda x{:}U.\,p\,(\tau\,(x\,U\,\tau)))$, and $x\,U\,\tau$ is the reduct of $\sigma\,x$. So for $t : \mathcal{P}\mathcal{P}U$ and $p : \mathcal{P}U$,
$$ \sigma\,(\tau\,t)\,p =_\beta t\,(\lambda y{:}U.\,p\,(\tau\,(\sigma\,y))). $$ {#eq:univ-sigma-tau}

So a class lies in $\sigma\,(\tau\,t)$ when its preimage under $\tau \circ \sigma$ lies in $t$. In sets no $U$ carries such maps. In λU⁻ the type $\mathcal{P}\mathcal{P}U$ is a type of predicates, not a set of subsets, and the maps exist.

## The paradox

::: theorem thm:univ-hurkens (Hurkens) {lean="none: this library has only a form of the argument in Lean itself, not the statement on the system λU⁻"}
In λU⁻, with the definitions of @eq:univ-hurkens-defs, the terms
$$ \ell_1 = \lambda p{:}\mathcal{P}U.\,\lambda h_1{:}\Pi x{:}U.\,(\sigma\,x\,p \to p\,x).\,h_1\,\Omega\,(\lambda x{:}U.\,h_1\,(\tau\,(\sigma\,x))) $$
$$ \ell_2 = \lambda h_0.\,h_0\,\Delta\,(\lambda x{:}U.\,\lambda h_2{:}\sigma\,x\,\Delta.\,\lambda h_3.\,h_3\,\Delta\,h_2\,(\lambda p{:}\mathcal{P}U.\,h_3\,p')) \, (\lambda p{:}\mathcal{P}U.\,h_0\,p'), $$
with $p' = \lambda y{:}U.\,p\,(\tau\,(\sigma\,y))$ and the domains of $h_0$ and $h_3$ given in the proof, have the types
$$ \ell_1 : \Pi p{:}\mathcal{P}U.\,(\Pi x{:}U.\,\sigma\,x\,p \to p\,x) \to p\,\Omega, \qquad \ell_2 : \neg\,\Pi p{:}\mathcal{P}U.\,(\Pi x{:}U.\,\sigma\,x\,p \to p\,x) \to p\,\Omega. $$
So $\ell_2\,\ell_1 : \bot$ is a closed term of λU⁻.
:::

::: proof
The first type says that $\Omega$ lies in each inductive class. Let $p$ be a class and $h_1$ a proof that it is inductive. Then $h_1\,\Omega$ needs a proof of $\sigma\,\Omega\,p$. By @eq:univ-sigma-tau, $\sigma\,\Omega\,p$ is β-equal to $\Pi x{:}U.\,\sigma\,x\,p' \to p'\,x$, which says that $p'$ is inductive. So we take $x : U$ and a proof $h$ of $\sigma\,x\,p'$, and we must prove $p'\,x$, that is $p\,(\tau\,(\sigma\,x))$. The term $h_1\,(\tau\,(\sigma\,x))$ proves it from a proof of $\sigma\,(\tau\,(\sigma\,x))\,p$, which is β-equal to $\sigma\,x\,p'$ by @eq:univ-sigma-tau with $t = \sigma\,x$. So $h_1\,(\tau\,(\sigma\,x))$ itself has the type $\sigma\,x\,p' \to p'\,x$, by conversion, and $\ell_1$ is typed.

For $\ell_2$, let $h_0$ be a proof that $\Omega$ lies in each inductive class. First, $\Delta$ is inductive. Let $x : U$ and $h_2 : \sigma\,x\,\Delta$, and let $h_3 : \Pi p{:}\mathcal{P}U.\,\sigma\,x\,p \to p\,(\tau\,(\sigma\,x))$; we derive $\bot$, which proves $\Delta\,x$. The term $h_3\,\Delta\,h_2$ proves $\Delta\,(\tau\,(\sigma\,x))$, a negation, so it needs a proof that $\sigma\,(\tau\,(\sigma\,x))\,p$ implies $p\,(\tau\,(\sigma\,(\tau\,(\sigma\,x))))$ for every $p$. By @eq:univ-sigma-tau the hypothesis is $\sigma\,x\,p'$, and $h_3\,p'$ sends it to $p'\,(\tau\,(\sigma\,x))$, which is the conclusion. So $h_0\,\Delta\,(\dots)$ proves $\Delta\,\Omega$, that is $\neg\,\Pi p.\,\sigma\,\Omega\,p \to p\,(\tau\,(\sigma\,\Omega))$. Last, for each $p$ a proof of $\sigma\,\Omega\,p$ says that $p'$ is inductive, by @eq:univ-sigma-tau, and $h_0\,p'$ turns it into $p'\,\Omega = p\,(\tau\,(\sigma\,\Omega))$. This is the argument that $\Delta\,\Omega$ refutes, and $\ell_2$ is typed. Each step uses only the rules of λU⁻ and conversion by β.
:::

In the reading above, $\Omega$ is well founded, since it lies in each inductive class, and the proof of $\ell_2$ shows that $\tau\,(\sigma\,\Omega)$ is a predecessor of $\Omega$, while $\Delta\,\Omega$ says that it is not. It is the order of all well-founded orders, which is well founded and smaller than itself, as in the paradox of Burali-Forti (@thm:wo-burali-forti). @fig:univ-hurkens draws the chain of terms.

::: figure fig:univ-hurkens {fig=f7-univ-hurkens width=1.0}
The steps of Hurkens's paradox as a chain of terms. From the left: the universe $U$ and the maps $\tau$ and $\sigma$, the equation $\sigma\,(\tau\,t)\,p = t\,(\lambda y.\,p\,(\tau\,(\sigma\,y)))$, then the point $\Omega$ and the class $\Delta$. Two boxes below give $\ell_1$, "$\Omega$ lies in every inductive class", and $\ell_2$, "this is false"; both use the equation, drawn as dashed arrows. The chain ends in $\ell_2\,\ell_1 : \bot$.
:::

::: theorem thm:univ-girard (Girard) {lean="none: the closed term of the paradox in a pure type system and the proof of its type are long"}
Let a pure type system have a sort $s$ with the axiom $s : s$ and the rule $(s, s)$. Then the type $\Pi q{:}s.\,q$ has a closed term, so in every context each type $A : s$ has a term. In λ* this term has no normal form.
:::

::: proof
Send each of $*$, $\square$ and $\triangle$ to $s$. This map sends the axioms and rules of λU⁻ to the axiom $s : s$ and the rule $(s, s)$. A derivation in λU⁻ becomes a derivation in the new system, step for step, since each rule of @def:dept-pts goes to the same rule. So the image of $\ell_2\,\ell_1$ has the type $\Pi q{:}s.\,q$, and applied to $A$ it gives a term of $A$.

Suppose that the term had a normal form $n$ in λ*. By subject reduction (@thm:dept-subject-reduction), $\vdash n : \Pi q{:}*.\,q$. A normal application has a variable, a sort or a Π-type at its head. In a typed term the head is not a sort or a Π-type, since its type is a sort, which is not β-equal to a Π-type by the theorem of Church and Rosser. So a closed typed normal term is a sort, a Π-type or an abstraction. A sort and a Π-type have a sort as their type, and $\Pi q{:}*.\,q$ is a normal term that is not a sort. By the theorem of Church and Rosser (@thm:ulc-church-rosser) distinct normal terms are not β-equal, so $n = \lambda q{:}B.\,m$. Generation and Π-injectivity (@lem:dept-pts-basic) give $q : * \vdash m : q$ with $m$ normal. Again $m$ is not a sort, a Π-type or an abstraction, whose types are sorts or Π-types. So $m$ is a variable with arguments, by the remark above, and the only variable is $q$, whose type $*$ is not a Π-type. So $m = q$, and its type $*$ is not β-equal to $q$. This is a contradiction.
:::

## Running the paradox

The checker of Chapter 7, `examples/F7/dept`, takes the sorts, axioms and rules of a system as data (@alg:dept-pts). With one sort `*` and the axiom `* : *` it is λ*, and with three sorts it is λU⁻. `univ` writes out the definitions of @eq:univ-hurkens-defs, types the result, and reduces it in normal order with a limit on the steps.

::: algorithm alg:univ-hurkens (Hurkens's term with Type : Type) {lean="none: the algorithm runs the reduction of the term of Hurkens, which is not written as a term in Lean"}
Input: a limit $N$ on the steps and a step $K$ for the trace. Output: the types of the term, the size of the term every $K$ steps, and how the run ended.

1. Expand the definitions into one closed term $P$.
2. Infer the type of $P$ with @alg:dept-pts in λ* and in λU⁻, and try it in the calculus of constructions.
3. Contract the leftmost outermost β-redex of $P$, at most $N$ times. Every $K$ steps, print the number of nodes of $P$.
4. Stop at a normal form, or after $N$ steps.
:::

Steps 3 and 4 are the loop of `Hurkens`, where `Step` contracts one redex:

```go file=examples/F7/univ/hurkens.go region=univ-hurkens
for n := 1; n <= limit; n++ {
    u, ok := Step(t)
    if !ok {
        return append(out, fmt.Sprintf("normal form after %d steps", n-1))
    }
    t = u
    if n%report == 0 {
        out = append(out, fmt.Sprintf("step %d: size %d", n, Size(t)))
    }
}
return append(out, fmt.Sprintf("no normal form within %d steps", limit))
```

`univ -hurkens 20000 -every 1000` begins

```text
λ*: paradox : Π(q : *). q (size 2553)
λU⁻: paradox : Π(q : Type0). q
λC: Π(X : *). (((X → *) → *) → X) → (X → *) → * does not fit *
step 1000: size 19175
step 2000: size 26083
```

and ends with `step 20000: size 79239` and `no normal form within 20000 steps`. In λU⁻ the program writes `Type0`, `Type1` and `Type2` for $*$, $\square$ and $\triangle$. The calculus of constructions rejects the term where $\sigma$ applies $s : U$ to $U$ itself: there $X$ ranges over the types of $*$, and $U$ is a kind. @fig:univ-loop plots the run. By @thm:univ-girard no limit is enough.

::: figure fig:univ-loop {fig=f7-univ-loop width=1.0}
The run of the checker with `* : *` on Hurkens's term. The axes give the β-steps and the number of nodes of the term, every 1000 steps. The size starts at 2553 and reaches 79239 at the limit, with small drops on the way. A box at the lower right records that the term types in λ* and in λU⁻, and fails in the calculus of constructions.
:::

## A form inside Lean

Lean has no type of all types, but a universe à la Tarski (@sec:univ-hierarchy) can play its part. Suppose that a type `V : Type` holds a code of each type of `Type`, with a decoding `El` and maps `enc` and `dec` that undo each other on one side. Then the proof of @thm:univ-hurkens goes through with `El (code A)` in place of `A`, and it proves the proposition

```lean
def HurkensStatement : Prop :=
  ∀ (V : Type) (El : V → Type) (code : Type → V)
    (enc : ∀ A, A → El (code A)) (dec : ∀ A, El (code A) → A),
    (∀ A a, dec A (enc A a) = a) → False
```

The Lean proof takes `UT := ∀ X : V, (P (P (El X)) → El X) → P (P (El X))` with `P X := X → Prop`, and it sets `U := El (code UT)`. The equation @eq:univ-sigma-tau is then a rewrite with `h`, and the rest follows the proof above. Lean 4.36.0 accepts it, and `#print axioms` reports that it depends on no axioms. So no type of `Type` can hold codes of all the types of `Type`.

::: check chk:univ-girard-paradox
1. In λ*, what is the type of $\Pi q{:}*.\,q$? Why does a closed term of this type give a term of each type $A : *$?
2. Which rule of λU⁻ does the calculus of constructions lack, and which type of Hurkens's term needs it?
:::
