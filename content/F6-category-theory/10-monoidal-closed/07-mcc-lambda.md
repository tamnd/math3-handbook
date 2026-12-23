---
title: Cartesian closed categories and the lambda calculus
---

A program that adds two numbers is a term $x + y$ with two free variables. The simply typed $\lambda$-calculus writes such terms, and it forms functions from them by $\lambda$-abstraction. This section reads each term with free variables as a morphism of a cartesian closed category, and each abstraction as a transpose.

## Types and terms

Fix a set of base types $o, o', \dots$. The types are built from them by three rules: $1$ is a type, and for types $A$ and $B$ the product $A \times B$ and the function type $A \to B$ are types. A context $\Gamma = x_1 : A_1, \dots, x_n : A_n$ lists different variables with their types. The terms and their types come from these rules, where $\Gamma \vdash t : B$ reads "$t$ has the type $B$ in the context $\Gamma$".

1. Each $x_i$ has the type $A_i$, and the empty pair $\langle\rangle$ has the type $1$.
2. If $s : A$ and $t : B$, then $\langle s, t \rangle : A \times B$. If $t : A \times B$, then $\operatorname{fst} t : A$ and $\operatorname{snd} t : B$.
3. If $s : A \to B$ and $t : A$, then the application $s \, t$ has the type $B$.
4. If $\Gamma, x : A \vdash t : B$, then $\Gamma \vdash \lambda x. t : A \to B$.

The calculus has equations as well as terms. The $\beta$ rule $(\lambda x. t) \, s = t[s / x]$ substitutes $s$ for $x$, and the $\eta$ rule $\lambda x. g \, x = g$ holds when $x$ is not free in $g$. Pairs have the rules $\operatorname{fst} \langle s, t \rangle = s$, $\operatorname{snd} \langle s, t \rangle = t$ and $\langle \operatorname{fst} p, \operatorname{snd} p \rangle = p$, and each term of type $1$ equals $\langle\rangle$.

## Terms as morphisms

