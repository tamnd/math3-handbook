---
title: β and η
---

This section defines the steps of computation. The step β applies a function to its argument. The step η removes a $\lambda$ that adds nothing. A term in which no step applies is in normal form, and the section ends with terms that have no normal form.

## Reduction

A β-redex is a term $(\lambda x.M) N$, and its contractum is $M[x := N]$. A step contracts one redex anywhere in a term.

::: definition def:ulc-beta-eta (β-reduction and η-reduction)
1. The relation $\to_\beta$ is the least relation on terms with $(\lambda x.M) N \to_\beta M[x := N]$ for all $x$, $M$ and $N$, and closed under the three rules: if $M \to_\beta M'$, then $M N \to_\beta M' N$, $N M \to_\beta N M'$ and $\lambda x.M \to_\beta \lambda x.M'$. A step $M \to_\beta M'$ is a β-step.
2. $M \twoheadrightarrow_\beta N$ when there is a sequence $M = M_0 \to_\beta M_1 \to_\beta \dots \to_\beta M_n = N$ with $n \ge 0$; this is β-reduction in zero or more steps. The relation $=_\beta$ is the least [[equivalence-relation|equivalence relation]] that contains $\to_\beta$.
3. **η-reduction** is the relation $\to_\eta$ defined in the same way from the steps $\lambda x.M x \to_\eta M$ for $x \notin \operatorname{FV}(M)$. We write $\to_{\beta\eta}$ for a step of either kind, and $\twoheadrightarrow_\eta$ and $\twoheadrightarrow_{\beta\eta}$ for zero or more steps.
4. **βη-conversion** is the least equivalence relation $=_{\beta\eta}$ that contains $\to_{\beta\eta}$.

A term with no β-redex is in β-normal form, or normal form for short; this is the [[normal-form|normal form]] of F4 for the rule β. A term $N$ in normal form with $M \twoheadrightarrow_\beta N$ is a normal form of $M$.
:::

::: lean def:ulc-beta-eta
:::

If $M \to_\beta N$, then $N$ is a one-step reduct of $M$, and if $M \twoheadrightarrow_\beta N$, then $N$ is a reduct of $M$.

The rule η says that a function is fixed by its values: $\lambda x.M x$ sends each $N$ to $M N$, as $M$ does. The condition $x \notin \operatorname{FV}(M)$ matters: $\lambda x.x x$ is not an η-redex, since $M$ would be $x$, and removing $\lambda x$ would set the bound $x$ free. On indices, the η-redex is $\lambda.M\,0$ with the index $0$ not free in $M$, and its contractum is $\mathrm{shift}^{-1}_0(M)$. The [[definitional-equality|definitional equality]] of Lean (@def:typ-definitional-equality) applies a `fun` to its argument, which is β, and Lean's kernel also checks terms up to η. So `rfl` proves both of the following equations.

```lean
example (f : Nat → Nat) : (fun x => f x) = f := rfl
example : (fun (x : Nat) => (fun (y : Nat) => y) x) = (fun (y : Nat) => y) := rfl
```

Lean accepts both lines with no message.

The package names the place of a subterm by its path from the root: `f` for the function of an application, `a` for its argument and `b` for the body of a $\lambda$. `Redexes` lists the paths of the redexes from left to right, by the place of their first symbol, and `Contract` contracts the redex at a path.

```go file=examples/F7/ulc/reduce.go region=contract
// Contract contracts the redex at the path p of m, and gives the new term.
func Contract(m *Term, p Path) *Term {
    if p == "" {
        if IsBetaRedex(m) {
            return Beta(m.Fun.Body, m.Arg)
        }
        if IsEtaRedex(m) {
            return Shift(-1, 0, m.Body.Fun)
        }
        panic("no redex at the path")
    }
    switch p[0] {
    case 'f':
        return A(Contract(m.Fun, p[1:]), m.Arg)
    case 'a':
        return A(m.Fun, Contract(m.Arg, p[1:]))
    }
    return &Term{Kind: Lam, Name: m.Name, Body: Contract(m.Body, p[1:])}
}

```

