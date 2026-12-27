---
title: "Data in System F"
---

System F has no base types, yet it can define Booleans, numbers, pairs, sums and lists. The idea is to define a piece of data by what can be done with it. A Boolean is used to choose between two values of any type, so the type of Booleans is the type of the choosers. A number $n$ is used to iterate a function $n$ times, at any type, so a number is its own iterator.

## The encodings

::: definition def:sysf-encoding (Encodings of data)
The types of Booleans, natural numbers, products, sums, lists and the empty type are
$$ \mathrm{Bool} = \forall X.X \to X \to X, \qquad \mathrm{Nat} = \forall X.(X \to X) \to X \to X, \qquad \bot = \forall X.X, $$
$$ \begin{gathered} A \times B = \forall X.(A \to B \to X) \to X, \qquad A + B = \forall X.(A \to X) \to (B \to X) \to X, \\ \mathrm{List}\,A = \forall X.(A \to X \to X) \to X \to X, \end{gathered} $$
where $X$ is not free in $A$ or $B$. The constructors are the terms $\mathrm{true}$, $\mathrm{false}$, the numerals $\overline{n} = \Lambda X.\lambda f{:}X \to X.\lambda x{:}X.f^n x$, $\mathrm{succ}$, $\mathrm{pair}$, $\mathrm{inl}$, $\mathrm{inr}$, $\mathrm{nil}$ and $\mathrm{cons}$ of the library below. These are the **impredicative encodings** of the data types.
:::

::: lean def:sysf-encoding
:::

The checker types every entry of the library, and `sysf -defs` prints the types, for example $\mathrm{pair} : \forall A.\forall B.A \to B \to A \times B$ and $\mathrm{map} : \forall A.\forall B.(A \to B) \to \mathrm{List}\,A \to \mathrm{List}\,B$:

```go file=examples/F7/sysf/encode.go region=sysf-encode
// Defs is the library of encodings. An entry may use the names before it.
var Defs = [][2]string{
    {"id", "ΛX.λx:X.x"},
    {"true", "ΛX.λx:X.λy:X.x"},
    {"false", "ΛX.λx:X.λy:X.y"},
    {"not", "λb:Bool.b [Bool] false true"},
    {"succ", "λn:Nat.ΛX.λf:X → X.λx:X.f (n [X] f x)"},
    {"add", "λm:Nat.λn:Nat.m [Nat] succ n"},
    {"mul", "λm:Nat.λn:Nat.m [Nat] (add n) 0"},
    {"iszero", "λn:Nat.n [Bool] (λb:Bool.false) true"},
    {"pair", "ΛA.ΛB.λa:A.λb:B.ΛX.λk:A → B → X.k a b"},
    {"fst", "ΛA.ΛB.λp:A × B.p [A] (λa:A.λb:B.a)"},
    {"snd", "ΛA.ΛB.λp:A × B.p [B] (λa:A.λb:B.b)"},
    {"inl", "ΛA.ΛB.λa:A.ΛX.λf:A → X.λg:B → X.f a"},
    {"inr", "ΛA.ΛB.λb:B.ΛX.λf:A → X.λg:B → X.g b"},
    {"case", "ΛA.ΛB.ΛC.λs:A + B.λf:A → C.λg:B → C.s [C] f g"},
    {"step", "λp:Nat × Nat.pair [Nat] [Nat] (snd [Nat] [Nat] p) (succ (snd [Nat] [Nat] p))"},
    {"pred", "λn:Nat.fst [Nat] [Nat] (n [Nat × Nat] step (pair [Nat] [Nat] 0 0))"},
    {"nil", "ΛA.ΛX.λc:A → X → X.λn:X.n"},
    {"cons", "ΛA.λh:A.λt:List A.ΛX.λc:A → X → X.λn:X.c h (t [X] c n)"},
    {"map", "ΛA.ΛB.λf:A → B.λl:List A.l [List B] (λa:A.λr:List B.cons [B] (f a) r) (nil [B])"},
    {"append", "ΛA.λk:List A.λl:List A.k [List A] (cons [A]) l"},
    {"rev", "ΛA.λl:List A.l [List A → List A] (λa:A.λk:List A → List A.λr:List A.k (cons [A] a r)) (λr:List A.r) (nil [A])"},
    {"twice", "ΛA.λl:List A.append [A] l l"},
    {"exfalso", "ΛA.λe:∀X.X.e [A]"},
}
```

