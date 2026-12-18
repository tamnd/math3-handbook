---
title: Exercises
---

::: exercise exr:lcalc-free {level=1}
Give the free variables of $(\lambda x.\, x y)(\lambda y.\, y z)\, x$, and an α-equivalent term in which no variable is both bound and free.
:::

::: exercise exr:lcalc-first {level=1}
Reduce $(\lambda x y.\, x) a b$ and $(\lambda x y.\, x)(\lambda z.\, z)\, a b$ to normal form, and count the steps.
:::

::: exercise exr:lcalc-add {level=2}
Reduce $\mathsf{add}\, c_2 c_3$ to $c_5$ by normal order, writing each of the $6$ steps.
:::

::: exercise exr:lcalc-and {level=2}
Give terms $\mathsf{and}$, $\mathsf{or}$ and $\mathsf{not}$ on $\mathsf{true}$ and $\mathsf{false}$, and check their tables.
:::

::: exercise exr:lcalc-strategies {level=2}
Let $D = \lambda x.\, x x x$. Reduce $(\lambda x.\, z)(D D)$ by normal order and by applicative order. What happens to the size of the term?
:::

::: exercise exr:lcalc-exp-zero {level=2}
1. Show that $\mathsf{exp}\, c_m c_0 \twoheadrightarrow_\beta \lambda x.\, x$, that this is not β-equal to $c_1$, and that $(\lambda x.\, x) F A$ and $c_1 F A$ have the same normal form for all $F$ and $A$.
2. Show that $\lambda m n.\, n\, (\mathsf{mult}\, m)\, c_1$ computes $m^n$ for every $n$.
:::

::: exercise exr:lcalc-ackermann {level=3}
Let $T = \lambda f n.\, n f (f c_1)$, so that $\mathsf{ack} = \lambda m.\, m T\, \mathsf{succ}$.

1. Show that $\mathsf{ack}\, c_m c_n =_\beta c_{A(m, n)}$ for the function $A$ of @def:prec-ackermann.
2. Chapter 3 proves that $A$ is not primitive recursive. Why does $\mathsf{ack}$, built by iteration, not contradict this?
:::

::: exercise exr:lcalc-weak-cr {level=3}
1. Show that if $M \to_\beta N_1$ and $M \to_\beta N_2$, then $N_1$ and $N_2$ have a common reduct.
2. Find objects $a, b, c, d$ and steps between them with the property of part 1, in which $b$ has two different normal forms. Why does this not contradict @thm:lcalc-church-rosser?
:::

::: exercise exr:lcalc-eater {level=3}
Find a term $M$ with $M N =_\beta M$ for every term $N$, and prove that $M$ has no β-normal form.
:::

::: exercise exr:lcalc-bracket-beta {level=3}
Show that the translation of a λ-term $M$ into combinators, read as a λ-term by @eq:lcalc-ski, is β-equal to $M$.
:::

::: exercise exr:lcalc-undecidable {level=3}
Chapter 6 proves that no program decides, for a register program $e$, whether it halts on the input $0$. Conclude that no program decides whether a closed λ-term has a β-normal form.
:::

::: exercise exr:lcalc-church1941 {level=4 source=church1941}
Church's book of 1941 works in the λI-calculus, in which $\lambda x.\, M$ is a term only when $x$ is free in $M$.

1. Show that if $M$ is a λI-term and $M \to_\beta N$, then $N$ is a λI-term with $\operatorname{FV}(N) = \operatorname{FV}(M)$.
2. Which of $c_0$, $c_1$, $\mathsf{succ}$, $\mathsf{add}$, $\mathsf{mult}$ and $\mathsf{K}$ are λI-terms? Why did Church start the numerals at $1$?
:::

::: exercise exr:lcalc-schonfinkel1924 {level=4 source=schonfinkel1924}
Schönfinkel's paper has, besides $\mathsf{S}$ and $\mathsf{K}$, the combinators $\mathsf{B}$ and $\mathsf{C}$ with $\mathsf{B}\, f g x = f (g x)$ and $\mathsf{C}\, f x y = f y x$. Write $\mathsf{B}$ and $\mathsf{C}$ in terms of $\mathsf{S}$ and $\mathsf{K}$, and check them by weak steps.
:::

::: exercise exr:lcalc-compute {level=2 compute=true}
Use the Go package `examples/F5/lambda`, with `go test ./F5/lambda` from `examples`, or your own program.

1. Reduce $\mathsf{fact}\, c_n$ for $n \le 5$ by normal order, and check the steps of @fig:lcalc-factorial.
2. Reduce $\mathsf{ack}\, c_m c_n$ for $m, n \le 3$, and check that $\mathsf{ack}\, c_3 c_3$ reaches $c_{61}$ in $3\,795$ steps.
3. Translate $c_2$ into combinators, apply it to $f$ and $x$, and count the weak steps to $f (f x)$.
:::

::: exercise exr:lcalc-lean {level=2 lean=true}
In Lean, define the product of two numerals of type `Church α` of @sec:lcalc-link-f4, and check $2 \cdot 3 = 6$ by `rfl`. Define the map `ofNat` from `ℕ` to `Church α`, and prove that `Church.add (ofNat m) (ofNat n) = ofNat (m + n)`.
:::
