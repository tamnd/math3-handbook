---
title: "Combinators"
---

Schönfinkel showed in 1924 that bound variables can be removed: two fixed terms and application suffice.

A **combinator** is a closed λ-term. Three of them have names:
$$ \mathsf{I} = \lambda x.\, x, \qquad \mathsf{K} = \lambda x y.\, x, \qquad \mathsf{S} = \lambda x y z.\, x z (y z). $$ {#eq:lcalc-ski}
$\mathsf{K}$ makes constant functions, and $\mathsf{S}$ applies two functions to the same argument and the first result to the second.

*Combinatory logic* is the calculus whose terms are built from $\mathsf{S}$, $\mathsf{K}$ and variables by application, with no $\lambda$, and whose only steps are
$$ \mathsf{K}\, a\, b \to a, \qquad \mathsf{S}\, a\, b\, c \to a c (b c), $$ {#eq:lcalc-weak}
applied anywhere in a term. This is weak reduction. It needs no substitution and no renaming. Read as λ-terms by @eq:lcalc-ski, each weak step is two or three β-steps.

::: theorem thm:lcalc-bracket (Bracket abstraction)
For a term $c$ of combinatory logic and a variable $x$, define $[x]\, c$ by
$$ [x]\, x = \mathsf{S}\, \mathsf{K}\, \mathsf{K}, \qquad [x]\, c = \mathsf{K}\, c \ \text{ if } x \text{ does not occur in } c, \qquad [x]\, (c\, d) = \mathsf{S}\, ([x]\, c)\, ([x]\, d) \ \text{ otherwise}. $$
Then $x$ does not occur in $[x]\, c$, and $([x]\, c)\, a$ reduces by weak steps to $c[a/x]$ for every term $a$.
:::

::: proof
By induction on $c$: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a \to \mathsf{K}\, a\, (\mathsf{K}\, a) \to a$, and $\mathsf{K}\, c\, a \to c = c[a/x]$ when $x$ is not in $c$. For $c\, d$ containing $x$: $\mathsf{S}\, ([x]\, c)\, ([x]\, d)\, a \to ([x]\, c)\, a\, (([x]\, d)\, a)$, which reduces to $c[a/x]\, d[a/x] = (c\, d)[a/x]$ by the induction hypothesis.
:::

::: lean thm:lcalc-bracket
:::

So $[x]$ does the work of $\lambda x$, and a λ-term is translated from the inside out by @alg:lcalc-ski. Read as a λ-term, the translation is β-equal to the original (@exr:lcalc-bracket-beta). So every λ-definable function is defined by a term built from $\mathsf{S}$ and $\mathsf{K}$ by application.

::: algorithm alg:lcalc-ski (Translate into combinators)
Input: a λ-term $M$. Output: a term of combinatory logic with the same free variables.

1. if $M$ is a variable, return it
2. if $M = P N$, return the translation of $P$ applied to the translation of $N$
3. if $M = \lambda x.\, N$, translate $N$ to $c$, and return $[x]\, c$ by the three rules of @thm:lcalc-bracket, tried in order
:::

```go file=examples/F5/lambda/ski.go region=ski
// Bracket returns [x] c, a term with no x such that ([x] c) a reduces to
// c with a for x (thm:lcalc-bracket): [x] x = S K K, [x] c = K c when x
// does not occur in c, and [x] (c d) = S ([x] c) ([x] d).
func Bracket(x string, c *CL) *CL {
    switch {
    case c.Op == 'v' && c.Name == x:
        return CApp(CS, CK, CK)
    case !c.occurs(x):
        return CApp(CK, c)
    }
    return CApp(CS, Bracket(x, c.F), Bracket(x, c.A))
}
```

The translation is short to write and long to run. $\mathsf{K}$ becomes $\mathsf{S}\, (\mathsf{K}\, \mathsf{K})\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, with $6$ letters, $c_2$ has $24$, $\mathsf{S}$ has $39$ and $\mathsf{succ}$ has $45$ (@fig:lcalc-ski). A fourth rule, $[x]\, (c\, x) = c$ when $x$ is not in $c$, shortens the output, but then the result equals $M$ only up to the η-rule $\lambda x.\, c x = c$.

::: figure fig:lcalc-ski {fig=f5-lcalc-ski width=1.0}
Left: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, x$ reaches $x$ in $2$ weak steps. Right: the tree of the translation of $c_2 = \lambda f x.\, f (f x)$ into $\mathsf{S}$ and $\mathsf{K}$, with $24$ leaves. Applied to $f$ and $x$ it reaches $f (f x)$ in $21$ leftmost outermost weak steps.
:::

Weak reduction is not β-reduction: $\mathsf{S}\, \mathsf{K}$ is in weak normal form, but as a λ-term it reduces to $\lambda y z.\, z$. Some functional languages compile programs to $\mathsf{S}$ and $\mathsf{K}$ and reduce graphs of them.

::: check chk:lcalc-combinators
1. Compute $[x]\, (y\, x)$ and $[x]\, (x\, y)$, and check each on an argument $a$.
2. Reduce $\mathsf{S}\, (\mathsf{K}\, a)\, (\mathsf{K}\, b)\, c$ by weak steps.
:::