Each type says how its data is used. An element $p$ of $A \times B$ takes a function $k : A \to B \to X$ and gives it the two components, so $\mathrm{fst}$ passes $\lambda a.\lambda b.a$. An element of $A + B$ takes two functions and calls one of them, so the case analysis $\mathrm{case}$ only passes them on. The list $[a_1, a_2, a_3]$, built with $\mathrm{cons}$ and $\mathrm{nil}$, has the normal form $\Lambda X.\lambda c.\lambda n.c\,a_1\,(c\,a_2\,(c\,a_3\,n))$, with the types left out: the fold of the list with $c$ for $\mathrm{cons}$ and $n$ for $\mathrm{nil}$. The steps
$$ \mathrm{fst}\,[A]\,[B]\,(\mathrm{pair}\,[A]\,[B]\,a\,b) \twoheadrightarrow_\beta a, \qquad \mathrm{case}\,[A]\,[B]\,[C]\,(\mathrm{inl}\,[A]\,[B]\,a)\,f\,g \twoheadrightarrow_\beta f\,a $$
are the detour reductions of Chapter 3, done by $\beta$ and $\beta\forall$. The empty type $\bot$ has the eliminator $\mathrm{exfalso} : \forall A.\bot \to A$, which applies its argument to $A$.

## Booleans and numbers

A term of System F is in normal form when it has no redex. As in @lem:cuho-normal-shape, a normal term is $\lambda x{:}A.N$, $\Lambda X.N$, or $x\,P_1 \cdots P_k$ with each $P_i$ a normal term or a type $[B]$. If the head of an application is not a variable, it is a $\lambda$ or a $\Lambda$ applied to something. In a typed term a $\lambda$ is applied only to terms and a $\Lambda$ only to types, so this is a redex.

::: proposition prop:sysf-booleans (Closed normal Booleans and numbers)
1. The closed normal terms of the type $\mathrm{Bool}$ are $\mathrm{true}$ and $\mathrm{false}$.
2. The closed normal terms of the type $\mathrm{Nat}$ are the numerals $\overline{n}$ for $n \ge 0$ and $\Lambda X.\lambda f{:}X \to X.f$.
:::

::: proof
A closed normal term is not a variable applied to arguments, since its head would be free. So a closed normal term of a type $\forall X.A$ is $\Lambda X.N$ with $\vdash N : A$, and one of a type $A \to B$ is $\lambda x{:}A.N$, by the uniqueness of types.

1. A closed normal term of $\mathrm{Bool}$ is $\Lambda X.\lambda x{:}X.N$ with $x : X \vdash N : X \to X$ and $N$ normal. If $N$ were $x\,P_1 \cdots P_k$, then $k = 0$ and $N$ would have the type $X$, which is not $X \to X$. So $N = \lambda y{:}X.N'$ with $x : X, y : X \vdash N' : X$, and $N'$ is $x$ or $y$, since a $\lambda$ or a $\Lambda$ does not have the type $X$ and neither variable takes arguments.
2. A closed normal term of $\mathrm{Nat}$ is $\Lambda X.\lambda f{:}X \to X.N$ with $f : X \to X \vdash N : X \to X$. Either $N = f$, or $N = \lambda x{:}X.N'$ with $f : X \to X, x : X \vdash N' : X$. In the second case $N'$ is a variable applied to arguments, and by induction on $N'$ it is $x$ or $f\,N''$ for such an $N''$, so $N' = f^n x$ for some $n$.
:::

::: lean prop:sysf-booleans
:::

With Girard's theorem of Chapter 6 every closed term has a normal form, and with @thm:sysf-church-rosser this form is unique. So every closed term of $\mathrm{Bool}$ reduces to exactly one of $\mathrm{true}$ and $\mathrm{false}$.

::: proposition prop:sysf-numerals (Arithmetic on numerals)
For all types $A$, closed terms $f : A \to A$ and $a : A$, and all $m, n \ge 0$:

1. $\overline{n}\,[A]\,f\,a \twoheadrightarrow_\beta f^n a$;
2. $\mathrm{succ}\,\overline{n} \twoheadrightarrow_\beta \overline{n + 1}$, $\mathrm{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m + n}$ and $\mathrm{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m n}$;
3. $\mathrm{iszero}\,\overline{0} \twoheadrightarrow_\beta \mathrm{true}$ and $\mathrm{iszero}\,\overline{n + 1} \twoheadrightarrow_\beta \mathrm{false}$.
:::

