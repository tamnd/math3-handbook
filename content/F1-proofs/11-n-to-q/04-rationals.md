---
title: The rationals as a quotient of pairs
---

In $\mathbb{Z}$ the equation $2x = 1$ has no solution. The repair follows the plan of @sec:integer-pairs. A pair $(a, b)$ of integers with $b \neq 0$ stands for the fraction $a/b$. Many pairs stand for the same fraction: $(1, 2)$, $(2, 4)$ and $(-3, -6)$ all stand for $\frac12$. The condition $a/b = c/d$ uses division, which we do not have yet, so we write it as $ad = bc$.

## The quotient set

::: definition def:rat-pair (Rationals as classes of pairs)
Let $\mathbb{Z}^{*}$ be the set of the integers other than 0. On $\mathbb{Z} \times \mathbb{Z}^{*}$ let $(a, b) \sim (c, d)$ mean $ad = bc$. The rational numbers are the elements of the quotient set $\mathbb{Q} = (\mathbb{Z} \times \mathbb{Z}^{*})/{\sim}$. We write $\frac{a}{b}$, or $a/b$, for the class of $(a, b)$.
:::

::: lean def:rat-pair
:::

The relation is reflexive, since $ab = ba$, and symmetric, since $ad = bc$ gives $cb = da$. For transitivity, let $ad = bc$ and $cf = de$. Multiply the first equation by $f$ and use the second:
$$ adf = bcf = bde . $$
So $d(af - be) = 0$. Since $d \neq 0$, part 3 of @prop:nq-int-rules gives $af - be = 0$, that is, $(a, b) \sim (e, f)$.

This proof needs $d \neq 0$, and it is the reason for the rule "do not divide by 0". If we allowed the pair $(0, 0)$, it would be related to every pair, since $0 \cdot d = 0 \cdot c$. Then transitivity would put all pairs in one class, and all fractions would be equal.

@fig:rational-lines gives a picture of the classes. Draw the pair $(a, b)$ as the point with the coordinates $(b, a)$. Two pairs are equivalent when their points lie on one line through the origin, since $ad = bc$ says that the slopes $a/b$ and $c/d$ agree. So a rational number is a line through the origin, other than the vertical line, that passes through a lattice point. The class is the set of the lattice points on the line, without the origin.

::: figure fig:rational-lines {fig=f1-rational-lines width=0.55}
The pairs $(a, b)$ with $b \neq 0$, drawn as the points $(b, a)$. Each class is the set of the lattice points on a line through the origin. The coloured points $(2, 1)$, $(4, 2)$, $(-2, -1)$ and $(-4, -2)$ are the class $\frac12$. The dashed lines are the classes $1$ and $-\frac23$.
:::

## The field operations

