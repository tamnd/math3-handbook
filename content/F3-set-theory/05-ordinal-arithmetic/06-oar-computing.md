---
title: Computing with normal forms
---

A normal form is a finite object when its tree is finite. Then a program can compare two ordinals, add them and multiply them, working on the trees and nothing else. This section gives the rules and the algorithms, and then finds the ordinal $\varepsilon_0$ where the trees stop being finite.

## Comparison

::: proposition prop:oar-normal-compare (Comparing normal forms)
Let $\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k$ and $\alpha' = \omega^{\beta'_1} \cdot c'_1 + \dots + \omega^{\beta'_m} \cdot c'_m$ be in Cantor normal form. Then $\alpha < \alpha'$ exactly when one of these holds:

1. the terms of $\alpha$ are the first $k$ terms of $\alpha'$, and $k < m$;
2. at the first index $i$ where the terms differ, $\beta_i < \beta'_i$, or $\beta_i = \beta'_i$ and $c_i < c'_i$.
:::

::: proof
Let $\delta$ be the sum of the terms that the two forms share at the start, so that $\alpha = \delta + \rho$ and $\alpha' = \delta + \rho'$. By part 3 of @prop:oar-add-laws, $\alpha < \alpha'$ exactly when $\rho < \rho'$. In case 1, $\rho = 0 < \rho'$. In case 2, let $\omega^\beta \cdot c$ and $\omega^{\beta'} \cdot c'$ be the leading terms of $\rho$ and $\rho'$. If $\beta < \beta'$, then @lem:oar-normal-bound gives $\rho < \omega^{\beta + 1} \le \omega^{\beta'} \le \rho'$. If $\beta = \beta'$ and $c < c'$, it gives $\rho < \omega^\beta \cdot (c + 1) \le \omega^\beta \cdot c' \le \rho'$. The two cases and their mirror images cover all pairs $\alpha \ne \alpha'$, so the converse holds too.
:::

So normal forms are compared like words in a dictionary, with the exponents compared by the same rule, one level down in the tree.

::: algorithm alg:oar-compare (Compare two normal forms)
1. for $i = 1, 2, \dots$ while both $\alpha$ and $\alpha'$ have an $i$-th term
2. | compare $\beta_i$ with $\beta'_i$ by this algorithm; if they differ, return the result
3. | if $c_i \ne c'_i$: return $\alpha < \alpha'$ when $c_i < c'_i$, and $\alpha > \alpha'$ otherwise
4. if $\alpha'$ has more terms: return $\alpha < \alpha'$
5. if $\alpha$ has more terms: return $\alpha > \alpha'$
6. return $\alpha = \alpha'$
:::

The package `examples/F3/cnf` stores an ordinal as the list of its terms, and each term as an exponent, which is again such a list, and a coefficient. The empty list is $0$. The function `Compare` is @alg:oar-compare:

```go file=examples/F3/cnf/cnf.go region=compare
for i := 0; i < len(a) && i < len(b); i++ {
    if c := Compare(a[i].Exp, b[i].Exp); c != 0 {
        return c // the larger leading exponent wins
    }
    if a[i].Coef != b[i].Coef {
        if a[i].Coef < b[i].Coef {
            return -1
        }
        return +1
    }
}
switch {
case len(a) < len(b):
    return -1 // a is an initial part of b
case len(a) > len(b):
    return +1
}
return 0
```

The recursion stops because each call goes one level down in the trees, and the trees are finite.

## Sum and product

The sum of two normal forms uses one more fact: a small ordinal on the left of a power of $\omega$ disappears.

::: lemma lem:oar-absorb (Absorption)
If $\xi < \omega^\gamma$, then $\xi + \omega^\gamma = \omega^\gamma$.
:::

::: proof
By part 6 of @prop:oar-add-laws, $\xi + \omega^\gamma \ge \omega^\gamma$; we prove $\le$ by induction on $\gamma$. For $\gamma = 0$, $\xi < 1$ gives $\xi = 0$. Let $\gamma = \delta + 1$. Then $\omega^\gamma = \omega^\delta \cdot \omega = \sup_n \omega^\delta \cdot n$, so $\xi < \omega^\delta \cdot n$ for some $n$. By part 7 of @prop:oar-add-laws,

