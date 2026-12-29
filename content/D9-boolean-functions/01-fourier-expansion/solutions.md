---
title: Solutions
---

## Check yourself

::: answer chk:wcub-opening

1. At $(-1, -1, 1)$ the value is $\frac{1}{2}(-1 - 1 + 1 - 1) = -1$. At $(-1, -1, -1)$ it is $\frac{1}{2}(-3 + 1) = -1$. Both agree with the majority.
2. It is the parity: it is $-1$ exactly when an odd number of signs are $-1$. It equals $\mathrm{Maj}_3$ only at $(1, 1, 1)$ and $(-1, -1, -1)$, so at 2 of the 8 inputs.
3. The polynomial $x_1$. It has one coefficient $1$, so the sum of the squares is $1$.
:::

::: answer chk:wcub-cube

1. $\mathrm{OR}_3$ is $1$ only at $(1, 1, 1)$, so $\mathbb{E}[\mathrm{OR}_3] = \frac{1 - 7}{8} = -\frac{3}{4}$ and $\Pr[\mathrm{OR}_3(x) = -1] = \frac{7}{8}$.
2. At the points $(1, 1)$, $(1, -1)$, $(-1, 1)$, $(-1, -1)$ the products $fg$ are $1, -1, -1, 1$, with the mean $0$. The functions differ at 2 of the 4 points, and $1 - 2 \cdot \frac{1}{2} = 0$.
3. No. In the signs, $x_1 x_2$ goes from $1$ at $(-1, -1)$ to $-1$ at $(1, -1)$. In the bits it is the sum modulo 2, which goes from $1$ at $(1, 0)$ to $0$ at $(1, 1)$. So it is increasing in neither code.
:::

::: answer chk:wcub-expansion

1. $\chi_{\{1, 2\}} \chi_{\{2, 3\}} = \chi_{\{1, 3\}} = x_1 x_3$, with the mean $0$.
2. $x_2 + 3 x_1 x_2$, of degree 2.
3. $\frac{1 + x_1}{2} \cdot \frac{1 + x_2}{2} = \frac{1}{4} + \frac{1}{4} x_1 + \frac{1}{4} x_2 + \frac{1}{4} x_1 x_2$.
:::

::: answer chk:wcub-parseval

1. $\operatorname{Var}(f) = 1 - \frac{1}{4} = \frac{3}{4}$. From $\mathbb{E}[f] = 1 - 2 \Pr[f = -1] = \frac{1}{2}$ we get $\Pr[f = -1] = \frac{1}{4}$, so 2 of the 8 points.
2. No. The number $2^n \hat{f}(S) = \sum_x f(x) \chi_S(x)$ is an integer, so $\hat{f}(S)$ is rational, and $\frac{1}{\sqrt{3}}$ is not.
3. $\operatorname{Cov}(x_1, \mathrm{Maj}_5) = \widehat{\mathrm{Maj}_5}(\{1\}) = \frac{3}{8}$, and $W^{\le 1}[\mathrm{Maj}_5] = 0 + 5 \cdot \frac{9}{64} = \frac{45}{64}$.
:::

::: answer chk:wcub-restrictions

1. The coefficients are the squares of those of $\mathrm{Maj}_3$, so $\mathrm{Maj}_3 \ast \mathrm{Maj}_3 = \frac{1}{4}(x_1 + x_2 + x_3) + \frac{1}{4} x_1 x_2 x_3$.
2. $\mathbb{E}_{\{3\}} \mathrm{Maj}_3 = \frac{1}{2} x_1 + \frac{1}{2} x_2$. It is $1$ at $(1, 1)$, $-1$ at $(-1, -1)$ and $0$ at the two other points.
3. The majority of $x_1$, $x_2$ and $-1$ is $1$ only when $x_1 = x_2 = 1$, so it is $\mathrm{OR}_2$. With $z = -1$, @eq:wcub-restriction gives $\hat{f}_z(\emptyset) = 0 - \frac{1}{2} = -\frac{1}{2}$, $\hat{f}_z(\{1\}) = \frac{1}{2} + 0 = \frac{1}{2}$, $\hat{f}_z(\{2\}) = \frac{1}{2}$ and $\hat{f}_z(\{1, 2\}) = 0 + \frac{1}{2} = \frac{1}{2}$. So $\mathrm{OR}_2 = -\frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_1 x_2$.
:::

