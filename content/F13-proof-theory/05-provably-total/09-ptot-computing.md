---
title: Computing
---

Can a computer say anything about functions that grow like this? Not much about their values. But the steps are simple, and for small arguments we can watch them. The package `examples/F13/fastgrowing` has the two hierarchies, the longest controlled sequences and the false path. It uses the codes of @sec:onot-computing and the names of @sec:gent-computing. All numbers of this chapter that are not worked out in the text come from its tests.

## The hierarchies

::: algorithm alg:ptot-hierarchy (The walk of Hardy with a limit) {lean="none: the program in examples/F13/fastgrowing checks it by tests"}
Input: a code $\alpha$, a number $n$ and a limit $L$. To compute $F_\alpha(n)$ begin with the code $\omega^\alpha$ in the place of $\alpha$.

1. Let $a = \alpha$, $m = n$ and $i = 0$.
2. If $a = 0$, stop with the value $m$.
3. If $i$ plus the number of terms of $a$ is larger than $L$, stop with the answer "too large".
4. If $a = b + 1$, replace $(a, m)$ by $(b, m + 1)$. If $a$ is a limit, replace $a$ by $a[m]$. Add 1 to $i$ and go to step 2.
:::

By @thm:ptot-hardy a value $m$ is the right one. In step 3 we may stop because each term needs at least one more step. The answer "too large" means that the walk has more than $L$ steps. It does not say that the walk is endless, and we know that it is not. Step 3 also protects the memory. The code $\omega^\omega[m]$ is short, but $\omega^3[m]$ has $m + 1$ terms, and without a limit such a code can fill the memory in one step.

```go file=examples/F13/fastgrowing/hierarchy.go region=hardy
// A State is a pair of a code and a number. The walk of Hardy goes from one state to the next.
type State struct {
    A Code
    N int
}

// Next is one step: from b+1 to b, and the number grows by 1; or from a limit a to a[n] with the same number n.
func (s State) Next() State {
    if ordinals.IsSucc(s.A) {
        return State{s.A[:len(s.A)-1], s.N + 1}
    }
    return State{ordinals.Step(s.A, s.N), s.N}
}

// Hardy returns H_a(n) of the hierarchy of Hardy (def:ptot-hardy) and the number of steps of the walk from (a, n) to the
// code 0. It answers ErrTooLarge if there are more than limit steps.
func Hardy(a Code, n, limit int) (value, steps int, err error) {
    s := State{a, n}
    for len(s.A) > 0 {
        if steps+len(s.A) > limit { // each term needs a step
            return 0, steps, ErrTooLarge
        }
        s = s.Next()
        steps++
    }
    return s.N, steps, nil
}
```

The walk needs at least $F_\alpha(n) - n$ steps, so it reaches only small values. For the larger ones the function `Fast` uses the formulas for $F_0$, $F_1$ and $F_2$ and repeats $F_2$ for $F_3$. The numbers are integers of any length, and the limit is the number of binary digits.

