---
title: Computing
---

This chapter says "a machine can check it" many times. Here is the machine, for the two smallest systems of the chapter: the calculus of sums from @sec:hilp-opening and the true equations of $\mathsf{PRA}$ between numerals from @sec:hilp-arithmetization.

## The checker

::: algorithm alg:hilp-check (Checking a derivation)
Input: a list of lines. Each line has an equation $t = u$, the name of a rule, and the numbers of the lines that the rule uses.

Output: "correct", or the first line that does not follow.

1. For each line, look up the equations of the lines that it names. If one of these numbers is not smaller than the number of the line itself, stop and report the line.
2. Compare the equation of the line with the pattern of the rule. If it does not fit, stop and report the line.
3. After the last line, answer "correct".
:::

A term is a tree with the signs $0$, $S$ and $+$ at its nodes, and `Same` compares two trees sign by sign. The function `follows` has one case for each of the eight rules. The checker does not count signs $S$ and does not know what a number is.

```go file=examples/F13/checker/check.go region=check
// Check tests a derivation of the calculus. It returns nil if each line follows by its rule from earlier lines.
func Check(d []Line) error {
    for i, l := range d {
        var p []Eq // the premises of line i
        for _, j := range l.From {
            if j < 0 || j >= i {
                return fmt.Errorf("line %d uses line %d", i, j)
            }
            p = append(p, d[j].Eq)
        }
        if !follows(l.Rule, p, l.Eq) {
            return fmt.Errorf("line %d: %v does not follow by %s", i, l.Eq, l.Rule)
        }
    }
    return nil
}

// follows decides whether the equation e comes from the premises p by one rule.
func follows(rule string, p []Eq, e Eq) bool {
    l, r := e.L, e.R
    switch {
    case rule == "refl" && len(p) == 0:
        return Same(l, r)
    case rule == "sym" && len(p) == 1:
        return Same(l, p[0].R) && Same(r, p[0].L)
    case rule == "trans" && len(p) == 2:
        return Same(l, p[0].L) && Same(p[0].R, p[1].L) && Same(r, p[1].R)
    case rule == "succ" && len(p) == 1:
        return Same(l, S(p[0].L)) && Same(r, S(p[0].R))
    case rule == "left" && len(p) == 1:
        return l.Op == '+' && Same(l.L, p[0].L) && Same(r, Add(p[0].R, l.R))
    case rule == "right" && len(p) == 1:
        return l.Op == '+' && Same(l.R, p[0].L) && Same(r, Add(l.L, p[0].R))
    case rule == "add0" && len(p) == 0:
        return Same(l, Add(r, Zero))
    case rule == "addS" && len(p) == 0:
        return l.Op == '+' && l.R.Op == 'S' && Same(r, S(Add(l.L, l.R.L)))
    }
    return false
}
```

The checker reads each line once and compares a fixed number of terms. So its time is at most a constant times the number of lines times the size of the longest line. The first condition of step 1 matters. Without it a line could use itself as a reason, and $0 = S0$ would pass.

To check is cheap, and to find is harder. The program has two ways to find derivations. `Derive` follows the text after @prop:hilp-toy-consistent and derives $t = \bar{n}$ for the number $n$ of signs $S$ in $t$. For $SS0 + SS0$ it needs 17 lines, while the derivation by hand has 7. The method is general, and it does not see short cuts.

The function `Search` works without any idea. It lists all terms with at most $n$ signs, writes down the instances of the three rules without premises, and applies the other rules until nothing new appears. For $n = 5$ it finds 83 of 289 equations, as many as @prop:hilp-toy-consistent allows. For $n = 6$ it finds 384 of 1444. @exr:hilp-seven-signs asks for the next case. For these sizes the search finds every true equation although it uses only terms up to the bound. We state this as a result of the runs, and not as a theorem for all $n$.

## Proofs for values

The second program follows the proofs of @lem:hilp-computes and @thm:hilp-provable-completeness. It takes a definition $f$ and numbers $n_1, \dots, n_k$, and it writes lines of the form $f(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. Each line follows from a defining equation and from the lines that it names.

```go file=examples/F13/checker/pra.go region=prove
// Prove returns lines that end with f(args) = val. It follows the proof of Theorem thm:hilp-provable-completeness:
// one case for each way to define a function, and a recursion on the last argument for "rec".
func Prove(f *Fun, args ...int) []Value {
    var d []Value
    prove(f, args, &d)
    return d
}

// prove adds lines for f(args) and returns the number of the last one and its value.
func prove(f *Fun, args []int, d *[]Value) (int, int) {
    val, from := 0, []int(nil)
    n := len(args)
    switch f.Kind {
    case "succ":
        val = args[0] + 1
    case "proj":
        val = args[f.I-1]
    case "comp":
        var mid []int
        for _, h := range f.Fs {
            i, v := prove(h, args, d)
            from, mid = append(from, i), append(mid, v)
        }
        i, v := prove(f.G, mid, d)
        from, val = append(from, i), v
    case "rec", "recA":
        x, y := slices.Clone(args[:n-1]), args[n-1]
        if y > 0 {
            i, v := prove(f, append(x, y-1), d)
            j, w := prove(f.G, append(x, y-1, v), d)
            from, val = []int{i, j}, w
        } else if f.Kind == "recA" {
            val = f.K
        } else {
            i, v := prove(f.Fs[0], x, d)
            from, val = []int{i}, v
        }
    }
    *d = append(*d, Value{f, slices.Clone(args), val, from})
    return len(*d) - 1, val
}
```

The cases for `zero` and `recA` with $y = 0$ use the first value of `val` or the start value. A second function checks the list and never computes a value of $f$. It only compares numerals.

| Equation | Lines |
| --- | --- |
| $2 + 2 = 4$ | 10 |
| $20 + 30 = 50$ | 122 |
| $3 \cdot 4 = 12$ | 74 |
| $6 \cdot 7 = 42$ | 212 |
| $2^5 = 32$ | 342 |
| $2^{10} = 1024$ | 8368 |

The number of lines grows with the size of the values and not with the number of their digits, because recursion goes down to 0 one step at a time. Yet the function that writes the list is primitive recursive, and that is all that @thm:hilp-provable-completeness needs. The theorem says that $\mathsf{PRA}$ knows that this program is right, for each fixed $f$ and all arguments at once.

What the programs cannot do is as interesting. No run shows that the calculus of sums never reaches $0 = S0$. The search up to five signs does not reach it, and a derivation could use longer terms. Only the proof of @prop:hilp-toy-consistent covers all derivations. This is the step from checking cases to a finitary proof, and it is the step that Hilbert wanted for all of mathematics.

::: check chk:hilp-computing

1. Why can one trust a derivation that `Search` found even if `Search` has an error?
2. A search up to seven signs does not find $0 = S0$. Which statement does this prove?
3. Why does `Prove` need more lines for $2^5$ than for $6 \cdot 7$, although 32 is smaller than 42?
:::