::: answer chk:wcub-catalogue

1. For $-x_2$: $W^1 = 1$ and all other weights are $0$. For $\chi_{[n]}$: $W^n = 1$ and all other weights are $0$.
2. Here $m = 3$, $k = 1$ and $j = 0$, so the value is $\frac{1}{1} \cdot \frac{\binom{6}{3}}{2^6} = \frac{20}{64} = \frac{5}{16}$, as in the table.
3. Yes. Its four coefficients are $\pm \frac{1}{2} = \pm 2^{-2/2}$. It is $\mathrm{IP}_2$.
:::

::: answer chk:wcub-transform

1. $10 \cdot 2^9 = 5120$ additions and $5120$ subtractions, so $10\,240$ operations. Each of the $1024$ sums has $1024$ terms and needs $1023$ additions, so the formula needs $1024 \cdot 1023 = 1\,047\,552$ additions.
2. The values are $1, 1, 1, -1$. Round 1 gives $2, 0, 0, 2$, and round 2 gives $2, 2, 2, -2$. Division by $4$ gives $\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{1}{2}$ at $\emptyset$, $\{1\}$, $\{2\}$, $\{1, 2\}$, as in @ex:wcub-and-two.
3. $|C| = 4$. By the formula for subcubes, $\widehat{1_C}$ is nonzero exactly at the 4 subsets of $\{1, 2\}$. The product is $16 = 2^4$.
:::

::: answer chk:wcub-group

1. $H$ is the set of the words with an even number of ones. It contains $000$, and the sum of two such words has an even number of ones. A word $s$ with $s \cdot 110 = s \cdot 101 = 0$ has $s_1 = s_2 = s_3$. So $H^{\perp} = \{000, 111\}$, and $4 \cdot 2 = 8$.
2. The formula gives $\hat{f}(\emptyset) + \hat{f}(\{1, 2, 3\}) = 0 - \frac{1}{2} = -\frac{1}{2}$. In signs, $H$ is $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$ and $(-1, -1, 1)$, with the values $1, -1, -1, -1$ and the mean $-\frac{1}{2}$.
3. The proof of @prop:wcub-homomorphisms gives $S = \{1, 3\}$, so $\varphi = \chi_{\{1, 3\}}$, that is $\varphi(x) = x_1 x_3$.
:::

## Exercises

::: solution exr:wcub-or-two
By @eq:wcub-point, $\mathrm{OR}_2 = -1 + 2 \cdot 1_{\{(1, 1)\}} = -1 + \frac{(1 + x_1)(1 + x_2)}{2} = -\frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_1 x_2$.

The function $x \mapsto -\mathrm{AND}_n(-x)$ is $1$ only where $-x = (-1, \dots, -1)$, that is at $x = (1, \dots, 1)$. So it is $\mathrm{OR}_n$. Since $\chi_S(-x) = (-1)^{|S|} \chi_S(x)$ and $-x$ is uniform, $\widehat{\mathrm{OR}_n}(S) = -(-1)^{|S|} \widehat{\mathrm{AND}_n}(S)$. With @eq:wcub-and this gives $\widehat{\mathrm{OR}_n}(\emptyset) = 2^{1-n} - 1$ and $\widehat{\mathrm{OR}_n}(S) = 2^{1-n}$ for $S \ne \emptyset$. For $n = 2$ this is the expansion above.
:::

::: solution exr:wcub-all-equal
$E = 1_{\{a\}} + 1_{\{-a\}}$ with $a = (1, 1, 1)$. Only the points $a$ and $-a$ count in the mean $\mathbb{E}[E \chi_S]$, so the coefficients are $\frac{1}{8}(\chi_S(a) + \chi_S(-a)) = \frac{1}{8}(1 + (-1)^{|S|})$. This is $\frac{1}{4}$ for $|S|$ even and $0$ for $|S|$ odd, so

