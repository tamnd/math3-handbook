---
title: "The recursor"
---

The recursor has one case for each constructor, with one argument for each argument of the constructor and one induction hypothesis for each recursive argument. This section makes the recipe exact, proves that its steps keep the type, and reads induction as the recursor into propositions.

::: definition def:indt-recursor (Recursor)
Take a declaration as in @def:indt-declaration. A motive is a family `motive : T p⃗ → Sort v`. For a constructor $c : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}$, its minor premise is the type
$$ M_c = (a_1 : A_1) \to \cdots \to (a_m : A_m) \to H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,(c\,\vec{a}), $$
where $l_1 < \cdots < l_q$ are the recursive arguments, and $H_l = (\vec{y} : \vec{B}) \to \mathrm{motive}\,(a_l\,\vec{y})$ when $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}$ with $r \ge 0$ binders $\vec{y}$. The recursor of $T$, for constructors $c_1, \dots, c_n$, is a constant of the type
$$ T.\mathrm{rec} : \{\vec{p}\} \to \{\mathrm{motive}\} \to M_{c_1} \to \cdots \to M_{c_n} \to (t : T\,\vec{p}) \to \mathrm{motive}\,t. $$
Its step for $c_j$, with $\vec{f}$ for the cases $f_1, \dots, f_n$, is
$$ T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a}) \to f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}, \qquad h_l = \lambda \vec{y}.\,T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y}). $$
:::

::: lean def:indt-recursor
:::

These steps are the ι-rules of $T$, and together they make up **ι-reduction**, the computation of the eliminator. For $r = 0$ the term $h_l$ is $T.\mathrm{rec}\,\vec{f}\,a_l$. In System T, $R_A\,a\,g\,n$ is `Nat.rec (motive := fun _ => A) a g n`, and its two steps of @def:indt-system-t are the ι-rules of `Nat`. For `Nat` with any motive, the definition gives @def:typ-recursor of F4, and the ι-rules give the two equations of @thm:typ-nat-rec. @fig:indt-recursor draws the recipe.

::: figure fig:indt-recursor {fig=f7-indt-recursor width=1.0}
The recipe for the type of a recursor. The parameters become implicit arguments, then come the motive and one minor premise for each constructor, and last the major premise $t$. A minor premise copies the arguments of its constructor, adds a hypothesis for each recursive argument, and ends in the motive at the constructor.
:::

`Minor` of `examples/F7/indt` follows the definition, and names the hypotheses as Lean does:

```go file=examples/F7/indt/recursor.go region=indt-recursor
// Minor gives the case of the recursor for the constructor c: its arguments,
// a hypothesis for each recursive one, and the motive at c.
func (d *Decl) Minor(c Ctor) *Ty {
    args, res := d.Args(c)
    bs := append([]Binder{}, args...)
    for _, a := range args {
        if !d.Recursive(a) {
            continue
        }
        ys, r := named(a.Ty)
        var yv []*Ty
        for _, y := range ys {
            yv = append(yv, Name(y.Name))
        }
        ih := App("motive", append(d.indices(r), App(a.Name, yv...))...)
        bs = append(bs, Binder{Name: a.Name + "_ih", Ty: Close(ys, ih)})
    }
    goal := App("motive", append(d.indices(res), d.ctorApp(c, args))...)
    return Close(bs, goal)
}
```

On the binary trees, `indt -decl Tree` prints the declaration, the verdict `strictly positive`, and then

```text
Tree.rec : {α : Type} → {motive : Tree α → Sort u} → motive Tree.leaf → ((l : Tree α) → (a : α) → (r : Tree α) → motive l → motive r → motive (Tree.node l a r)) → (t : Tree α) → motive t
  Tree.rec leaf node Tree.leaf ⟶ leaf
  Tree.rec leaf node (Tree.node l a r) ⟶ node l a r (Tree.rec leaf node l) (Tree.rec leaf node r)
```

and Lean, with `set_option pp.fieldNotation false`, prints the same type for `#check @Tree.rec`, with `Sort u_1` for `Sort u`. A recursive argument of function type gets a hypothesis for each value: the type `Ord` of the program has the constructors `zero`, `succ` and `lim (f : Nat → Ord)`, and the case for `lim` is `(f : Nat → Ord) → ((a : Nat) → motive (f a)) → motive (Ord.lim f)`.

::: theorem thm:indt-recursor-type (Type of the recursor)
For each declaration as in @def:indt-declaration, each ι-rule keeps the type: if the left side has a type, then the right side has the same type, $\mathrm{motive}\,(c_j\,\vec{a})$.
:::

::: proof
Let the left side $T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a})$ have a type, with the parameters and the motive given. Then each $f_i$ has the type $M_{c_i}$, and $c_j\,\vec{a} : T\,\vec{p}$, so each $a_l$ has the type $A_l$ with the earlier arguments substituted. By the rule of application, the left side has the type $\mathrm{motive}\,(c_j\,\vec{a})$.

On the right, $f_j : M_{c_j}$ applied to $a_1, \dots, a_m$ has the type $H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,(c_j\,\vec{a})$, with the given $\vec{a}$ substituted in each $H_l$; this is allowed since the hypotheses come after all the arguments in $M_{c_j}$. It is left to show $h_l : H_l$. Let $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}$. Under the binders $\vec{y} : \vec{B}$, the term $a_l\,\vec{y}$ has the type $T\,\vec{p}$, so $T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y}) : \mathrm{motive}\,(a_l\,\vec{y})$, and abstraction over $\vec{y}$ gives $h_l : H_l$. So the right side has the type $\mathrm{motive}\,(c_j\,\vec{a})$.
:::

