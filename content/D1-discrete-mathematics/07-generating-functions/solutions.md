---
title: Solutions
---

## Check yourself

::: answer chk:gf-formal
1. $a_0 b_3 + a_1 b_2 + a_2 b_1 + a_3 b_0 = -1 + 2 - 3 + 4 = 2$.
2. It is the coefficient of $x^3$ in $(1 + x)^4$, which is $\binom{4}{3} = 4$.
3. The derivative is $\sum_{n \ge 1} n x^{n-1} = \sum_{n \ge 0} (n + 1) x^n$, with the coefficients $1, 2, 3, \dots$.
:::

::: answer chk:gf-inverses
1. Here $a_0 = 1$, $a_1 = a_2 = -1$. Then $b_0 = 1$, $b_1 = 1$, $b_2 = -(a_1 b_1 + a_2 b_0) = 2$ and $b_3 = -(a_1 b_2 + a_2 b_1) = 3$. These are the Fibonacci numbers $F_{n+1}$.
2. By @eq:gf-negative-powers with $k = 2$ and $c = -2$, the coefficient is $(n + 1)(-2)^n$.
3. $2 + x$ and $-1$ have inverses. The series $x + x^2$ has the constant term 0, so it has none.
:::

::: answer chk:gf-recurrences
1. $Q(x) = 1 - 3x + 2x^2$ and $P(x) = a_0 + (a_1 - 3a_0) x = 2 - 3x$. Partial fractions then give $a_n = 1 + 2^n$.
2. $\frac{1}{(1 - x)(1 - 2x)} = \frac{2}{1 - 2x} - \frac{1}{1 - x}$, so the coefficient is $2^{n+1} - 1$.
3. $\lfloor 10/2 \rfloor + 1 = 6$ ways.
:::

::: answer chk:gf-catalan
1. $C_9 = \frac{34}{10} \cdot 1430 = 4862$.
2. $UDUDUD = U \, w(L) \, D \, w(R)$ with $w(L)$ empty and $w(R) = UDUD$. So the root has only a right child, and that child has only a right child.
3. The five are $(((ab)c)d)$, $((a(bc))d)$, $((ab)(cd))$, $(a((bc)d))$ and $(a(b(cd)))$. The tree with right children only gives $(a(b(cd)))$.
:::

::: answer chk:gf-partitions
1. Distinct parts: $7$, $6 + 1$, $5 + 2$, $4 + 3$, $4 + 2 + 1$. Odd parts: $7$, $5 + 1 + 1$, $3 + 3 + 1$, $3 + 1 + 1 + 1 + 1$ and seven parts 1. There are five of each.
2. The part 3 occurs $3 = 2 + 1$ times and gives $6$ and $3$; the part 1 occurs twice and gives $2$. The image is $6 + 3 + 2$. For the inverse, $12 = 3 \cdot 4$ gives four parts 3 and $5$ stays: $5 + 3 + 3 + 3 + 3$.
3. After the pass for $k = 1$ all $r_m = 1$. The pass for $k = 2$ gives $r_m = 1, 1, 2, 2, 3, 3, 4$ for $m = 0, \dots, 6$.
:::

::: answer chk:gf-egf
1. $E(2x) = \sum 2^n x^n/n!$ and $E(-x) = \sum (-1)^n x^n/n!$.
2. $D_4/4! = 1 - 1 + \frac12 - \frac16 + \frac{1}{24} = \frac{9}{24}$, so $D_4 = 9$.
3. $S(4, 2) = 2^3 - 1 = 7$.
:::

::: answer chk:gf-convergence
1. The series is $\sum x^n$, with the radius 1.
2. Its coefficients are $3^{n+1} - 2^{n+1}$ (@ex:gf-extra-term), and their quotients tend to 3, so the radius is $\frac13$.
3. $\binom{1/2}{2} = \frac{\frac12 \cdot (-\frac12)}{2} = -\frac18$, and $-\frac12 \cdot (-\frac18) \cdot 16 = 1 = C_1$.
:::

## Exercises

::: solution exr:gf-simple-series
1. $\frac{1}{1 - x^2}$.
2. $\frac{1}{1 - 3x}$.
3. $\sum (n + 1) x^n + \sum x^n = \frac{1}{(1 - x)^2} + \frac{1}{1 - x} = \frac{2 - x}{(1 - x)^2}$.
4. $\frac{x^2}{1 - x}$, the shift of $\frac{1}{1 - x}$ by $x^2$.
5. $\frac{1}{(1 + x)^2}$, from $\frac{1}{(1 - x)^2}$ with $-x$ for $x$.
:::