We copy the rules for fractions from school:
$$ \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd} . $$ {#eq:nq-rat-ops}
The new denominator $bd$ is not 0, by part 3 of @prop:nq-int-rules, so the right sides are classes of pairs in $\mathbb{Z} \times \mathbb{Z}^{*}$.

::: proposition prop:rat-pair-field-ops (The field operations on ℚ)
1. The addition and the multiplication of @eq:nq-rat-ops are well defined.
2. With $0 = \frac01$ and $1 = \frac11$, the rules 1, 2 and 3 of @prop:nq-int-rules hold in $\mathbb{Q}$.
3. Each $x \in \mathbb{Q}$ with $x \neq 0$ has an inverse $x^{-1}$, with $x \cdot x^{-1} = 1$: if $x = \frac{a}{b}$, then $a \neq 0$ and $x^{-1} = \frac{b}{a}$.
4. The map $\mathbb{Z} \to \mathbb{Q}$, $a \mapsto \frac{a}{1}$, is injective and keeps sums and products.
:::

::: proof
1. We change the first pair, and the second one goes the same way. Let $(a, b) \sim (a', b')$, so $ab' = a'b$. For the sum we must show $(ad + bc, bd) \sim (a'd + b'c, b'd)$:
$$ (ad + bc) \, b'd = (ab') \, d^2 + bb'cd = (a'b) \, d^2 + bb'cd = (a'd + b'c) \, bd . $$
For the product we must show $(ac, bd) \sim (a'c, b'd)$: $ac \cdot b'd = (ab') cd = (a'b) cd = a'c \cdot bd$.

2. Each rule turns into a rule of $\mathbb{Z}$ on representatives. For example, $\frac{a}{b} + \frac{0}{1} = \frac{a \cdot 1 + b \cdot 0}{b \cdot 1} = \frac{a}{b}$, and $\frac{a}{b} + \frac{-a}{b} = \frac{ab - ba}{b^2} = \frac{0}{b^2} = \frac01$, since $0 \cdot 1 = b^2 \cdot 0$. And $0 \neq 1$, since $(0, 1) \sim (1, 1)$ would need $0 \cdot 1 = 1 \cdot 1$.

3. If $a = 0$, then $(a, b) \sim (0, 1)$, since $0 \cdot 1 = b \cdot 0$. So $x \neq 0$ gives $a \neq 0$, and $(b, a)$ is a pair in $\mathbb{Z} \times \mathbb{Z}^{*}$. Then $\frac{a}{b} \cdot \frac{b}{a} = \frac{ab}{ba} = \frac11$, since $ab \cdot 1 = ba \cdot 1$.

4. If $\frac{a}{1} = \frac{a'}{1}$, then $a \cdot 1 = 1 \cdot a'$. And $\frac{a}{1} + \frac{a'}{1} = \frac{a + a'}{1}$ and $\frac{a}{1} \cdot \frac{a'}{1} = \frac{aa'}{1}$.
:::

::: lean prop:rat-pair-field-ops
:::

A set with an addition and a multiplication that obey the rules of parts 2 and 3 is a field. The rational numbers are the first field of this book. As before, we identify the integer $a$ with $\frac{a}{1}$. Then $\frac{a}{b} = a \cdot b^{-1}$, so the fraction $\frac{a}{b}$ is the quotient $a \div b$, and the notation agrees with school. Each equation $bx = a$ with $b \neq 0$ now has the solution $x = \frac{a}{b}$.

## Order and lowest terms

Each rational number has a pair with a positive second entry, since $(a, b) \sim (-a, -b)$. For pairs with $b > 0$ and $d > 0$, let
$$ \frac{a}{b} \leq \frac{c}{d} \quad \text{mean} \quad ad \leq bc . $$
The check that this is well defined is like the one for $\mathbb{Z}$, and it uses that a positive factor keeps an inequality. With this order, $\mathbb{Q}$ is an ordered field: the rules of part 4 of @prop:nq-int-rules hold. Between two rationals $x < y$ lies a third one, their average $\frac{x + y}{2}$. So there is no least positive rational and no next rational after $x$. In this the order of $\mathbb{Q}$ differs from the order of $\mathbb{N}$ (part 1 of @prop:nq-nat-order).

::: proposition prop:nq-lowest-terms (Lowest terms)
Each rational number has exactly one pair $(a, b)$ with $b > 0$ and $\gcd(a, b) = 1$.
:::

::: proof
Let $x = \frac{a}{b}$ with $b > 0$, and let $g = \gcd(a, b)$. Then $a = ga'$ and $b = gb'$ with $b' > 0$ and $\gcd(a', b') = 1$, and $(a, b) \sim (a', b')$, since $ab' = ga'b' = a'b$. For uniqueness, let $\frac{a}{b} = \frac{c}{d}$, both with a positive second entry and gcd 1. Then $ad = bc$. Since $\gcd(a, b) = 1$, Bézout's identity of Chapter 8 gives integers $u, v$ with $ua + vb = 1$. Then $d = uad + vbd = ubc + vbd = b(uc + vd)$, so $b$ divides $d$. In the same way $d$ divides $b$. Both are positive, so $b = d$, and then $a = c$.
:::

::: lean prop:nq-lowest-terms
:::

## Decimal expansions

Long division writes a fraction as a decimal. For $\frac17$, divide 10 by 7: the digit is 1 and the remainder is 3. Divide 30 by 7: the digit is 4 and the remainder is 2. Go on, and the remainders are $1, 3, 2, 6, 4, 5$, and then 1 again. From there the division repeats itself, so
$$ \frac17 = 0.142857142857\ldots = 0.\overline{142857} , $$
where the bar marks the block of digits that repeats. @fig:decimal-expansion draws the remainders as a cycle.

::: figure fig:decimal-expansion {fig=f1-decimal-expansion width=0.42}
The long division of 1 by 7. Each circle is a remainder $r$. The arrow from $r$ carries the digit $10r \operatorname{div} 7$ and leads to the next remainder $10r \bmod 7$. After six steps the remainder 1 comes back, so the digits 142857 repeat for ever.
:::

In each step, the remainder $r$ gives the digit $10r \operatorname{div} q$ and the next remainder $10r \bmod q$. So the remainder fixes all the digits after it. The Go function of the examples does long division and stops when a remainder comes back:

```go file=examples/F1/decimals/decimals.go region=expand
// Expand gives the digits of p/q after the point, for 0 <= p < q, split into
// the part before the repeating block and the repeating block itself. A
// terminating decimal has the repeating block "0".
func Expand(p, q int) (head, block string) {
    digits := []byte{}
    seen := map[int]int{} // the remainder -> the place where it first came
    r := p
    for {
        if at, ok := seen[r]; ok { // r came before, at place at
            return string(digits[:at]), string(digits[at:])
        }
        seen[r] = len(digits)
        digits = append(digits, byte('0'+10*r/q)) // the next digit
        r = 10 * r % q                            // the next remainder
    }
}
```

Its test checks, for example, that $\frac{1}{12} = 0.08\overline{3}$, $\frac{5}{22} = 0.2\overline{27}$ and $\frac{1}{17}$ has a block of 16 digits.

::: proposition prop:nq-decimal-repeats (Decimals of fractions repeat)
Let $p, q$ be integers with $0 \leq p < q$. The decimal expansion of $\frac{p}{q}$ by long division repeats: after at most $q$ digits, a block of at most $q - 1$ digits repeats for ever. The block is $0$ if the expansion stops.
:::

::: proof
The remainders $r_0 = p, r_1, r_2, \dots$ of the division lie in $\{0, 1, \dots, q - 1\}$, a set of $q$ elements. By the pigeonhole principle (@cor:card-pigeonhole), two of the $q + 1$ remainders $r_0, \dots, r_q$ are equal, say $r_i = r_j$ with $i < j \leq q$. Each remainder fixes all the later digits and remainders, so from place $i$ on the digits repeat with the block of places $i$ to $j - 1$. If some remainder is 0, all later digits are 0, and the expansion stops. If no remainder is 0, the remainders lie in $\{1, \dots, q - 1\}$, and the same argument with $q - 1$ holes gives a block of at most $q - 1$ digits.
:::

::: lean prop:nq-decimal-repeats
:::

The converse also holds: a decimal that repeats is the expansion of a fraction. For example, if $x = 0.\overline{27}$, then $100x - x = 27$, so $x = \frac{27}{99} = \frac{3}{11}$. @exr:nq-decimals-rational asks for the proof in general. What an infinite decimal means as a number is a question about limits, and N1 answers it. Here we treat the expansion as the list of digits that long division writes.

::: check chk:nq-rat
1. Show that $(2, -4) \sim (-1, 2)$, and give the lowest terms of this rational number.
2. Compute $\frac12 + \frac13$ and $\frac23 \cdot \frac94$ with @eq:nq-rat-ops, and bring the results to lowest terms.
3. Use @fig:decimal-expansion to write down the decimal expansion of $\frac27$ without a new division.
:::
