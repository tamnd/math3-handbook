---
title: "Quotients in the kernel"
---

The quotient types of F4 (@def:sfq-quotient-type) are not an inductive type in Lean. They are four constants that the kernel adds with one declaration, `quotDecl`, and one rule of computation that the kernel knows by name. The axiom `Quot.sound` comes with them, and with it the proof of function extensionality of F4 (@prop:sfq-funext-from-quot).

## The four constants

::: definition def:lkern-quot (The quotient constants of Lean)
For a type $A : \mathrm{Sort}\,u$ and a relation $r : A \to A \to \mathrm{Prop}$, the declaration `quotDecl` adds four constants:

$$ \begin{aligned} \mathrm{Quot}\,r &: \mathrm{Sort}\,u,\\ \mathrm{Quot.mk}\,r &: A \to \mathrm{Quot}\,r,\\ \mathrm{Quot.lift} &: (f : A \to B) \to (\forall a\,b,\ r\,a\,b \to f\,a = f\,b) \to \mathrm{Quot}\,r \to B,\\ \mathrm{Quot.ind} &: (\forall a,\ P\,(\mathrm{Quot.mk}\,r\,a)) \to \forall q : \mathrm{Quot}\,r,\ P\,q, \end{aligned} $$

with $A$, $r$, $B : \mathrm{Sort}\,v$ and $P : \mathrm{Quot}\,r \to \mathrm{Prop}$ as implicit arguments. Their computation rules are the ι-steps