::: solution exr:gf-read-coefficients
1. $5^n$.
2. $0$ for $n < 3$, and the coefficient of $x^{n-3}$ in $\frac{1}{(1 - x)^2}$, which is $n - 2$, for $n \ge 3$.
3. $(1 + 2x + x^2) \sum x^j$ has the coefficients $1$ for $n = 0$, $1 + 2 = 3$ for $n = 1$, and $1 + 2 + 1 = 4$ for $n \ge 2$.
4. $1$ if 3 divides $n$, and $0$ otherwise.
:::

::: solution exr:gf-small-catalan
1. $C_5 = 14 + 5 + 4 + 5 + 14 = 42$, $C_6 = 42 + 14 + 10 + 10 + 14 + 42 = 132$ and $C_7 = 132 + 42 + 28 + 25 + 28 + 42 + 132 = 429$.
2. A root with a left child gives $U (UD) D = UUDD$. A root with a right child gives $U D (UD) = UDUD$.
3. A triangulation of a pentagon has two diagonals, and they meet at a vertex. So there is one triangulation for each vertex: the two diagonals from that vertex. This gives $5 = C_3$ triangulations.
:::

::: solution exr:gf-small-partitions
1. $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $3 + 1 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$ and six parts 1.
2. Distinct parts: $6$, $5 + 1$, $4 + 2$, $3 + 2 + 1$. Odd parts: $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$ and six parts 1. Four of each.
3. The partition is fixed by the number of parts 2, which is $0, 1, 2, 3$ or $4$. So there are 5, and $\lfloor 8/2 \rfloor + 1 = 5$.
:::

::: solution exr:gf-solve-recurrences
1. $Q(x) = 1 - 5x + 6x^2 = (1 - 2x)(1 - 3x)$ and $P(x) = 0 + (1 - 0) x = x$. Since $x = (1 - 2x) - (1 - 3x)$, $A(x) = \frac{1}{1 - 3x} - \frac{1}{1 - 2x}$, and $a_n = 3^n - 2^n$.
2. $Q(x) = 1 - 6x + 9x^2 = (1 - 3x)^2$ and $P(x) = 1 + (6 - 6) x = 1$. So $A(x) = \frac{1}{(1 - 3x)^2}$ and $a_n = (n + 1) 3^n$. Check: $a_2 = 36 - 9 = 27 = 3 \cdot 9$.
3. $A(x) - 1 = x A(x) + \frac{1}{1 - 2x} - 1$, so $A(x) = \frac{1}{(1 - x)(1 - 2x)} = \frac{2}{1 - 2x} - \frac{1}{1 - x}$ and $a_n = 2^{n+1} - 1$.
:::

::: solution exr:gf-change
1. By @prop:gf-change, $\frac{1}{(1 - x^2)(1 - x^3)}$.
2. Multiply $1 + x^2 + x^4 + \dots$ by $1 + x^3 + x^6 + \dots$ and collect: $c_0, \dots, c_{12} = 1, 0, 1, 1, 1, 1, 2, 1, 2, 2, 2, 2, 3$.
3. Let $e$ be the number of coins of 3 cents. The rest $n - 3e$ must be paid with coins of 2 cents, which is possible in one way when $n - 3e$ is even and at least 0, and in no way otherwise.
4. 9 ways. The number of coins of 10 cents is 0, 1 or 2. For each choice, the rest $r = 20, 10$ or $0$ is paid with coins of 1 and 5 cents in $\lfloor r/5 \rfloor + 1$ ways, which gives $5 + 3 + 1 = 9$.
:::

::: solution exr:gf-sum-of-squares
1. The derivative of $\frac{1}{1 - x}$ is $\frac{1}{(1 - x)^2}$ (Section 2), so $\sum n x^n = \frac{x}{(1 - x)^2}$. By the rule $(A^k)' = k A^{k-1} A'$ with $A = \frac{1}{1 - x}$, the derivative of $\frac{1}{(1 - x)^2}$ is $\frac{2}{(1 - x)^3}$. The product rule gives
$$ \Bigl( \frac{x}{(1 - x)^2} \Bigr)' = \frac{1}{(1 - x)^2} + \frac{2x}{(1 - x)^3} = \frac{1 + x}{(1 - x)^3} , $$
and multiplication by $x$ gives the claim.
2. The partial sums $1^2 + \dots + n^2$ have the series $\frac{x + x^2}{(1 - x)^4}$. By @eq:gf-negative-powers with $k = 4$, the coefficient of $x^n$ is $\binom{n + 2}{3} + \binom{n + 1}{3} = \frac{(n + 1) n}{6} \bigl( (n + 2) + (n - 1) \bigr) = \frac{n (n + 1)(2n + 1)}{6}$.
:::

