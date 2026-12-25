---
title: What typed terms compute
---

The untyped calculus computes every computable function. This section asks what the typed calculus computes, with the numbers coded as Church numerals of one type. The answer is a small class: sums, products and a test for zero, and no predecessor. The section ends with the reason for the gap, a diagonal argument that no total calculus escapes, and with the step to Gödel's System T, which adds a recursor.

## Numerals at a type

The Church numeral of $n$ at the type $A$ is the Church-style term
$$ \overline{n}_A = \lambda f{:}A \to A.\lambda x{:}A.f^n x, $$
of the type $N_A = (A \to A) \to A \to A$, where $f^n x$ is $f$ applied $n$ times to $x$, as in the Link section at the end of Chapter 1. Its erasure is the untyped numeral $\overline{n}$. As in @sec:stlc-weak, $N$ is $N_o$, and the term $2_A$ of that section is $\overline{2}_A$. We write $\overline{n}$ for $\overline{n}_o$ when the type is clear.

A function $f : \mathbb{N}^k \to \mathbb{N}$ is definable at $N$ if some closed term $F$ with $\vdash F : N \to \cdots \to N \to N$, with $k$ arguments of the type $N$, satisfies
$$ F\,\overline{n_1} \cdots \overline{n_k} =_\beta \overline{f(n_1, \dots, n_k)} $$
for all $n_1, \dots, n_k \in \mathbb{N}$. By @thm:stlc-strong-normalization and the Church-Rosser theorem, the left side has one normal form, and it is a closed normal term of the type $N$. The next lemma lists those.

::: lemma lem:stlc-closed-normal (Closed normal terms of type N)
The closed normal Church-style terms of the type $N = (o \to o) \to o \to o$ are the numerals $\overline{n}$ for $n \ge 0$ and the term $\lambda f{:}o \to o.f$.
:::

::: proof
A normal term that is not an abstraction is an application $y\,M_1 \cdots M_m$ with a variable $y$ at its head, since a $\lambda$ at the head would make a redex. A closed term has no free variable, so a closed normal term is an abstraction, and by @prop:stlc-generation it is $\lambda f{:}o \to o.P$ with $f : o \to o \vdash P : o \to o$ and $P$ normal. If $P$ is not an abstraction, then $P = y\,P_1 \cdots P_m$ with $y = f$, the only variable in the context; since $f$ has the type $o \to o$ and $P$ has the same type, $m = 0$ and $P = f$. If $P = \lambda x{:}o.Q$, then $Q$ is normal of the type $o$ in the context $f : o \to o, x : o$, and $Q$ is not an abstraction since $o$ is not an arrow type. So $Q = y\,Q_1 \cdots Q_m$. If $y = x$, then $m = 0$, since $x$ has the type $o$. If $y = f$, then $m = 1$ and $Q = f\,Q_1$, with $Q_1$ of the same kind as $Q$. By induction on the size of $Q$, $Q = f^n x$ for some $n$, and $\lambda f{:}o \to o.\lambda x{:}o.f^n x = \overline{n}$.
:::

::: lean lem:stlc-closed-normal
:::

The term $\lambda f{:}o \to o.f$ is the η-short form of $\overline{1}$, and it is not a numeral. It plays a part below.

## Three definable functions

Addition, multiplication and a test for zero are definable at $N$:
$$ \begin{aligned} \mathit{add} &= \lambda m{:}N.\lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.m\,f\,(n\,f\,x), \\ \mathit{mul} &= \lambda m{:}N.\lambda n{:}N.\lambda f{:}o \to o.m\,(n\,f), \\ \mathit{zero} &= \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.x)\,(f\,x). \end{aligned} $$
The sum applies $f$ $n$ times and then $m$ more times, and the product applies $n\,f$ $m$ times. The test applies the constant function $\lambda y.x$ to $f x$, $n$ times: if $n = 0$ the result is $f x$, the numeral $1$, and otherwise it is $x$, the numeral $0$. `ExampleValue` checks the types and computes the values on $0, \dots, 3$, with one row for each first argument. `Value` applies the erased term to untyped numerals, normalizes in normal order and reads the result as a numeral.

```go file=examples/F7/stlc/expressive.go region=stlc-value
// Value applies the closed term m to the numerals of args, normalizes the
// result in normal order, and reads the normal form as a numeral. It gives
// false if there is no normal form within limit steps or the normal form is
// not a numeral.
func Value(m *ulc.Term, limit int, args ...int) (int, bool) {
    for _, a := range args {
        m = ulc.A(m, Church(a))
    }
    ts, ok := ulc.Reduce(ulc.NormalOrder, m, limit)
    if !ok {
        return 0, false
    }
    return ReadNumeral(ts[len(ts)-1])
}

```