$$ E = \frac{1}{4} + \frac{1}{4}(x_1 x_2 + x_1 x_3 + x_2 x_3) . $$

The Boolean function is $1 - 2E = \frac{1}{2} - \frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_3)$. At $(1, 1, 1)$ it is $\frac{1}{2} - \frac{3}{2} = -1$, and at $(1, 1, -1)$ it is $\frac{1}{2} + \frac{1}{2} = 1$.
:::

::: solution exr:wcub-reflection
The point $y = -x$ is uniform when $x$ is uniform, and $\chi_S(-y) = (-1)^{|S|} \chi_S(y)$. So $\hat{g}(S) = \mathbb{E}_x[f(-x) \chi_S(x)] = \mathbb{E}_y[f(y) \chi_S(-y)] = (-1)^{|S|} \hat{f}(S)$.
:::

::: solution exr:wcub-four-means
The mean is the coefficient at $\emptyset$, and the variance is the sum of the other squares.

1. Mean $3$, variance $2^2 + 1^2 = 5$.
2. Mean $\frac{1}{2}$, variance $3 \cdot \frac{1}{4} = \frac{3}{4}$.
3. Mean $0$, variance $4 \cdot \frac{1}{4} = 1$.
4. The indicator is $\frac{1}{4}(1 + x_1)(1 + x_2)$, so the mean is $\frac{1}{4}$ and the variance $3 \cdot \frac{1}{16} = \frac{3}{16}$. This agrees with $p(1 - p)$ for $p = \frac{1}{4}$.
:::

::: solution exr:wcub-odd
By @exr:wcub-reflection, the coefficients of $f(-x)$ are $(-1)^{|S|} \hat{f}(S)$. If $f$ is odd, the uniqueness in @thm:wcub-expansion gives $(-1)^{|S|} \hat{f}(S) = -\hat{f}(S)$, so $\hat{f}(S) = 0$ for $|S|$ even. If $f$ is even, $(-1)^{|S|} \hat{f}(S) = \hat{f}(S)$, so $\hat{f}(S) = 0$ for $|S|$ odd. Conversely, if $\hat{f}(S) = 0$ for all $|S|$ even, then $(-1)^{|S|} \hat{f}(S) = -\hat{f}(S)$ for every $S$. So $f(-x)$ and $-f(x)$ have the same coefficients, and they are the same function.
:::

::: solution exr:wcub-point-indicator
$\widehat{1_{\{a\}}}(S) = \mathbb{E}[1_{\{a\}} \chi_S] = 2^{-n} \chi_S(a)$, since only the point $a$ contributes. The expansion reads $1_{\{a\}}(x) = 2^{-n} \sum_S \chi_S(a) \chi_S(x)$. Multiply by $2^n$.
:::

::: solution exr:wcub-address
For an address $a \in \{-1, 1\}^2$ the indicator of $x = a$ is $\frac{1}{4}(1 + a_1 x_1)(1 + a_2 x_2) = \frac{1}{4} \sum_{T \subseteq \{1, 2\}} \chi_T(a) \chi_T(x)$. The function is $\sum_a 1_{\{a\}}(x) \, y_a$, so

$$ \mathrm{Addr}(x, y) = \sum_{a} \sum_{T \subseteq \{1, 2\}} \frac{\chi_T(a)}{4} \, \chi_T(x) \, y_a . $$

Each term is $\pm \frac{1}{4}$ times a character, on the set $T$ together with the data coordinate $y_a$. Different pairs $(a, T)$ give different sets, so by the uniqueness of the expansion these are the coefficients: $4 \cdot 4 = 16$ of them, each $\pm \frac{1}{4}$. Their squares have the sum $\frac{16}{16} = 1$, as Parseval demands. The set of the pair $(a, T)$ has $|T| + 1$ elements. For each $a$ there is one $T$ of size 0, two of size 1 and one of size 2. So $W^1 = \frac{4}{16} = \frac{1}{4}$, $W^2 = \frac{8}{16} = \frac{1}{2}$ and $W^3 = \frac{1}{4}$, and the other weights are $0$.
:::

