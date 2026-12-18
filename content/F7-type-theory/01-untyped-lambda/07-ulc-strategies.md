---
title: Strategies
---

A term can have many redexes. A strategy chooses the redex of the next step. By @thm:ulc-church-rosser, two strategies that reach a normal form reach the same one, but one strategy can reach it while another runs for ever. This section compares the two main strategies, and states the theorem that one of them always finds the normal form when there is one.

## Normal order and applicative order

The redexes of a term are ordered by the place of their first symbol, from left to right, as in `Redexes`. A redex is outermost if no other redex contains it, and innermost if it contains no other redex.

::: algorithm alg:ulc-reduce (Normal order and applicative order)
Input: a term $M$, a strategy and a bound $n$ on the number of steps. Output: the terms of the reduction, and whether the last one is in normal form.

1. If $M$ has no redex, stop: $M$ is in normal form.
2. In normal order, choose the leftmost redex. It is outermost, since a redex that contains another one starts to the left of it. In applicative order, choose the leftmost innermost redex.
3. Contract the chosen redex, and go to step 1 with the new term, unless $n$ steps are done.
:::

```go file=examples/F7/ulc/reduce.go region=reduce
// Reduce runs the strategy on m for at most limit steps. It gives the terms
// of the reduction, m first, and says whether the last one is in normal form.
func Reduce(s Strategy, m *Term, limit int) ([]*Term, bool) {
    trace := []*Term{m}
    for len(trace) <= limit {
        p, ok := Choose(s, m)
        if !ok {
            return trace, true
        }
        m = Contract(m, p)
        trace = append(trace, m)
    }
    return trace, Normal(m)
}

```

`ExampleReduce` runs the two strategies on the term of @fig:ulc-opening. Normal order contracts the redex at the root first and copies the argument, so it needs three steps. Applicative order reduces the argument first, so it needs two:

```text
0  (λx.xx)((λy.y)z)
1  (λy.y)z((λy.y)z)
2  z((λy.y)z)
3  zz
normal: true
0  (λx.xx)((λy.y)z)
1  (λx.xx)z
2  zz
normal: true
```

But applicative order can also run for ever where normal order stops. In $(\lambda x.y)\,\Omega$ the leftmost redex is the whole term, and the leftmost innermost redex is $\Omega$. So `ExampleReduce_strategies` gives, with at most three steps,

```text
0  (λx.y)((λx.xx)(λx.xx))
1  y
normal: true
0  (λx.y)((λx.xx)(λx.xx))
1  (λx.y)((λx.xx)(λx.xx))
2  (λx.y)((λx.xx)(λx.xx))
3  (λx.y)((λx.xx)(λx.xx))
normal: false
```

@fig:ulc-strategies draws both examples in their reduction graphs.

::: figure fig:ulc-strategies {fig=f7-ulc-strategies width=1.0}
Two strategies in two reduction graphs. Left, the graph of $(\lambda x.x x)((\lambda y.y)z)$: normal order takes three steps to $z z$ (solid), and applicative order takes two (dashed). Right, $(\lambda x.y)\,\Omega$: normal order reaches $y$ in one step, while applicative order stays on the loop at $(\lambda x.y)\,\Omega$ for ever.
:::

Applicative order fails on $(\lambda x.y)\,\Omega$ because it reduces an argument that the function then deletes. Normal order never does this: it contracts a redex only when no redex to its left could delete it or copy it. This is the idea of the next theorem.

::: theorem thm:ulc-normalization (Normalization)
If $M$ has a normal form $N$, then the reduction of $M$ in normal order is finite and ends at $N$.
:::

We do not prove this theorem here. The usual proof goes through the standardization theorem of Curry [@curry1958]: if $M \twoheadrightarrow_\beta N$, then there is a reduction from $M$ to $N$ that works from left to right: after each step, no later step contracts a copy of a redex that was to the left of the redex of that step. Takahashi gives a short proof of both theorems with parallel reduction [@takahashi1995], and Barendregt gives the classical proofs [@barendregt1984, Chapters 11 and 13]. By @prop:ulc-unique-normal-form, the end of the reduction is the normal form $N$ of $M$; the theorem adds that normal order reaches it.

## Twenty terms

`ExampleReduce_twenty` runs both strategies on twenty terms, with at most $50$ steps. The table gives the number of steps of normal order (NO) and of applicative order (AO), with a dash when there is no normal form within $50$ steps, and the normal form. Here $B = \lambda x.\lambda y.\lambda z.x(y z)$ and $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$, with $I$, $K$ and $S$ as in @sec:ulc-beta-eta.