Let $\mathcal{C}$ be a cartesian closed category, with an object $[o]$ for each base type. Put $[1] = 1$, $[A \times B] = [A] \times [B]$ and $[A \to B] = [B]^{[A]}$. A context gives the product $[\Gamma] = [A_1] \times \dots \times [A_n]$, which is $1$ for the empty context. By induction on the rules, a term $\Gamma \vdash t : B$ gives a morphism $[t] \colon [\Gamma] \to [B]$:
$$ [x_i] = \pi_i , \qquad [\langle s, t \rangle] = \langle [s], [t] \rangle , \qquad [\operatorname{fst} t] = \pi_1 \circ [t] , \qquad [s \, t] = \operatorname{ev} \circ \langle [s], [t] \rangle , \qquad [\lambda x. t] = \widehat{[t]} . $$ {#eq:mcc-interpretation}
Here $\langle\rangle$ goes to the morphism $[\Gamma] \to 1$, and $\operatorname{snd}$ is like $\operatorname{fst}$. In the last formula $[t]$ is a morphism $[\Gamma] \times [A] \to [B]$, and its transpose (@eq:mcc-transpose) is a morphism $[\Gamma] \to [B]^{[A]}$.

In $\mathsf{Set}$ the morphism $[t]$ is the map that computes the value of $t$ from the values of its free variables. @fig:mcc-lambda shows the term $\lambda x. f(x, y)$ in the context $y : B$.

::: figure fig:mcc-lambda {fig=f6-mcc-lambda width=0.95}
The term $\lambda x. f(x, y)$ as a morphism of a cartesian closed category, and its values in $\mathsf{Set}$. (a) In the context $y : B, x : A$, the term $f(x, y)$ is a morphism $[f(x, y)] \colon B \times A \to C$. The term $\lambda x. f(x, y)$ in the context $y : B$ is its transpose $B \to C^A$, the dashed arrow. (b) For $A = \{0, 1\}$, $B = \{0, 1, 2\}$, $C = \{0, 1\}$ and $f(x, y) = x + y \bmod 2$, the table lists the map $\lambda x. f(x, y) \colon A \to C$ for each $y$, as the pair of its values at $0$ and $1$. The program checks the $\beta$ rule for all $a$ and $y$, and the $\eta$ rule for all $64$ maps $g \colon B \to C^A$.
:::

The equations of the calculus hold in each cartesian closed category. The proof uses the substitution rule $[t[s / x]] = [t] \circ \langle 1_{[\Gamma]}, [s] \rangle$, which follows by induction on $t$.

::: proposition prop:mcc-beta-eta (The $\beta$ and $\eta$ rules hold) {lean="none: Mathlib has no simply typed lambda calculus, no substitution of terms and no interpretation of terms in a cartesian closed category"}
Let $\Gamma, x : A \vdash t : B$, $\Gamma \vdash s : A$ and $\Gamma \vdash g : A \to B$. Then $[(\lambda x. t) \, s] = [t[s / x]]$, and $[\lambda x. g \, x] = [g]$.
:::

::: proof
By @eq:mcc-interpretation and @eq:mcc-transpose,
$$ [(\lambda x. t) \, s] = \operatorname{ev} \circ \langle \widehat{[t]}, [s] \rangle = \operatorname{ev} \circ (\widehat{[t]} \times 1_{[A]}) \circ \langle 1_{[\Gamma]}, [s] \rangle = [t] \circ \langle 1_{[\Gamma]}, [s] \rangle , $$
and this is $[t[s / x]]$. In the context $\Gamma, x : A$ the term $g$ is $[g] \circ \pi_1$, so $[g \, x] = \operatorname{ev} \circ \langle [g] \circ \pi_1, \pi_2 \rangle = \operatorname{ev} \circ ([g] \times 1_{[A]})$. Its transpose is $[g]$, by the uniqueness in @eq:mcc-transpose.
:::

The rules for pairs and for $1$ hold by the definition of the product and of the terminal object. So terms that the rules make equal give equal morphisms.

## Proofs, programs and morphisms

Read a type as a proposition: $A \times B$ as "$A$ and $B$", $A \to B$ as "$A$ implies $B$", and $1$ as "true". Then the rules for terms become the rules of natural deduction for these connectives, and a term of type $B$ in the context $\Gamma$ is a proof of $B$ from the assumptions $\Gamma$. This match of proofs and programs is due to Curry and Howard. Lambek added the third side: proofs and programs are morphisms of cartesian closed categories.

Lambek's result has two directions [@lambek1986]. The types and the terms, up to the equations above, form the free cartesian closed category on the base types, and the functor that it gives to $\mathcal{C}$ is the interpretation $t \mapsto [t]$. Conversely, each cartesian closed category has an internal language, whose types are its objects and whose terms are its morphisms. So an equation of terms holds in all cartesian closed categories exactly when the rules prove it.

A Heyting algebra is a cartesian closed category with at most one morphism between two objects. There $[A \to B] = [A] \Rightarrow [B]$, and a term only says that $[\Gamma] \le [B]$: the proof is forgotten and only provability is kept.

## Type theory and Lean {#sec:mcc-link-f7 link=F7,F4}

This section links the chapter to F7 and F4, and the rest of the book does not depend on it.

F7 develops the [[simply-typed-lambda-calculus|simply typed $\lambda$-calculus]] with the simple types of @def:stlc-type, the contexts of @def:stlc-context and the typing judgements of @def:stlc-typing. Its rules are the rules of this section for the function types. F7 then adds pairs and states the [[curry-howard-correspondence|Curry-Howard correspondence]] (@thm:cuho-curry-howard), with the proof terms of @def:cuho-proof-term. The interpretation @eq:mcc-interpretation sends these proof terms to the morphisms of each cartesian closed category, and @prop:mcc-beta-eta says that equal terms give equal morphisms.

Lean is a typed $\lambda$-calculus with many more type formers. F4 introduces its [[function-type|function types]] (@def:typ-function-type) and writes a function of two arguments in two ways (@ex:typ-two-ways): as a function on pairs and as a function that returns a function. Mathlib has the bijection of @thm:mcc-set-ccc for types as `Equiv.curry`.

```lean
example (A B C : Type) : (A × B → C) ≃ (A → B → C) := Equiv.curry A B C

example (A B C : Type) : (A × B → C) ≃ (A → B → C) :=
  ⟨fun f a b => f (a, b), fun g p => g p.1 p.2, fun _ => rfl, fun _ => rfl⟩
```

The second proof writes the two maps of @alg:mcc-curry. The $\beta$ and $\eta$ rules hold in Lean by definition, so `rfl` proves that they are inverse.

::: check chk:mcc-lambda
1. In the context $y : B$, find the morphism $[\lambda x. \langle x, y \rangle] \colon [B] \to ([A] \times [B])^{[A]}$ as the transpose of a morphism $[B] \times [A] \to [A] \times [B]$, and describe it in $\mathsf{Set}$.
2. In the context $x : A, y : B$, compute $[\operatorname{fst} \langle x, y \rangle]$ and check that it equals $[x]$.
3. In the Heyting algebra $\{0, 1\}$, compute $[\lambda x. \lambda y. x]$ for the type $A \to (B \to A)$, for all four choices of $[A]$ and $[B]$.
:::
