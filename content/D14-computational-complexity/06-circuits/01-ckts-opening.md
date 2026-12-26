---
title: All functions of three variables
---

A *Boolean function* of $n$ variables is a function $f \colon \{0, 1\}^n \to \{0, 1\}$. There are $2^{2^n}$ of them (@prop:plf-truth-function-count). For $n = 3$ this is $2^8 = 256$, so we can look at all.

A gate reads two bits and gives one bit. We allow each of the $2^4 = 16$ functions of two bits as a gate, and each gate costs $1$. The variables and the constants $0$ and $1$ are free. A bit that is there can be used many times. For example, let
$$ d = a \oplus b , \qquad e = b \oplus c , \qquad \operatorname{maj}(a, b, c) = (d \wedge e) \oplus b . $$ {#eq:ckts-majority}
If $d = e = 1$, then $a = c \neq b$, and the majority is $a = b \oplus 1$. Otherwise $b$ is equal to $a$ or to $c$, and the majority is $b$. So four gates are enough.

Is there a circuit with three gates? A program can try all circuits. It keeps the list of the functions that the gates have computed so far. In each step it adds one gate, and it skips a gate that gives no new function.

```go file=examples/D14/circuits/least.go region=least
// Least returns the least number of gates for each function of three variables. A function that
// needs more than limit gates gets the value -1.
func Least(limit int) [256]int {
    var size [256]int
    for f := range size {
        size[f] = -1
    }
    known := []Table{0, 0xff, X1, X2, X3}
    for _, f := range known {
        size[f] = 0
    }
    var extend func(s int)
    extend = func(s int) { // known contains the results of s-1 gates
        if s > limit {
            return
        }
        var tried [256]bool
        for _, f := range known {
            tried[f] = true
        }
        for i, f := range known {
            for _, g := range known[:i] {
                for o := range Op(16) {
                    if h := combine(o, f, g); !tried[h] {
                        tried[h] = true
                        if size[h] < 0 || size[h] > s {
                            size[h] = s
                        }
                        known = append(known, h)
                        extend(s + 1)
                        known = known[:len(known)-1]
                    }
                }
            }
        }
    }
    extend(1)
    return size
}
```

There are $5$ functions without a gate: $0$, $1$, $a$, $b$ and $c$. One gate gives $33$ more, the $3$ negations of a variable and the $10$ functions of each of the $3$ pairs that depend on both variables. The program gives all numbers:

| Least number of gates | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| Functions of three variables | $5$ | $33$ | $114$ | $80$ | $24$ |

So each function of three variables needs at most four gates (@fig:ckts-three-variables). The majority is one of the $24$ functions that need all four. Negations of the inputs or of the output give $8$ functions of this kind. The other $16$ come in the same way from "exactly one of $a$, $b$, $c$ is $1$". The parity $a \oplus b \oplus c$ depends on all three variables too, but it needs only two gates.

::: figure fig:ckts-three-variables {fig=d14-ckts-three-variables width=0.8}
The $256$ functions of three variables, sorted by the least number of gates.
:::

For $n = 6$ there are $2^{64}$ functions, too many for a program. We ask two questions.

1. How many gates does a function of $n$ variables need? @sec:ckts-counting counts circuits: for most functions the number is between $2^n/(2n)$ and about $2^n/n$.
2. What do circuits say about machines? For a set $A \subseteq \{0, 1\}^*$ take one circuit for each length $n$. If $A \in \mathrm{P}$, then these circuits need only polynomially many gates (@sec:ckts-classes). So a set in $\mathrm{NP}$ that needs more gates would show $\mathrm{P} \neq \mathrm{NP}$.

::: check chk:ckts-opening
1. Write "exactly one of $a$, $b$, $c$ is $1$" with four gates. Hint: start with $a \oplus b \oplus c$.
2. How many functions of two variables need $0$ gates, and how many need $1$ gate?
3. The numbers $5, 33, 114, 80, 24$ have the sum $256$. How many functions of three variables depend on all three? Hint: count the functions that depend on at most two variables.
:::
