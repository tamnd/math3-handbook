---
title: Cofinality
---

Some subsets of an ordinal $\alpha$ reach to the top of $\alpha$, and others stop below it. The cofinality of $\alpha$ is the least order type of a subset that reaches the top.

::: definition def:cof-cofinal (Cofinal subset)
Let $\alpha$ be an ordinal. A subset $X \subseteq \alpha$ is a **cofinal subset** of $\alpha$ if for each $\beta < \alpha$ there is a $\gamma \in X$ with $\beta \le \gamma$. A function with values in $\alpha$ is cofinal in $\alpha$ if its range is a cofinal subset of $\alpha$.
:::

::: lean def:cof-cofinal
:::

So $X$ is cofinal in $\alpha$ when no element of $\alpha$ lies above all of $X$. The empty set is cofinal in $0$. If $\alpha = \beta + 1$, a subset of $\alpha$ is cofinal exactly when it contains $\beta$. If $\alpha$ is a limit, a subset $X$ is cofinal exactly when $\sup X = \alpha$.

::: definition def:cof-cofinality (Cofinality)
The **cofinality** of an ordinal $\alpha$, written $\operatorname{cf} \alpha$, is the least order type of a cofinal subset of $\alpha$.
:::

::: lean def:cof-cofinality
:::

The ordinal $\alpha$ is a cofinal subset of itself, so $\operatorname{cf} \alpha \le \alpha$. If $X$ is a cofinal subset of type $\operatorname{cf} \alpha$, the enumeration of $X$ in increasing order is a strictly increasing cofinal map from $\operatorname{cf} \alpha$ to $\alpha$.

::: example ex:cof-small (Small cofinalities)
1. $\operatorname{cf} 0 = 0$, since $\emptyset$ is cofinal in $0$.
2. $\operatorname{cf} (\beta + 1) = 1$, since $\{\beta\}$ is cofinal and a cofinal subset of $\beta + 1$ is not empty.
3. $\operatorname{cf} \omega = \omega$. A finite nonempty subset of $\omega$ has a greatest element $n$, and $n + 1$ lies above it. So each cofinal subset of $\omega$ is infinite, and its order type is $\omega$.
4. $\operatorname{cf} (\omega + \omega) = \omega$. The set $\{\omega + n : n < \omega\}$ is cofinal, and a finite set is not cofinal, as in part 3.
5. $\operatorname{cf} \omega_\omega = \omega$. The set $\{\omega_n : n < \omega\}$ is cofinal in $\omega_\omega$, since $\omega_\omega$ is the supremum of the $\omega_n$.
:::

@fig:cof-cofinal shows part 4. The ordinal $\omega + \omega$ has many cofinal subsets, and each of them has order type $\omega$ or more.

::: figure fig:cof-cofinal {fig=f3-cof-cofinal width=0.85}
The ordinal $\omega + \omega$. The points $\omega + 2n$, in colour, form a cofinal subset of order type $\omega$. The first block $\omega$ is not cofinal, because $\omega$ lies above all of it.
:::

A cofinal map need not be increasing. The next lemma turns any cofinal map into a cofinal subset of no larger type.

::: lemma lem:cof-any-map (A cofinal map gives a cofinal subset)
Let $\beta$ and $\alpha$ be ordinals. If a function $h : \beta \to \alpha$ is cofinal in $\alpha$, then $\operatorname{cf} \alpha \le \beta$.
:::

::: proof
Call $\xi < \beta$ a record if $h(\eta) < h(\xi)$ for each $\eta < \xi$, and let $R$ be the set of the records. The map $h$ is strictly increasing on $R$. So $h[R]$ has the order type of $R$, which is at most $\beta$, since $R \subseteq \beta$.

We show that $h[R]$ is cofinal in $\alpha$. Let $\gamma < \alpha$. Some $\xi$ has $h(\xi) \ge \gamma$, since $h$ is cofinal. Take the least such $\xi$. For each $\eta < \xi$ we have $h(\eta) < \gamma \le h(\xi)$, so $\xi$ is a record, and $h(\xi) \in h[R]$ lies at or above $\gamma$. So $\operatorname{cf} \alpha$ is at most the type of $h[R]$, and that is at most $\beta$.
:::

::: lean lem:cof-any-map
:::

::: proposition prop:cof-cof-cof (The cofinality is a cardinal)
Let $\alpha$ be an ordinal.

1. $\operatorname{cf} \alpha$ is a cardinal.
2. $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$.
3. If $\alpha$ is a limit, then $\operatorname{cf} \alpha \ge \omega$.
:::

::: proof
1. Let $\theta = \operatorname{cf} \alpha$, and let $f : \theta \to \alpha$ be strictly increasing and cofinal. Let $g : |\theta| \to \theta$ be a bijection. The map $f \circ g$ has the same range as $f$, so it is cofinal in $\alpha$, and @lem:cof-any-map gives $\theta \le |\theta|$. So $\theta = |\theta|$, and $\theta$ is a cardinal.
2. This is @exr:cof-cof-cof.
3. A finite nonempty subset of a limit $\alpha$ has a greatest element $\gamma$, and $\gamma + 1 < \alpha$ lies above it. So a cofinal subset of $\alpha$ is infinite.
:::

