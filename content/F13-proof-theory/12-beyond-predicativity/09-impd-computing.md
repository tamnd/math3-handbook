---
title: "Computing with notations"
---

The names with $\Omega$ were made with an uncountable ordinal. A program sees only signs. How does it find the smaller of two names?

::: algorithm alg:impd-compare (Which notation is smaller?) {lean="none: planned in math3-lean on the notations as an inductive type"}
Input: notations $a$ and $b$. Output: smaller, equal or larger.

1. Go through the terms of $a$ and $b$ from the left until two terms $s$ and $t$ differ.
2. If one sum ends before, it is the smaller one. If both end, they are equal.
3. If $s$ and $t$ begin with the same sign, compare their arguments.
4. If $s = \omega^c$ and $t$ is $\Omega$ or $\psi(d)$, compare $c$ with $t$. The other case is the mirror image.
5. If one of them is $\psi(d)$ and the other one is $\Omega$, then $\psi(d)$ is smaller.
:::

These are the rules of @def:impd-notation. With them we can also decide whether $\psi(a)$ is a notation: compare $a$ with each $b$ such that $\psi(b)$ is in $K(a)$.

```go file=examples/F13/collapse/collapse.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:impd-compare).
func Compare(a, b Notation) int {
    for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
        if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
            return c // the first terms that differ decide
        }
    }
    return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two terms. Omega and each psi(b) are fixed points of the power of w.
func compareTerms(s, t Term) int {
    switch {
    case s.kind == t.kind:
        return Compare(s.arg, t.arg)
    case s.kind == power:
        return Compare(s.arg, single(t)) // w^a against t = w^t
    case t.kind == power:
        return Compare(single(s), t.arg)
    default:
        return cmp.Compare(s.kind, t.kind) // psi(b) < Omega
    }
}

// Normal tells if psi(a) is a notation: each psi(b) that occurs in a outside of any other psi has b < a.
func Normal(a Notation) bool {
    for _, b := range outer(a) {
        if Compare(b, a) >= 0 {
            return false
        }
    }
    return true
}

// outer returns the arguments b of all psi(b) that occur in a outside of any other psi.
func outer(a Notation) []Notation {
    var list []Notation
    for _, t := range a.terms {
        switch t.kind {
        case psi:
            list = append(list, t.arg)
        case power:
            list = append(list, outer(t.arg)...)
        }
    }
    return list
}
```

The function `outer` lists these $b$. So a program can count the notations of each size.

| size | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| notations | 1 | 3 | 10 | 38 | 159 | 693 | 3148 | 14654 |

The 14 notations up to size 2 are, in their order,
$$ \begin{gathered} 0, \; 1, \; 2, \; \omega, \; \psi(0), \; \psi(0) + 1, \; \psi(0) \cdot 2, \; \psi(1), \; \psi(\psi(0)), \; \psi(\Omega), \\ \Omega, \; \Omega + 1, \; \Omega + \psi(0), \; \Omega \cdot 2 . \end{gathered} $$
The tests sort all 904 notations up to size 5 and compare each pair again. For names below $\Gamma_0$ there is a second test. By @thm:impd-psi-values each notation below $\psi(\Omega^\Omega)$ has a code of @sec:pdic-codes. Up to size 7 there are 10985 of them, and both programs put them in the same order.

A second program computes stages (@def:impd-inductive-definition). Its input is a finite list of rules. In each round it adds the conclusions whose premises are all in, until nothing new comes in. For the rumor up to 30 it finds 12 numbers, and the largest one, 28, comes in at round 4.

::: check chk:impd-computing

1. Which three notations have the size 1?
2. Follow @alg:impd-compare for $\psi(\Omega)$ and $\omega^{\psi(1) + 1}$.
3. Why do two different notations never get the answer "equal"?
:::
