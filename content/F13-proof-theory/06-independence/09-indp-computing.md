---
title: Computing
---

The processes of this chapter are easy to program and hopeless to run to the end. The programs show the first steps, all steps of the few short cases, and the ordinals, which stay small when the numbers do not. Each function has limits for the number of steps and for the size of numbers, and it answers "too large" when it meets one of them. There are three packages: `examples/F13/goodstein`, `examples/F13/hydra` and `examples/F13/largesets`. They use the codes of @sec:onot-computing. All numbers of this chapter that are not worked out in the text come from their tests.

## Goodstein sequences

The function `Ordinal` computes the code $o_b(m)$ from the digits of $m$ in base $b$, and it calls itself for the exponents. The function `Value` computes $v_b(\alpha)$ of @eq:indp-value. One step of the sequence uses both.

```go file=examples/F13/goodstein/goodstein.go region=sequence
// Sequence returns the terms of the sequence that starts with m in base b. It stops after the term 0. If more than
// steps steps are needed, or a number has more than bits binary digits, it returns the terms so far and ErrTooLarge.
func Sequence(b int, m *big.Int, steps, bits int) ([]Term, error) {
    out := []Term{{b, m, Ordinal(b, m)}}
    for i := 0; ; i++ {
        t := out[i]
        if t.Value.Sign() == 0 {
            return out, nil
        }
        if i == steps {
            return out, ErrTooLarge
        }
        v, err := Value(t.Base+1, t.Code, bits) // the base b becomes b + 1
        if err != nil {
            return out, err
        }
        v.Sub(v, big.NewInt(1))
        out = append(out, Term{t.Base + 1, v, Ordinal(t.Base+1, v)})
    }
}
```

With numbers one cannot come far. But a second function, `Next`, takes only the code of a term and its base. It makes the limit steps and the successor step of @lem:indp-step. The test compares `Next` with the numbers, for all $m$ from 1 to 299 and the bases 2, 3 and 4. It checks also that the code goes down in the step and that all coefficients are smaller than the base. For @thm:indp-cichon the test compares the last base with the function `Hardy` of Chapter 5. It takes the starts $m < 60$ in the bases 2 to 6. Of these 300 sequences, 90 end within 300 steps with numbers of at most 64 bits, and in all 90 cases the two values agree.

How does the program find the last base of the sequence from 4? It does not walk. Below $\omega^2$ there is a formula: a term $\omega$ is used up when the base goes from $x$ to $2x + 1$. So $k$ terms $\omega$ take the base $x$ to $2^k (x + 1) - 1$. With this the test goes from the base 23 to the base 402 653 183 with the code $\omega^2$. It does not write down the last base. It checks the two equations between numbers that give @eq:indp-last-base-four.

## Battles

::: algorithm alg:indp-hydra (A battle with the head on the right) {lean="none: the program in examples/F13/hydra checks it by tests"}
Input: a hydra $h$, a first stage $s$ and a limit $L$.

1. Let $n = s$.
2. If $h$ is only a root, stop with the value $n$.
3. If $n - s = L$, stop with the answer "too large".
4. Go from the root to the last child again and again, up to a head $x$. Let $p$ be its parent. Remove $x$.
5. If $p$ is not the root, let $q$ be the parent of $p$. Put $n$ copies of the branch at $p$ next to it at $q$.
6. Add 1 to $n$ and go to step 2.
:::

The number of steps is the value minus $s$. By @thm:indp-hydra-ends the loop ends without step 3 too. In the program a hydra is the list of its branches, and each branch is again a hydra. A head is given by the path that leads to it.

```go file=examples/F13/hydra/hydra.go region=cut
// Cut returns the hydra after the head at the given path is cut and n copies grow (def:indp-hydra).
func (h Hydra) Cut(path []int, n int) Hydra {
    i := path[0]
    out := append(Hydra{}, h[:i]...)
    switch {
    case len(path) == 1: // the head goes, and the caller makes the copies
    case len(path) == 2: // h is the grandparent: the damaged branch and n copies of it
        damaged := h[i].Cut(path[1:], n)
        for range n + 1 {
            out = append(out, damaged)
        }
    default:
        out = append(out, h[i].Cut(path[1:], n))
    }
    return append(out, h[i+1:]...)
}

// Right returns the path to the head on the right: always the last branch.
func (h Hydra) Right() []int {
    if len(h) == 0 {
        return nil
    }
    return append([]int{len(h) - 1}, h[len(h)-1].Right()...)
}

// Battle cuts the head on the right in each step, from the given stage on, until only the root is left. It returns the
// stage at that moment. The battle may take at most limit steps.
func Battle(h Hydra, stage, limit int) (end int, err error) {
    for ; len(h) > 0; stage++ {
        if limit == 0 {
            return 0, ErrTooLarge
        }
        h = h.Cut(h.Right(), stage)
        limit--
    }
    return stage, nil
}
```

