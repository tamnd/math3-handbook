---
title: The rational root theorem
---

The polynomial $f(x) = 2x^3 + 3x^2 - 8x + 3$ of the opening has the root $\frac{1}{2}$, which is not an integer. What can we say about such a root? Suppose that a fraction $\frac{p}{q}$ is a root. Put it into $f$ and multiply by $q^3$:
$$ 2p^3 + 3p^2q - 8pq^2 + 3q^3 = 0. $$
Each term except the last one has the factor $p$, and each term except the first one has the factor $q$. So
$$ 3q^3 = -p\left(2p^2 + 3pq - 8q^2\right), \qquad 2p^3 = -q\left(3p^2 - 8pq + 3q^2\right). $$
So $p$ divides $3q^3$, and $q$ divides $2p^3$. If the fraction is in lowest terms, then $p$ and $q$ have no common prime factor. So the factors $q^3$ and $p^3$ give no help in the divisions, and we expect that $p$ divides 3 and $q$ divides 2. The next lemma makes this step exact.

## A lemma on coprime numbers

Recall from S10 that two integers are coprime when their only positive common divisor is 1. Divisibility does not depend on the signs: $b$ divides $m$ exactly when $-b$ divides $m$, and exactly when $b$ divides $-m$.

::: lemma lem:rrt-coprime (A coprime factor does not help)
Let $b$, $c$ and $m$ be integers with $b \ne 0$. If $b$ and $c$ are coprime and $b$ divides $cm$, then $b$ divides $m$.
:::

::: proof
The signs do not matter, so we can take $b > 0$. We use induction on the number $k$ of prime factors of $b$, counted with repetition. For example, $12 = 2 \cdot 2 \cdot 3$ has $k = 3$.

If $k = 0$, then $b = 1$, and 1 divides $m$.

Now let $k \ge 1$, and suppose that the lemma is true for each positive number with $k - 1$ prime factors. Let $P$ be a prime factor of $b$, and write $b = Pb'$. Then $b'$ has $k - 1$ prime factors. Since $P$ divides $b$ and $b$ divides $cm$, the prime $P$ divides $cm$. By @prop:prm-euclid, used for the whole numbers $|c|$ and $|m|$, the prime $P$ divides $c$ or $m$. It does not divide $c$: otherwise $P$ would be a common divisor of $b$ and $c$ greater than 1. So $P$ divides $m$, and we can write $m = Pm'$.

Now $Pb'$ divides $cPm'$, so $cPm' = Pb'e$ for an integer $e$. We cancel $P \ne 0$ and get $cm' = b'e$, so $b'$ divides $cm'$. Each common divisor of $b'$ and $c$ divides $b$ and $c$, so $b'$ and $c$ are coprime. By the hypothesis of the induction, $b'$ divides $m'$. Then $b = Pb'$ divides $Pm' = m$.
:::

We use the lemma several times in a row. If $b$ and $c$ are coprime and $b$ divides $c^km$, then the lemma gives that $b$ divides $c^{k-1}m$, then that $b$ divides $c^{k-2}m$, and after $k$ steps that $b$ divides $m$.

## The theorem

