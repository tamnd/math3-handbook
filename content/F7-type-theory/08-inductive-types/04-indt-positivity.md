---
title: "Strict positivity"
---

The recipe of @def:indt-recursor gives a recursor for any declaration, but for some declarations the recursor breaks normalization, and in `Prop` it proves `False`. The fault is a constructor that takes a function out of the type being declared.

::: definition def:indt-positive (Strict positivity)
Let $T$ be the type being declared. A type $A$ is **strictly positive** in $T$ if $T$ does not occur in $A$, or if $A = (y_1 : B_1) \to \cdots \to (y_k : B_k) \to T\,\vec{p}\,\vec{\imath}$ with $k \ge 0$ and the parameters $\vec{p}$, where $T$ occurs in no $B_j$ and in no index $\vec{\imath}$. A declaration is strictly positive if each argument type of each constructor is strictly positive in $T$, and each constructor returns $T\,\vec{p}$ applied to indices in which $T$ does not occur.
:::

::: lean def:indt-positive
:::

Read an arrow as a change of sign: the place to its left is negative, and the place to its right is positive, so $T$ in $(T \to \mathrm{Bool}) \to \mathrm{Bool}$ is positive again. Strict positivity asks more: $T$ may occur only as the final result of an argument, never to the left of an arrow, and not inside the argument of another type, as in `List T`. Lean accepts such nested types by a translation that Chapter 9 describes.

## A type with a negative constructor

Take `inductive D | lam : (f : D → D) → D`, with `D` to the left of an arrow in `D → D`. The recipe still gives the case `(f : D → D) → ((a : D) → motive (f a)) → motive (D.lam f)` and the ι-rule $D.\mathrm{rec}\,F\,(\mathrm{lam}\,f) \to F\,f\,(\lambda a.\,D.\mathrm{rec}\,F\,(f\,a))$. A function `D → D` gives an element of `D`, and the recursor gives back the function, so `D` can hold the untyped λ-calculus of Chapter 1, and the term Ω comes back.

::: theorem thm:indt-negative (Negative constructors)
1. Add to the simply typed calculus the type $D$, the constructor $\mathrm{lam} : (D \to D) \to D$ and the recursor $D.\mathrm{rec}$ of @def:indt-recursor, with the motive $\lambda \_.\,D \to D$. Then there is a closed term of type $D$ with no normal form.
2. Add to Lean's logic a proposition `Bad` with a constructor `mk : (Bad → False) → Bad` and the case analysis `Bad.rec' : ((Bad → False) → C) → Bad → C` for each proposition `C`. Then `False` has a proof.
:::

::: proof
1. Let $F = \lambda f.\,\lambda h.\,f$, of the type $(D \to D) \to (D \to D \to D) \to D \to D$, which is the case of $\mathrm{lam}$ for the motive $\lambda \_.\,D \to D$. Let
$$ \omega = \lambda x.\,D.\mathrm{rec}\,F\,x\,x : D \to D, \qquad \delta = \mathrm{lam}\,\omega : D, \qquad \Omega = \omega\,\delta : D. $$
With $H = \lambda y.\,D.\mathrm{rec}\,F\,(\omega\,y)$, the term reduces as
$$ \omega\,\delta \to_\beta D.\mathrm{rec}\,F\,\delta\,\delta \to_\iota F\,\omega\,H\,\delta \to_\beta (\lambda h.\,\omega)\,H\,\delta \to_\beta \omega\,\delta. $$
The redexes inside $H$ are $\omega\,y$, which gives $H' = \lambda y.\,D.\mathrm{rec}\,F\,(D.\mathrm{rec}\,F\,y\,y)$, and $H'$ has no redex, since $y$ is a variable. The terms $\omega$, $F$ and $\delta$ have no redex. So the set of the four terms of the cycle, with $H$ or $H'$ in the places of $H$, is closed under one step of reduction, in any place. Each term in the set has a redex at its head, so none is normal. All reducts of $\Omega$ lie in the set, so $\Omega$ has no normal form.
2. Let `notBad : Bad → False` be `fun b => Bad.rec' (fun f => f b) b`, with `C := False`: the case receives `f : Bad → False` and applies it to `b`. Then `notBad (Bad.mk notBad) : False`.
:::

