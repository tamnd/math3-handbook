---
title: "The identity type"
---

Martin-Löf gave the identity type four rules: formation, introduction, elimination and computation [@martinlof1984]. They are the rules of an inductive family with one constructor, written out by hand.

::: definition def:idty-identity (Identity type)
Let $\Gamma \vdash A : \mathrm{Type}$. The **identity type** $\mathrm{Id}_A(a, b)$ is the type with the rules
$$ \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : A}{\Gamma \vdash \mathrm{Id}_A(a, b) : \mathrm{Type}}\ \mathrm{IdF} \qquad \dfrac{\Gamma \vdash a : A}{\Gamma \vdash \mathrm{refl}_a : \mathrm{Id}_A(a, a)}\ \mathrm{IdI} $$
A term $p : \mathrm{Id}_A(a, b)$ is a proof of the equation, or a path from $a$ to $b$, and $\mathrm{refl}_a$ is the reflexivity path.
:::

::: lean def:idty-identity
:::

The elimination rule says how to use a path. Its motive is a family $C$ that may depend on both end points and on the path.

::: definition def:idty-j (The eliminator J)
Let $\Gamma, x : A, y : A, p : \mathrm{Id}_A(x, y) \vdash C : \mathrm{Type}$, and let $\Gamma, x : A \vdash c : C[x, y, p := x, x, \mathrm{refl}_x]$. Then
$$ \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : A \quad \Gamma \vdash q : \mathrm{Id}_A(a, b)}{\Gamma \vdash \mathrm{J}_C(c, a, b, q) : C[x, y, p := a, b, q]}\ \mathrm{IdE} $$
with the computation rule $\mathrm{J}_C(c, a, a, \mathrm{refl}_a) \to c[x := a]$. As one constant,
$$ \begin{aligned} \mathrm{J} : {} & \Pi A{:}\mathrm{Type}.\,\Pi C{:}(\Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Type}). \\ &(\Pi x{:}A.\,C\,x\,x\,\mathrm{refl}_x) \to \Pi x\,y{:}A.\,\Pi p{:}\mathrm{Id}_A(x, y).\,C\,x\,y\,p. \end{aligned} $$
:::

::: lean def:idty-j
:::

Read as a proof rule, J says: to prove $C\,x\,y\,p$ for all $x$, $y$ and all paths $p$ from $x$ to $y$, it is enough to prove $C\,x\,x\,\mathrm{refl}_x$ for each $x$. This rule is **path induction**. It looks like the induction principle of the natural numbers with one case, and the computation rule is its ι-step. @fig:idty-j draws the idea: a path with a free end point can be pulled back along itself until it becomes the constant path, and the property moves with it.

::: figure fig:idty-j {fig=f7-idty-j width=1.0}
Path induction. On the left, a point $x$ and a path $p$ to a free end point $y$, with the property $C\,x\,y\,p$ to prove. In the middle, the end point slides back along $p$, and the path shrinks with it. On the right, $y$ has reached $x$ and $p$ has become $\mathrm{refl}_x$, where the property is the case $c\,x$ that J asks for. A path whose two end points are both fixed cannot be pulled back in this way.
:::

The picture also says what path induction does not give. Both end points of the path move in the motive $C\,x\,y\,p$, or at least $y$ does. A loop $p : \mathrm{Id}_A(a, a)$ with both ends fixed at $a$ cannot be pulled back, since the motive would have to fix $y$ at $a$. So J does not prove that each loop equals $\mathrm{refl}_a$. Section 11.4 makes this precise.

There is a second form of the rule, with one end point fixed. Fix $a : A$, and let the motive be $C : \Pi y{:}A.\,\mathrm{Id}_A(a, y) \to \mathrm{Type}$. Based path induction gives, from $c : C\,a\,\mathrm{refl}_a$, a term of $C\,y\,p$ for all $y$ and $p : \mathrm{Id}_A(a, y)$, with the same computation rule. This is the recursor of the inductive family `inductive Id (α : Type) (x : α) : α → Type | refl : Id α x x`, in the sense of @def:indt-recursor, with $a$ a parameter and $y$ an index. The unbased J follows from the based form at once: put $C\,x$ for the motive at the point $x$. The other direction holds too, and @rem:idty-based gives a short proof that uses a larger universe.

