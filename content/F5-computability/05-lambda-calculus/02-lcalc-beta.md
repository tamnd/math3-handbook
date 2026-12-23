---
title: "β-reduction"
---

A term computes by applying its abstractions to their arguments, one application at a time.

::: definition def:lcalc-beta (β-reduction)
A **redex** is a term of the form $(\lambda x.\, M) N$, and its contractum is $M[N/x]$. A term $P$ reduces to $Q$ in one step, written $P \to_\beta Q$, when $Q$ is $P$ with one redex in it replaced by its contractum. **β-reduction** $P \twoheadrightarrow_\beta Q$ is the reflexive and transitive closure of $\to_\beta$: $Q$ is reached from $P$ in zero or more steps. β-conversion $P =_\beta Q$ is the least equivalence relation that contains $\to_\beta$.
:::

::: lean def:lcalc-beta
:::

The redex may sit anywhere in $P$, even under a $\lambda$. So $(\lambda x.\, x x) a \to_\beta a a$, and $(\lambda x y.\, x) a b \to_\beta (\lambda y.\, a) b \to_\beta a$ in $2$ steps.

A term with several redexes has several reducts. @fig:lcalc-reduction-graph draws all the terms that $(\lambda x.\, x x)((\lambda y.\, y) z)$ reduces to. Contracting the outer redex first copies the inner one, which must then be contracted twice.

::: figure fig:lcalc-reduction-graph {fig=f5-lcalc-reduction-graph width=1.0}
Left: the reduction graph of $(\lambda x.\, x x)((\lambda y.\, y) z)$, with $6$ terms and $7$ steps. Normal order, the left path, takes $3$ steps to $z z$, and applicative order takes $2$. Right: $\Omega = (\lambda x.\, x x)(\lambda x.\, x x)$ reduces only to itself, and $(\lambda x.\, y)\, \Omega$ reaches $y$ in one step by normal order, while applicative order reduces $\Omega$ for ever.
:::

## Normal forms

::: definition def:lcalc-normal-form (β-normal form)
A term is in **β-normal form** when it contains no redex. A term $M$ has a normal form $N$ when $M \twoheadrightarrow_\beta N$ and $N$ is in β-normal form.
:::

::: lean def:lcalc-normal-form
:::

A term in normal form is a finished result, such as $\lambda f x.\, f (f x)$ or $x (\lambda y.\, y)$. Not every term has one. The term
$$ \Omega = (\lambda x.\, x x)(\lambda x.\, x x) $$ {#eq:lcalc-omega}
is its own only reduct, so its reduction goes on for ever, like an endless loop. A term with a normal form may still have an endless reduction: $(\lambda x.\, y)\, \Omega$ gives $y$ in one step, or itself again and again.

## Strategies

A strategy chooses the redex to contract. Two are standard.

- *Normal order* contracts the leftmost outermost redex, the one that starts furthest left: functions before arguments.
- *Applicative order* contracts the leftmost of the redexes that contain no other redex: arguments before functions.

@fig:lcalc-reduction-graph compares them. Normal order is slower on some terms, but it finds a normal form whenever there is one (@thm:lcalc-standardization).

::: algorithm alg:lcalc-reduce (One step of reduction)
Input: a term $t$ and a strategy, normal or applicative. Output: the term after one step, or "normal" when $t$ is in β-normal form.

1. if $t = \lambda x.\, M$ and $M$ steps to $M'$, return $\lambda x.\, M'$
2. if $t = P Q$, the strategy is normal, and $P = \lambda x.\, M$, return $M[Q/x]$
3. if $t = P Q$, try one step in $P$, then one step in $Q$, and return the first that succeeds
4. if $t = P Q$ and $P = \lambda x.\, M$, return $M[Q/x]$
5. return "normal": $t$ is a variable, or no case applied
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

`Normalize` repeats the step up to a limit. A limit is needed, since no program decides whether a term has a normal form (@exr:lcalc-undecidable).

::: check chk:lcalc-beta
1. Reduce $(\lambda x y.\, y x) a (\lambda z.\, z)$ to normal form, and count the steps.
2. Which of $\lambda x.\, x x$, $x (\lambda y.\, y)\, z$ and $\lambda x.\, (\lambda y.\, y) x$ are in β-normal form?
:::