::: proof
1. One $\beta\forall$-step and two $\beta$-steps.
2. $\mathrm{succ}\,\overline{n}$ reduces to $\Lambda X.\lambda f.\lambda x.f\,(\overline{n}\,[X]\,f\,x)$, and part 1 under the binders gives $\overline{n + 1}$. By part 1, $\mathrm{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \mathrm{succ}^m\,\overline{n}$, which reduces to $\overline{m + n}$ by the first claim, used $m$ times. In the same way $\mathrm{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta (\mathrm{add}\,\overline{n})^m\,\overline{0}$, which reduces to $\overline{m n}$ by induction on $m$.
3. By part 1, $\mathrm{iszero}\,\overline{n} \twoheadrightarrow_\beta (\lambda b{:}\mathrm{Bool}.\mathrm{false})^n\,\mathrm{true}$, which is $\mathrm{true}$ for $n = 0$ and reduces to $\mathrm{false}$ otherwise.
:::

::: lean prop:sysf-numerals
:::

The numerals of Chapter 2 have the type $N_A = (A \to A) \to A \to A$ for one fixed $A$, and @prop:stlc-no-predecessor showed that the predecessor is not definable on them. In System F a single numeral is used at every type, and a function on $\mathrm{Nat}$ can iterate at a type built from $\mathrm{Nat}$ itself. The predecessor iterates on pairs: from $(0, 0)$, the step $(a, b) \mapsto (b, b + 1)$ applied $n$ times gives $(n - 1, n)$ for $n \ge 1$, and the first component is the answer.

::: proposition prop:sysf-predecessor (Predecessor)
$\mathrm{pred}\,\overline{0} \twoheadrightarrow_\beta \overline{0}$, and $\mathrm{pred}\,\overline{n + 1} \twoheadrightarrow_\beta \overline{n}$ for all $n \ge 0$.
:::

::: proof
Write $\langle a, b \rangle$ for $\mathrm{pair}\,[\mathrm{Nat}]\,[\mathrm{Nat}]\,a\,b$, and $\mathrm{snd}$ and $\mathrm{fst}$ for their instances at $\mathrm{Nat}$, $\mathrm{Nat}$. If $p \twoheadrightarrow_\beta \langle \overline{a}, \overline{b} \rangle$, then $\mathrm{step}\,p \twoheadrightarrow_\beta \langle \mathrm{snd}\,p, \mathrm{succ}\,(\mathrm{snd}\,p) \rangle \twoheadrightarrow_\beta \langle \overline{b}, \overline{b + 1} \rangle$ by @prop:sysf-numerals. By induction on $k$, $\mathrm{step}^k \langle \overline{0}, \overline{0} \rangle$ reduces to $\langle \overline{0}, \overline{0} \rangle$ for $k = 0$ and to $\langle \overline{k - 1}, \overline{k} \rangle$ for $k \ge 1$. Now $\mathrm{pred}\,\overline{n} \twoheadrightarrow_\beta \mathrm{fst}\,(\overline{n}\,[\mathrm{Nat} \times \mathrm{Nat}]\,\mathrm{step}\,\langle \overline{0}, \overline{0} \rangle) \twoheadrightarrow_\beta \mathrm{fst}\,(\mathrm{step}^n \langle \overline{0}, \overline{0} \rangle)$ by part 1 of @prop:sysf-numerals, and $\mathrm{fst}$ takes the first component.
:::

::: lean prop:sysf-predecessor
:::

The command `sysf -norm "pred 3"` reduces the term in normal order and prints:

```text
type      Nat
typed     59 steps: 36 β, 23 β∀; normal true
typed nf  ΛX.λf:X → X.λx:X.f (f x)
erased    36 steps in normal order; normal true
value     2
```

We read the value from the normal form by its type. @fig:sysf-pred shows the counts for $n = 0, \dots, 10$: each unit of $n$ costs $10$ $\beta$-steps and $6$ $\beta\forall$-steps. So the predecessor of this encoding takes time linear in $n$, while on the inductive type of numbers of F4 it is one step of the recursor.

::: figure fig:sysf-pred {fig=f7-sysf-pred width=1.0}
The reduction steps of $\mathrm{pred}\,\overline{n}$ in normal order for $n = 0, \dots, 10$, from `sysf -norm`: all steps of the typed term, and its $\beta$-steps, which equal the steps of the erased term. From $n = 1$ on, the typed count is $16 n + 11$ and the erased count is $10 n + 6$.
:::

The functions that System F defines on $\mathrm{Nat}$ go far beyond the extended polynomials of @thm:stlc-schwichtenberg: the Ackermann function is definable, by an iteration at the type $\mathrm{Nat} \to \mathrm{Nat}$. Chapter 6 states which functions are definable.

::: check chk:sysf-encodings
1. Write $\mathrm{and} : \mathrm{Bool} \to \mathrm{Bool} \to \mathrm{Bool}$ with one instance of its first argument.
2. Why is $\Lambda X.\lambda f{:}X \to X.f$ not a numeral, and which numeral does it behave like?
3. Which term of the library is $[a, b]$ in the encoding of lists, and what is $\mathrm{append}\,[A]\,[a]\,[b]$ in normal form?
:::
