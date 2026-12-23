---
title: "What System F computes"
---

A closed term $F : \mathrm{Nat} \to \mathrm{Nat}$ of System F defines a function on the natural numbers: by @thm:girsn-girard, @thm:sysf-subject-reduction and @thm:sysf-church-rosser, $F\,\overline{n}$ reduces to exactly one closed normal term of $\mathrm{Nat}$, and @prop:sysf-booleans lists these terms. When this term is a numeral $\overline{f(n)}$ for each $n$, the term $F$ defines a function $f$, and such a function is total and computable. This section asks which they are.

## The provably total functions

A function $f : \mathbb{N}^k \to \mathbb{N}$ is *definable* in System F if a closed term $F : \mathrm{Nat} \to \dots \to \mathrm{Nat}$ with $k$ arguments has $F\,\overline{n_1} \cdots \overline{n_k} =_\beta \overline{f(n_1, \dots, n_k)}$ for all arguments. A computable function is provably total in $\mathsf{PA}_2$ if some program for it can be proved in $\mathsf{PA}_2$ to halt on every input.

::: theorem thm:girsn-representable (Girard) {lean="none: the statement needs provable totality in second-order arithmetic, which is not defined in Lean"}
A function $f : \mathbb{N}^k \to \mathbb{N}$ is definable in System F if and only if it is computable and provably total in $\mathsf{PA}_2$.
:::

The theorem is stated without proof [@girard1972; @girard1989]. One direction formalizes the normalization of the terms of System F at the type $\mathrm{Nat}$ in $\mathsf{PA}_2$, which works for each term separately, as @sec:girsn-consistency said. The other is the interpretation of $\mathsf{PA}_2$ in System F behind @thm:girsn-unprovable. The class is large. It contains every function that Peano arithmetic proves total, and more, since a function that diagonalizes over the normalization of all terms of System T is provably total in $\mathsf{PA}_2$ but not in $\mathsf{PA}$.

## The Ackermann-Péter function

The simply typed calculus with the numerals at one type defines only the extended polynomials (@thm:stlc-schwichtenberg). System F iterates at any type, and an iteration at the type $\mathrm{Nat} \to \mathrm{Nat}$ goes beyond primitive recursion. Let
$$ \mathrm{ack} = \lambda m{:}\mathrm{Nat}.\,m\,[\mathrm{Nat} \to \mathrm{Nat}]\,G\,\mathrm{succ}, \qquad G = \lambda f{:}\mathrm{Nat} \to \mathrm{Nat}.\lambda n{:}\mathrm{Nat}.\,n\,[\mathrm{Nat}]\,f\,(f\,\overline{1}). $$

::: proposition prop:girsn-ackermann (Ackermann-Péter in System F) {lean="none: only the typing and the equations are in reach; the bound on the number of reduction steps needs a cost model of reduction in System F"}
1. The term $\mathrm{ack}$ has the type $\mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat}$, and $\mathrm{ack}\,\overline{m}\,\overline{n} =_\beta \overline{A(m, n)}$ for the Ackermann-Péter function $A$ of @def:prec-ackermann.
2. The number of steps of any reduction of the erasure of $\mathrm{ack}\,\overline{m}\,\overline{m}$ to its normal form is not bounded by any primitive recursive function of $m$. The same holds for the term itself, whose reductions have at least as many steps as their erasures.
:::

::: proof
1. The type follows from the rules: $n\,[\mathrm{Nat}]\,f\,(f\,\overline{1})$ has the type $\mathrm{Nat}$ when $f : \mathrm{Nat} \to \mathrm{Nat}$, so $G : (\mathrm{Nat} \to \mathrm{Nat}) \to \mathrm{Nat} \to \mathrm{Nat}$. Say that a term $h$ represents a function $g : \mathbb{N} \to \mathbb{N}$ if $h\,\overline{k} =_\beta \overline{g(k)}$ for all $k$. We have $\mathrm{ack}\,\overline{m} =_\beta G^m\,\mathrm{succ}$, with $m$ copies of $G$, and we show by induction on $m$ that $G^m\,\mathrm{succ}$ represents $A(m, \cdot)$. For $m = 0$, $\mathrm{succ}$ represents $n \mapsto n + 1$ (@prop:sysf-numerals). Let $h$ represent $g = A(m, \cdot)$. Then $G\,h\,\overline{n} =_\beta \overline{n}\,[\mathrm{Nat}]\,h\,(h\,\overline{1}) =_\beta h^{n+1}\,\overline{1} =_\beta \overline{g^{n+1}(1)}$. By induction on $n$, $A(m + 1, n) = g^{n+1}(1)$: for $n = 0$ both sides are $A(m, 1)$, and $A(m + 1, n + 1) = g(A(m + 1, n)) = g(g^{n+1}(1))$. So $G\,h$ represents $A(m + 1, \cdot)$.
2. The size of a term is the number of its variables, abstractions and applications. A step $(\lambda x.P)\,Q \to_\beta P[x := Q]$ inside a term of size $s$ gives a term of size at most $s^2$. The reason is that the number of copies of $x$ in $P$ is at most the size of $P$, and each copy is replaced by a term of the size of $Q$. So $k$ steps from a term of size $s_0$ give a size at most $s_0^{2^k}$. The erased term $\mathrm{ack}\,\overline{m}\,\overline{m}$ has a size $s_0 \le c\,(m + 1)$ for a constant $c$, and its normal form is the numeral of $A(m, m)$, of a size greater than $A(m, m)$. If the number of steps were at most $p(m)$ for a primitive recursive $p$, then $A(m, m) < (c\,(m + 1))^{2^{p(m)}}$, with a primitive recursive right side $q(m)$. By @thm:prec-ackermann-dominates there is an $m_0$ with $q(m) < A(m_0, m)$ for all $m$, and $A(m_0, m) \le A(m, m)$ for $m \ge m_0$ by @prop:prec-ackermann-monotone. So $A(m, m) < A(m, m)$ for $m \ge m_0$, which is false.
:::

The program writes $\mathrm{ack}$ in the syntax of the checker of @sec:sysf-encodings:

```go file=examples/F7/girsn/ack.go region=girsn-ack
// Ack is the Ackermann function in System F. The step from row m to row
// m + 1 takes f to the function n ↦ f^(n+1)(1), by an iteration at Nat.
const Ack = "λm:Nat.m [Nat → Nat] (λf:Nat → Nat.λn:Nat.n [Nat] f (f 1)) succ"
```

`ExampleAckF` checks its type, and `AckF` normalizes the erased term $\mathrm{ack}\,\overline{m}\,\overline{n}$ in normal order. The values agree with the recursion of @def:prec-ackermann, and the step counts grow with the values:

```text
ack : Nat → Nat → Nat
A(m,n)/steps      n=0      n=1      n=2      n=3
m=0               1/6      2/6      3/6      4/6
m=1              2/10     3/13     4/16     5/19
m=2              3/17     5/33     7/55     9/83
m=3              5/37   13/191   29/881  61/3795
```

The same iteration at a higher type is possible in Gödel's System T, so the Ackermann-Péter function does not separate System F from System T. What separates them is @thm:girsn-representable: System T defines the functions that Peano arithmetic proves total, and System F those that $\mathsf{PA}_2$ proves total.