| | Term | NO | AO | Normal form |
|---|---|---|---|---|
| 1 | $(\lambda x.x x)((\lambda y.y)z)$ | 3 | 2 | $z z$ |
| 2 | $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ | 4 | 3 | $w w$ |
| 3 | $(\lambda x.y)\,\Omega$ | 1 | - | $y$ |
| 4 | $\Omega$ | - | - | - |
| 5 | $S K K$ | 4 | 4 | $\lambda z.z$ |
| 6 | $K I \Omega$ | 2 | - | $\lambda x.x$ |
| 7 | $(\lambda x.\lambda y.x)a b$ | 2 | 2 | $a$ |
| 8 | $\lambda x.(\lambda y.y)x$ | 1 | 1 | $\lambda x.x$ |
| 9 | $(\lambda f.\lambda x.f(f x))(\lambda f.\lambda x.f(f x))$ | 6 | 5 | $\lambda x.\lambda x'.x(x(x(x x')))$ |
| 10 | $(\lambda x.x x x)(\lambda x.x x x)$ | - | - | - |
| 11 | $\lambda z.(\lambda x.\lambda y.x)z$ | 1 | 1 | $\lambda z.\lambda y.z$ |
| 12 | $(\lambda x.\lambda y.x y)y$ | 1 | 1 | $\lambda y'.y y'$ |
| 13 | $(\lambda x.x x)(\lambda y.(\lambda z.z)y)$ | 4 | 3 | $\lambda y.y$ |
| 14 | $S I I a$ | 5 | 5 | $a a$ |
| 15 | $B f g x$ | 3 | 3 | $f(g x)$ |
| 16 | $Y f$ | - | - | - |
| 17 | $(\lambda x.\lambda y.y x)a(\lambda z.z)$ | 3 | 3 | $a$ |
| 18 | $(\lambda x.\lambda y.y)\,\Omega$ | 1 | - | $\lambda y.y$ |
| 19 | $(\lambda n.\lambda f.\lambda x.f(n f x))(\lambda f.\lambda x.f x)$ | 3 | 3 | $\lambda f.\lambda x.f(f x)$ |
| 20 | $(\lambda x.x x)(\lambda x.\lambda y.y)$ | 2 | 2 | $\lambda y.y$ |

Three patterns show in the table. Where both strategies stop, they give the same normal form, as @prop:ulc-unique-normal-form says. Where applicative order stops, normal order stops too, as @thm:ulc-normalization says, and it can need more steps (rows 1, 2, 9 and 13), since it copies arguments that are not yet reduced. And in rows 3, 6 and 18, applicative order runs for ever on an argument that the function deletes. Row 12 shows a renaming: the free $y$ of the argument goes under $\lambda y$, so the substitution renames the bound variable to $y'$. @exr:ulc-twenty asks for some of these counts by hand.

## Strategies in programming languages

A programming language fixes a strategy, and it does not reduce under a $\lambda$: a function is a value, and its body runs only when the function is called. Call by value reduces the argument to a value before the call, like applicative order; most languages work in this way, and so does the code that Lean compiles. Call by name passes the argument unreduced, like normal order. Haskell uses call by need, which is call by name where the copies of an argument share one reduction, so that the argument is reduced at most once.

Lean's kernel and its tactics also reduce terms. A term is in weak head normal form if it is a λ-abstraction, or it has the form $x M_1 \dots M_n$ with a variable $x$ and $n \ge 0$. The function `whnf` of Lean stops at such a term, and does not reduce inside a λ or inside the arguments. The command `#reduce` reduces to the full normal form.

```lean
import Lean
#reduce fun (f : Nat → Nat) (x : Nat) => (fun (g : Nat → Nat) => g (g x)) f

open Lean Elab Term Meta in
#eval show TermElabM Unit from do
  let e ← elabTerm (← `(fun (f : Nat → Nat) => (fun (g : Nat → Nat) (x : Nat) => g (g x)) f)) none
  let e ← instantiateMVars e
  logInfo m!"whnf: {← whnf e}"
  logInfo m!"reduce: {← reduce e}"
  let a ← elabTerm (← `((fun (g : Nat → Nat) (x : Nat) => g (g x)) (fun n => n + 1))) none
  let a ← instantiateMVars a
  logInfo m!"whnf: {← whnf a}"
```

```text
fun f x => f (f x)
whnf: fun f => (fun g x => g (g x)) f
reduce: fun f x => f (f x)
whnf: fun x => (fun n => n + 1) ((fun n => n + 1) x)
```

The first `whnf` changes nothing, since the term is a λ-abstraction already. The second one contracts the redex at the head, gets a λ-abstraction, and stops, with two redexes left inside.

::: check chk:ulc-strategies
1. Reduce $K I \Omega$ in normal order, and say what applicative order does.
2. Write the four steps of normal order on $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$.
3. Is $\lambda x.(\lambda y.y)x$ in weak head normal form? Is $(\lambda y.y)(\lambda x.x)$?
:::