The term $M = (\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ has three β-redexes: $M$ itself at the root, $(\lambda y.y)x$ at the path `fba`, and $(\lambda z.z)w$ at the path `a`. `ExampleContract` contracts them one after the other, first the one at `fba`, then the one at `a`, then the one at the root (the empty path), and prints each new term with its path:

```text
fba (λx.xx)((λz.z)w)
a (λx.xx)w
 ww
```

The reduction graph of a term is the set of the terms that it reaches, with the steps between them. The graph of $M$ has $10$ terms, and @fig:ulc-opening is the graph of $(\lambda x.x x)((\lambda y.y)z)$, with $6$ terms. With η, `Reducts` finds more steps. `ExampleReducts_eta` prints the terms that each term reaches in one β-step or η-step:

```text
λx.(λy.fy)x -> λy.fy
λx.(λy.y)x -> λy.y
λx.λy.fxy -> λx.fx
λx.xx ->
```

The first term has three steps: η at the root, β inside, and η on the inner $\lambda y.f y$. All three give the same term up to α, which the package prints once. The same holds for the second, where both steps give $\lambda y.y$. The third has one η-step, inside the outer $\lambda$. The last term has no step, since $\lambda x.x x$ is not an η-redex.

## Normal forms and normalization

::: definition def:ulc-normalizing (Normalizing terms)
A term $M$ is **weakly normalizing** if it has a normal form. It is **strongly normalizing** if there is no infinite sequence $M = M_0 \to_\beta M_1 \to_\beta M_2 \to_\beta \cdots$. WN and SN are the sets of the weakly and of the strongly normalizing terms. For $M \in \mathrm{SN}$, $\nu(M)$ is the length of the longest reduction of $M$.
:::

::: lean def:ulc-normalizing
:::

A strongly normalizing term is weakly normalizing: a reduction that cannot go on for ever stops, at a normal form. For $M \in \mathrm{SN}$ the number $\nu(M)$ exists, since a term has finitely many redexes, so the reductions of $M$ form a finitely branching tree with no infinite path, and such a tree is finite (@exr:ulc-nu). A strongly normalizing term can still have a large graph and long reductions. The term $(\lambda f.\lambda x.f(f x))(\lambda f.\lambda x.f(f x))$ computes $2^2$ in the coding of numbers by terms that the Link section at the end of this chapter recalls. It has $12$ terms in its reduction graph and $\nu = 6$. The function `Longest` of the package computes $\nu$ by a search of the graph. In the table, $S = \lambda x.\lambda y.\lambda z.x z(y z)$ and $K = \lambda x.\lambda y.x$, two of the combinators of Curry, the closed terms that he took as the basic functions [@curry1958].

```text
(λx.xx)((λy.y)z)               6 terms   ν = 3
(λx.x((λy.y)x))((λz.z)w)      10 terms   ν = 4
S K K                          9 terms   ν = 5
(λx.xx)(λy.(λz.z)y)            8 terms   ν = 4
```

Not every term has a normal form. The term $\omega = \lambda x.x x$ applies its argument to itself, and $\Omega = \omega\,\omega$ applies it to itself.

::: proposition prop:ulc-omega (Terms with no normal form)
1. $\Omega = (\lambda x.x x)(\lambda x.x x)$ has exactly one β-step, $\Omega \to_\beta \Omega$, so it is not weakly normalizing.
2. $(\lambda x.y)\,\Omega$ is weakly normalizing and not strongly normalizing.
3. $(\lambda x.x x x)(\lambda x.x x x)$ has exactly one reduction. It does not stop, and the sizes of its terms are $13, 20, 27, \dots$, so no term repeats.
:::

::: proof
1. The only redex of $\Omega$ is $\Omega$ itself, since the two $\lambda$-terms $\lambda x.x x$ are in normal form. Its contractum is $(x x)[x := \lambda x.x x] = \Omega$. So every reduction of $\Omega$ is $\Omega \to_\beta \Omega \to_\beta \cdots$, and never reaches a normal form.
2. Contracting the root gives $y[x := \Omega] = y$, a normal form. Contracting $\Omega$ inside gives the term back, so $(\lambda x.y)\,\Omega \to_\beta (\lambda x.y)\,\Omega \to_\beta \cdots$ is an infinite reduction.
3. Let $D = \lambda x.x x x$, of size $6$, and let $T_k = D D D \cdots D$ with $k + 2$ copies of $D$, brackets to the left, so that $T_0 = D D$ and $T_{k+1} = T_k D$. The term $D$ is in normal form, so the only redex of $T_k$ is its first $D D$. Contracting it gives $(x x x)[x := D] = D D D$ in place of $D D$, so $T_k \to_\beta T_{k+1}$, and this is the only step of $T_k$. So the only reduction of $T_0$ is $T_0 \to_\beta T_1 \to_\beta T_2 \to_\beta \cdots$. The size of $T_k$ is $13 + 7k$, and no $T_k$ is in normal form.
:::

::: lean prop:ulc-omega
:::

@fig:ulc-omega draws the graphs of $\Omega$ and $(\lambda x.y)\,\Omega$, and that of $K I \Omega$, where $I = \lambda x.x$: it reaches $\lambda x.x$ in two steps, and each of its first two terms has a step to itself.

::: figure fig:ulc-omega {fig=f7-ulc-omega width=1.0}
Three reduction graphs with loops. Left, $\Omega$ reduces only to itself, so it has no normal form. Middle, $(\lambda x.y)\,\Omega$ reaches the normal form $y$ in one step, but it also has an infinite reduction round its loop. Right, $(\lambda x.\lambda y.x)(\lambda x.x)\,\Omega$ reaches $\lambda x.x$ in two steps, and its first two terms have loops. The boxes of the normal forms have their own colour, and the loops have another.
:::

A program that reduces $\Omega$ sees the same term again and can stop. The reduction of $(\lambda x.x x x)(\lambda x.x x x)$ never repeats a term, so this test does not help there. No test works for all terms: Church proved that no algorithm decides whether a term has a normal form [@church1936a], and F5 takes up this question as part of computability.

::: check chk:ulc-beta-eta
1. Reduce $(\lambda x.\lambda y.y x)\,a\,(\lambda z.z)$ to normal form.
2. Is $\lambda x.(\lambda y.y)x$ an η-redex? Is $\lambda x.f x x$?
3. Is $K I \Omega$ weakly normalizing? Strongly normalizing?
:::