```go file=examples/F13/fastgrowing/hierarchy.go region=fast
// Fast returns F_a(n) of the fast-growing hierarchy (def:ptot-fast-growing) if this number has at most bits binary
// digits, and ErrTooLarge if it has more.
func Fast(a Code, n *big.Int, bits int) (*big.Int, error) {
    switch {
    case len(a) == 0: // F_0(n) = n + 1
        return fit(new(big.Int).Add(n, one), bits)
    case ordinals.Equal(a, ordinals.One): // F_1(n) = 2n + 1
        return fit(new(big.Int).Add(new(big.Int).Lsh(n, 1), one), bits)
    case ordinals.Equal(a, codeTwo): // F_2(n) = 2^(n+1) (n+1) - 1
        m := new(big.Int).Add(n, one)
        if !m.IsInt64() || m.Int64() >= int64(bits) {
            return nil, ErrTooLarge
        }
        return fit(m.Sub(m.Lsh(m, uint(m.Int64())), one), bits)
    case n.Sign() == 0: // F_a(0) = 1 for each a
        return big.NewInt(1), nil
    case ordinals.Equal(a, ordinals.Omega) && n.Cmp(two) <= 0: // F_ω(n) = F_{n+1}(n)
        return Fast(ordinals.At(a, int(n.Int64())), n, bits)
    case ordinals.Equal(a, ordinals.Nat(3)) && n.Cmp(two) <= 0: // n + 1 repetitions of F_2
        v, err := n, error(nil)
        for i := int64(0); i <= n.Int64() && err == nil; i++ {
            v, err = Fast(codeTwo, v, bits)
        }
        return v, err
    }
    return nil, ErrTooLarge // the value is at least F_3(3), and this has more than 2^69 binary digits
}

// fit returns v if it has at most bits binary digits.
func fit(v *big.Int, bits int) (*big.Int, error) {
    if v.BitLen() > bits {
        return nil, ErrTooLarge
    }
    return v, nil
}
```

What do the tests cover? For the codes with a norm of at most 5 they compare three ways to compute $F_\alpha(n)$: the function `Fast`, the three equations of the definition, and the walk of Hardy from $\omega^\alpha$. With $n \le 13$ for finite $\alpha$, $n \le 3$ for the other codes and 5000 equations as the limit there are 73 pairs $(\alpha, n)$ to compare. All three ways agree on them. For $\alpha \ge 3$ and a norm of at most 6 only four values with $1 \le n \le 2$ have at most $2^{30}$ binary digits: $F_3(1)$, $F_3(2)$, $F_\omega(1)$ and $F_\omega(2)$. The program computes $F_3(2)$ with all its digits and compares it with @eq:ptot-f3-of-2.

This is a tiny part of the hierarchy. The test of @thm:ptot-domination takes the codes with a norm of at most 5, $n \le 8$ and values with at most 5000 binary digits. This leaves 28 comparisons. For $\alpha \ge \omega + 1$ and $n \ge 1$ no test touches a value of $F_\alpha$. The table of $F_\alpha$ is not where a computer helps. It helps with the walks.

## The longest walks

The longest controlled sequence takes the largest allowed code in each step. So we need a function that finds the largest code $b < a$ with $N(b) \le m$. It keeps as many terms of $a$ as it can, makes the next exponent smaller, and fills the rest of the budget with the largest terms that fit.

```go file=examples/F13/fastgrowing/controlled.go region=controlled
// Below returns the largest code b < a with a norm of at most m. The code a is not 0.
func Below(a Code, m int) Code {
    for k := len(a) - 1; ; k-- { // keep the first k terms, and make the next exponent smaller
        front := a[:k:k]
        r := m - ordinals.Norm(front)
        switch {
        case r < 0:
            continue
        case r == 0 || len(a[k]) == 0:
            return front
        }
        return append(front, fill(Below(a[k], r-1), r)...)
    }
}

// fill returns the largest code with the first exponent e and a norm of at most r, where N(e) < r.
func fill(e Code, r int) Code {
    c := Code{e}
    for r -= 1 + ordinals.Norm(e); r > 0; r -= 1 + ordinals.Norm(e) {
        if ordinals.Norm(e) >= r {
            e = Below(e, r-1)
        }
        c = append(c, e)
    }
    return c
}

// Longest returns the longest sequence a > a_1 > a_2 > ... > a_l such that the norm of a_i is at most g(g(...g(n))) with i
// signs g (def:ptot-controlled). Each member is the largest one that is allowed. It gives up with ErrTooLarge if l is
// more than limit.
func Longest(a Code, g func(int) int, n, limit int) ([]Code, error) {
    var s []Code
    for len(a) > 0 {
        if len(s) == limit {
            return s, ErrTooLarge
        }
        n = min(g(n), limit+1) // a larger bound for the norm changes nothing below the limit
        a = Below(a, n)
        s = append(s, a)
    }
    return s, nil
}
```

