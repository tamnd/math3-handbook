---
title: "β-reduction"
---

A term computes by applying its abstractions to their arguments. One such application is one step, and a computation is a sequence of steps that ends when no abstraction is applied any more.

::: definition def:lcalc-beta (β-reduction)
A **redex** is a term of the form $(\lambda x.\, M) N$, and its contractum is $M[N/x]$. A term $P$ reduces to $Q$ in one step, written $P \to_\beta Q$, when $Q$ is $P$ with one redex in it replaced by its contractum. **β-reduction** $P \twoheadrightarrow_\beta Q$ is the reflexive and transitive closure of $\to_\beta$: $Q$ is reached from $P$ in zero or more steps. β-conversion $P =_\beta Q$ is the least equivalence relation that contains $\to_\beta$.
:::

The redex may sit anywhere in $P$: under a $\lambda$, on the left of an application or on the right. So $\lambda z.\, (\lambda x.\, x) z \to_\beta \lambda z.\, z$. Some examples:

- $(\lambda x.\, x x) a \to_\beta a a$: the function that applies its argument to itself;
- $(\lambda x y.\, x) a b \to_\beta (\lambda y.\, a) b \to_\beta a$, in $2$ steps: the first of two arguments;
- $(\lambda x y.\, x) y \to_\beta \lambda y'.\, y$, in $1$ step, with the renaming of @eq:lcalc-subst.

A term may contain several redexes, and then it has several reducts. @fig:lcalc-reduction-graph draws all the terms that $(\lambda x.\, x x)((\lambda y.\, y) z)$ reduces to: $6$ terms joined by $7$ steps, all ending in $z z$. Contracting the outer redex first copies the inner redex, which must then be contracted twice. Contracting the inner one first does the work once.

::: figure fig:lcalc-reduction-graph {fig=f5-lcalc-reduction-graph width=1.0}
Left: the reduction graph of $(\lambda x.\, x x)((\lambda y.\, y) z)$, with $6$ terms and $7$ steps. Normal order, the outer path, takes $3$ steps to $z z$, and applicative order takes $2$. Right: $\Omega = (\lambda x.\, x x)(\lambda x.\, x x)$ reduces only to itself, and $(\lambda x.\, y)\, \Omega$ reaches $y$ in one step by normal order, while applicative order reduces $\Omega$ for ever.
:::

## Normal forms

::: definition def:lcalc-normal-form (β-normal form)
A term is in **β-normal form** when it contains no redex. A term $M$ has a normal form $N$ when $M \twoheadrightarrow_\beta N$ and $N$ is in β-normal form.
:::

A term in normal form is a finished result: no step applies to it. The variables, $\lambda x.\, x$ and $\lambda f x.\, f (f x)$ are in normal form, and so is $x (\lambda y.\, y)$, whose applied part is a variable. Not every term has a normal form. The term
$$ \Omega = (\lambda x.\, x x)(\lambda x.\, x x) $$ {#eq:lcalc-omega}
is a redex whose contractum is $\Omega$ again, and it is its only reduct. So every reduction of $\Omega$ goes on for ever, the way a program with an endless loop does. There are worse terms: $(\lambda x.\, x x x)(\lambda x.\, x x x)$ grows at each step.

A term that has a normal form may still have an endless reduction. In $(\lambda x.\, y)\, \Omega$ the outer redex throws its argument away, and one step gives $y$. Contracting $\Omega$ instead, again and again, never ends. The order in which redexes are chosen matters.

## Strategies

A strategy chooses the redex to contract. Two are standard. Of two redexes in a term, one may lie inside the other, or they lie apart, and then one is to the left of the other in the written term.

- *Normal order* contracts the leftmost outermost redex: the redex that starts furthest left. It applies a function before its arguments are reduced.
- *Applicative order* contracts the leftmost innermost redex: the leftmost of the redexes that contain no other redex. It reduces the arguments of a function before it applies the function.

On $(\lambda x.\, x x)((\lambda y.\, y) z)$, normal order takes the $3$ steps of the outer path in @fig:lcalc-reduction-graph, and applicative order takes $2$. On $(\lambda x.\, y)\, \Omega$, normal order stops after $1$ step and applicative order never stops. Applicative order is how most programming languages evaluate a call: arguments first. Normal order is slower on some terms, but @thm:lcalc-standardization proves that it finds a normal form whenever there is one.

::: algorithm alg:lcalc-reduce (One step of reduction)
Input: a term $t$ and a strategy, normal or applicative. Output: the term after one step, or "normal" when $t$ is in β-normal form.

1. if $t = \lambda x.\, M$, reduce $M$ one step, and return $\lambda x.\, M'$, or "normal"
2. if $t = P Q$, the strategy is normal, and $P = \lambda x.\, M$, return $M[Q/x]$
3. if $t = P Q$, try one step in $P$, then one step in $Q$, and return the first that succeeds
4. if $t = P Q$ and $P = \lambda x.\, M$, return $M[Q/x]$; otherwise return "normal"
:::

```go file=examples/F5/lambda/reduce.go region=reduce
// Step contracts one redex of t, chosen by s, and reports false when t is
// in β-normal form. A redex is a term (λx. M) N, and its contractum is M
// with N for x.
func Step(t *Term, s Strategy) (*Term, bool) {
    switch t.Kind {
    case KLam:
        if b, ok := Step(t.F, s); ok {
            return Lam(t.Name, b), true
        }
    case KApp:
        if s == Normal && t.F.Kind == KLam {
            return inst(t.F.F, 0, t.A), true
        }
        if f, ok := Step(t.F, s); ok {
            return App(f, t.A), true
        }
        if a, ok := Step(t.A, s); ok {
            return App(t.F, a), true
        }
        if t.F.Kind == KLam {
            return inst(t.F.F, 0, t.A), true
        }
    }
    return t, false
}
```

The two strategies differ only in when they contract a redex at the top: before looking inside it, or after. `Normalize` repeats the step up to a limit, and reports whether a normal form was reached. A limit is needed, since no program decides whether a term has a normal form (@exr:lcalc-undecidable).

::: check chk:lcalc-beta
1. Reduce $(\lambda x y.\, y x) a (\lambda z.\, z)$ to normal form, and count the steps.
2. Which of $\lambda x.\, x x$, $x (\lambda y.\, y)\, z$ and $\lambda x.\, (\lambda y.\, y) x$ are in β-normal form?
3. Why does $(\lambda x.\, y)\, \Omega =_\beta y$ hold, although $\Omega$ has no normal form?
:::