::: solution exr:gf-egf-basics
1. $E(2x)$; $\sum n \frac{x^n}{n!} = \sum_{n \ge 1} \frac{x^n}{(n - 1)!} = x E(x)$; and $\sum (n + 1)! \frac{x^n}{n!} = \sum (n + 1) x^n = \frac{1}{(1 - x)^2}$.
2. A word is fixed by the set $S$ of positions of the letters $a$ and by a word over $\{b, c\}$ on the other positions. On $S$ there is one structure if $\lvert S \rvert$ is even and none otherwise, with the series $\sum_{m \text{ even}} \frac{x^m}{m!} = \frac{E(x) + E(-x)}{2}$. On the rest there are $2^m$ words, with the series $E(2x)$. By @prop:gf-binomial-convolution and @prop:gf-exp-add the product is $\frac{E(3x) + E(x)}{2}$, so $w_n = \frac{3^n + 1}{2}$.
:::

::: solution exr:gf-partitions-compute
The package `examples/D1/partitions` has both ways: `ByParts` is @alg:partition-numbers and `Pentagonal` is the recurrence. Its test `TestAgree` checks that they agree for $n \le 1000$ and that $p(1000) = 24061467864032622473692149727991$. The pentagonal recurrence uses about $2\sqrt{2n/3}$ earlier values for each $n$, so it makes about $n^{3/2}$ additions in all, against $n^2/2$ for @alg:partition-numbers. So it is the faster one for large $n$.

1. They agree. For all $n \le 1000$, `ByParts` makes about $5 \cdot 10^5$ additions of big integers and `Pentagonal` about $3.5 \cdot 10^4$. The run times follow these counts.
2. $p(405)$ fits into a signed 64-bit integer, and $p(406) > 2^{63} - 1$, so $n = 406$.
3. The check passes: $p(4) = 5$, $p(9) = 30$, $p(14) = 135$, and so on up to $p(999)$.
4. The loop of @alg:partition-numbers with $r_m = r_m + r_{m-k}$ for $m$ from $n$ down to $k$ multiplies by $1 + x^k$. It gives 444793 partitions of 100 into distinct parts.
:::

::: solution exr:gf-catalan-lean
```lean
example (n : ℕ) : catalan n = n.centralBinom / (n + 1) :=
  catalan_eq_centralBinom_div n

example : catalan 4 = 14 := by
  rw [catalan_eq_centralBinom_div]
  decide

example (n : ℕ) : (n + 1) * catalan n = n.centralBinom :=
  succ_mul_catalan_eq_centralBinom n
```
For part 2, $\binom{8}{4} = 70$ and $70 / 5 = 14$. For part 3, the last theorem says that $n + 1$ divides $\binom{2n}{n}$ with the quotient `catalan n`. So the division of natural numbers has the remainder 0, and it gives the same result as the division of rational numbers in @eq:gf-catalan-formula.
:::

::: solution exr:gf-catalan-binomial
For $m \ge 1$,
$$ \binom{1/2}{m} = \frac{\frac12 \bigl( \frac12 - 1 \bigr) \cdots \bigl( \frac12 - m + 1 \bigr)}{m!} = \frac{(-1)^{m-1} \cdot 1 \cdot 3 \cdots (2m - 3)}{2^m \, m!} = \frac{(-1)^{m-1} (2m - 2)!}{2^{2m-1} \, m! \, (m - 1)!} , $$
since $1 \cdot 3 \cdots (2m - 3) = \frac{(2m - 2)!}{2 \cdot 4 \cdots (2m - 2)} = \frac{(2m - 2)!}{2^{m-1} (m - 1)!}$. Put $m = n + 1$:
$$ -\frac12 \binom{1/2}{n+1} (-4)^{n+1} = -\frac12 \cdot \frac{(-1)^n (2n)!}{2^{2n+1} (n + 1)! \, n!} \cdot (-1)^{n+1} 2^{2n+2} = \frac{(2n)!}{(n + 1)! \, n!} . $$
The signs give $(-1)^{2n+2} = 1$, and the powers of 2 cancel.
:::

::: hint exr:gf-central-binomial
1. The quotient $\binom{2n+2}{n+1} / \binom{2n}{n}$ is $\frac{2(2n + 1)}{n + 1}$. Compare the coefficients of $x^n$ on the two sides.
2. The derivative is $-4B^2 + 2(1 - 4x) B B'$; use part 1. A series with the derivative 0 is its constant term, here 1. Then divide by $1 - 4x$.
3. Compare the coefficients of $x^n$ in $B(x)^2$ and in $\frac{1}{1 - 4x}$.
:::