The copies share the memory of the first one, because a cut never changes a branch and builds a new one. So a hydra with a million nodes can take little memory.

The tests check @eq:indp-right-cut for the codes with a norm of at most 5, the first stages 1 to 4 and the first 12 steps of each battle. They compare the last stage with the Hardy function for the 55 battles among them that end within 200 steps. They also look at all codes with a norm of at most 6. There each cut with 0 to 4 copies makes the ordinal smaller, and a hydra with another order of its branches has the same ordinal. For the table of shortest and longest battles a program looks at all choices of Hercules.

## Relatively large sets

To find all colourings without a relatively large homogeneous set we add one number after another. When the number $y$ comes, we colour its pairs with all smaller numbers in all ways. Then only the sets with the largest member $y$ are new. If one of them is homogeneous, has at least $m$ members and is relatively large, we give up this branch.

```go file=examples/F13/largesets/largesets.go region=search
// Pairs is a colouring of pairs of numbers below 64 with red and blue: the bit x of Pairs[y] says that {x, y} with
// x < y is red.
type Pairs []uint64

// Avoiding visits the colourings of the pairs of the numbers from n to top that have no relatively large set of one
// colour with at least m members. It stops when visit answers false.
func Avoiding(n, top, m int, visit func(Pairs) bool) {
    red, blue := make(Pairs, top+1), make(Pairs, top+1)
    var row func(y int) bool
    row = func(y int) bool { // colour the pairs whose larger member is y, then the later ones
        if y > top {
            return visit(red)
        }
        all := uint64(1)<<y - uint64(1)<<n
        for mask := all; ; mask = (mask - 1) & all {
            red[y], blue[y] = mask, all&^mask
            if !red.large(y, m) && !blue.large(y, m) && !row(y+1) {
                return false
            }
            if mask == 0 {
                return true
            }
        }
    }
    row(n)
}

// large says if some relatively large set with at least m members and the largest member y has all its pairs in c.
func (c Pairs) large(y, m int) bool {
    var grow func(left uint64, least, size int) bool
    grow = func(left uint64, least, size int) bool { // left has the numbers that fit to all members so far
        if size >= max(m, least) {
            return true
        }
        for rest := left; rest != 0; rest &= rest - 1 {
            x := bits.TrailingZeros64(rest) // the next member, below all members so far
            if grow(left&c[x], x, size+1) {
                return true
            }
        }
        return false
    }
    return grow(c[y], y, 1)
}
```

This gives the numbers of @ex:indp-small-intervals: 12 for the interval from 1 to 5, 24 from 2 to 7, 0 from 2 to 8, and 7230 from 3 to 9. For the intervals from 1 to 5 and from 2 to 6 a second program tries all $2^{10}$ colourings without any trick, and it finds the same numbers. The tree of @thm:indp-paris-harrington-true is behind this program. A branch of its search is a branch of the tree of bad colourings.

For the colouring of @sec:indp-paris-harrington there are functions `Difference` and `Colour`. The tests check the triples of @ex:indp-colours and the bound of @lem:indp-colouring. For $d = 1$ and $n = 2, 3$ they look at all homogeneous sets among 24 bases in a row, where the smallest member is one of the first 8 bases after $n$. For $d = 2$ they do this with 14 bases in a row and the first 4 bases. In these cases the bound holds. This is a check of the program and of our signs. The bases that matter for @thm:indp-paris-harrington are out of reach.

::: check chk:indp-computing

1. The function `Next` never sees the numbers of the sequence. What does it need to know besides the code?
2. In step 5 of @alg:indp-hydra, what happens if the copies are put at the left end of the branches of $q$? Is the ordinal affected? Is @eq:indp-right-cut?
3. The search for the interval from 3 to 9 finds 7230 colourings. How many colourings of the pairs of 7 numbers are there in all?
:::
