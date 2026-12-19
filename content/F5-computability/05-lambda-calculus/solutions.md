---
title: Solutions
---

## Check yourself

::: answer chk:lcalc-terms
1. $(\lambda x.\, ((x y)\, (\lambda z.\, (z x))))$, with the free variable $y$ only.
2. The first two: both are $\lambda\, \lambda\, 1\, 0$ in de Bruijn form. The third is $\lambda\, \lambda\, 0\, 1$.
3. The bound $x$ must be renamed first: $\lambda x'.\, x z x'$.
:::

::: answer chk:lcalc-beta
1. $(\lambda x y.\, y x) a (\lambda z.\, z) \to_\beta (\lambda y.\, y a)(\lambda z.\, z) \to_\beta (\lambda z.\, z) a \to_\beta a$, so $3$ steps.
2. $\lambda x.\, x x$ and $x (\lambda y.\, y)\, z$. The third contains the redex $(\lambda y.\, y) x$.
:::

::: answer chk:lcalc-church-rosser
1. $M^* = (x x)[z/x] = z z$. Each of the $6$ terms reaches $z z$ when all its redexes are contracted at once.
2. Take $a \to b$, $a \to c$ and $c \to d$, with $b$ and $d$ normal: $a$ has the two normal forms $b$ and $d$.
:::

::: answer chk:lcalc-numerals
1. $\mathsf{succ}\, c_1 \to_\beta \lambda f x.\, f (c_1 f x) \to_\beta \lambda f x.\, f ((\lambda x'.\, f x') x) \to_\beta \lambda f x.\, f (f x) = c_2$.
2. $\mathsf{iszero}\, c_2 \twoheadrightarrow_\beta (\lambda z.\, \mathsf{false})((\lambda z.\, \mathsf{false})\, \mathsf{true}) \to_\beta \mathsf{false}$, and $\mathsf{if}\, \mathsf{false}\, M N \twoheadrightarrow_\beta N$.
:::

::: answer chk:lcalc-fixed-points
1. $X = \Theta\, (\lambda x.\, x a)$, since $\Theta F =_\beta F (\Theta F) =_\beta (\Theta F)\, a$.
2. Normal order gives $\mathsf{Y}\, \mathsf{I} \to_\beta W W \to_\beta \mathsf{I} (W W) \to_\beta W W$, a cycle, so by @thm:lcalc-standardization there is no normal form.
:::

::: answer chk:lcalc-equivalence
1. $\lambda x.\, \Omega$: every reduct of $(\lambda x.\, \Omega)\, c_n$ is itself or $\Omega$, and neither is normal.
2. With $F = \lambda x.\, x$ and $G = \lambda x y z.\, \mathsf{succ}\, z$ in the formula for $H$, it defines addition.
:::

::: answer chk:lcalc-combinators
1. $[x]\, (y x) = \mathsf{S}\, (\mathsf{K} y)\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, and applied to $a$ it gives $\mathsf{K} y a\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a) \to y\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a) \twoheadrightarrow y a$. Likewise $[x]\, (x y) = \mathsf{S}\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})\, (\mathsf{K} y)$ gives $a y$.
2. $\mathsf{K} a c\, (\mathsf{K} b c) \to a\, (\mathsf{K} b c) \to a b$.
:::

## Exercises

::: solution exr:lcalc-free
$\{x, y, z\}$: the $x$ at the end and the $y$ and $z$ in the bodies are free. An α-variant is $(\lambda u.\, u y)(\lambda v.\, v z)\, x$.
:::

::: solution exr:lcalc-first
$(\lambda x y.\, x) a b \to_\beta (\lambda y.\, a) b \to_\beta a$, in $2$ steps. Then $(\lambda y.\, \lambda z.\, z)\, a b \to_\beta (\lambda z.\, z) b \to_\beta b$, in $3$ steps: $\mathsf{K}\, \mathsf{I}$ picks the second of two arguments.
:::