::: lean prop:cof-cof-cof
:::

For a cardinal $\kappa$, we write $\operatorname{cf} \kappa$ for the cofinality of $\kappa$ as an ordinal, the initial ordinal of Chapter 6. By part 1, $\operatorname{cf} \kappa$ is a cardinal, and $\operatorname{cf} \kappa \le \kappa$.

## Ordinals below epsilon zero

Each ordinal $\alpha < \varepsilon_0$ has a normal form (@thm:oar-cantor-normal-form), and the last term of the normal form gives the cofinality. Write a nonzero $\alpha$ as $\alpha = \beta + \omega^\gamma$, where $\omega^\gamma$ is one copy of the last term. If $\gamma = 0$, then $\alpha = \beta + 1$ is a successor, and $\operatorname{cf} \alpha = 1$. If $\gamma > 0$, then $\alpha$ is a limit, and these terms $\alpha[n]$ form a cofinal sequence:

$$\alpha[n] = \beta + \omega^\delta \cdot n \text{ if } \gamma = \delta + 1, \qquad \alpha[n] = \beta + \omega^{\gamma[n]} \text{ if } \gamma \text{ is a limit}.$$

For $\gamma = \delta + 1$, the ordinal $\omega^{\delta + 1} = \omega^\delta \cdot \omega$ is the supremum of the $\omega^\delta \cdot n$. For a limit $\gamma$, the ordinal $\omega^\gamma$ is the supremum of the $\omega^\xi$ with $\xi < \gamma$ (@def:oar-exponentiation), and the $\gamma[n]$ are cofinal in $\gamma$, by induction on $\gamma$. Addition is continuous in its right argument, so in both cases the $\alpha[n]$ are cofinal in $\alpha$. So $\operatorname{cf} \alpha = \omega$ for each limit $\alpha < \varepsilon_0$.

::: algorithm alg:cof-ordinal (Cofinality below epsilon zero)
Input: an ordinal $\alpha < \varepsilon_0$ in normal form. Output: $\operatorname{cf} \alpha$, and for a limit $\alpha$ the terms $\alpha[n]$ of a cofinal sequence.

1. If $\alpha = 0$, return $0$. If the last exponent of $\alpha$ is $0$, return $1$.
2. Otherwise return $\omega$. Compute $\alpha[n]$ by the two rules above, and apply them again to $\gamma$ when $\gamma$ is a limit.
:::

The Go code uses the package `cnf` of Chapter 5 for the normal forms.

```go file=examples/F3/cof/cof.go region=cof
// Cof returns the cofinality of a below ε₀: 0 for 0, 1 for a successor and ω for a limit.
func Cof(a cnf.Ord) cnf.Ord {
    switch {
    case a.IsZero():
        return cnf.Nat(0)
    case a.IsSucc():
        return cnf.Nat(1)
    default:
        return cnf.Omega()
    }
}

// Seq returns term n of a cofinal sequence of the limit a. Write a = β + ω^γ. Then term n is β + ω^δ·n when
// γ = δ + 1, and β + ω^(γ[n]) when γ is a limit, where γ[n] is term n of the sequence of γ.
func Seq(a cnf.Ord, n uint64) cnf.Ord {
    last := a[len(a)-1]
    beta := append(cnf.Ord{}, a[:len(a)-1]...)
    if last.Coef > 1 {
        beta = append(beta, cnf.Term{Exp: last.Exp, Coef: last.Coef - 1})
    }
    g := last.Exp
    if g.IsSucc() {
        if n == 0 {
            return beta
        }
        return cnf.Add(beta, cnf.Ord{{Exp: pred(g), Coef: n}})
    }
    return cnf.Add(beta, cnf.OmegaPow(Seq(g, n)))
}

// pred returns δ for a successor γ = δ + 1.
func pred(g cnf.Ord) cnf.Ord {
    d := append(cnf.Ord{}, g[:len(g)-1]...)
    if c := g[len(g)-1].Coef; c > 1 {
        d = append(d, cnf.Term{Coef: c - 1})
    }
    return d
}
```

For example, $\alpha = \omega^2 \cdot 3$ has $\beta = \omega^2 \cdot 2$ and $\gamma = 2$, so $\alpha[n] = \omega^2 \cdot 2 + \omega \cdot n$. For $\alpha = \omega^\omega$, $\alpha[n] = \omega^n$. The tests check the cofinality of the normal forms of Chapter 5. For 3000 random normal forms, they check that the terms $\alpha[n]$ lie below $\alpha$, increase, and pass each smaller random ordinal.

::: check chk:cof-cofinality
1. Find $\operatorname{cf} (\omega \cdot 3 + 2)$, $\operatorname{cf} \omega^2$ and $\operatorname{cf} (\omega^\omega + \omega^2)$.
2. Which subsets of $\omega + 1$ are cofinal?
3. Is the set of the even numbers cofinal in $\omega$? Is the set of the primes?
:::