$$
\xi + \omega^\gamma = \sup_m (\xi + \omega^\delta \cdot m) \le \sup_m \omega^\delta \cdot (n + m) = \omega^\gamma .
$$

Let $\gamma$ be a limit. Then $\xi < \omega^\delta$ for some $\delta < \gamma$, and the hypothesis gives $\xi + \omega^\eta = \omega^\eta$ for $\delta \le \eta < \gamma$. Taking the supremum over these $\eta$ gives $\xi + \omega^\gamma = \omega^\gamma$.
:::

::: lean lem:oar-absorb
:::

::: lemma lem:oar-normal-arith (Sum and product of normal forms)
Let $\alpha = \omega^{\beta_1} \cdot c_1 + \rho$ be in Cantor normal form, with $\rho < \omega^{\beta_1}$ the rest of its terms.

1. If $\beta < \beta_1$ and $c \ge 1$, then $\omega^\beta \cdot c + \omega^{\beta_1} = \omega^{\beta_1}$. So in a sum $\alpha + \alpha'$, each term of $\alpha$ with exponent below the leading exponent $\beta'$ of $\alpha'$ is absorbed, and a term with exponent $\beta'$ merges with the leading term of $\alpha'$: $\omega^{\beta'} \cdot c + \omega^{\beta'} \cdot c' = \omega^{\beta'} \cdot (c + c')$.
2. For a natural number $n \ge 1$, $\alpha \cdot n = \omega^{\beta_1} \cdot (c_1 n) + \rho$.
3. For $\beta \ge 1$, $\alpha \cdot \omega^\beta = \omega^{\beta_1 + \beta}$.
:::

::: proof
1. The term $\omega^\beta \cdot c$ is below $\omega^{\beta + 1} \le \omega^{\beta_1}$; apply @lem:oar-absorb. The terms of $\alpha$ below $\beta'$ add up to an ordinal below $\omega^{\beta'}$, by @lem:oar-normal-bound, so they are absorbed by $\omega^{\beta'}$, and by associativity by the leading term of $\alpha'$. The merge is left distributivity.
2. By induction on $n$. The case $n = 1$ is clear. Then $\alpha \cdot (n + 1) = \alpha \cdot n + \alpha = \omega^{\beta_1} \cdot (c_1 n) + \rho + \omega^{\beta_1} \cdot c_1 + \rho$, and $\rho + \omega^{\beta_1} \cdot c_1 = \omega^{\beta_1} \cdot c_1$ by part 1. Left distributivity gives $\omega^{\beta_1} \cdot (c_1 n + c_1) + \rho$.
3. By part 2 and @lem:oar-normal-bound, $\omega^{\beta_1} \cdot n \le \alpha \cdot n < \omega^{\beta_1 + 1}$ for each $n \ge 1$. Taking suprema, $\alpha \cdot \omega = \omega^{\beta_1} \cdot \omega = \omega^{\beta_1 + 1}$. For $\beta \ge 1$ write $\beta = 1 + \beta'$ by @thm:oar-division. Then $\alpha \cdot \omega^\beta = \alpha \cdot \omega \cdot \omega^{\beta'} = \omega^{\beta_1 + 1} \cdot \omega^{\beta'} = \omega^{\beta_1 + \beta}$, by part 2 of @prop:oar-exp-laws.
:::

::: lean lem:oar-normal-arith
:::

Part 1 gives the sum, and parts 2 and 3 with left distributivity give the product:

$$
\alpha \cdot (\omega^{\beta'_1} \cdot c'_1 + \dots + \omega^{\beta'_m} \cdot c'_m) = \alpha \cdot \omega^{\beta'_1} \cdot c'_1 + \dots + \alpha \cdot \omega^{\beta'_m} \cdot c'_m ,
$$

where each $\alpha \cdot \omega^{\beta'_i} \cdot c'_i$ is $\omega^{\beta_1 + \beta'_i} \cdot c'_i$, except that a last term with $\beta'_m = 0$ gives $\alpha \cdot c'_m$.

::: algorithm alg:oar-add (Sum of two normal forms)
1. if $\alpha' = 0$: return $\alpha$
2. let $\omega^{\beta'} \cdot c'$ be the leading term of $\alpha'$, and let $s$ be an empty list
3. for each term $\omega^\beta \cdot c$ of $\alpha$, in order
4. | if $\beta > \beta'$: append $\omega^\beta \cdot c$ to $s$
5. | if $\beta = \beta'$: append $\omega^{\beta'} \cdot (c + c')$ and the other terms of $\alpha'$ to $s$, and return $s$
6. | if $\beta < \beta'$: append the terms of $\alpha'$ to $s$, and return $s$
7. append the terms of $\alpha'$ to $s$, and return $s$
:::

::: algorithm alg:oar-mul (Product of two normal forms)
1. if $\alpha = 0$ or $\alpha' = 0$: return $0$
2. let $\omega^{\beta_1} \cdot c_1$ be the leading term of $\alpha$, and $\rho$ the rest of $\alpha$
3. set $p = 0$
4. for each term $\omega^\beta \cdot c$ of $\alpha'$, in order
5. | if $\beta = 0$: set $p = p + (\omega^{\beta_1} \cdot (c_1 c) + \rho)$, by @alg:oar-add
6. | else: set $p = p + \omega^{\beta_1 + \beta} \cdot c$, by @alg:oar-add
7. return $p$
:::

The exponent $\beta_1 + \beta$ in line 6 is a sum of normal forms, so @alg:oar-mul calls @alg:oar-add one level down. In Go:

```go file=examples/F3/cnf/cnf.go region=add
if b.IsZero() {
    return a
}
e := b[0].Exp
var s Ord
for _, t := range a {
    switch c := Compare(t.Exp, e); {
    case c > 0:
        s = append(s, t) // a term above the head of b survives
    case c == 0:
        s = append(s, Term{Exp: e, Coef: t.Coef + b[0].Coef})
        return append(s, b[1:]...)
    default:
        return append(s, b...) // the rest of a is absorbed by b
    }
}
return append(s, b...)
```

```go file=examples/F3/cnf/cnf.go region=mul
if a.IsZero() || b.IsZero() {
    return nil
}
var p Ord
for _, t := range b { // a · (ω^β₁·c₁ + ⋯) = a·ω^β₁·c₁ + ⋯, by left distributivity
    if t.Exp.IsZero() {
        // a · c = ω^α₁·(a₁·c) + the rest of a, for a natural c > 0
        q := append(Ord{{Exp: a[0].Exp, Coef: a[0].Coef * t.Coef}}, a[1:]...)
        p = Add(p, q)
    } else {
        // a · ω^β = ω^(α₁ + β): the lower terms of a are absorbed
        p = Add(p, Ord{{Exp: Add(a[0].Exp, t.Exp), Coef: t.Coef}})
    }
}
return p
```

::: example ex:oar-computing (A product)
Let $\alpha = \omega^2 + \omega$ and $\alpha' = \omega \cdot 2 + 3$. The leading term of $\alpha$ is $\omega^2$, and $\rho = \omega$. The term $\omega \cdot 2$ of $\alpha'$ gives $\omega^{2 + 1} \cdot 2 = \omega^3 \cdot 2$. The term $3$ gives $\omega^2 \cdot 3 + \omega$. So $\alpha \cdot \alpha' = \omega^3 \cdot 2 + \omega^2 \cdot 3 + \omega$. The tests of the package check this kind of result against the laws: they draw random normal forms and test associativity of both operations and left distributivity.
:::

## The ordinal $\varepsilon_0$

The trees of normal forms are finite as long as each exponent is smaller than the ordinal it belongs to. The first ordinal where this fails is a fixed point of $\beta \mapsto \omega^\beta$.

::: definition def:oar-epsilon-number (Epsilon number)
An **epsilon number** is an ordinal $\varepsilon$ with $\omega^\varepsilon = \varepsilon$.
:::

::: lean def:oar-epsilon-number
:::

The map $\beta \mapsto \omega^\beta$ is a normal function, by parts 4 and 7 of @prop:oar-exp-laws. So @thm:tfr-fixed-point says that it has fixed points above each ordinal, and that the least one is the supremum of the iterates of the map. The tower starts at $\omega$:

$$
e_0 = \omega , \qquad e_{n + 1} = \omega^{e_n} , \qquad \varepsilon_0 = \sup \{e_n : n < \omega\} .
$$ {#eq:oar-epsilon-zero}

So $\varepsilon_0$ is the limit of $\omega, \omega^\omega, \omega^{\omega^\omega}, \dots$, as @fig:oar-epsilon-tower shows.

::: figure fig:oar-epsilon-tower {fig=f3-oar-epsilon-tower width=0.9}
The tower $\omega$, $\omega^\omega$, $\omega^{\omega^\omega}$ and so on, drawn as marks on the line of ordinals that crowd toward $\varepsilon_0$. Each mark is $\omega$ raised to the mark before it. The first ordinal after all of them is $\varepsilon_0$, and $\omega^{\varepsilon_0} = \varepsilon_0$.
:::

::: proposition prop:oar-epsilon-zero (The least epsilon number)
1. $\omega^{\varepsilon_0} = \varepsilon_0$, and each epsilon number $\varepsilon$ has $\varepsilon_0 \le \varepsilon$.
2. If $0 < \alpha < \varepsilon_0$, the exponents in the Cantor normal form of $\alpha$ are smaller than $\alpha$.
3. So each ordinal below $\varepsilon_0$ is a finite tree of normal forms, as in @fig:oar-cnf-tree. Conversely, each finite tree in which the exponents at each node strictly decrease is the normal form of an ordinal below $\varepsilon_0$.
:::

::: proof
1. The ordinal $\varepsilon_0$ is a limit, and the $e_n$ are cofinal in it, so part 7 of @prop:oar-exp-laws gives $\omega^{\varepsilon_0} = \sup_n \omega^{e_n} = \sup_n e_{n + 1} = \varepsilon_0$. Let $\omega^\varepsilon = \varepsilon$. No natural number $n$ has $\omega^n = n$, so $\varepsilon \ge \omega = e_0$. If $e_n \le \varepsilon$, then $e_{n + 1} = \omega^{e_n} \le \omega^\varepsilon = \varepsilon$. So each $e_n \le \varepsilon$, and $\varepsilon_0 \le \varepsilon$.
2. Let $\beta_1$ be the leading exponent. Then $\omega^{\beta_1} \le \alpha$, and $\beta_1 \le \omega^{\beta_1}$ by part 6 of @prop:oar-exp-laws. If $\beta_1 = \alpha$, then $\omega^\alpha = \alpha$, an epsilon number below $\varepsilon_0$, which part 1 rules out. So the exponents are at most $\beta_1 < \alpha$.
3. By part 2, each exponent of $\alpha$ is smaller than $\alpha$, each of its exponents is smaller again, and so on. A descending sequence of ordinals is finite (@prop:wo-basic-facts), so each branch of the tree ends, and the tree is finite by induction on $\alpha$. For the converse, use induction on the height of the tree. The empty tree is $0$. If the exponents of a tree are below $\varepsilon_0$, there are finitely many of them, so all are below one $e_n$. Then @lem:oar-normal-bound puts the tree below $\omega^{\beta_1 + 1} \le \omega^{e_n} = e_{n + 1}$.
:::

::: lean prop:oar-epsilon-zero
:::

The next epsilon number $\varepsilon_1$ is the limit of $\varepsilon_0 + 1$, $\omega^{\varepsilon_0 + 1}$, $\omega^{\omega^{\varepsilon_0 + 1}}$, and so on. The normal form of $\varepsilon_0$ is $\omega^{\varepsilon_0}$, a tree that never ends. The package `examples/F3/cnf` knows only finite trees, so it stops below $\varepsilon_0$.

::: check chk:oar-computing
1. Compare $\omega^{\omega} \cdot 2 + 1$ with $\omega^{\omega + 1}$, and $\omega^3 \cdot 5 + \omega$ with $\omega^3 \cdot 5 + 7$.
2. Compute $(\omega^3 + \omega \cdot 2 + 1) + (\omega^2 \cdot 4 + 3)$ and $(\omega + 1) \cdot (\omega + 1) \cdot (\omega + 1)$.
3. Is $\omega^{\omega^{\omega^\omega}} + 1$ below $\varepsilon_0$? Is $\varepsilon_0 + 1$ an epsilon number?
:::