$$
\mathrm{Quot.lift}\,f\,h\,(\mathrm{Quot.mk}\,r\,a) \to f\,a, \qquad \mathrm{Quot.ind}\,h\,(\mathrm{Quot.mk}\,r\,a) \to h\,a .
$$ {#eq:lkern-quot-iota}

The axiom `Quot.sound` has the type $r\,a\,b \to \mathrm{Quot.mk}\,r\,a = \mathrm{Quot.mk}\,r\,b$.
:::

::: lean def:lkern-quot
:::

Before it adds the four constants, the kernel checks that the environment has `Eq` with its one constructor `Eq.refl`, since the type of `Quot.lift` mentions `Eq`. The rule @eq:lkern-quot-iota is in `whnf_core` (@def:lkern-whnf, step 3, and @fig:lkern-quot). If the sixth argument of `Quot.lift`, or the fifth of `Quot.ind`, has the weak head normal form `Quot.mk r a`, the kernel applies the function to `a`.

::: figure fig:lkern-quot {fig=f7-lkern-quot width=1.0}
The four constants of quotients in Lean. `Quot` and `Quot.mk` build the type and its elements; `Quot.lift` and `Quot.ind` take a function or a proof on $A$ to one on `Quot r`. The ι-step of `Quot.lift` is the arrow at the bottom; the axiom `Quot.sound`, shaded, is the only axiom in the figure.
:::

The rule for `Quot.ind` builds a proof, and proofs are equal by @prop:lkern-proof-irrelevance anyway, so only the rule for `Quot.lift` changes what the kernel can prove. The axiom `Quot.sound` has no rule, so a cast along one of its proofs stops. Take $r\,a\,b := \mathrm{True}$ on `Nat` and `e01 : Quot.mk r 0 = Quot.mk r 1` by `Quot.sound trivial`. The closed term `Eq.rec 5 e01`, with the constant motive `Nat`, does not reduce to a literal, and Lean rejects `rfl` for its equation with 5.

## Why the axiom is sound

The following theorem, which we only state, is the reason that the axiom `Quot.sound` is safe.

::: theorem thm:lkern-quot-sound (Soundness of Quot.sound) {lean="none: the set model of Lean is not defined in Lean"}
Interpret each type as a set, as in the model of Lean 3 in Carneiro's thesis [@carneiro2019]. Let $\mathrm{Quot}\,r$ be the set of classes of the least equivalence relation that contains $r$, let $\mathrm{Quot.mk}\,r\,a$ be the class of $a$, and let $\mathrm{Quot.lift}\,f\,h$ send the class of $a$ to $f\,a$. Then the four constants of @def:lkern-quot have their types, the rules @eq:lkern-quot-iota hold as equations, and `Quot.sound` is true. So Lean with `Quot.sound` is consistent if Lean without it is consistent in this model.
:::

Each part is a fact about sets. `Quot.lift f h` is well defined because $h$ says that $f$ takes equal values on related elements, and so on the classes of the least equivalence relation that contains $r$. `Quot.ind` holds because each class is the class of some $a$. `Quot.sound` holds because related elements have the same class. Carneiro gives the full proof in the whole model [@carneiro2019, Chapter 6].

## Function extensionality, traced

In Lean, function extensionality (@def:sfq-funext) is the theorem `funext`, proved in the file `Init/Prelude.lean` by this term:

```lean
theorem funext {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}
    (h : ∀ x, Eq (f x) (g x)) : Eq f g :=
  let eqv (f g : (x : α) → β x) := ∀ x, Eq (f x) (g x)
  let extfunApp (f : Quot eqv) (x : α) : β x :=
    Quot.liftOn f
      (fun (f : ∀ (x : α), β x) => f x)
      (fun _ _ h => h x)
  congrArg extfunApp (Quot.sound h)
```

::: theorem thm:lkern-funext (Function extensionality from quotients)
For functions $f, g : \Pi x{:}A.\,B\,x$, a proof of $\forall x,\ f\,x = g\,x$ gives a proof of $f = g$ that uses the axiom `Quot.sound` and no other axiom. The term above is such a proof, and the kernel of Lean accepts it.
:::

::: proof
Let $E\,f\,g := \forall x,\ f\,x = g\,x$, a relation on the type $\Pi x{:}A.\,B\,x$, and let $e := \lambda q\,x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\lambda k\,k'\,p.\,p\,x)\,q$, of the type $\mathrm{Quot}\,E \to \Pi x{:}A.\,B\,x$. The second argument of `Quot.lift` has the right type: for $p : E\,k\,k'$, the term $p\,x$ proves $k\,x = k'\,x$. Since $h : E\,f\,g$, the axiom gives $\mathrm{Quot.sound}\,h : \mathrm{Quot.mk}\,E\,f = \mathrm{Quot.mk}\,E\,g$, and `congrArg e` applied to it has the type

$$
e\,(\mathrm{Quot.mk}\,E\,f) = e\,(\mathrm{Quot.mk}\,E\,g).
$$ {#eq:lkern-funext-type}

The kernel must show that this type is definitionally equal to $f = g$. The two `let`s are removed by ζ-steps when the kernel infers the type of the body (@def:lkern-whnf), and `Quot.liftOn q f h` is a definition that unfolds by a δ-step to `Quot.lift f h q`. Both sides of @eq:lkern-funext-type and $f = g$ have the head `Eq`, so the kernel compares the arguments (@def:lkern-defeq, step 7). On the left side, the kernel compares $e\,(\mathrm{Quot.mk}\,E\,f)$ with the free variable $f$:

1. a β-step gives $\lambda x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\ldots)\,(\mathrm{Quot.mk}\,E\,f)$, a λ-term, while $f$ is a variable;
2. η for functions (step 8) compares the body with $f\,x$, for a new variable $x$;
3. the ι-step @eq:lkern-quot-iota of `Quot.lift` gives $(\lambda k.\,k\,x)\,f$;
4. a β-step gives $f\,x$, which is the right side.

The same four steps show $e\,(\mathrm{Quot.mk}\,E\,g) \equiv g$. The constants of the term are `Quot`, `Quot.mk`, `Quot.lift`, `Quot.liftOn`, `congrArg`, `Eq` and `Quot.sound`, and only the last is an axiom, so `#print axioms funext` gives `[Quot.sound]`.
:::

::: lean thm:lkern-funext
:::

The ι-step at step 3 does the work that F4 did with the rule of @thm:sfq-lift (@exr:lkern-funext-proof).

::: check chk:lkern-quotients
1. Why is the rule for `Quot.ind` not needed by the kernel to decide the equality of two proofs?
2. At which step does the proof of @thm:lkern-funext use the axiom `Quot.sound`, and at which step the rule of `Quot.lift`?
:::