::: solution exr:wcub-majority-nine
The line `w := walsh.Weights(walsh.Coefficients(walsh.Values(9, walsh.Majority(9))))` gives the even weights $0$ and

$$ \begin{aligned} W^1 &= \tfrac{11025}{16384} \approx 0.6729 , & W^3 &= \tfrac{525}{4096} \approx 0.1282 , & W^5 &= \tfrac{567}{8192} \approx 0.0692 , \\ W^7 &= \tfrac{225}{4096} \approx 0.0549 , & W^9 &= \tfrac{1225}{16384} \approx 0.0748 . \end{aligned} $$

The test `TestMajorityNine` checks these values. The weight $W^1 \approx 0.6729$ is larger than $2 / \pi \approx 0.6366$, by less than $0.04$.
:::

::: solution exr:wcub-one-coefficient
By @thm:wcub-parseval, $\sum_T \hat{f}(T)^2 = \mathbb{E}[f^2] = 1$ for a Boolean $f$. If $\hat{f}(S)^2 = 1$, then all other coefficients are $0$, and $f = \hat{f}(S) \chi_S = \pm \chi_S$. Without the Boolean values the argument breaks: $1 + x_1$ has $\hat{f}(\emptyset) = 1$ and $\hat{f}(\{1\}) = 1$, and it takes the values $2$ and $0$.
:::

::: solution exr:wcub-change-coordinates
By definition $\hat{g}(s) = 2^{-n} \sum_a f(Aa) (-1)^{s \cdot a}$. Put $b = Aa$. Since $A$ is invertible, $b$ runs over $\mathbb{F}_2^n$ when $a$ does, and $a = A^{-1} b$. Also $s \cdot A^{-1} b = (A^{-1})^{\mathsf{T}} s \cdot b$. So $\hat{g}(s) = 2^{-n} \sum_b f(b) (-1)^{((A^{-1})^{\mathsf{T}} s) \cdot b} = \hat{f}((A^{-1})^{\mathsf{T}} s)$.

So $g$ has the same coefficients as $f$, at other sets, and the weights $W^k$ can change. For $n = 2$, $f(a) = (-1)^{a_1}$ and $A$ with the rows $(1, 1)$ and $(0, 1)$, we get $g(a) = (-1)^{a_1 + a_2} = \chi_{\{1, 2\}}$. The weight moves from level 1 to level 2.
:::

::: solution exr:wcub-large-coefficient
By @thm:wcub-parseval the $2^n$ numbers $\hat{f}(S)^2$ have the sum $1$, so the largest is at least $2^{-n}$. If the largest is exactly $2^{-n}$, then all of them are at most $2^{-n}$ and have the sum $1$, so all are equal to $2^{-n}$, and $f$ is bent. A bent function has $\max_S |\hat{f}(S)| = 2^{-n/2}$ by definition.
:::

::: solution exr:wcub-bent-count
The program runs through the $2^{16}$ tables of values and keeps those whose transform has only the entries $\pm 4$, that is, entries with the square $16$.

```go file=examples/D9/walsh/walsh_test.go region=bentcount
count := 0
v := make([]int64, 16)
for m := range 1 << 16 {
    for x := range v {
        v[x] = 1 - 2*int64(m>>x&1)
    }
    Transform(v)
    bent := true
    for _, a := range v {
        bent = bent && a*a == 16
    }
    if bent {
        count++
    }
}
```

It finds 896 bent functions on 4 bits; the test `TestBentFourBits` checks this number. On 2 bits it finds 8. These are the functions with an odd number of values $-1$. Indeed, a sum of four signs is $\pm 2$ exactly when an odd number of them are $-1$, and each $f \chi_S$ then also has an odd number of values $-1$. The 8 functions are $\pm \mathrm{AND}_2(\pm x_1, \pm x_2)$.
:::

