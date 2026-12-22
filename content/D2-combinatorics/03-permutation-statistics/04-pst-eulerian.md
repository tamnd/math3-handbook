---
title: The Eulerian numbers
---

The number of descents does not have the distribution of the inversions. Its numbers form a new triangle, which Euler met in 1755 when he summed the series $\sum_k k^n x^k$. This section counts the permutations by descents, proves the recurrence of the triangle, and proves two identities of Worpitzky and Euler with one count of words.

## The triangle

::: definition def:pst-eulerian-number (Eulerian number)
For $1 \le k \le n$, the **Eulerian number** $A(n, k)$ is the number of permutations $w \in S_n$ with $\operatorname{des}(w) = k - 1$. The [Eulerian polynomial]{.idx} is $A_n(x) = \sum_{k=1}^{n} A(n, k) \, x^k$.
:::

::: lean def:pst-eulerian-number
:::

So $A_n(x) = \sum_{w \in S_n} x^{\operatorname{des}(w) + 1}$, the generating polynomial of $\operatorname{des} + 1$. The shift by one makes the identities below cleaner. We follow Knuth [@knuth1998, Section 5.1.3]; other books count by $\operatorname{des}(w) = k$ and shift the index. For $n = 3$ the permutation $123$ has no descent, $132$, $213$, $231$ and $312$ have one, and $321$ has two. So $A(3, 1) = 1$, $A(3, 2) = 4$, $A(3, 3) = 1$.