::: hint exr:gf-motzkin
1. A nonempty path starts with a flat step followed by a path of length $n - 1$, or with a step up. In the second case cut at the first return to the axis, as in the proof of @prop:gf-dyck-count.
2. From part 1, $x^2 M^2 = (1 - x) M - 1$. Use it to remove $x^4 M^2$ from $D^2$.
3. Differentiate $D^2$ and multiply by $D$: $(1 - 2x - 3x^2) D' = -(1 + 3x) D$. Here $d_0 = 1$, $d_1 = -1$ and $d_n = -2 M_{n-2}$ for $n \ge 2$. The values are $1, 1, 2, 4, 9, 21, 51$.
:::

::: hint exr:gf-glaisher-three
1. Cancel the factors $1 - x^k$ with $3 \mid k$, with a bound $K$ on the parts as in the proof of @thm:odd-equals-distinct.
2. Each positive integer is $m \cdot 3^j$ in exactly one way with $3 \nmid m$. Write the number of parts $m$ in base 3, and turn a digit $e_j \in \{0, 1, 2\}$ into $e_j$ parts $m \cdot 3^j$.
3. There are seven of each. No part divisible by 3: $5 + 1$, $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$, six parts 1. No part three times: $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $2 + 2 + 1 + 1$.
:::

::: hint exr:gf-involutions
1. Either $\sigma(n) = n$, or $\sigma$ swaps $n$ with one of the other $n - 1$ numbers.
2. The coefficient of $x^n/n!$ in $\hat{T}'$ is $t_{n+1}$, and in $(1 + x) \hat{T}$ it is $t_n + n t_{n-1}$.
3. The derivative of $\sum \frac{x^{2k}}{2^k k!}$ is $x$ times the same series. The equation $G' = (1 + x) G$ fixes each coefficient of $G$ from the ones before it, and $G$ and $\hat{T}$ have the same constant term 1.
4. Use @prop:gf-binomial-convolution. The number of ways to split $2k$ points into $k$ pairs is $\frac{(2k)!}{2^k k!}$.
:::

::: hint exr:gf-sicherman
A die with faces $f_1, \dots, f_6$ has the series $x^{f_1} + \dots + x^{f_6}$, and the pair needs the product $x^2 (1 + x)^2 (1 + x + x^2)^2 (1 - x + x^2)^2$. Each die has the factor $x$, since its faces are positive, and the value 6 at $x = 1$. The factors $1 + x$, $1 + x + x^2$ and $1 - x + x^2$ take the values 2, 3 and 1 at $x = 1$. So each die gets one $1 + x$ and one $1 + x + x^2$. Put both factors $1 - x + x^2$ on one die: the faces are $1, 2, 2, 3, 3, 4$ and $1, 3, 4, 5, 6, 8$.
:::

::: hint exr:gf-bell-egf
1. $B_n = \sum_k S(n, k)$, and only $k \le n$ adds to the coefficient of $x^n$.
2. $E' = E$, so the derivative of $\frac{(E - 1)^k}{k!}$ is $\frac{(E - 1)^{k-1}}{(k - 1)!} E$. Each coefficient of the sum is a finite sum, so the sum can be differentiated term by term.
3. Compare the coefficients of $x^n/n!$ with @prop:gf-binomial-convolution. The values are $1, 1, 2, 5, 15, 52, 203$. For the counting proof, let $k$ be the number of elements of $[n]$ that are not in the block of $n + 1$.
:::

::: hint exr:gf-partition-radius
1. Each factor is a geometric series with positive terms. The product of the $K$ series is $\sum_m p_{\le K}(m) x^m$, and $p_{\le K}(n) = p(n)$.
2. $-\ln(1 - t) = \sum_{m \ge 1} \frac{t^m}{m} \le \sum_{m \ge 1} t^m$.
3. Take the logarithm of the product in part 1, and use $1 - x^k \ge 1 - x$.
4. Take the $n$th root, let $n \to \infty$, and then let $x \to 1$. The Cauchy-Hadamard formula (@thm:cauchy-hadamard) gives the radius at least 1, and $p(n) \ge 1$ gives at most 1.
:::

::: hint exr:gf-pentagonal
1. Expand $\prod_{k \le K} (1 - x^k)$: each term chooses a set of distinct parts, with the sign $(-1)$ to the number of parts.
2. If the map moves the smallest part, the new staircase is at least $s$ long, so the inverse removes it again. Check the two cases $s \le \sigma$ and $s > \sigma$ against each other.
3. The map fails when the staircase contains the smallest part and $s = \sigma$ or $s = \sigma + 1$. With $j$ parts these partitions are $(2j - 1) + \dots + j = \frac{j(3j - 1)}{2}$ and $2j + \dots + (j + 1) = \frac{j(3j + 1)}{2}$.
4. The product of the two sides is 1. Compare the coefficients of $x^n$ for $n \ge 1$.
:::