::: remark rem:idty-based (The based form from J)
Let $D\,x\,y\,p$ be the type $\Pi C{:}(\Pi z{:}A.\,\mathrm{Id}_A(x, z) \to \mathrm{Type}).\,C\,x\,\mathrm{refl}_x \to C\,y\,p$, and $d\,x = \lambda C\,c.\,c$, a term of $D\,x\,x\,\mathrm{refl}_x$. Then $\mathrm{J}_D(d, a, b, q)$ applied to $C$ and $c$ is the term that based path induction asks for, and the computation rule of J gives its computation rule. The family $D$ quantifies over all families $C$ into $\mathrm{Type}$, so $D$ lives in $\mathrm{Type}\,1$, and J must eliminate into $\mathrm{Type}\,1$. The HoTT book gives this proof in its Section 1.12 [@hottbook2013].
:::

Lean's `Eq.rec` is the based form, with the motive into any sort $\mathrm{Sort}\,u$. Since `Eq` lives in `Prop`, a motive into `Type` is a large elimination from `Prop`. Lean allows it for `Eq`, since `Eq` has one constructor with no arguments other than its parameters, a rule that Chapter 10 studies. So Lean has J in its based form, with the computation rule `Eq.rec c (Eq.refl a) ≡ c` as an ι-step.

## J in the kernel

The kernel of Chapter 9 already accepts the declaration of `Id` above. Its recursor `Id.rec.{1}` is based path induction with the motive into `Type`, and all the operations on paths of this chapter are definitions on top of it.

::: algorithm alg:idty-j (The identity type and J in the kernel) {lean="none: the kernel of Chapter 9 has no inductive declarations, so Id and its recursor cannot be checked by it"}
Input: the environment of @alg:cic-kernel with `Nat` and `Bool`. Output: the environment with `Id`, its recursor, and the definition `J`, each one checked.

1. Add the declaration of `Id`. The kernel checks the five conditions of @def:cic-inductive and makes the type former, the constructor `Id.refl` and the recursor `Id.rec.{u}`.
2. Define $\mathrm{J}\,\alpha\,C\,c\,x\,y\,p$ as $\mathrm{Id.rec}.\{1\}\,\alpha\,x\,(\lambda z\,q.\,C\,x\,z\,q)\,(c\,x)\,y\,p$, and check this body against the type of @def:idty-j.
3. For each later definition by path induction, check its body against its type in the same way.
:::

The command `idty -env` runs the algorithm. Its output lists `Nat` and `Bool`, then these lines in the notation of the kernel, then the later definitions `sym`, `trans`, `ap` and `transport`:

```text
inductive Id : Π(α : Type). α → α → Type
  constructor Id.refl : Π(α : Type). Π(x : α). Id α x x
  recursor Id.rec.{1} : Π(α : Type). Π(x : α). Π(motive : Π(a : α). Id α x a → Type). motive x (Id.refl α x) → Π(a : α). Π(t : Id α x a). motive a t
def J : Π(α : Type). Π(C : Π(x : α). Π(y : α). Id α x y → Type). (Π(x : α). C x x (Id.refl α x)) → Π(x : α). Π(y : α). Π(p : Id α x y). C x y p
```

The recursor is the based form, with `x` a parameter and the end point `a` an index of the motive. The check of `J` in step 2 needs one conversion: the type of `c x` is `C x x (Id.refl α x)`, and the minor premise must have the type `(λz q. C x z q) x (Id.refl α x)`, which two β-steps turn into the same term. The computation rule is an ι-step of the kernel. The command `idty -whnf` shows it on the closed term `transport Nat (λ(_ : Nat). Bool) 2 2 (Id.refl Nat 2) Bool.true`, and prints its weak head normal form and the steps:

```text
Bool.true
δ transport, β, β, β, β, β, β, ι Id.rec
```

Here `transport` is the definition of @def:idty-transport in the next section. One δ-step unfolds it, six β-steps give its six arguments to the body, and one ι-step of `Id.rec` meets the constructor `Id.refl`.

::: check chk:idty-rules
1. Write the motive $C$ of J that proves $\Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, x)$.
2. Why does the declaration of `Id` live in `Type` in the kernel, and not in `Prop` as `Eq` does?
:::