::: solution exr:lcalc-add
The terms are $(\lambda n f x.\, c_2 f (n f x))\, c_3$, then $\lambda f x.\, c_2 f (c_3 f x)$, $\lambda f x.\, (\lambda y.\, f (f y)) (c_3 f x)$, $\lambda f x.\, f (f (c_3 f x))$, $\lambda f x.\, f (f ((\lambda y.\, f^3 y) x))$ and $c_5$.
:::

::: solution exr:lcalc-and
$\mathsf{and} = \lambda p q.\, p q p$, $\mathsf{or} = \lambda p q.\, p p q$ and $\mathsf{not} = \lambda p.\, p\, \mathsf{false}\, \mathsf{true}$. For instance $\mathsf{and}\, \mathsf{true}\, q \twoheadrightarrow_\beta \mathsf{true}\, q\, \mathsf{true} \twoheadrightarrow_\beta q$ and $\mathsf{and}\, \mathsf{false}\, q \twoheadrightarrow_\beta \mathsf{false}$; the other rows are alike.
:::

::: solution exr:lcalc-strategies
Normal order gives $z$ in one step. Applicative order reduces $D D \to_\beta D D D \to_\beta D D D D$, one more $D$ at each step, and never stops.
:::

::: solution exr:lcalc-exp-zero
1. $\mathsf{exp}\, c_m c_0 \twoheadrightarrow_\beta c_0 c_m \twoheadrightarrow_\beta \lambda x.\, x$, a normal form other than $c_1$, so not β-equal to it.
2. $c_n\, (\mathsf{mult}\, c_m)\, c_1 =_\beta (\mathsf{mult}\, c_m)^n c_1 =_\beta c_{m^n}$ by @prop:lcalc-arithmetic, also for $n = 0$.
:::

::: solution exr:lcalc-ackermann
1. $\mathsf{ack}\, c_0 =_\beta \mathsf{succ}$, and $\mathsf{ack}\, c_{m + 1} =_\beta T\, (\mathsf{ack}\, c_m)$. With $g = \mathsf{ack}\, c_m$, $T g c_n =_\beta g^{n + 1} c_1$. So $\mathsf{ack}\, c_{m + 1} c_0 =_\beta g c_1$ and $\mathsf{ack}\, c_{m + 1} c_{n + 1} =_\beta g\, (\mathsf{ack}\, c_{m + 1} c_n)$, the equations of @def:prec-ackermann. Induction on $m$, and on $n$ inside, gives the claim.
2. Primitive recursion iterates functions on numbers. Here $c_m$ iterates $T$, a map on functions, which is a stronger recursion.
:::

::: solution exr:lcalc-weak-cr
1. $M \Rightarrow N_1$ and $M \Rightarrow N_2$, so both reach $M^*$ by step 3 of the proof of @thm:lcalc-church-rosser, and $\Rightarrow$ is contained in $\twoheadrightarrow_\beta$.
2. Let $b \to a$, $b \to c$, $c \to b$ and $c \to d$. Each pair of one-step reducts meets, but $b$ has the normal forms $a$ and $d$. So the meeting of single steps does not give confluence, and the proof of @thm:lcalc-church-rosser needs parallel reduction.
:::

::: solution exr:lcalc-eater
$M = \Theta\, \mathsf{K}$. Then $M =_\beta \mathsf{K} M$, so $M N =_\beta \mathsf{K} M N =_\beta M$. Also $M =_\beta \lambda y.\, M$. If $M$ had the normal form $P$, then $\lambda y.\, P$ would be a normal form of $M$ too, and $P = \lambda y.\, P$ by @thm:lcalc-unique-normal-form, which is impossible for sizes.
:::