```text
λm:N.λn:N.λf:o→o.λx:o.m f (n f x) true <nil>
0 1 2 3
1 2 3 4
2 3 4 5
3 4 5 6
λm:N.λn:N.λf:o→o.m (n f) true <nil>
0 0 0 0
0 1 2 3
0 2 4 6
0 3 6 9
λn:N.λf:o→o.λx:o.n (λy:o.x) (f x) true <nil>
1 0 0 0
```

The word `true` says that `Check` gives the term the type $N \to N \to N$ or $N \to N$. @fig:stlc-numerals shows the three tables.

::: figure fig:stlc-numerals {fig=f7-stlc-numerals width=1.0}
The values of the terms $\mathit{add}$, $\mathit{mul}$ and $\mathit{zero}$ on the numerals $0$ to $3$ at the type $N = (o \to o) \to o \to o$, as computed by the package. Left, $m + n$; middle, $m \cdot n$; right, the test, which is $1$ at $0$ and $0$ elsewhere. Below each table, the term that computes it, with the types of its bound variables left out.
:::

Exponentiation is missing. In Chapter 1, $\overline{n}\,\overline{m}$ reduces to $\overline{m^n}$, and in @sec:stlc-weak the term $2_{o \to o}\,2_o$ has the type $N$. But there the two numerals have different types, $N_{o \to o}$ and $N_o$, and no term of the type $N \to N \to N$ computes $m^n$. The theorem of Schwichtenberg says exactly what is definable.

## Extended polynomials

The extended polynomials are the functions $\mathbb{N}^k \to \mathbb{N}$, for all $k$, built by these rules.

1. The constant functions $0$ and $1$, and the projections $(n_1, \dots, n_k) \mapsto n_i$, are extended polynomials.
2. If $f$ and $g$ are extended polynomials of $k$ arguments, so are $f + g$ and $f \cdot g$.
3. If $f$, $g$ and $h$ are extended polynomials of $k$ arguments, so is the function $\operatorname{ifzero}(f, g, h)$, whose value at $\vec{n}$ is $g(\vec{n})$ if $f(\vec{n}) = 0$ and $h(\vec{n})$ otherwise.

Without rule 3 these are the polynomials with natural coefficients. With it, a function can take a different polynomial on each of finitely many regions cut out by tests for zero, as $\operatorname{ifzero}(n_1, n_2, n_1 \cdot n_2)$, which is $n_2$ if $n_1 = 0$ and $n_1 n_2$ otherwise.

::: theorem thm:stlc-schwichtenberg (Schwichtenberg) {lean="none: the proof needs the normal forms of all closed terms from numerals to numerals and the extended polynomials, which is long"}
A function $\mathbb{N}^k \to \mathbb{N}$ is definable at $N$ in the simply typed λ-calculus exactly when it is an extended polynomial.
:::

We state the theorem without proof [@schwichtenberg1975]. One direction is @exr:stlc-extended: the three terms above, with the constants and the projections, give every extended polynomial. The other direction takes a closed normal term of the type $N \to \cdots \to N \to N$ and reads off the function from its form, by an analysis of normal terms of the kind in @lem:stlc-closed-normal. One consequence needs only the statement.

::: proposition prop:stlc-no-predecessor (No predecessor) {lean="none: the proof needs the theorem of Schwichtenberg, which is not yet in Lean"}
The predecessor, with $\operatorname{pred}(0) = 0$ and $\operatorname{pred}(n + 1) = n$, is not definable at $N$. Nor is $n \mapsto 2^n$.
:::

::: proof
First, every extended polynomial $f$ of one argument agrees, at all $n \ge 1$, with a polynomial $p$ with natural coefficients. This is proved by induction on the rules. The constants and the identity are polynomials, and sums and products of polynomials are polynomials. For $\operatorname{ifzero}(f, g, h)$, let $f$, $g$ and $h$ agree at $n \ge 1$ with the polynomials $p$, $q$ and $r$. If $p$ is the zero polynomial, then $f(n) = 0$ for all $n \ge 1$ and $\operatorname{ifzero}(f, g, h)$ agrees with $q$ there. Otherwise $p$ has a coefficient $c \ge 1$ at some power $n^i$, and all its coefficients are natural numbers, so $p(n) \ge c\,n^i \ge 1$ for $n \ge 1$; then $\operatorname{ifzero}(f, g, h)$ agrees with $r$ there.