::: theorem thm:rrt-rational-root (The rational root theorem)
Let $f(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0$ be a polynomial with integer coefficients, with $n \ge 1$ and $a_n \ne 0$. Let $p$ and $q$ be coprime integers with $q > 0$. If $\frac{p}{q}$ is a root of $f$, then $p$ divides the constant term $a_0$, and $q$ divides the leading coefficient $a_n$. This statement is the **rational root theorem**.
:::

::: proof
From $f\left(\frac{p}{q}\right) = 0$, multiply by $q^n$. The term $a_k\left(\frac{p}{q}\right)^k$ becomes $a_kp^kq^{n-k}$, so
$$ a_np^n + a_{n-1}p^{n-1}q + \cdots + a_1pq^{n-1} + a_0q^n = 0. $$
All the terms except the last one have the factor $p$. So
$$ a_0q^n = -p\left(a_np^{n-1} + a_{n-1}p^{n-2}q + \cdots + a_1q^{n-1}\right). $$
The bracket is an integer, so $p$ divides $a_0q^n$. If $p = 0$, then $a_0 = 0$ from this equation, and 0 divides 0. If $p \ne 0$, then $p$ and $q$ are coprime, and @lem:rrt-coprime, used $n$ times, gives that $p$ divides $a_0$.

In the same way, all the terms except the first one have the factor $q$:
$$ a_np^n = -q\left(a_{n-1}p^{n-1} + a_{n-2}p^{n-2}q + \cdots + a_0q^{n-1}\right). $$
So $q$ divides $a_np^n$. Since $q$ and $p$ are coprime, @lem:rrt-coprime, used $n$ times, gives that $q$ divides $a_n$.
:::

Each rational number can be written as a fraction $\frac{p}{q}$ in lowest terms with $q > 0$ (@prop:gcl-simplest). So the theorem gives a finite list that contains each rational root: the fractions $\pm\frac{p}{q}$, where $p$ is a positive divisor of $a_0$ and $q$ is a positive divisor of $a_n$. Here we need $a_0 \ne 0$. If $a_0 = 0$, we first take out the factor $x$, as in Section 1.

::: example ex:rrt-opening-list (The opening equation)
For $f(x) = 2x^3 + 3x^2 - 8x + 3$, the numerator $p$ divides 3 and the denominator $q$ divides 2. With $p \in \{1, 3\}$ and $q \in \{1, 2\}$ and both signs we get eight candidates, arranged in @fig:rrt-candidates:
$$ \pm 1, \quad \pm 3, \quad \pm\tfrac{1}{2}, \quad \pm\tfrac{3}{2}. $$
We test them. $f(1) = 2 + 3 - 8 + 3 = 0$ and $f(-3) = -54 + 27 + 24 + 3 = 0$. Also
$$ f\left(\tfrac{1}{2}\right) = \tfrac{2}{8} + \tfrac{3}{4} - 4 + 3 = 0. $$
So the roots are 1, $-3$ and $\frac{1}{2}$, and $f(x) = (x - 1)(x + 3)(2x - 1)$. The factor is $2x - 1$, not $x - \frac{1}{2}$, so that the coefficients stay integers and the leading coefficient is 2.
:::

::: figure fig:rrt-candidates {fig=s17-rrt-candidates width=0.8}
The candidates for $2x^3 + 3x^2 - 8x + 3$. The upper line has the denominator 1 and the lower line has the denominator 2. The numerators are 1 and 3, with both signs. The three roots $-3$, 1 and $\frac{1}{2}$ are filled.
:::

## Monic polynomials

A [[monic-polynomial|monic]] polynomial has the leading coefficient 1. Then the denominator of a root must divide 1.

::: corollary cor:rrt-monic (Rational roots of a monic polynomial)
Let $f$ be a monic polynomial with integer coefficients. Then each rational root of $f$ is an integer, and it divides the constant term if the constant term is not 0.
:::

::: proof
Write a rational root as $\frac{p}{q}$ in lowest terms with $q > 0$. By @thm:rrt-rational-root, $q$ divides the leading coefficient 1. So $q = 1$, and the root is the integer $p$. If $a_0 \ne 0$, then $p$ divides $a_0$ by the same theorem.
:::

::: example ex:rrt-monic (A monic cubic without rational roots)
Let $f(x) = x^3 - 3x + 1$. By @cor:rrt-monic, a rational root is an integer that divides 1, so it is 1 or $-1$. But $f(1) = 1 - 3 + 1 = -1$ and $f(-1) = -1 + 3 + 1 = 3$. So $f$ has no rational root.

@fig:rrt-monic shows that $f$ still has three real roots. They are near $-1.88$, $0.35$ and $1.53$, and all three are irrational. From $f(0) = 1$, $f(1) = -1$ and $f(2) = 3$ we see sign changes between 0 and 1 and between 1 and 2. In Section 5 we see why the usual formulas do not give these roots in a simple form.
:::

::: figure fig:rrt-monic {fig=s17-rrt-monic width=0.8}
The graph of $f(x) = x^3 - 3x + 1$. The only candidates are $\pm 1$, with the values $f(-1) = 3$ and $f(1) = -1$. The graph crosses the $x$-axis three times, at irrational numbers.
:::

## Lowest terms

::: example ex:rrt-lowest-terms (A non-example: a fraction not in lowest terms)
The number $\frac{2}{4}$ is a root of $f(x) = 2x - 1$. But the numerator 2 does not divide the constant term $-1$, and the denominator 4 does not divide the leading coefficient 2. This does not contradict the theorem, because $\frac{2}{4}$ is not in lowest terms. In lowest terms it is $\frac{1}{2}$, and 1 divides $-1$ and 2 divides 2.
:::

::: pitfall pit:rrt-candidates-not-roots (A candidate is not a root)
The theorem gives a list of numbers that can be roots. It does not say that any of them is a root. For $x^3 - 3x + 1$ the list is $\pm 1$, and neither is a root. Each candidate must be tested. If no candidate passes the test, the polynomial has no rational root. It can still have irrational roots.
:::

::: check chk:rrt-theorem
1. List the candidates for $3x^3 - x^2 + 6x - 2$, and find the rational root.
2. A polynomial with integer coefficients has the leading coefficient 6 and the constant term 10. Which of $\frac{5}{3}$, $\frac{2}{5}$, $\frac{5}{6}$ and $\frac{1}{4}$ can be roots?
3. Show that $x^4 + 3x^2 + 7x - 1$ has no rational root.
:::