::: solution exr:lcalc-bracket-beta
First show $[x]\, c =_\beta \lambda x.\, c$ by induction on $c$. $\mathsf{S}\, \mathsf{K}\, \mathsf{K} \twoheadrightarrow_\beta \lambda z.\, \mathsf{K} z (\mathsf{K} z) \twoheadrightarrow_\beta \lambda z.\, z$. $\mathsf{K} c \to_\beta \lambda y.\, c$, which is $\lambda x.\, c$ when $x$ is not in $c$. And $\mathsf{S}\, (\lambda x.\, c)(\lambda x.\, d) \twoheadrightarrow_\beta \lambda z.\, c[z/x]\, d[z/x] = \lambda x.\, c d$. Then induction on $M$, since $=_\beta$ is preserved by application and by $\lambda$.
:::

::: solution exr:lcalc-undecidable
The proofs of @prop:lcalc-recursive-definable and @thm:murec-normal-form are uniform in the program. So a program turns each register program $e$ into a closed term $F_e$ that λ-defines the function of $e$. Then $F_e c_x$ has a normal form exactly when $e$ halts on $x$. A program that decided normal forms would decide halting.
:::

::: solution exr:lcalc-church1941
1. A step replaces $(\lambda x.\, P) Q$ by $P[Q/x]$. Since $x$ is free in $P$, $\operatorname{FV}(P[Q/x]) = (\operatorname{FV}(P) \setminus \{x\}) \cup \operatorname{FV}(Q)$, the free variables of the redex. Each $\lambda$ keeps its variable, so $N$ is a λI-term.
2. $c_1$, $\mathsf{succ}$, $\mathsf{add}$ and $\mathsf{mult}$ are λI-terms. $c_0 = \lambda f x.\, x$ and $\mathsf{K}$ are not, since they discard an argument, so Church's positive integers start at $1$.
:::

::: solution exr:lcalc-schonfinkel1924
$\mathsf{B} = \mathsf{S}\, (\mathsf{K}\, \mathsf{S})\, \mathsf{K}$: $\mathsf{B} f g x \to \mathsf{K}\, \mathsf{S} f (\mathsf{K} f)\, g x \to \mathsf{S}\, (\mathsf{K} f)\, g x \twoheadrightarrow f (g x)$. And $\mathsf{C} = \mathsf{S}\, (\mathsf{B}\, \mathsf{B}\, \mathsf{S})\, (\mathsf{K}\, \mathsf{K})$: $\mathsf{C} f x \twoheadrightarrow \mathsf{S} f (\mathsf{K} x)$, and $\mathsf{S} f (\mathsf{K} x)\, y \to f y (\mathsf{K} x y) \to f y x$.
:::

::: solution exr:lcalc-compute
1. The steps are $12$, $45$, $248$, $1\,525$, $10\,384$ and $78\,831$.
2. For $m = 0, 1, 2, 3$ and $n = 0, \dots, 3$ the steps are $6, 6, 6, 6$; $10, 13, 16, 19$; $17, 33, 55, 83$; and $37, 191, 881, 3\,795$, where $\mathsf{ack}\, c_3 c_3$ reaches $c_{61}$.
3. $21$ weak steps, against $2$ β-steps for $c_2 f x$.
:::

::: solution exr:lcalc-lean
```lean
def Church.mul (m n : Church α) : Church α := fun f => m (n f)

example : Church.mul (two : Church α) three = fun f x => f (f (f (f (f (f x))))) := rfl

def Church.ofNat : ℕ → Church α
  | 0 => fun _ x => x
  | n + 1 => fun f x => f (Church.ofNat n f x)

theorem Church.ofNat_apply (n : ℕ) (f : α → α) (x : α) :
    Church.ofNat n f x = f^[n] x := by
  induction n with
  | zero => rfl
  | succ n ih =>
    show f (Church.ofNat n f x) = f^[n + 1] x
    rw [ih, Function.iterate_succ_apply']

theorem Church.ofNat_add (m n : ℕ) :
    Church.add (Church.ofNat m) (Church.ofNat n) = (Church.ofNat (m + n) : Church α) := by
  funext f x
  show Church.ofNat m f (Church.ofNat n f x) = Church.ofNat (m + n) f x
  simp only [Church.ofNat_apply, Function.iterate_add_apply]
```
:::
