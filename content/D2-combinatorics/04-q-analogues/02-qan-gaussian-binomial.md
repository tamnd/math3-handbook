---
title: Gaussian binomial coefficients
---

The binomial coefficient $\binom{n}{k}$ is $n!/(k!\,(n - k)!)$. Replace each factorial by a $q$-factorial and you get its $q$-analogue. This section shows that the result is a polynomial with nonnegative integer coefficients, by finding what the coefficients count.

## The definition

::: definition def:qan-gaussian-binomial (Gaussian binomial coefficient)
For integers $0 \le k \le n$, the **Gaussian binomial coefficient** is
$$ \binom{n}{k}_q = \frac{[n]_q!}{[k]_q! \, [n - k]_q!} . $$ {#eq:qan-gaussian}
For $k < 0$ or $k > n$ we set $\binom{n}{k}_q = 0$.
:::

::: lean def:qan-gaussian-binomial
:::

The Gaussian binomial coefficients are also called $q$-binomial coefficients or Gaussian polynomials. By definition they are quotients of polynomials. For example,
$$ \binom{4}{2}_q = \frac{[4]_q \, [3]_q}{[2]_q \, [1]_q} = \frac{(1 + q)(1 + q^2)(1 + q + q^2)}{1 + q} = 1 + q + 2q^2 + q^3 + q^4 , $$
the polynomial of @fig:qan-opening. Here $1 + q$ divides $[4]_q = (1 + q)(1 + q^2)$, and the quotient is a polynomial. The first theorem of the section shows that this always happens. Two cases are immediate: $\binom{n}{0}_q = \binom{n}{n}_q = 1$, and $\binom{n}{1}_q = [n]_q!/[n - 1]_q! = [n]_q$.

## Inversions of words

Let $W(n, k)$ be the set of words $u = u_1 u_2 \cdots u_n$ with $k$ letters 1 and $n - k$ letters 0. It has $\binom{n}{k}$ elements, one for each choice of the places of the ones. An [inversion]{.idx} of a word $u$ is a pair of places $i < j$ with $u_i > u_j$, as for permutations in @def:pst-inversion. In a word of zeros and ones, an inversion is a 1 that stands before a 0. We write $\operatorname{inv}(u)$ for the number of inversions. The word $0^{n-k} 1^k$ has no inversion, and $1^k 0^{n-k}$ has the most, $k (n - k)$.

::: theorem thm:qan-inversions-of-words (Inversions of words)
For $0 \le k \le n$,
$$ \sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} = \binom{n}{k}_q . $$ {#eq:qan-words}
:::

::: proof
We build a bijection $\Phi$ from $S_n$ to the triples $(u, w', w'')$ with $u \in W(n, k)$, $w' \in S_k$ and $w'' \in S_{n-k}$. Call the values $n - k + 1, \dots, n$ large and the values $1, \dots, n - k$ small. For $w \in S_n$:

- $u_i = 1$ when $w_i$ is large and $u_i = 0$ when $w_i$ is small;
- $w'$ is the sequence of the large values of $w$ in their order in $w$, each decreased by $n - k$, a permutation of $[k]$;
- $w''$ is the sequence of the small values of $w$ in their order in $w$, a permutation of $[n - k]$.

For example, with $n = 5$ and $k = 2$, the permutation $w = 41523$ gives $u = 10100$, $w' = 12$ and $w'' = 123$. Given the triple, we find $w$ back. Put the entries of $w'$, increased by $n - k$, in order into the places of the ones of $u$, and the entries of $w''$ into the places of the zeros. So $\Phi$ is a bijection.

Now sort the inversions $(i, j)$ of $w$ by the sizes of $w_i$ and $w_j$. If both are large, the pair is an inversion of $w'$, and each inversion of $w'$ arises once in this way. If both are small, the pair is an inversion of $w''$. If one is large and one is small, the pair is an inversion exactly when the large value comes first, that is, when $u_i = 1$ and $u_j = 0$. So
$$ \operatorname{inv}(w) = \operatorname{inv}(u) + \operatorname{inv}(w') + \operatorname{inv}(w'') . $$
Sum $q^{\operatorname{inv}(w)}$ over $S_n$ through the bijection $\Phi$. The sum over the triples factors, and @eq:qan-factorial-inversions gives
$$ [n]_q! = \Bigl( \sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} \Bigr) \, [k]_q! \, [n - k]_q! . $$
Divide by $[k]_q! \, [n - k]_q!$, which is not the zero polynomial.
:::

::: lean thm:qan-inversions-of-words
:::

The theorem answers the first part of @exr:pst-maj-q-binomial. The second part says that the major index has the same polynomial on $W(n, k)$, so the Gaussian binomial coefficients are Mahonian on words as well.

::: proposition prop:qan-polynomial (Gaussian binomials are polynomials)
For $0 \le k \le n$, $\binom{n}{k}_q$ is a polynomial in $q$ of degree $k (n - k)$. Its coefficients are nonnegative integers, its constant term and its leading coefficient are 1, and the coefficient of $q^i$ is the number of words in $W(n, k)$ with $i$ inversions.
:::

::: proof
By @thm:qan-inversions-of-words the coefficient of $q^i$ counts the words with $i$ inversions. The only word with no inversion is $0^{n-k} 1^k$, and the only word with $k (n - k)$ inversions is $1^k 0^{n-k}$, the largest possible number.
:::

::: lean prop:qan-polynomial
:::

::: corollary cor:qan-q-to-one (The value at q = 1)
At $q = 1$, $[n]_1 = n$, $[n]_1! = n!$ and $\binom{n}{k}_1 = \binom{n}{k}$.
:::

::: proof
The first two hold term by term. For the third, the coefficients of $\binom{n}{k}_q$ add up to $|W(n, k)| = \binom{n}{k}$ by @prop:qan-polynomial.
:::

::: lean cor:qan-q-to-one
:::

## The q-Pascal rules

Pascal's rule $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ has two $q$-analogues. They differ in the power of $q$, and they agree at $q = 1$.

::: theorem thm:qan-pascal (The q-Pascal rules)
For $1 \le k \le n - 1$,
$$ \binom{n}{k}_q = \binom{n-1}{k-1}_q + q^k \binom{n-1}{k}_q , $$ {#eq:qan-pascal-1}
$$ \binom{n}{k}_q = q^{n-k} \binom{n-1}{k-1}_q + \binom{n-1}{k}_q . $$ {#eq:qan-pascal-2}
:::

::: proof
Sort the words $u \in W(n, k)$ by their last letter. If $u_n = 1$, the last letter is in no inversion, and $u_1 \cdots u_{n-1}$ is any word of $W(n - 1, k - 1)$ with the same number of inversions. If $u_n = 0$, the last letter forms an inversion with each of the $k$ ones, and $u_1 \cdots u_{n-1}$ is any word of $W(n - 1, k)$. Sum $q^{\operatorname{inv}(u)}$ over the two kinds and use @thm:qan-inversions-of-words: this gives @eq:qan-pascal-1. Sort by the first letter instead. A first letter 1 forms an inversion with each of the $n - k$ zeros, and a first letter 0 is in no inversion. This gives @eq:qan-pascal-2.
:::

::: lean thm:qan-pascal
:::

There is also a proof by algebra. Take out the common factor $[n - 1]_q! / ([k]_q! \, [n - k]_q!)$ from the right side of @eq:qan-pascal-1. What remains is $[k]_q + q^k [n - k]_q$, which is $[n]_q$ by @eq:qan-q-add. For @eq:qan-pascal-2 use $[n]_q = [n - k]_q + q^{n-k} [k]_q$. Either rule, with the boundary values $\binom{n}{0}_q = \binom{n}{n}_q = 1$, determines all the Gaussian binomial coefficients by induction on $n$.

The first rule gives a triangle like Pascal's, in @fig:qan-q-pascal. Each entry is the sum of the entry above it on the left and $q^k$ times the entry above it on the right. The coloured entries show $\binom{5}{2}_q = \binom{4}{1}_q + q^2 \binom{4}{2}_q$: the string $1122211$ is $1111$ plus $11211$ moved two places to the right.

::: figure fig:qan-q-pascal {fig=d2-qan-q-pascal width=1.0}
The Gaussian binomial coefficients $\binom{n}{k}_q$ for $0 \le k \le n \le 6$. Each entry lists the coefficients of $q^0, q^1, q^2, \dots$ from left to right, so $11211$ is $1 + q + 2q^2 + q^3 + q^4$. The coloured entries are an instance of @eq:qan-pascal-1.
:::

The program `Gaussian` of `examples/D2/qbinom` builds the rows by @eq:qan-pascal-1, with the polynomials of `examples/D2/poly`. The multiplication by $q^j$ moves the coefficients $j$ places up.

```go file=examples/D2/qbinom/qbinom.go region=pascal
row := []poly.Poly{poly.New(1)} // row 0 of the q-Pascal triangle
for m := 1; m <= n; m++ {
    next := make([]poly.Poly, m+1)
    next[0], next[m] = poly.New(1), poly.New(1)
    for j := 1; j < m; j++ {
        // [m j] = [m-1 j-1] + q^j [m-1 j]
        shifted := poly.Mul(poly.Monomial(1, j), row[j])
        next[j] = poly.Add(row[j-1], shifted)
    }
    row = next
}
```

The tests compare each entry with the quotient @eq:qan-gaussian, computed by division of polynomials, and with the inversions of all words of $W(n, k)$, for $n \le 12$.

## Symmetry and unimodality

::: proposition prop:qan-symmetry (Symmetry)
For $0 \le k \le n$,
$$ \binom{n}{k}_q = \binom{n}{n - k}_q \qquad \text{and} \qquad q^{k(n-k)} \binom{n}{k}_{1/q} = \binom{n}{k}_q . $$ {#eq:qan-symmetry}
:::

::: proof
The first equation holds because the definition @eq:qan-gaussian is symmetric in $k$ and $n - k$. For the second, write $\binom{n}{k}_q = \sum_i a_i q^i$, where $a_i$ is the number of words in $W(n, k)$ with $i$ inversions. Reversal of the letters maps $W(n, k)$ to itself. A word has $k(n - k)$ pairs of a 1 and a 0. Such a pair is an inversion of the reversed word exactly when the matching pair is not an inversion of $u$, so $i$ inversions become $k(n - k) - i$. Hence $a_i = a_{k(n-k)-i}$, which is the second equation.
:::

::: lean prop:qan-symmetry
:::

The second equation says that the coefficients read the same forwards and backwards: the polynomial is palindromic. @fig:qan-coefficients shows the coefficients of $\binom{8}{4}_q$. They rise to the middle and then fall.

::: figure fig:qan-coefficients {fig=d2-qan-coefficients width=1.0}
The coefficients of $\binom{8}{4}_q$, from $q^0$ to $q^{16}$. They add up to $\binom{8}{4} = 70$, read the same in both directions, and never fall before the middle term 8.
:::

A sequence $a_0, a_1, \dots, a_m$ is [unimodal]{.idx} when it rises to a maximum and then falls: there is a $j$ with $a_0 \le a_1 \le \dots \le a_j \ge a_{j+1} \ge \dots \ge a_m$. Rows of binomial coefficients are unimodal, by the ratio $\binom{n}{k+1} / \binom{n}{k} = (n - k)/(k + 1)$. No such ratio exists for the coefficients of a Gaussian binomial, and the known proofs of their unimodality are long.

::: theorem thm:qan-unimodal (Sylvester's theorem) {lean="none: Sylvester's theorem needs sl2 representations or O'Hara's proof, long"}
For $0 \le k \le n$, the coefficients of $\binom{n}{k}_q$ form a unimodal sequence.
:::

We do not prove @thm:qan-unimodal. J. J. Sylvester proved it in 1878 [@sylvester1878b] with the invariants of binary forms. Later proofs use the representations of a Lie algebra, and K. O'Hara found a proof by explicit maps of partitions in 1990 [@ohara1990]. @exr:qan-unimodal outlines the proof by linear algebra. The tests of `examples/D2/qbinom` check the theorem for $n \le 12$.

::: check chk:qan-gaussian-binomial
1. Compute $\binom{5}{2}_q$ from @eq:qan-gaussian and from @eq:qan-pascal-2.
2. List the words of $W(5, 2)$ with 3 inversions.
3. What is the coefficient of $q$ in $\binom{n}{k}_q$ for $1 \le k \le n - 1$?
:::
