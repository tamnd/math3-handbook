---
title: Computing
---

The sequence of @sec:soar-opening is computable, and its limit is not. What does one see if one computes the first stages? The programs are in `examples/F13/secondorder`. All numbers are exact fractions.

## The sums, and what the limit tells

::: algorithm alg:soar-specker (The sums, and a decision from the limit) {lean="none: the program in examples/F13/secondorder checks it by tests"}
Input: a numbered language of programs, a number $e$, a rational number $q$ with $|c - q| \le 2^{-e - 3}$ for the limit $c$ of the sums, and a largest stage. Output: whether program $e$ halts on $e$.

1. For $s = e, e + 1, e + 2, \dots$ compute $c_s$ (@eq:soar-specker): run the programs $0, \dots, s$ on their own numbers for $s$ steps.
2. Stop at the first $s$ with $c_s \ge q - 2^{-e - 2}$. If the largest stage is reached before, give an error.
3. Answer "yes" if program $e$ has halted within $s$ steps, and "no" if not.
:::

The proof of @prop:soar-specker shows that the answer is right. A language is anything that can run program number $e$ on the input $e$ for some steps and say whether it has halted.

```go file=examples/F13/secondorder/sum.go region=sum
// Sum is c_s: the sum of 2^(-e-1) over the programs e <= s that halt on e
// within s steps.
func Sum(l Language, s int) *big.Rat {
    must(l != nil && s >= 0, "no language, or the stage %d", s)
    c := new(big.Rat)
    for e := 0; e <= s; e++ {
        if _, halted := l.Run(e, s); halted {
            c.Add(c, pow(e+1))
        }
    }
    return c
}
```

```go file=examples/F13/secondorder/sum.go region=decide
// Decide says if program e halts on e. It needs a rational number q with
// |c - q| <= 2^(-e-3), where c is the limit of the sums. The stage is the
// one at which it stops. If limit is below e, no stage is tried and the
// answer is ErrLimit.
func Decide(l Language, e int, q *big.Rat, limit int) (halts bool, stage int, err error) {
    must(l != nil && e >= 0 && q != nil, "no language, no number, or program %d", e)
    low := new(big.Rat).Sub(q, pow(e+2))
    for s := e; s <= limit; s++ {
        if Sum(l, s).Cmp(low) >= 0 {
            _, halts = l.Run(e, s)
            return halts, s, nil
        }
    }
    return false, limit, ErrLimit
}
```

For the table of @ex:soar-eight-programs and the number $q = \frac{45}{64}$, `Decide` finds at stage 3 that program 1 does not halt. The program does not know where $q$ comes from. For a real language nobody can give it the right $q$ for each $e$.

## The register programs of F5

The numbering of F5 (@prop:rgm-numbering) gives a program to *each* number. So the sum has a gap only where a program does not halt, and not where a number has no meaning. The first gap comes late: the programs 0 to 21 halt within 3 steps, and $c_{21} = 1 - 2^{-22}$. Program 22 does not halt.

How do we know this? That a program has not halted within 1000 steps is no proof. In a table of numbers, "not yet" and "never" look the same. Among the programs 0 to 373 there are 36 that do not halt within 3 steps. For 35 of them the run comes back to an earlier state, with the same line and the same registers, so it goes round for ever. The one that remains is program 348. It adds 1 to register 1 and then goes back, again and again. No state comes twice, but we can read the program and see that it never halts. So for each of the 36 we have a reason. By @thm:halt-halting no program finds out for all programs whether there is one. And program 374 is a warning. It counts its own number down to 0, with two steps in each round, and it halts only after 749 steps.

## The tree up to a level

```go file=examples/F13/secondorder/tree.go region=kleene
// Kleene is the tree of the text. A node of length n decides, for each
// program e < n, on which side e is. It must be 1 if program e halts within n
// steps with output 0, and 0 if program e halts within n steps with output 1.
func Kleene(l Language) Tree {
    must(l != nil, "no language")
    return func(node string) bool {
        digits(node)
        n := len(node)
        for e := range n {
            out, halted := l.Run(e, n)
            if halted && (out == 0 && node[e] != '1' || out == 1 && node[e] != '0') {
                return false
            }
        }
        return true
    }
}
```

`Level` lists the nodes of one level. It refuses a set in which a string with at most $n$ digits is there without one of its initial segments. It does not look above level $n$. `Alive` gives the nodes of level $n$ that have an extension on a higher level $m$. For the table, all eight nodes of level 5 are alive if one looks from level 6. From level 7 only 00110, 00111, 01110 and 01111 are. So the answer depends on $m$, and for no $m$ can the program say that a node lies on a path.

For the register programs the tree is thin at first: the levels 0 to 9 have one node each, and the levels 10, 11 and 12 have two. The first programs all halt with output 0 or 1, except program 9. Its output is 2, and its digit is free.

::: check chk:soar-computing

1. What does `Decide` need from the caller that no program can compute?
2. A run of 1000 steps has not come to an end. What have you shown?
3. A node of level 5 has an extension on level 100. Does it lie on a path?
:::