::: proposition prop:pst-eulerian-recurrence (The recurrence for the Eulerian numbers) {lean="none: insertion bijection on descents, long"}
$A(1, 1) = 1$, and for $n \ge 2$ and $1 \le k \le n$,
$$ A(n, k) = k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1) , $$ {#eq:pst-eulerian-rec}
with $A(n - 1, 0) = A(n - 1, n) = 0$. Moreover $A(n, k) = A(n, n + 1 - k)$.
:::

::: proof
Insert $n$ into $v \in S_{n-1}$, as in the proof of @thm:pst-macmahon. The four kinds of gaps change $\operatorname{des}$ as follows. The gap at the end and the $\operatorname{des}(v)$ gaps after a descent keep the number of descents: at a descent $v_i > v_{i+1}$ the result $v_i < n > v_{i+1}$ trades one descent for another. The gap at the front and the gaps after an ascent add one descent. So a $v$ with $k - 1$ descents gives $k$ permutations with $k - 1$ descents. A $v$ with $k - 2$ descents has $n - 2 - (k - 2) = n - k$ ascents, so it gives $n - k + 1$ permutations with $k - 1$ descents. This is @eq:pst-eulerian-rec.

For the symmetry, the [complement]{.idx} $w \mapsto (n + 1 - w_1) \cdots (n + 1 - w_n)$ turns each descent into an ascent and each ascent into a descent. So it is a bijection from the permutations with $k - 1$ descents to those with $n - k$ descents.
:::

@fig:pst-eulerian-triangle shows the triangle up to $n = 7$, beside the Pascal triangle of the same shape. The rows of both are symmetric. The rows of Pascal add up to $2^{n-1}$ and the rows of Euler to $n!$. The rule of Pascal adds the two numbers above. The rule of Euler weights them by $k$ and by $n - k + 1$, the numbers of gaps of each kind.

::: figure fig:pst-eulerian-triangle {fig=d2-pst-eulerian-triangle width=1.0}
Left: the Pascal triangle, $\binom{n-1}{k-1}$ in row $n$. Right: the Eulerian triangle, $A(n, k)$ in row $n$. The coloured entries show @eq:pst-eulerian-rec for $n = 5$, $k = 3$: $66 = 3 \cdot 11 + 3 \cdot 11$.
:::

## Worpitzky's identity

::: theorem thm:pst-worpitzky (Worpitzky's identity) {lean="none: rests on the Eulerian recurrence or barred permutations"}
For each $n \ge 1$, as polynomials in $x$,
$$ x^n = \sum_{k=1}^{n} A(n, k) \binom{x + k - 1}{n} . $$ {#eq:pst-worpitzky}
:::

::: proof
Both sides are polynomials in $x$ of degree at most $n$, so it is enough to prove the identity for the positive integers $x$. Then $x^n$ counts the words $f = f(1) f(2) \cdots f(n)$ with letters in $[x]$. We sort these words by a permutation.

For a word $f$, let $w(f)$ list the places $1, \dots, n$ in the order of their letters, with equal letters in increasing order of places. So $f(w_1) \le f(w_2) \le \dots \le f(w_n)$. If $w_i > w_{i+1}$ is a descent, the letters $f(w_i)$ and $f(w_{i+1})$ cannot be equal, since equal letters keep their places in order. So
$$ f(w_1) \le f(w_2) \le \dots \le f(w_n), \quad \text{with } f(w_i) < f(w_{i+1}) \text{ for each descent } i \text{ of } w . $$ {#eq:pst-compatible}
Conversely, for each permutation $w$, each sequence $a_1 \le \dots \le a_n$ in $[x]$ with $a_i < a_{i+1}$ at the descents of $w$ gives one word, $f(w_i) = a_i$, and $w(f) = w$ for this word.

Fix $w$ with $d$ descents. Subtract from $a_i$ the number of descents of $w$ before place $i$. This turns the sequences of @eq:pst-compatible into the sequences $1 \le b_1 \le \dots \le b_n \le x - d$, and back. By @thm:stars-and-bars there are $\binom{x - d + n - 1}{n}$ of them, the multisets of size $n$ from $[x - d]$, and this binomial coefficient is 0 when $x \le d$. So
$$ x^n = \sum_{w \in S_n} \binom{x - \operatorname{des}(w) + n - 1}{n} = \sum_{k=1}^{n} A(n, k) \binom{x + n - k}{n} . $$
Replace $k$ by $n + 1 - k$ and use $A(n, n + 1 - k) = A(n, k)$ from @prop:pst-eulerian-recurrence.
:::

@fig:pst-worpitzky shows the count. For $n = 2$ and $x = 4$, the 16 words split into the 10 with $f(1) \le f(2)$ and the 6 with $f(1) > f(2)$, and $16 = \binom{5}{2} + \binom{4}{2}$. For $n = 3$ and $x = 3$, $27 = 1 \cdot \binom{5}{3} + 4 \cdot \binom{4}{3} + 1 \cdot \binom{3}{3}$. Geometrically, the cube $[0, 1]^n$ splits into the $n!$ simplices $t_{w_1} \le \dots \le t_{w_n}$, one for each order of the coordinates. Worpitzky's identity counts the lattice points of the cube $[x]^n$ simplex by simplex, with the faces at the descents removed.

::: figure fig:pst-worpitzky {fig=d2-pst-worpitzky width=1.0}
The words $f \colon [n] \to [x]$ as points, coloured by the number of descents of their permutation $w(f)$: filled for 0, hollow for 1, the large dot for 2. Left, $n = 2$, $x = 4$: $10 + 6 = 16$. Right, $n = 3$, $x = 3$: $10 + 16 + 1 = 27$.
:::

## Euler's series

::: theorem thm:pst-eulerian-gf (The series of the powers) {lean="none: rests on Worpitzky"}
For each $n \ge 1$, as formal power series,
$$ \sum_{m \ge 0} m^n x^m = \frac{A_n(x)}{(1 - x)^{n+1}} . $$ {#eq:pst-eulerian-gf}
:::

::: proof
By @eq:pst-worpitzky with $x = m$,
$$ \sum_{m \ge 0} m^n x^m = \sum_{k=1}^{n} A(n, k) \sum_{m \ge 0} \binom{m + k - 1}{n} x^m . $$
Put $j = m + k - 1$. Since $\binom{j}{n} = 0$ for $j < n$ and $k - 1 < n$, the inner sum is $x^{1-k} \sum_{j \ge n} \binom{j}{n} x^j$. By @prop:gf-negative-powers, $\sum_{j \ge n} \binom{j}{n} x^j = x^n / (1 - x)^{n+1}$. So the inner sum is $x^{n+1-k} / (1 - x)^{n+1}$, and
$$ \sum_{m \ge 0} m^n x^m = \frac{1}{(1 - x)^{n+1}} \sum_{k=1}^{n} A(n, k) \, x^{n+1-k} . $$
By the symmetry $A(n, k) = A(n, n + 1 - k)$, the last sum is $A_n(x)$.
:::

For $n = 1$ this is $\sum_m m x^m = x/(1 - x)^2$, and for $n = 2$ it is $\sum_m m^2 x^m = (x + x^2)/(1 - x)^3$. Euler found the numerators in this form [@euler1755]. The test `TestEulerian` checks @eq:pst-eulerian-rec against the count of descents for $n \le 9$, and @eq:pst-worpitzky and @eq:pst-eulerian-gf for $n \le 12$ with the polynomials of `examples/D2/poly`.

::: check chk:pst-eulerian
1. Compute row 5 of the Eulerian triangle from row 4, $1, 11, 11, 1$, by @eq:pst-eulerian-rec.
2. Check @eq:pst-worpitzky for $n = 3$ and $x = 2$.
:::
