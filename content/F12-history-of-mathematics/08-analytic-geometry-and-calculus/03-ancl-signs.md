---
title: The rule of signs
---

Book III of La Géométrie is about equations as such. It starts from products of simple factors. Multiply $x - 2 = 0$ and $x - 3 = 0$, and you get $x^2 - 5x + 6 = 0$, "an equation in which $x$ has the value 2 and at the same time $x$ has the value 3" [@smithlatham1925, p. 159]. One more factor $x - 4$ gives a cubic with the values 2, 3 and 4.

"It often happens, however, that some of the roots are false or less than nothing." [@smithlatham1925, p. 159] Descartes takes $x + 5 = 0$ and multiplies it with the cubic. This gives
$$ x^4 - 4x^3 - 19x^2 + 106x - 120 = 0 , $$ {#eq:ancl-quartic}
"an equation having four roots, namely three true roots, 2, 3, and 4, and one false root, 5" [@smithlatham1925, p. 159]. The editors explain that "false roots" is "a term formerly used for 'negative roots'" [@smithlatham1925, p. 159]. In modern words the equation has the three positive roots 2, 3 and 4 and the negative root $-5$. We keep Descartes' words in quotation marks: a "true" root is a positive root, and a "false" root is a negative root.

## The rule

On p. 160 Descartes checks that @eq:ancl-quartic is divisible by $x - 2$, $x - 3$, $x - 4$ and $x + 5$, and by no other binomial. So it can have only these four roots. Then he states the rule.

The rule has two halves. "An equation can have as many true roots as it contains changes of sign, from $+$ to $-$ or from $-$ to $+$" [@smithlatham1925, p. 160]. It can have "as many false roots as the number of times two $+$ signs or two $-$ signs are found in succession" [@smithlatham1925, p. 160].

He applies it to @eq:ancl-quartic. The signs of the terms are $+ \; - \; - \; + \; -$. The pair $+x^4$, $-4x^3$ is a change, and so are $-19x^2$, $+106x$ and $+106x$, $-120$. "We know there are three true roots; and since $-4x^3$ is followed by $-19x^2$ there is one false root." [@smithlatham1925, p. 160] The counts 3 and 1 agree with the roots.

Note the word "can". Descartes gives an upper bound, not an exact count. A footnote of the editors says that he "neither states nor explicitly assumes the fundamental theorem of algebra" [@smithlatham1925, p. 160]. The next sentence of his text turns false roots into true ones. "It is also easy to transform an equation so that all the roots that were false shall become true roots, and all those that were true shall become false." [@smithlatham1925, p. 160] He does it by a change of the signs of every second term. In our terms, he replaces $f(x)$ by $f(-x)$.

@fig:ancl-signs shows the graph of the quartic. Its three positive roots lie close together, and between them the graph stays near the axis.

::: figure fig:ancl-signs {fig=f12-ancl-signs width=0.95}
Descartes' quartic $f(x) = x^4 - 4x^3 - 19x^2 + 106x - 120 = (x - 2)(x - 3)(x - 4)(x + 5)$. Left: the graph for $-5.4 \le x \le 5$, with the "false" root $-5$ and the least value, about $-420$, near $x = -3$. Right: the part from $1.6$ to $4.3$ with a taller vertical scale. Between the "true" roots 2, 3 and 4 the curve rises to $f(2.5) = 2.8125$ and falls to $f(3.5) = -3.1875$.
:::

## The modern statement

For a real polynomial $f(x) = a_n x^n + \dots + a_1 x + a_0$ with $f \ne 0$, write the nonzero coefficients in the order $a_n, a_{n-1}, \dots, a_0$ and drop the zeros. Let $V(f)$ be the number of neighbors in this list with opposite signs. Let $Z(f)$ be the number of positive roots of $f$, each counted with its [[root-multiplicity|multiplicity]] (@def:pgr-multiplicity).

::: theorem thm:ancl-rule-of-signs (Descartes' rule of signs) {lean="none: Mathlib has the bound as Polynomial.roots_countP_pos_le_signVariations and the parity part is new"}
Let $f$ be a nonzero polynomial with real coefficients. Then
$$ Z(f) \le V(f) , $$
and the difference $V(f) - Z(f)$ is an even number.
:::

This is **Descartes' rule of signs**. Before the proof, look at the parity part on a small case. For $f(x) = x^2 - x + 1$ the signs are $+ \; - \; +$, so $V = 2$. The roots are $(1 \pm i\sqrt 3)/2$, so $Z = 0$. The bound is not reached, and the gap is 2. It can never be 1, and the reason is the sign of $f(0)$.

::: proof
The plan has three steps. First we make $a_0 \ne 0$. Then we show that $V$ and $Z$ have the same parity, by two ways to read the sign of $a_0$. Last we prove the bound by induction on the degree, with the theorem of Rolle and the parity.

*Step 1: reduction.* Let $x^m$ be the highest power of $x$ that divides $f$, and write $f = x^m g$ with $g(0) \ne 0$. The coefficients of $g$ are those of $f$, moved down by $m$ places, so $V(g) = V(f)$. The positive roots of $g$ and of $f$ are the same, with the same multiplicities, since $x^m$ has no positive root. So $Z(g) = Z(f)$, and $\deg g \le \deg f$. It is enough to prove the theorem for polynomials with $a_0 \ne 0$.

*Step 2: parity.* Let $a_0 \ne 0$, and let $a_n \ne 0$ be the leading coefficient. Walk along the list of nonzero coefficients from $a_n$ to $a_0$. The sign flips exactly $V(f)$ times, so
$$ \operatorname{sign} a_0 = (-1)^{V(f)} \operatorname{sign} a_n . $$ {#eq:ancl-sign-v}
Now read the same sign from the roots. Let $r_1, \dots, r_k$ be the different positive roots of $f$, with the multiplicities $m_1, \dots, m_k$, so that $Z(f) = m_1 + \dots + m_k$. Then
$$ f(x) = (x - r_1)^{m_1} \cdots (x - r_k)^{m_k} \, h(x) $$
with a real polynomial $h$ that has no positive root. Also $h(0) \ne 0$, since $f(0) = a_0 \ne 0$. So $h$ has no zero on $[0, \infty)$. By the intermediate value theorem (@thm:intermediate-value), $h$ has one sign on all of $[0, \infty)$. The leading coefficient of $h$ is $a_n$, so $h(x)$ has the sign of $a_n$ for large $x$, and hence also at $x = 0$. At $x = 0$ the product gives
$$ a_0 = f(0) = (-r_1)^{m_1} \cdots (-r_k)^{m_k} \, h(0), \qquad \operatorname{sign} a_0 = (-1)^{Z(f)} \operatorname{sign} a_n . $$ {#eq:ancl-sign-z}
Compare @eq:ancl-sign-v and @eq:ancl-sign-z. They give $(-1)^{V(f)} = (-1)^{Z(f)}$, so $V(f) - Z(f)$ is even.

*Step 3: the bound.* We use strong induction on the degree $n$. For $n = 0$ the polynomial is a nonzero constant, and $V = Z = 0$. Let $n \ge 1$, and assume the bound for all degrees below $n$. If $a_0 = 0$, Step 1 gives $f = x^m g$ with $\deg g < n$, and the bound for $g$ is the bound for $f$. So let $a_0 \ne 0$.

The derivative is $f^{\prime}(x) = n a_n x^{n-1} + \dots + 2a_2 x + a_1$. It is not zero, since $n a_n \ne 0$. Its coefficients $j a_j$ have the signs of the $a_j$ for $j \ge 1$, and the zeros stand at the same places. So the list of nonzero coefficients of $f^{\prime}$ is the list of $f$ without its last entry $a_0$. Dropping the last entry removes at most one change of sign:
$$ V(f^{\prime}) \le V(f) . $$
Next we count the positive roots of $f^{\prime}$. If $Z(f) = 0$, there is nothing to count. Otherwise, with the roots $r_1 < \dots < r_k$ as in Step 2:

1. A root $r_i$ of multiplicity $m_i$ of $f$ is a root of multiplicity $m_i - 1$ of $f^{\prime}$. Indeed, write $f = (x - r_i)^{m_i} q$ with $q(r_i) \ne 0$. Then $f^{\prime} = (x - r_i)^{m_i - 1} \big( m_i q + (x - r_i) q^{\prime} \big)$, and the second factor has the value $m_i q(r_i) \ne 0$ at $r_i$.
2. Between two neighbors $r_i < r_{i+1}$ the theorem of Rolle (@thm:rolle) gives a point $c_i$ with $f^{\prime}(c_i) = 0$. It lies strictly between them, so it is none of the $r_j$, and the $k - 1$ points $c_i$ are different.

So $f^{\prime}$ has at least $(m_1 - 1) + \dots + (m_k - 1) + (k - 1) = Z(f) - 1$ positive roots, counted with multiplicity. The degree of $f^{\prime}$ is $n - 1$, so the induction hypothesis applies to it. Together,
$$ Z(f) \le Z(f^{\prime}) + 1 \le V(f^{\prime}) + 1 \le V(f) + 1 . $$
By Step 2, $Z(f)$ and $V(f)$ have the same parity, so $Z(f) = V(f) + 1$ is impossible. Hence $Z(f) \le V(f)$.
:::

## The false roots

A number $r < 0$ is a root of $f$ exactly when $-r > 0$ is a root of $f(-x)$, with the same multiplicity. So the theorem applied to $f(-x)$ bounds the negative roots. For @eq:ancl-quartic,
$$ f(-x) = x^4 + 4x^3 - 19x^2 - 106x - 120 , $$
with the signs $+ \; + \; - \; - \; -$ and one change. So $f$ has at most one negative root, and by the parity part exactly one.

When no coefficient is 0, Descartes' count of like neighbors is the same as $V(f(-x))$. Replacing $x$ by $-x$ flips the sign of every second coefficient. So two neighbors with the same sign in $f$ have opposite signs in $f(-x)$, and the other way around. But when a term is missing, the two counts differ. Take $x^2 - 1$. Its signs are $+ \; -$, with no two like signs in succession, so Descartes' count of false roots is 0. Yet $-1$ is a root. The second half of his rule, read as a bound, needs all the terms. The form with $f(-x)$ is the one that always holds.

## When the rule is exact

For Descartes' quartic both bounds are reached: 3 positive roots and 1 negative root. This is no accident. We claim that
$$ V(f) + V(f(-x)) \le n $$ {#eq:ancl-v-sum}
for every real $f$ of degree $n$. Let the nonzero coefficients stand at the exponents $e_1 > e_2 > \dots > e_s$, and look at two neighbors $e_t$ and $e_{t+1}$ with the gap $g = e_t - e_{t+1} \ge 1$. In $f(-x)$ their two coefficients are multiplied by $(-1)^{e_t}$ and $(-1)^{e_{t+1}}$, so the product of their signs changes by $(-1)^g$. If $g$ is odd, exactly one of $f$ and $f(-x)$ has a change at this place. If $g$ is even, both or neither have one, and $2 \le g$. In each case the two changes together are at most $g$. The sum over all neighbors is at most $e_1 - e_s \le n$.

Now let every root of $f$ be real, and let $f(0) \ne 0$. Then the positive and the negative roots together are all $n$ roots, and the theorem gives
$$ n = Z(f) + Z(f(-x)) \le V(f) + V(f(-x)) \le n . $$
So both inequalities of the theorem are equalities. For @eq:ancl-quartic this is $4 = 3 + 1$.

## The count by program

The package `examples/F12/calculus` counts the changes of sign in a list of coefficients. It skips the zeros, as the modern statement asks.

```go file=examples/F12/calculus/calculus.go region=signs
n, last := 0, 0.0
for _, a := range c {
    if a == 0 {
        continue // a missing term does not count
    }
    if last != 0 && (a > 0) != (last > 0) {
        n++ // + then -, or - then +
    }
    last = a
}
return n
```

The tests run this count on the coefficients $1, -4, -19, 106, -120$ and get 3, and on the coefficients of $f(-x)$ and get 1. They also count the different real roots of $f$ in another way, by a Sturm sequence in exact rational arithmetic. The Sturm count is 3 on $(0, 200)$ and 1 on $(-200, 0)$, so on this example both bounds are reached. For $x^2 - x + 1$ the count of changes is 2 and the Sturm count of positive roots is 0. A third test builds 2000 polynomials from random factors and checks that $V - Z$ is even and not negative.

## Who stated the rule first

Smith and Latham add a footnote to the rule. They call it "the well known 'Descartes's Rule of Signs.'" [@smithlatham1925, p. 160] They then write that "Harriot had given it in his Artis analyticae praxis, London, 1631" [@smithlatham1925, p. 160]. They report that Cantor says Descartes may have learned it from Cardano, "but was the first to state it as a general rule" [@smithlatham1925, p. 160]. These are the claims of the editors, and of Cantor as they report him. We did not open Cantor. We opened Harriot's book of 1631 and read its definitions on pp. 4 to 6 [@harriot1631, pp. 4-6]. On these pages we found no general statement of the rule, and we did not read the rest of the book. @exr:ancl-harriot leaves the question open.

::: check chk:ancl-signs

1. Count the changes of sign of $x^3 - 7x + 6$ and of its $f(-x)$. Then find the roots.
2. Why does the derivative $f^{\prime}$ have the same list of signs as $f$ without its last entry?
3. Give a polynomial with $V = 3$ and $Z = 1$.
:::