::: lean thm:indt-negative
:::

Both parts use only case analysis, since $F$ drops the induction hypothesis, so the fault lies in the constructor, not in the strength of the recursor. @fig:indt-negative draws the cycle: $\delta$ holds the function $\omega$, and $\omega$ applied to $\delta$ unfolds $\delta$ again.

::: figure fig:indt-negative {fig=f7-indt-negative width=1.0}
The term built from the negative constructor $\mathrm{lam} : (D \to D) \to D$. One ι-step and three β-steps take $D.\mathrm{rec}\,F\,\delta\,\delta$ back to itself, so the term never reaches a normal form.
:::

Lean refuses both declarations, with the error `(kernel) arg #1 of 'D.lam' has a non positive occurrence of the datatypes being declared` and the same for `Bad.mk`. Part 2 goes through only with axioms in place of the declaration:

```lean
axiom Bad : Prop
axiom Bad.mk : (Bad → False) → Bad
axiom Bad.rec' {C : Prop} : ((Bad → False) → C) → Bad → C
theorem notBad : Bad → False := fun b => Bad.rec' (fun f => f b) b
theorem oops : False := notBad (Bad.mk notBad)
#print axioms oops
```

The last line lists `[Bad, Bad.mk, Bad.rec']`, the three axioms that a declaration would have added in silence.

## Positive but not strictly positive

The type `P` with `mk : ((P → Bool) → Bool) → P` has `P` in a positive place, and Lean refuses it with the same message. In System F, inductive types that are positive but not strictly positive keep the terms strongly normalizing [@mendler1991]. With an impredicative `Prop`, such a type breaks consistency: Coquand and Paulin showed that a constructor of the type $((A \to \mathrm{Prop}) \to \mathrm{Prop}) \to A$ gives a proof of `False` in the calculus of constructions [@coquand1990]. The reason is that $X \mapsto \mathrm{mk}\,(\lambda p.\,p = X)$ from $A \to \mathrm{Prop}$ to $A$ is one to one, and Cantor's argument applies. Lean, Coq and Agda all ask for strict positivity.

## The check

The check follows @def:indt-positive. It splits each argument type into its binders and its result, refuses $T$ in a binder, and asks the result to be $T$ applied to the parameters; the helper `self` checks that last part:

```go file=examples/F7/indt/positive.go region=indt-positivity
// Positive checks that d is strictly positive. The error names the first
// bad occurrence.
func Positive(d *Decl) error {
    for _, c := range d.Ctors {
        args, res := d.Args(c)
        if err := d.self(res); err != nil {
            return fmt.Errorf("%s.%s returns %s: %v", d.Name, c.Name, res, err)
        }
        for i, a := range args {
            if err := d.strict(a.Ty); err != nil {
                return fmt.Errorf("%s.%s, argument %d of type %s: %v", d.Name, c.Name, i+1, a.Ty, err)
            }
        }
    }
    return nil
}

// strict accepts a type in which T does not occur, and a type
// (y1 : B1) → ... → (yk : Bk) → T ... in which T occurs in no Bj.
func (d *Decl) strict(a *Ty) error {
    if !Occurs(d.Name, a) {
        return nil
    }
    bs, res := Spine(a)
    for _, b := range bs {
        if Occurs(d.Name, b.Ty) {
            return fmt.Errorf("%s occurs to the left of an arrow, in %s", d.Name, b.Ty)
        }
    }
    return d.self(res)
}
```

On the four declarations that it refuses, the check prints

```text
D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
Bad.mk, argument 1 of type Bad → False: Bad occurs to the left of an arrow, in Bad
P.mk, argument 1 of type (P → Bool) → Bool: P occurs to the left of an arrow, in P → Bool
Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
```

and it accepts the other twelve declarations of the program. Lean accepts `Rose`, since its kernel looks inside `List`, and refuses the other three.
