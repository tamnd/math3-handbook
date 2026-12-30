---
title: Unit fractions and the 2/n table
---

The scribes of the Rhind papyrus wrote parts of a whole as sums of [[unit-fraction|unit fractions]] $1/n$, with the single exception of $2/3$ [@peet1923, p. 34]. We give the form a name.

::: definition def:meso-egyptian-fraction (Egyptian fraction) {lean="none: a way of writing a fraction, not a statement"}
An **Egyptian fraction** is a sum $1/n_1 + 1/n_2 + \dots + 1/n_k$ of unit fractions with integers $1 < n_1 < n_2 < \dots < n_k$. An Egyptian fraction *for* a rational number $r$ is one with sum $r$.
:::

The denominators must be different. Peet explains the use of a table for $2/n$. Any proper fraction is a sum of fractions with numerators 1 or 2, and with such a table one can break it up into unit fractions (p. 34). The Rhind papyrus opens with a **2/n table**: a list of Egyptian fractions for $2/n$, one for each odd $n$ from 3 to 101. The Kahun papyrus has a shorter table of the same kind (p. 34).

The papyrus does not show how a row was found. In Peet's words, the answer "is not worked out at all, but merely assumed and then proved" (p. 34). The proof is a check that the parts add up to $2/n$. Here are three rows.

| $n$ | Rhind papyrus | greedy rule |
| --- | --- | --- |
| 7 | $1/4 + 1/28$ (p. 34) | $1/4 + 1/28$ |
| 13 | $1/8 + 1/52 + 1/104$ (p. 39) | $1/7 + 1/91$ |
| 101 | $1/101 + 1/202 + 1/303 + 1/606$ (p. 47) | $1/51 + 1/5151$ |

The last row is partly restored, in brackets, from fragments in New York. Peet remarks that "a type of resolution is here adopted which has been purposely avoided throughout the long table" (p. 47). It uses the divisors of 6, since $1 + 1/2 + 1/3 + 1/6 = 2$.

## The greedy rule

The third column of the table comes from a rule that takes, at each step, the largest unit fraction that is not more than what remains. Sylvester studied it in 1880. He calls the reciprocal of an integer a "simple fraction" and the expansion that the rule gives a "sorites". He states that every rational number between 0 and 1 "can be expanded (and only in one way) under the form of a finite sorites" [@sylvester1880, p. 332]. Here is the proof.

::: theorem thm:meso-greedy (The greedy rule ends) {lean="none: a short fact of elementary number theory"}
Let $a$ and $b$ be integers with $0 < a < b$. Put $n = \lceil b/a \rceil$, $a' = an - b$ and $b' = bn$. Then
$$ \frac{a}{b} - \frac{1}{n} = \frac{a'}{b'}, \qquad 0 \le a' < a, $$ {#eq:meso-greedy}
and if $a' > 0$, every unit fraction $1/m \le a'/b'$ has $m > n$. Repeat the step on $a'/b'$ while the numerator is positive. The rule stops after at most $a$ steps, and the unit fractions that it takes form an Egyptian fraction for $a/b$.
:::

::: proof
The integer $n$ is the least one with $n \ge b/a$. So $an \ge b$ and $a(n-1) < b$. The first inequality gives $a' \ge 0$, and the second gives $a' = an - b < a$. The identity is $a/b - 1/n = (an - b)/(bn)$. Since $a < b$, we have $n \ge 2$.

Let $a' > 0$. From $a(n-1) < b$ we get $a/b < 1/(n-1)$, and so
$$ \frac{a'}{b'} = \frac{a}{b} - \frac{1}{n} < \frac{1}{n-1} - \frac{1}{n} = \frac{1}{n(n-1)} \le \frac{1}{n}. $$
So $1/m \le a'/b'$ gives $1/m < 1/n$ and $m > n$. The denominators strictly increase, so the unit fractions are different.

The numerators form a strictly decreasing sequence of integers $a > a' > a'' > \dots \ge 0$. A reduction of $a'/b'$ to lowest terms makes a numerator smaller, never larger. So the numerator reaches 0 after at most $a$ steps. At that point the unit fractions taken add up to $a/b$ by @eq:meso-greedy.
:::

For odd $n$ the rule writes $2/n$ in two terms, since $\lceil n/2 \rceil = (n+1)/2$ and
$$ \frac{2}{n} - \frac{2}{n+1} = \frac{2}{n(n+1)}. $$
So the greedy form of $2/101$ is $1/51 + 1/5151$. The bound of $a$ steps says nothing about the size of the denominators. For $5/121$ the rule takes five steps, and the last denominator has 25 digits (@exr:meso-121).

The program in examples/F12/sexagesimal makes one step of the rule with exact integers. Here `a` and `b` are the numerator and the denominator of what remains, and `out` collects the denominators.

```go file=examples/F12/sexagesimal/sexagesimal.go region=greedy
n := new(big.Int).Add(b, new(big.Int).Sub(a, one))
n.Quo(n, a) // n = ceil(b/a), the least n with 1/n <= a/b
out = append(out, n)
a.Sub(new(big.Int).Mul(a, n), b) // a/b - 1/n = (an - b)/(bn)
b.Mul(b, n)
if a.Sign() > 0 {
    g := new(big.Int).GCD(nil, nil, a, b)
    a.Quo(a, g)
    b.Quo(b, g)
}
```

The tests of the package check the rows above and the forms of the papyrus. The rule of the papyrus is a different matter. It prefers $1/8 + 1/52 + 1/104$ to $1/7 + 1/91$, and its choices are not the greedy ones. What rule, if any, the scribes followed is an open question of @sec:meso-open.

::: check chk:meso-unit-fractions

1. Add $1/8 + 1/52 + 1/104$ over the denominator 104, as the check of the papyrus does.
2. Find the greedy forms of $2/9$ and $2/15$.
3. Where does the proof of @thm:meso-greedy use the condition $a < b$?
:::
