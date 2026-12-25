---
title: De Bruijn indices
---

Names of bound variables cause all the work of the last two sections: α-equivalence, renaming, and the convention that hides both. De Bruijn removed the names. A bound variable is written as a number that says which $\lambda$ binds it. Then α-equivalent terms are the same, and substitution needs no renaming.

## Indices

In the tree of a term, the path from a bound occurrence up to its $\lambda$ passes some other $\lambda$ nodes. Their number fixes the binder: $0$ for the nearest $\lambda$ above the occurrence, $1$ for the next one, and so on.

::: definition def:ulc-de-bruijn (De Bruijn index)
The terms with indices are defined by these rules: each natural number $i$ is a term, each variable $x$ is a term, and if $M$ and $N$ are terms, then $\lambda.M$ and $M N$ are terms. The translation $\ulcorner M \urcorner_\Gamma$ of a named term $M$ under a list $\Gamma = x_{n-1}, \dots, x_1, x_0$ of names, with $x_0$ the last, is defined by recursion on $M$:

1. $\ulcorner x \urcorner_\Gamma = i$ if $x = x_i$ and $x \neq x_k$ for all $k < i$, and $\ulcorner x \urcorner_\Gamma = x$ if $x$ is not in $\Gamma$;
2. $\ulcorner M N \urcorner_\Gamma = \ulcorner M \urcorner_\Gamma\, \ulcorner N \urcorner_\Gamma$;
3. $\ulcorner \lambda x.M \urcorner_\Gamma = \lambda.\ulcorner M \urcorner_{\Gamma, x}$.

The translation of $M$ is $\ulcorner M \urcorner = \ulcorner M \urcorner_{\varnothing}$, with the empty list. The number that replaces a bound occurrence is its **de Bruijn index**: the number of $\lambda$ nodes strictly between the occurrence and its binder.
:::

::: lean def:ulc-de-bruijn
:::

The list $\Gamma$ holds the names of the $\lambda$ nodes above the current place, the nearest one last. A free variable keeps its name. The indices start at $0$, as the indices of Lean do. De Bruijn himself started at $1$ [@debruijn1972]. For example,
$$ \ulcorner \lambda x.x(\lambda y.y x)z \urcorner = \lambda.0\,(\lambda.0\,1)\,z. $$
The first $x$ is under one $\lambda$, its own, so it gets $0$; the second $x$ is under $\lambda y$ and then $\lambda x$, so it gets $1$. @fig:ulc-de-bruijn shows this term and an α-equivalent one, with the same translation. More examples, as the package prints them:

```text
S = λx.λy.λz.xz(yz)   λ.λ.λ.2 0 (1 0)
K = λx.λy.x           λ.λ.1
Ω = (λx.xx)(λx.xx)    (λ.0 0) (λ.0 0)
λf.λx.f(fx)           λ.λ.1 (1 0)
λx.x(λy.xy)y          λ.0 (λ.1 0) y
```

::: figure fig:ulc-de-bruijn {fig=f7-ulc-de-bruijn width=1.0}
Left and right, the trees of $\lambda x.x(\lambda y.y x)z$ and $\lambda u.u(\lambda v.v u)z$, with their bindings. Middle, the tree of both with de Bruijn indices: each bound occurrence holds the number of $\lambda$ nodes between it and its binder, and the free $z$ keeps its name. Both terms translate to $\lambda.0\,(\lambda.0\,1)\,z$.
:::

## Shifting and substitution on indices

An index counts $\lambda$ nodes, so it changes when a term moves under a $\lambda$. If $N$ is put under one more $\lambda$, each index of $N$ that points out of $N$ must go up by $1$, and the indices that point to a $\lambda$ inside $N$ must stay. The shift does this.