::: solution exr:wcub-affine-equality
In words, $x \in a + H$ exactly when $a + x \in H$, so $1_{a + H}(x) = 1_H(a + x)$. By the rule for shifts in @sec:wcub-group and @prop:wcub-poisson,

$$ \widehat{1_{a + H}}(s) = (-1)^{s \cdot a} \, \widehat{1_H}(s) = (-1)^{s \cdot a} \, \frac{|H|}{2^n} \, 1_{H^{\perp}}(s) . $$

So $|\operatorname{supp} 1_{a + H}| = |H|$ and $|\operatorname{supp} \widehat{1_{a + H}}| = |H^{\perp}| = 2^n / |H|$ by @lem:wcub-subspace-sum, with the product $2^n$. The function $\chi_T 1_{a + H}$ has the same support of values. Its coefficient at $S$ is $\widehat{1_{a + H}}(S \triangle T)$, since $\chi_T \chi_U = \chi_{U \triangle T}$. So the support of its coefficients has the same size too.
:::

::: solution exr:wcub-symmetric

1. A permutation $\pi$ of the coordinates does not change $|x|$, so $f(x^{\pi}) = f(x)$. As in the proof of @prop:wcub-majority, $\hat{f}(S) = \hat{f}(\pi(S))$, and each set of size $k$ is $\pi([k])$ for some $\pi$.
2. Take $S = [k]$. A point $x$ with $|x| = j$ that has $i$ coordinates $-1$ inside $S$ has $\chi_S(x) = (-1)^i$. There are $\binom{k}{i} \binom{n-k}{j-i}$ such points. So $c_k = 2^{-n} \sum_x f(x) \chi_S(x)$ is the stated sum.
3. Here $F(j) = 1$ for $j < n$ and $F(n) = -1$, so $F(j) = 1 - 2 \cdot [j = n]$. For $F = 1$ the double sum is $\sum_i (-1)^i \binom{k}{i} \sum_j \binom{n-k}{j-i} = 2^{n-k} (1 - 1)^k$, which is $2^n$ for $k = 0$ and $0$ for $k \ge 1$. For $j = n$ only $i = k$ gives a nonzero term, namely $(-1)^k$. So $c_0 = 1 - 2^{1-n}$ and $c_k = -2^{1-n}(-1)^k = (-1)^{k+1} 2^{1-n}$ for $k \ge 1$, as in @eq:wcub-and.
:::

::: solution exr:wcub-bent-even
The number $2^n \hat{f}(S) = \sum_x f(x) \chi_S(x)$ is an integer. For a bent $f$ its absolute value is $2^{n/2}$, and $2^{n/2}$ is an integer only for $n$ even, since $\sqrt{2}$ is irrational.

Let $f$ be bent on the bits in $A$ and $g$ bent on the bits in $B$, with $|A| = n$, $|B| = m$ and $A \cap B = \emptyset$. Then $fg$ is Boolean, and by @lem:wcub-product each coefficient of $fg$ has the absolute value $2^{-n/2} \cdot 2^{-m/2} = 2^{-(n+m)/2}$. So $fg$ is bent. With $\mathrm{AND}_2$ as the bent function on 2 bits, this gives a bent function for every even $n \ge 2$, namely $\mathrm{IP}_n$.
:::

::: solution exr:wcub-uncertainty-equality

