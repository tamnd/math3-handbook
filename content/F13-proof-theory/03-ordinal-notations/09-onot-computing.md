---
title: Computing
---

The package `ordinals` holds the codes of this chapter, and the programs of Chapters 4 to 6 use it. A code is stored as the list of its exponents, `type Code []Code`. So $0$ is the empty list, `Pow(a)` is $\omega^a$, and `Nat(n)` is the number $n$.

## The comparison

This is @alg:onot-compare, word for word:

```go file=examples/F13/ordinals/code.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:onot-compare).
func Compare(a, b Code) int {
    for i := 0; i < len(a) && i < len(b); i++ {
        if c := Compare(a[i], b[i]); c != 0 {
            return c // the first exponents that differ decide
        }
    }
    return cmp.Compare(len(a), len(b)) // one sum continues the other
}
```

The type also has values that are no codes, such as $1 + \omega$. The function `IsCode` finds them. The functions for the operations expect codes, and they return codes.

## The operations

::: algorithm alg:onot-arithmetic (Arithmetic of codes) {lean="none: planned in math3-lean with an own type of codes"}
Input: codes $\alpha$ and $\beta$ with the exponents $\alpha_1, \dots, \alpha_k$ and $\beta_1, \dots, \beta_l$, and a number $n$.

1. *Natural sum* $\alpha \oplus \beta$: while both lists have a term, move the larger one of the two first terms to the end of the result. Then add what is left.
2. *Ordinary sum* $\alpha + \beta$: if $\beta = 0$, return $\alpha$. Otherwise remove from the end of $\alpha$ all terms with $\alpha_i < \beta_1$, and add the terms of $\beta$.
3. *Ordinary product* $\alpha \cdot \beta$: if $\alpha = 0$, return $0$. Otherwise start with $0$. For $j = 1, \dots, l$ add $\alpha$ if $\beta_j = 0$, and add $\omega^{\alpha_1 + \beta_j}$ if $\beta_j > 0$, both with step 2.
4. *Norm* $N(\alpha)$: return $k + N(\alpha_1) + \dots + N(\alpha_k)$.
5. *Step* $\alpha[n]$: if $\alpha = 0$, return $0$. If $\alpha_k = 0$, remove the last term. If $\alpha_k$ is a successor $\eta + 1$, replace the last term by $n + 1$ terms $\omega^\eta$. If $\alpha_k$ is a limit, replace the last term by $\omega^{\alpha_k[n]}$.
:::

Step 1 is right because it is the merge of two sorted lists. Step 2 is @eq:onot-ordinary-sum. Step 3 uses that multiplication distributes over a sum on the right (part 3 of @prop:oar-mul-laws) and the product with one power, @lem:oar-normal-arith. Step 5 is @def:onot-fundamental-sequence, and the code of it is short:

```go file=examples/F13/ordinals/walk.go region=walk
// At returns a[n], the n-th member of the fundamental sequence of a limit a (def:onot-fundamental-sequence).
func At(a Code, n int) Code {
    k := len(a) - 1
    front, e := a[:k], a[k] // a = front + w^e
    if IsSucc(e) {
        return join(front, repeat(e[:len(e)-1], n+1))
    }
    return join(front, Pow(At(e, n)))
}

// Step goes one step down with the number n: from b+1 to b, and from a limit a to a[n]. The code 0 has no step, and Step
// returns it again.
func Step(a Code, n int) Code {
    switch {
    case IsSucc(a):
        return a[:len(a)-1]
    case IsLimit(a):
        return At(a, n)
    }
    return a
}

// Walk returns the walk down from a with the number n: a, its step, the next step, and so on to 0. It ends early after
// limit steps, since many walks are too long for any machine.
func Walk(a Code, n, limit int) []Code {
    w := []Code{a}
    for len(a) > 0 && len(w) <= limit {
        a = Step(a, n)
        w = append(w, a)
    }
    return w
}
```

The package has more: `Exp2` for the powers $2^\alpha$ of @exr:onot-two-power, `Otimes` for the product of @exr:onot-natural-product, and `Number` for the number of a code in @eq:onot-number.

## All codes of a given norm

A code of norm $n \ge 1$ has a first term $\omega^\xi$ and a rest $\rho$, with $N(\xi) + N(\rho) = n - 1$. So the lists for the norms $0, \dots, n - 1$ give the list for $n$: take each pair $\xi, \rho$ with the right norms, and keep it if $\rho = 0$ or $\xi$ is at least the first exponent of $\rho$. The function `Codes` does this and sorts the result. It gives the counts of @sec:onot-norm. A test compares them with a formula for rooted trees that does not use codes.

The tests take these lists as the supply of examples. For all triples of codes of norm at most 4 they check the laws in parts 1 to 3 of @prop:onot-natural-sum. For all pairs of norm at most 5 they check part 2 of @lem:onot-norm-step, and they check part 3 for the walks of at most 200 steps. A test like this is a good habit before one begins a proof. It shows at once that a bound is too weak: with $N(\beta) \le n + 2$ in the place of $N(\beta) \le n$, part 2 of the lemma fails already for $\beta = 2$, $\lambda = \omega$ and $n = 0$, since $\omega[0] = 1$.

::: check chk:onot-computing

1. Trace `Compare` for $\omega^2 + 1$ and $\omega^2 + \omega$. How many calls are there?
2. Which of the operations need the comparison of codes, and which do not?
3. Multiply $(\omega + 1) \cdot (\omega + 2)$ by step 3 of @alg:onot-arithmetic.
:::