::: definition def:ulc-shift (Shift and substitution on indices)
For integers $d$ and $c \ge 0$, the shift $\mathrm{shift}^d_c(M)$ adds $d$ to each index of $M$ that is at least the cutoff $c$:
$$ \mathrm{shift}^d_c(i) = \begin{cases} i + d & \text{if } i \ge c, \\ i & \text{if } i < c, \end{cases} \qquad \mathrm{shift}^d_c(x) = x, $$
$$ \mathrm{shift}^d_c(\lambda.M) = \lambda.\mathrm{shift}^d_{c+1}(M), \qquad \mathrm{shift}^d_c(M N) = \mathrm{shift}^d_c(M)\, \mathrm{shift}^d_c(N). $$
The substitution $M[j := N]$ of $N$ for the index $j$ is
$$ i[j := N] = \begin{cases} N & \text{if } i = j, \\ i & \text{if } i \neq j, \end{cases} \qquad x[j := N] = x, $$
$$ (\lambda.M)[j := N] = \lambda.(M[j + 1 := \mathrm{shift}^1_0(N)]), \qquad (M P)[j := N] = M[j := N]\; P[j := N]. $$
The step of β on indices is
$$ (\lambda.M)\, N \;\to\; \mathrm{shift}^{-1}_0\big(M[0 := \mathrm{shift}^1_0(N)]\big). $$ {#eq:ulc-beta-indices}
:::

::: lean def:ulc-shift
:::

Under $\lambda$ the cutoff rises by $1$, because the indices below it now point to binders inside the term. In the substitution, the index of the replaced variable rises by $1$ under each $\lambda$, and $N$ is shifted by $1$ to keep its free indices pointing out. In @eq:ulc-beta-indices the $\lambda$ disappears, so the indices of the body that pointed past it go down by $1$; the argument is shifted up first so that this lowering leaves it as it was. The following algorithm is these three definitions; @alg:ulc-parse gives the translation.

::: algorithm alg:ulc-subst (Shift and substitute on indices)
1. input: a term $M$ with indices, and $d, c$ for a shift, or $j, N$ for a substitution
2. shift: walk the tree of $M$; at an index $i \ge c$ write $i + d$; under a $\lambda$ go on with $c + 1$
3. substitute: walk the tree of $M$; at the index $j$ write $N$; under a $\lambda$ go on with $j + 1$ and $\mathrm{shift}^1_0(N)$
4. β: for $(\lambda.M) N$, return $\mathrm{shift}^{-1}_0(M[0 := \mathrm{shift}^1_0(N)])$
:::

::: lean alg:ulc-subst
:::

```go file=examples/F7/ulc/subst.go region=shift
// Shift adds d to each index of m that is at least the cutoff c. Indices
// below c are bound inside m and stay as they are.
func Shift(d, c int, m *Term) *Term {
    switch m.Kind {
    case Var:
        if m.Index >= c {
            return &Term{Kind: Var, Index: m.Index + d, Name: m.Name}
        }
        return m
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Shift(d, c+1, m.Body)}
    case App:
        return A(Shift(d, c, m.Fun), Shift(d, c, m.Arg))
    }
    return m
}

```

```go file=examples/F7/ulc/subst.go region=subst
// Subst replaces the index j in m by n. Under a λ the index of the same
// variable is j+1, and the free indices of n go up by 1.
func Subst(j int, n, m *Term) *Term {
    switch m.Kind {
    case Var:
        if m.Index == j {
            return n
        }
        return m
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Subst(j+1, Shift(1, 0, n), m.Body)}
    case App:
        return A(Subst(j, n, m.Fun), Subst(j, n, m.Arg))
    }
    return m
}

// Beta gives the result of applying λ.m to n: it puts n for the index 0 in
// the body m, and lowers the other free indices of the body by 1, since the λ
// is gone.
func Beta(m, n *Term) *Term {
    return Shift(-1, 0, Subst(0, Shift(1, 0, n), m))
}

```

The tests of the package print three cases. The step $(\lambda.\lambda.1\,0)\,y \to \lambda.y\,0$ is the step of @fig:ulc-capture, $(\lambda x.\lambda y.x y)\,y \to \lambda y'.y y'$, with no renaming: the free $y$ cannot be captured, since a bound variable has no name to clash with. And for $M = 0\,(\lambda.0\,1)\,z$, which has the index $0$ pointing out of it,
$$ \mathrm{shift}^1_0(M) = 1\,(\lambda.0\,2)\,z, \qquad M[0 := w] = w\,(\lambda.0\,w)\,z. $$

::: proposition prop:ulc-shift (Shifts compose)
For each term $M$ with indices and each $c \ge 0$:

1. $\mathrm{shift}^0_c(M) = M$;
2. $\mathrm{shift}^d_c(\mathrm{shift}^e_c(M)) = \mathrm{shift}^{d+e}_c(M)$ for $d, e \ge 0$;
3. $\mathrm{shift}^{-1}_c(\mathrm{shift}^1_c(M)) = M$.
:::

::: proof
By induction on $M$, for all $c$ at once, since the cutoff changes under $\lambda$. For an index $i$: in part 1, $i + 0 = i$. In part 2, if $i \ge c$ then $i + e \ge c$, so both sides are $i + e + d$; if $i < c$, both sides are $i$. In part 3, if $i \ge c$ then $i + 1 \ge c$, and the result is $i + 1 - 1 = i$; if $i < c$, neither shift changes $i$. A variable is unchanged by every shift. For $\lambda.M$ and $M N$ the induction hypothesis, with the cutoff $c + 1$ under the $\lambda$, gives the result.
:::

::: lean prop:ulc-shift
:::

## Back to names

To print a term with indices, each $\lambda$ needs a name again. The package keeps the name that each $\lambda$ had, as a hint. The translation back and forth is one algorithm.

::: algorithm alg:ulc-parse (Parse, translate and print) {lean="none: the algorithm reads and prints strings, and no parser or printer for terms is written in Lean yet"}
1. input: a named term $M$ as a string
2. parse $M$ into its tree, with the conventions on brackets of @sec:ulc-terms
3. translate the tree to indices by @def:ulc-de-bruijn, keeping the list $\Gamma$ of the names of the $\lambda$ nodes above the current place
4. to print a term with indices, walk its tree with a list of the names given to the $\lambda$ nodes above
5. at a $\lambda$ take its hint, and add a prime while the hint is the name of a variable that occurs in the body and is bound outside this $\lambda$ or free
6. at an index $i$ print the name number $i$ from the end of the list
:::

```go file=examples/F7/ulc/term.go region=toindex
// ToIndex translates a named term to indices. A variable bound by the k-th
// enclosing λ, counted from 0 at the nearest, gets the index k; a free
// variable keeps its name.
func ToIndex(m *Named) *Term { return toIndex(m, nil) }

func toIndex(m *Named, env []string) *Term {
    switch m.Kind {
    case Var:
        for k := len(env) - 1; k >= 0; k-- {
            if env[k] == m.Name {
                return &Term{Kind: Var, Index: len(env) - 1 - k, Name: m.Name}
            }
        }
        return F(m.Name)
    case Lam:
        return LN(m.Name, toIndex(m.Body, append(env[:len(env):len(env)], m.Name)))
    }
    return A(toIndex(m.Fun, env), toIndex(m.Arg, env))
}

```

```go file=examples/F7/ulc/term.go region=tonamed
// ToNamed translates a term with indices back to names. Each λ takes its hint
// (or x when it has none), with primes added until the name differs from
// every name that the body uses for another variable, free or bound
// outside. So no variable is captured, and ToIndex(ToNamed(m)) equals m.
func ToNamed(m *Term) *Named { return toNamed(m, nil) }

func toNamed(m *Term, env []string) *Named {
    switch m.Kind {
    case Var:
        if m.Index >= len(env) {
            panic(fmt.Sprintf("loose index %d", m.Index))
        }
        return NVar(env[len(env)-1-m.Index])
    case Free:
        return NVar(m.Name)
    case Lam:
        x := m.Name
        if x == "" {
            x = "x"
        }
        used := outside(m.Body, 0, env)
        for used[x] {
            x += "'"
        }
        return NLam(x, toNamed(m.Body, append(env[:len(env):len(env)], x)))
    }
    return NApp(toNamed(m.Fun, env), toNamed(m.Arg, env))
}

// outside gives the names that the body of a λ at depth d prints for the
// variables it does not bind itself.
func outside(m *Term, d int, env []string) map[string]bool {
    out := map[string]bool{}
    var walk func(m *Term, d int)
    walk = func(m *Term, d int) {
        switch m.Kind {
        case Var:
            if k := m.Index - d - 1; k >= 0 && k < len(env) {
                out[env[len(env)-1-k]] = true
            }
        case Free:
            out[m.Name] = true
        case Lam:
            walk(m.Body, d+1)
        case App:
            walk(m.Fun, d)
            walk(m.Arg, d)
        }
    }
    walk(m, d)
    return out
}

```

The test `TestRoundTrip` checks, on the twenty terms of @sec:ulc-strategies, that a printed term reads back as itself and that the translation to names and back gives the same term with indices.

::: theorem thm:ulc-de-bruijn (Names and indices) {lean="none: only part 1 is in reach; part 2, that substitution commutes with the de Bruijn translation, needs a long proof over the two syntaxes"}
1. For named terms $M$ and $N$, $M =_\alpha N$ if and only if $\ulcorner M \urcorner = \ulcorner N \urcorner$.
2. Substitution commutes with the translation: for named terms $M$, $N$ and a variable $x$,
$$ \ulcorner M[x := N] \urcorner = \mathrm{shift}^{-1}_0\big(\ulcorner M \urcorner_{x}[0 := \mathrm{shift}^1_0(\ulcorner N \urcorner)]\big). $$
:::

Part 2 says that the step $(\lambda x.M) N \to M[x := N]$ on names and the step @eq:ulc-beta-indices on indices give the same term. So the theory of the next sections can be done in either form.

::: proof
We prove part 1 and leave part 2 to @exr:ulc-de-bruijn-proof. We prove, by induction on the size of $M$, that $M =_\alpha N$ if and only if $\ulcorner M \urcorner_\Gamma = \ulcorner N \urcorner_\Gamma$, for all lists $\Gamma$ at once. Variables and applications follow from clauses 1 and 2 of @def:ulc-alpha and @def:ulc-de-bruijn. For $\lambda x.P$ and $\lambda y.Q$, let $z$ be a variable that occurs in neither term nor in $\Gamma$. Renaming a bound variable and its occurrences to a variable that occurs nowhere does not change the indices, so
$$ \ulcorner \lambda x.P \urcorner_\Gamma = \lambda.\ulcorner P \urcorner_{\Gamma, x} = \lambda.\ulcorner P\{z/x\} \urcorner_{\Gamma, z}, $$
and the same for $\lambda y.Q$. So the translations are equal if and only if $\ulcorner P\{z/x\} \urcorner_{\Gamma, z} = \ulcorner Q\{z/y\} \urcorner_{\Gamma, z}$, which by the induction hypothesis holds if and only if $P\{z/x\} =_\alpha Q\{z/y\}$, that is, by clause 3 of @def:ulc-alpha, if and only if $\lambda x.P =_\alpha \lambda y.Q$.
:::

The test `TestSubstNamedAgrees` checks part 2 of @thm:ulc-de-bruijn for all terms $M$ up to size $5$ with free variables among $x$ and $y$, for four choices of $N$. De Bruijn wrote the indices for Automath, one of the first proof checkers [@debruijn1972], the same de Bruijn of the [[de-bruijn-criterion|de Bruijn criterion]] of F4. Lean's kernel (@def:tac-proof-kernel) stores a bound variable as `bvar i`, with the index $i$ of this section, and a free variable as `fvar` with a unique name. This mix of indices for bound variables and names for free ones is called locally nameless.

```lean
import Lean
open Lean Elab Term Meta in
#eval show TermElabM Unit from do
  let e ← instantiateMVars (← elabTerm (← `(fun (f : Nat → Nat) (x : Nat) => f x)) none)
  IO.println (repr e.bindingBody!.bindingBody!)
```

```text
Lean.Expr.app (Lean.Expr.bvar 1) (Lean.Expr.bvar 0)
```

The names `f` and `x` are kept only as hints for printing, as in the package; the body `f x` is `app (bvar 1) (bvar 0)`.

::: check chk:ulc-de-bruijn
1. Translate $\lambda x.\lambda y.y x$ and $\lambda f.\lambda x.f(f x)$ to indices.
2. Translate $\lambda.\lambda.0\,(1\,0)$ back to names.
3. Compute $\mathrm{shift}^2_1(\lambda.0\,1\,2)$.
:::