If the predecessor were definable, then by @thm:stlc-schwichtenberg there would be a polynomial $p$ with natural coefficients and $p(n) = n - 1$ for all $n \ge 1$. The polynomial $p(n) - n + 1$ would have infinitely many roots, so it would be zero, and $p(n) = n - 1$ would have the constant coefficient $-1$, which is not a natural number. For $2^n$, a polynomial $p$ of degree $e$ with $p(n) = 2^n$ for all $n \ge 1$ is impossible, since $2^n / n^e$ is unbounded.
:::

Church's student Kleene found the predecessor in the untyped calculus in the early 1930s, with pairs of numerals. The typed calculus can do the same trick only by changing the type of the numeral, so that the input has a larger type than the output; at one type it fails.

## No interpreter

A total calculus cannot hold an interpreter for itself. The proof is the [[diagonal-argument|diagonal argument]] of Cantor, applied to the closed terms of the type $N \to N$.

::: proposition prop:stlc-no-interpreter (No interpreter)
Let $M \mapsto \ulcorner M \urcorner$ be any one-to-one map from the closed Church-style terms of the type $N \to N$ to $\mathbb{N}$. There is no closed term $E$ of the type $N \to N \to N$ with
$$ E\,\overline{\ulcorner M \urcorner}\,\overline{n} =_\beta M\,\overline{n} $$
for every closed term $M$ of the type $N \to N$ and every $n \in \mathbb{N}$.
:::

::: proof
Let $E$ be such a term. Let $\mathit{succ} = \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.f(n\,f\,x)$, the successor, and let $D = \lambda n{:}N.\mathit{succ}\,(E\,n\,n)$. Then $D$ is closed and $\vdash D : N \to N$. Let $d = \ulcorner D \urcorner$. The hypothesis gives
$$ E\,\overline{d}\,\overline{d} =_\beta D\,\overline{d} =_\beta \mathit{succ}\,(E\,\overline{d}\,\overline{d}). $$
The term $E\,\overline{d}\,\overline{d}$ has the type $N$, so by @thm:stlc-strong-normalization and @thm:stlc-subject-reduction it has a normal form $P$, closed and of the type $N$. By @lem:stlc-closed-normal, $P$ is $\overline{k}$ for some $k$ or $\lambda f{:}o \to o.f$. In the first case $\mathit{succ}\,\overline{k}$ reduces to $\overline{k + 1}$, and in the second $\mathit{succ}\,(\lambda f{:}o \to o.f)$ reduces to $\lambda f{:}o \to o.\lambda x{:}o.f(f x) = \overline{2}$. Either way, $P$ is β-convertible to a different normal term, $\overline{k + 1}$ or $\overline{2}$. This contradicts the uniqueness of normal forms, which follows from the Church-Rosser theorem (@prop:ulc-unique-normal-form).
:::

::: lean prop:stlc-no-interpreter
:::

In the untyped calculus such a term $E$ exists for a computable coding, since that calculus computes every computable function. There the argument breaks down. The term $E\,\overline{d}\,\overline{d}$ need not have a normal form, and the equation $X =_\beta \mathit{succ}\,X$ has the solution $X = Y\,\mathit{succ}$, which has none. So a calculus in which every term normalizes cannot interpret itself, and a calculus that interprets itself has terms that do not normalize. Lean is total in this sense, since its checked definitions, other than `partial` and `unsafe` ones, must terminate, and its kernel is written outside Lean.

## The step to System T

The gap between the extended polynomials and the computable functions is filled in part by adding the natural numbers as a base type with a recursor, as in F4 ([[recursor|recursor]]). Gödel's System T has a base type $\mathbb{N}$ with the constants $0 : \mathbb{N}$ and $S : \mathbb{N} \to \mathbb{N}$, and for each type $A$ a constant $R_A : A \to (\mathbb{N} \to A \to A) \to \mathbb{N} \to A$ with the two steps
$$ R_A\,a\,g\,0 \to a, \qquad R_A\,a\,g\,(S\,n) \to g\,n\,(R_A\,a\,g\,n). $$
The predecessor is $R_{\mathbb{N}}\,0\,(\lambda n.\lambda r.n)$. Every primitive recursive function is definable, and with $R_{\mathbb{N} \to \mathbb{N}}$ so is the function of Ackermann, which grows faster than any of them. Tait's method still proves strong normalization (@exr:stlc-tait1967), and by the diagonal argument above, System T still does not define every computable function. Lean's `Nat.rec` is the recursor $R_A$ with a dependent type, and Chapter 8 derives it from the declaration of the inductive type.

::: check chk:stlc-expressive
1. Reduce $\mathit{zero}\,\overline{0}$ and $\mathit{zero}\,\overline{2}$ to normal form.
2. Which function is defined by $\lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.f x)\,x$? Is it an extended polynomial?
3. Why is the term $\lambda f{:}o \to o.f$ not a numeral, and which numeral is it η-equal to?
:::