The test compares `Below` with a search through all codes with a norm of at most 6. It also compares `Longest` with a search through all controlled sequences, for the starts with a norm of at most 5, the function $g(x) = x + 1$ and $n = 0, 1$. For larger $n$ there are too many sequences to look at, and we rely on the argument of @sec:ptot-controlled.

Look at the sequences from $\omega^2$ and from $\omega^\omega$ for $g(x) = x + 1$ and $n = 2$:
$$ \begin{aligned} & \omega^2 > \omega + 1 > \omega > 5 > 4 > \dots > 0 , \\ & \omega^\omega > \omega^2 > \omega \cdot 2 > \omega + 3 > \omega + 2 > \omega + 1 > \omega > 9 > 8 > \dots > 0 . \end{aligned} $$
The first one has 8 members, and the second one has 16. With $\omega^\omega$ the budget 3 is enough for $\omega^2$, and this code is not below $\omega^2$. While the second sequence goes down through the codes above $\omega$, the budget grows, and so the jump to a number is larger. For the start $\omega^\omega + 1$ the first member is $\omega^\omega$, and the budget is one larger when we leave it. The length goes from 16 to 184.

What happens if $g$ is faster? With $g(x) = 2x + 2$ the longest sequence from $\omega \cdot 2$ for $n = 1$ has 50 members, and with $g(x) = x + 1$ it has 5. By @thm:ptot-controlled the choice of a primitive recursive $g$ changes the code $\beta$ in the bound, but $\beta$ stays below $\varepsilon_0$.

## The false path

The last function follows the false path of @lem:ptot-false-path. The names, their last rules and their parts come from the package of Chapter 4.

```go file=examples/F13/fastgrowing/falsepath.go region=falsepath
// FalsePath goes up from a name h without cuts whose last sequent has the formula goal = ∃y A(y), where A has only
// bounded quantifiers, and else only false formulas with bounded quantifiers. At each rule it takes a premise with the
// same property. It stops at the first step for ∃ with a number k such that A(k) is true, and returns the names on the
// path and k (lem:ptot-false-path). It gives up with ErrTooLarge after limit steps.
func FalsePath(h *om.Name, goal *om.Formula, limit int) (path []*om.Name, k int, err error) {
    path = append(path, h)
    for range limit {
        r, n := h.Rule(), 0
        switch r.Kind {
        case om.ExR:
            if r.Main.Eq(goal) && om.Test(Instance(goal, r.K)) {
                return path, r.K, nil
            }
        case om.AndR:
            if om.Test(r.Main.A) {
                n = 1 // the first part is true, so the second one is false
            }
        case om.AllR:
            n, _ = om.Witness(cutelim.Not(r.Main)) // the least n with a false instance
        }
        h = h.Part(n)
        path = append(path, h)
    }
    return path, 0, ErrTooLarge
}
```

At each name the test checks the invariant of the lemma: the ordinal is smaller than the one before, and all formulas except the goal are false. It does this for the theorem of @ex:ptot-half with the inputs $0, 1, \dots, 6$ and for the ladder of @ex:ptot-ladder. These are two small theorems. For all other proofs in $\mathsf{PA}$ we have the lemma.

The false path is a program that comes out of a proof. This is the pattern of a larger subject: Chapter 7 turns proofs into programs by another method.

::: check chk:ptot-computing

1. `Hardy` answers "too large" for $\omega^3$, $n = 2$ and the limit 5000. What do you know about $F_3(2)$ from this answer?
2. In step 3 of @alg:ptot-hierarchy we count the terms of $a$. Why is it right that each term needs a step of its own?
3. Compute the largest code below $\omega^2$ with a norm of at most 5, first by hand and then with the rule of `Below`.
4. The false path for $n = 6$ in @ex:ptot-half has 119 names. A loop that tests $y = 0, 1, 2, \dots$ needs four tests. Why do we study the longer way?
:::