::: lean thm:indt-recursor-type
:::

The hypothesis $H_l$ is the type of the recursive call $h_l$, and the step needs no more, so the motive may be any family, and one recursor serves for functions and for proofs.

## Steps on values

@fig:indt-iota shows one ι-step on the list `[1, 2]`. The recursor calls in the result are on smaller lists, so the calls stop.

::: figure fig:indt-iota {fig=f7-indt-iota width=1.0}
An ι-step on a list. The recursor at `List.cons 1 [2]` becomes the case `f` applied to the head, the tail and the recursor on the tail. The `cons` at the root, in orange, is consumed, and the tail, in blue, appears twice: once as an argument of `f` and once under the recursor.
:::

::: proposition prop:indt-iota (One ι-step for each constructor) {lean="none: the iota steps on the syntax of terms are not defined in Lean, where the recursor is a function"}
Let the recursive arguments of the constructors of $T$ have the form $T\,\vec{p}$, with $r = 0$. Let $v$ be a closed term built from constructors, and let $|v|$ be the number of occurrences of constructors of $T$ in $v$. Let $\vec{f}$ be variables. Then each sequence of ι-steps from $T.\mathrm{rec}\,\vec{f}\,v$ is finite, and each maximal one has $|v|$ steps and ends in a term with no recursor.
:::

::: proof
Give a term the weight $\sum |u|$ over the occurrences of $T.\mathrm{rec}\,\vec{f}\,u$ in it. Each such $u$ is a subterm of $v$ of the type $T\,\vec{p}$, so it starts with a constructor. An ι-step at $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{a})$ removes the weight $|c\,\vec{a}| = 1 + \sum_l |a_l|$ and adds $\sum_l |a_l|$, the weight of the calls $h_l = T.\mathrm{rec}\,\vec{f}\,a_l$; the other arguments of $c$ are not of the type $T\,\vec{p}$ and hold no recursor. So each step lowers the weight by exactly 1. A term with a recursor has positive weight and an ι-redex, since its $u$ starts with a constructor. The first term has the weight $|v|$, so every maximal sequence has $|v|$ steps and ends at the weight 0, with no recursor.
:::

In System T the numeral $\underline{n}$ has $n + 1$ constructors, and `TestSystemT` checks that $R_{\mathbb{N}}\,0\,(\lambda k.\lambda r.S\,(S\,r))\,\underline{n}$ takes $n + 1$ ι-steps.

## Induction

When the motive lands in `Prop`, the case for a constructor is the case of a proof by induction, and the recursor proves a statement for every value.

::: proposition prop:indt-induction (Induction and uniqueness)
1. For a motive `motive : T p⃗ → Prop`, the type of $T.\mathrm{rec}$ is the principle of structural induction for $T$: if the property holds at $c\,\vec{a}$ whenever it holds at each recursive argument, then it holds for every $t$.
2. Let `motive : T p⃗ → Sort v`, with cases $\vec{f}$, and let $g : (t : T\,\vec{p}) \to \mathrm{motive}\,t$ satisfy the ι-rules as equations: $g\,(c_j\,\vec{a}) = f_j\,\vec{a}\,(\lambda \vec{y}.\,g\,(a_l\,\vec{y}))_l$ for each $j$ and all $\vec{a}$. Then $g\,t = T.\mathrm{rec}\,\vec{f}\,t$ for every $t$, given function extensionality.
:::

::: proof
Part 1 is @def:indt-recursor read with $\mathrm{motive}\,t$ a proposition: $M_c$ is the case of $c$, and $H_l$ the hypothesis at $a_l$.

For part 2, prove $g\,t = T.\mathrm{rec}\,\vec{f}\,t$ by part 1, with the motive `fun t => g t = T.rec f⃗ t`. At $c_j\,\vec{a}$ the hypotheses give $g\,(a_l\,\vec{y}) = T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y})$ for all $\vec{y}$, so $\lambda \vec{y}.\,g\,(a_l\,\vec{y}) = h_l$ by function extensionality, which is not needed when $r = 0$. Then
$$ g\,(c_j\,\vec{a}) = f_j\,\vec{a}\,(\lambda \vec{y}.\,g\,(a_l\,\vec{y}))_l = f_j\,\vec{a}\,(h_l)_l = T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a}), $$
by the equation for $g$ and by the ι-rule.
:::

::: lean prop:indt-induction
:::

For `Nat`, part 2 is the uniqueness in @thm:typ-nat-rec. In Lean, a proof by induction on lists is `List.rec` with a motive in `Prop`, and an ι-step is a definitional equality that `rfl` proves:

```lean
theorem append_nil' {α : Type} (l : List α) : l ++ [] = l :=
  List.rec (motive := fun l => l ++ [] = l) rfl (fun x _ ih => congrArg (x :: ·) ih) l

example {α β : Type} (a : β) (f : α → List α → β → β) (x : α) (xs : List α) :
    List.rec (motive := fun _ => β) a f (x :: xs) = f x xs (List.rec (motive := fun _ => β) a f xs) := rfl
```

The case for `x :: xs` has the type `x :: (xs ++ []) = x :: xs` after a step of `List.append`, and `congrArg` gives it from `ih : xs ++ [] = xs`.

::: check chk:indt-recursor
1. How many minor premises does `Ord.rec` have, and which hypotheses does each one take?
2. Write the ι-rule of `Nat.rec` at `Nat.succ n`.
:::
