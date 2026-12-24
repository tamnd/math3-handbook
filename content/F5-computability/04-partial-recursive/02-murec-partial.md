---
title: "Partial recursive functions"
---

The rules of Chapter 3 apply to partial functions as they stand, once we say where the results are defined. With the notation $\simeq$ of @def:rgm-partial-function, composition and primitive recursion read
$$ h(x) \simeq g(f_1(x), \dots, f_l(x)), \qquad h(x, 0) \simeq f(x), \quad h(x, y + 1) \simeq g(x, y, h(x, y)). $$ {#eq:murec-rules}

::: proposition prop:murec-composition-partial (Domains of the rules)
Let $f$, $g$, $f_1, \dots, f_l$ be partial functions of the right numbers of arguments.

1. The composite $h = g \circ (f_1, \dots, f_l)$ is defined at $x$ exactly when every $f_i(x)$ is defined and $g$ is defined at $(f_1(x), \dots, f_l(x))$.
2. The recursion $h = \operatorname{Rec}(f, g)$ is defined at $(x, y)$ exactly when $f(x)$ is defined and $g(x, z, h(x, z))$ is defined for every $z < y$. Then $h(x, z)$ is defined for every $z \le y$: the domain of $h(x, \cdot)$ is an initial segment of $\mathbb{N}$.
3. The minimization $h(x) = \mu y \, [\, f(x, y) = 0 \,]$ is defined at $x$ exactly when there is a $y$ with $f(x, y) = 0$ and $f(x, z)$ defined for all $z < y$.
:::

::: proof
Part 1 is the meaning of $\simeq$ for a composite. For part 2, induction on $y$: $h(x, 0) \simeq f(x)$ is defined when $f(x)$ is, and $h(x, y + 1)$ is defined when $h(x, y)$ is and $g$ is defined at $(x, y, h(x, y))$. Part 3 is @def:murec-minimization.
:::

::: lean prop:murec-composition-partial
:::

In part 1 the composite is undefined when some $f_i(x)$ is undefined, even when $g$ does not use that argument: $\operatorname{zero}(f(x))$ is undefined where $f$ is. This is the rule a program follows. It computes every argument before it calls $g$, as the macro of @prop:rgm-macro does.

::: definition def:murec-partial-recursive (Partial recursive function)
The **partial recursive functions** are the partial functions $\mathbb{N}^k \rightharpoonup \mathbb{N}$, for $k \ge 1$, in the smallest class that contains the initial functions $\operatorname{zero}$, $\operatorname{succ}$ and $\operatorname{proj}^k_i$ of @def:prec-initial and is closed under composition, primitive recursion and minimization. The domains are those of @prop:murec-composition-partial.
:::

::: lean def:murec-partial-recursive
:::

As in Chapter 3, a function is partial recursive exactly when some term denotes it. The terms are those of Chapter 3 with one more rule, $\operatorname{Mu}(f)$, for $\mu y \, [\, f(x, y) = 0 \,]$, where $f$ has $k + 1 \ge 2$ arguments. We do not need the constant recursion $\operatorname{Rec}(a, g)$ of Chapter 3. Since $\operatorname{zero}$ and the projections take at least one argument, a recursion in one argument can carry a dummy first argument, as the term for $\operatorname{pred}$ in the package `mu` does.

::: definition def:murec-total-recursive (Total recursive function)
A **total recursive function** is a partial recursive function that is total. A predicate is *recursive* when its indicator function is total recursive.
:::

::: lean def:murec-total-recursive
:::

Many books say *recursive function* for total recursive function, and *recursive set* for a set with a recursive indicator function. Every primitive recursive function is total recursive, since the rules of Chapter 3 are among the rules here. The Ackermann-Péter function is total recursive by the search at the end of @sec:murec-minimization, and not primitive recursive. So the total recursive functions are a larger class.

## Examples

::: proposition prop:murec-inverse (Inverse of an increasing function)
Let $f \colon \mathbb{N} \to \mathbb{N}$ be total recursive and strictly increasing.

1. The partial function $f^{-1}(y) = \mu x \, [\, f(x) = y \,]$ is partial recursive. It is defined exactly on the range of $f$, and there $f(f^{-1}(y)) = y$.
2. The range of $f$ is a recursive set. If $f$ is primitive recursive, the range is a primitive recursive set.
:::

::: proof
1. The function $(y, x) \mapsto |f(x) - y|$ is total recursive, and $f^{-1}$ is its minimization. A strictly increasing $f$ is one-to-one, so $f^{-1}(y)$ is the unique $x$ with $f(x) = y$ when there is one, and undefined otherwise.
2. A strictly increasing $f$ satisfies $f(x) \ge x$, by induction on $x$. So $f(x) \ge y$ for $x = y$, and the search $g(y) = \mu x \, [\, f(x) \ge y \,]$ stops at some $x \le y$. Then $y$ is in the range of $f$ exactly when $f(g(y)) = y$, since $f(x) < y$ for $x < g(y)$ and $f(x) > f(g(y))$ for $x > g(y)$. The search is bounded by $y$, so for a primitive recursive $f$ it is the bounded minimization of @def:prec-bounded-minimization, and the test is primitive recursive.
:::

::: lean prop:murec-inverse
:::

For $f(x) = x^2$ this gives the exact square root on the squares. For $f(n) = p_n$, the $n$-th prime of @prop:prec-nth-prime, it gives the index of a prime, $\mu n \, [\, p_n = y \,]$, defined on the primes.

The next example shows a partial recursive function that nobody can yet compute by hand. Goldbach's conjecture says that every even number $2n \ge 4$ is a sum of two primes. Let
$$ \gamma(x) = \mu n \, [\, n \ge 2 \text{ and } 2n \text{ is not the sum of two primes} \,]. $$ {#eq:murec-goldbach}
The predicate in the brackets is primitive recursive, with quantifiers bounded by $2n$. So $\gamma$ is partial recursive. It does not depend on $x$: either it is the constant function whose value is $n$, where $2n$ is the least counterexample, or it is the empty function, as the conjecture claims. Both are partial recursive, and nobody knows which one $\gamma$ is. A definition by a search tells us that a function is partial recursive. It does not tell us its domain.

## Evaluation with a budget

The recursion of @alg:prec-eval by itself cannot evaluate a term with $\mu$, since the evaluation may run for ever. The evaluator of the package carries a budget of calls. When the budget runs out it reports "undefined so far": the value may be undefined, or it may need a larger budget, and no budget tells the two apart.

::: algorithm alg:murec-eval (Evaluate a partial recursive term with a budget)
Input: a term $t$ of $k$ arguments, $x \in \mathbb{N}^k$ and a budget $b$. Output: $t(x)$, or "undefined so far".

1. if $b = 0$, report "undefined so far"; otherwise take $1$ from $b$
2. for an initial function, a composition or a recursion, do as @alg:prec-eval, and pass "undefined so far" up as soon as a part reports it
3. for $\operatorname{Mu}(f)$: for $y = 0, 1, 2, \dots$ evaluate $f(x, y)$ with what is left of $b$; pass "undefined so far" up, and return the first $y$ with the value $0$
:::

```go file=examples/F5/mu/mu.go region=eval
// Eval returns t(x) when the evaluation needs at most *budget calls, one
// for each application of an initial function or a rule, and takes the calls
// from *budget. It returns ok = false, "undefined so far", when the budget
// runs out; the value is then undefined or needs a larger budget.
func (t *Term) Eval(budget *int, x ...int) (v int, ok bool) {
    if *budget == 0 {
        return 0, false
    }
    *budget--
    switch t.Kind {
    case KZero:
        return 0, true
    case KSucc:
        return x[0] + 1, true
    case KProj:
        return x[t.I-1], true
    case KComp:
        ys := make([]int, len(t.Sub)-1)
        for j, f := range t.Sub[1:] {
            if ys[j], ok = f.Eval(budget, x...); !ok {
                return 0, false
            }
        }
        return t.Sub[0].Eval(budget, ys...)
    case KRec:
        k := len(x) - 1
        h, ok := t.Sub[0].Eval(budget, x[:k]...)
        for y := 0; ok && y < x[k]; y++ {
            h, ok = t.Sub[1].Eval(budget, append(append([]int{}, x[:k]...), y, h)...)
        }
        return h, ok
    default: // KMu: try y = 0, 1, 2, ... in turn
        for y := 0; ; y++ {
            v, ok := t.Sub[0].Eval(budget, append(append([]int{}, x...), y)...)
            if !ok {
                return 0, false
            }
            if v == 0 {
                return y, true
            }
        }
    }
}
```

Each call takes one unit of the budget, so the loop of step 3 ends: either some $f(x, y)$ is $0$ or the budget runs out. If $t(x)$ is defined, some budget is large enough, namely the number of calls that the evaluation makes. If $t(x)$ is undefined, every budget runs out. So the set of $(x, b)$ for which the evaluator returns a value is decidable, and $t(x)$ is defined exactly when some $b$ is in it. Chapter 8 makes this shape, "defined when some search succeeds", into a class of sets.

The integer square root of @fig:murec-search, $\operatorname{Mu}(\operatorname{sq})$ with $\operatorname{sq}(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$ built from addition, multiplication and $\mathbin{\dot -}$, gives $3$ at $x = 10$ with a budget of $604$ calls, and reports "undefined so far" with $603$. The term $\operatorname{Mu}(\operatorname{succ} \circ \operatorname{proj}^2_1)$, for $\mu y \, [\, x + 1 = 0 \,]$, reports "undefined so far" for every budget.

::: check chk:murec-partial
1. Let $f$ be undefined everywhere. Where are $\operatorname{proj}^2_1(x, f(x))$ and $\operatorname{Rec}(\operatorname{proj}^1_1, f')(x, y)$ defined, where $f'(x, z, w) \simeq f(w)$?
2. Use @prop:murec-inverse to decide whether $50$ is a value of $x \mapsto x^2 + 1$.
3. Why can no budget tell "undefined" from "needs more calls"?
:::