1. The proof gives $M^2 \le |A| \, \lVert f \rVert_2^2 \le |A| \, |B| \, 2^{-n} M^2$. If $|A| \, |B| = 2^n$, both steps are equalities. In the second, $\sum_{x \in B} f(x)^2 = |B| M^2$ with each term at most $M^2$, so $|f(x)| = M$ on $B$. In the first, the chain $M \le \sum_{S \in A} |\hat{f}(S)| \le |A|^{1/2} \lVert f \rVert_2$ has equal ends, so both of its steps are equalities. Equality in the inequality of Cauchy and Schwarz means that the list $(|\hat{f}(S)|)_{S \in A}$ is a multiple of the list of ones. So $|\hat{f}(S)|$ is the same for all $S \in A$. Now take any $x \in B$. Then $M = |f(x)| = |\sum_{S \in A} \hat{f}(S) \chi_S(x)| \le \sum_{S \in A} |\hat{f}(S)| = M$. A sum of real numbers whose absolute value is the sum of their absolute values has all its nonzero terms of one sign, here the sign of $f(x)$.
2. Put $y = x_0 x$, which is uniform with $x$, and use $\chi_S(x) = \chi_S(x_0) \chi_S(y)$. This gives $\hat{g}(S) = \chi_S(x_0) \hat{f}(S) / f(x_0)$. So $\operatorname{supp} \hat{g} = A$, and the support of $g$ is $x_0 B$, with $|B|$ points. Then $g$ satisfies the same equality, and $g(\boldsymbol{1}) = 1$ and $\max |g| = 1$. The third fact of step 1, at the point $\boldsymbol{1}$, says that each $\hat{g}(S) \chi_S(\boldsymbol{1}) = \hat{g}(S)$, $S \in A$, is positive. With the second fact, $\hat{g}(S) = c$ for all $S \in A$. Then $1 = g(\boldsymbol{1}) = \sum_{S \in A} \hat{g}(S) = |A| \, c$.
3. Let $B'$ be the support of $g$. For $x \in B'$ the third fact gives $\chi_S(x) = \varepsilon(x)$ for all $S \in A$, where $\varepsilon(x) = g(x) \in \{-1, 1\}$. So $h(x) = \chi_{S_0}(x) g(x) = \varepsilon(x)^2 = 1$ on $B'$, and $h = 0$ outside $B'$. The coefficients of $h$ are $\hat{h}(U) = \hat{g}(U \triangle S_0)$, so $\operatorname{supp} \hat{h} = A' = \{S \triangle S_0 : S \in A\}$, with the value $1 / |A|$ at each set. For $x \in B'$ and $U = S \triangle S_0 \in A'$ we have $\chi_U(x) = \chi_S(x) \chi_{S_0}(x) = \varepsilon(x)^2 = 1$. Conversely, if $\chi_U(x) = 1$ for all $U \in A'$, then $h(x) = \sum_{U \in A'} \frac{1}{|A|} \chi_U(x) = 1$, so $x \in B'$. Thus $B'$ is the set of the common points where all $\chi_U$, $U \in A'$, are $1$. By @prop:wcub-homomorphisms each $\chi_U$ respects the product, so $B'$ contains $\boldsymbol{1}$ and the product of any two of its points. In the code of words, $B'$ is a subspace $H$.
4. From step 3, $g = \chi_{S_0} h = \chi_{S_0} 1_H$, since $\chi_{S_0}^2 = 1$. Then $f(y) = f(x_0) \, g(x_0 y) = f(x_0) \chi_{S_0}(x_0) \, \chi_{S_0}(y) \, 1_H(x_0 y)$. The point $x_0 y$ is in $H$ exactly when $y$ is in $x_0 H$, which in words is $a + H$ for the word $a$ of $x_0$. So $f = c \, \chi_{S_0} 1_{a + H}$ with $c = f(x_0) \chi_{S_0}(x_0) \ne 0$. Conversely, @exr:wcub-affine-equality shows that each such function reaches equality, and a factor $c \ne 0$ changes no support.

A search over all functions on 3 bits with values in $\{-1, 0, 1, 2\}$ finds 307 cases of equality, and each of them has this form.
:::

::: solution exr:wcub-lean-majority
After the cases on $a$, $b$ and $c$ each goal is a statement about fixed integers. The tactic `norm_num` decides the condition of the `if` and computes both sides.

```lean
import Mathlib.Tactic

example (a b c : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
    2 * (if a + b + c > 0 then (1 : ℤ) else -1) = a + b + c - a * b * c := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> rcases hc with rfl | rfl <;> norm_num
```
:::
