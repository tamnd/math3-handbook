---
title: "Link: typed terms in Lean"
---

## λ-terms with types {#sec:lcalc-link-f4 link=F4}

This section links the chapter to the [[typed-term|typed terms]] of F4 (@def:typ-typed-term), and the rest of the volume does not depend on it. A term of Lean such as `fun x => x + 1` is a [[lambda-abstraction|lambda abstraction]], $\lambda x.\, x + 1$, and applying it to `3` and computing is a β-step. Lean's definitional equality (@def:typ-definitional-equality) includes β-conversion, so `rfl` proves $(\lambda x.\, M) N = M[N/x]$.

The difference is the types. Each Lean term has a type, and a function has a [[function-type|function type]] $\alpha \to \beta$ that says which arguments it takes. The term $\lambda x.\, x x$ has no type: if $x \colon \alpha$, then $x x$ needs $x \colon \alpha \to \beta$ as well, and no type $\alpha$ is equal to $\alpha \to \beta$. So $\Omega$, $\mathsf{Y}$ and $\Theta$ have no types. This is not an accident of these terms. In the simply typed λ-calculus every term has a normal form, and every reduction reaches it; F7 proves this. So a typed calculus with nothing more cannot run for ever, and it cannot define every partial recursive function.

Church numerals keep a type. The numeral $c_n$ takes a function $f \colon \alpha \to \alpha$ and a start $x \colon \alpha$, so it has the type $(\alpha \to \alpha) \to \alpha \to \alpha$, and the terms of @eq:lcalc-arith for $\mathsf{succ}$ and $\mathsf{add}$ are typed:

```lean
def Church (α : Type) := (α → α) → α → α

variable {α : Type}

def Church.add (m n : Church α) : Church α := fun f x => m f (n f x)

def two : Church α := fun f x => f (f x)
def three : Church α := fun f x => f (f (f x))
def five : Church α := fun f x => f (f (f (f (f x))))

example : Church.add (two : Church α) three = five := rfl
```

The proof `rfl` works because the kernel reduces both sides to the same normal form, $\lambda f x.\, f^5 x$, by β-steps and the unfolding of the definitions. Lean gets recursion in another way than by fixed points. Recursion on the natural numbers is a constant of the system, the recursor, which F4 uses for definitions by recursion, and each such definition stops by construction. Programs that may run for ever are marked `partial` and are kept out of proofs. So Lean keeps the λ-terms and β-reduction of this chapter, and gives up the terms with no normal form in exchange for consistency as a logic.

The numerals with $\mathsf{mult}$, and a proof that the numeral of $m + n$ is the sum of the numerals of $m$ and $n$, are @exr:lcalc-lean.
