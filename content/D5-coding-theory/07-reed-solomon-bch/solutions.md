---
title: Solutions
---

## Check yourself

::: answer chk:rsb-opening
1. The polynomial is $6 - 2x$, so the value is $-2 = 3$.
2. With $e$ wrong values, $f$ agrees with $12 - e$ of them and another cubic with at most $3 + e$. So $e \le 4$.
3. The repetition code of length $n$.
:::

::: answer chk:rsb-rs
1. $d = 9$, so 4 errors or 8 erasures.
2. It is $\mathbb{F}_q^n$ with $d = 1$, and its dual is $\{0\}$.
3. The differences $\alpha_i - \alpha_j$ with $j \ne i$ run through all nonzero elements, so $u_i = -1$ for all $i$. The dual is $\operatorname{RS}_q[q, q - k]$.
:::

::: answer chk:rsb-cyclic
1. $(x - 2)(x - 4) = x^2 - 6x + 8 = x^2 + 4x + 3$.
2. $C_{11}$, since $-4 \equiv 11 \pmod{15}$.
3. Its length is $q$, and 0 is not a power of $\alpha$. The theorem needs the $q - 1$ powers of $\alpha$ as points.
:::

::: answer chk:rsb-bch
1. The run $0, 1, 2$ gives $d \ge 4$.
2. $T = K_1 \cup K_3$ has 12 elements, so $k = 51$.
3. The code $\{0\}$ has no minimum distance, and the proof starts from a nonzero codeword. A run of $n$ exponents is all of $\mathbb{Z}/n\mathbb{Z}$, and this gives $C = \{0\}$.
:::

::: answer chk:rsb-subfield
1. Both are the repetition code over $\mathbb{F}_q$. For the trace use that it is onto (@prop:ffc-trace-onto).
2. The bound is $15 - 4 \cdot 2 = 7$. The subcode is the BCH code with $\delta = 3$, so the dimension is 11.
3. In the step from $\operatorname{Tr}(\lambda (x \cdot y)) = 0$ for all $\lambda$ to $x \cdot y = 0$.
:::

::: answer chk:rsb-concatenation
1. $[12, 4]$ with $d \ge 2 \cdot 3 = 6$.
2. Then the code is linear over $\mathbb{F}_q$. For any bijection it still has $q^{mK}$ words and distance at least $dD$, since different letters go to inner words of distance at least $d$.
3. $(1 - 1/2) \cdot 0.110 = 0.055$.
:::

::: answer chk:rsb-practice
1. Bursts of length at most 30, and the length is 150.
2. At most $\lceil \ell/I \rceil$ letters in each codeword, for $\ell \le In$.
3. $d = 5$, so 2 wrong bytes or 4 erased bytes.
:::

## Exercises

::: solution exr:rsb-list25
The word of $m_0 + m_1 x$ is $(m_0 + m_1, m_0 + 2m_1, m_0 + 3m_1, m_0 + 4m_1)$. For $m_0 = 0, \dots, 4$ the words are

| $m_1$ | words |
| --- | --- |
| 0 | 0000, 1111, 2222, 3333, 4444 |
| 1 | 1234, 2340, 3401, 4012, 0123 |
| 2 | 2413, 3024, 4130, 0241, 1302 |
| 3 | 3142, 4203, 0314, 1420, 2031 |
| 4 | 4321, 0432, 1043, 2104, 3210 |

There are 16 words of weight 3, 8 of weight 4, and the word 0.
:::

::: solution exr:rsb-defining-157
$T = K_1 \cup K_3 = \{1, 2, 3, 4, 6, 8, 9, 12\}$. The check polynomial has the zeros $\alpha^i$ with $i \in K_0 \cup K_5 \cup K_7$, so it is $(1 + x)(1 + x + x^2)(1 + x^3 + x^4) = 1 + x^4 + x^6 + x^7$.

The words of even weight have $c(1) = 0$, so the defining set is $T \cup \{0\}$. The run $0, 1, 2, 3, 4$ gives $d \ge 6$.
:::

::: solution exr:rsb-bytes
The binary code is $[2040, 1784]$ with $d \ge 1 \cdot 33$. The outer decoder corrects 16 wrong bytes. In the best case all 8 bits in each of them are wrong, which is 128 bits. In the worst case 17 wrong bits in 17 bytes are too many for this decoder.
:::

::: solution exr:rsb-depth
The code corrects 16 errors, so we need $16 I \ge 100$, that is, $I \ge 7$. Depth 8 allows bursts of 128 bytes.
:::

::: solution exr:rsb-shorten
We keep the codewords with the last letter 0, and delete this letter. The words with $v_n f(\alpha_n) = 0$ are those with $f = (x - \alpha_n) h$ and $\deg h < k - 1$. So the new words are $(v_i (\alpha_i - \alpha_n) h(\alpha_i))_{i < n}$. This is the GRS code of dimension $k - 1$ with the points $\alpha_1, \dots, \alpha_{n-1}$ and the nonzero multipliers $v_i (\alpha_i - \alpha_n)$.

Each step keeps $n - k$, and $d = n - k + 1$. From $[255, 251]$ we come to $[32, 28]$ after 223 steps and to $[28, 24]$ after 227 steps, both with $d = 5$.
:::

::: solution exr:rsb-other-run
For a word $c$ let $c'_i = \alpha^{i(b-1)} c_i$. Then $c'(\alpha^j) = c(\alpha^{j+b-1})$. So $c$ is in the given code exactly when $c'(\alpha^j) = 0$ for $1 \le j \le n - k$. By @thm:rsb-cyclic-rs this says that $c'_i = f(\alpha^i)$ for some $f$ with $\deg f < k$. So $c_i = \alpha^{-i(b-1)} f(\alpha^i)$.
:::

::: solution exr:rsb-ternary
$K_{qi} = K_i$, so the exponents $i \le \delta - 1$ that are multiples of $q$ add nothing to $T$. There are $\lfloor (\delta - 1)/q \rfloor$ of them. The others give at most $m$ elements each.

For the numbers $m = 3$, and $T = \{1, 3, 9\} \cup \{2, 6, 18\} \cup \{4, 12, 10\}$. So $k = 17$, and the bound is $26 - 3(4 - 1) = 17$ too.
:::

::: solution exr:rsb-simplex-concat
1. An outer word of weight $D$ gives a word of weight exactly $dD$. For the simplex code the parameters are $[49, 3k, 4(8 - k)]$.
2. For $a \ne 0$ the three letters are the three nonzero elements, and their bits are $10$, $01$ and $11$ in some order. So all nonzero words have weight 4, but $dD = 3$.
:::

::: solution exr:rsb-interleaved-cyclic
With $c^{(i)}(x) = a_i(x) g(x)$ and $\deg a_i < k$ the interleaved word is
$$ \sum_{i=0}^{I-1} x^i c^{(i)}(x^I) = \Bigl( \sum_{i=0}^{I-1} x^i a_i(x^I) \Bigr) g(x^I) . $$
The sum in brackets runs through all polynomials of degree less than $Ik$, since we can sort the exponents by their remainder modulo $I$. And $g(x^I)$ is monic, has degree $I(n - k)$ and divides $x^{In} - 1$. So by @thm:cycc-generator the words form the cyclic code with this generator polynomial.
:::

::: solution exr:rsb-lean
```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

/-- A polynomial of degree less than n with n distinct zeros is 0. -/
example {F : Type*} [Field F] {n : ℕ} (a : Fin n → F) (ha : Function.Injective a) (p : F[X])
    (hp : p.natDegree < n) (h : ∀ i, p.eval (a i) = 0) : p = 0 :=
  eq_zero_of_natDegree_lt_card_of_eval_eq_zero p ha h (by simpa using hp)
```

Let $f \ne 0$ have degree less than $k$, and let its codeword have $z$ zeros. The statement for these $z$ points gives $z \le \deg f \le k - 1$. So the weight is at least $n - k + 1$.
:::

::: solution exr:rsb-self-dual
Let $P_i = \prod_{j \ne i} (\alpha_i - \alpha_j) \ne 0$. The condition $v_i = (v_i P_i)^{-1}$ says $v_i^2 = P_i^{-1}$. In characteristic 2 the map $x \mapsto x^2$ is an automorphism of $\mathbb{F}_q$, so there is exactly one such $v_i$, and it is not 0. With $n - k = k$ the dual is the same code.

For $n = q$ we have $P_i = -1 = 1$, so $v_i = 1$. The code is $\operatorname{RS}_q[q, q/2]$.
:::

::: solution exr:rsb-bch-step
1. The element $\beta = \alpha^a$ has order $n$ too. Let $aa' \equiv 1 \pmod n$. Then $\alpha^i = \beta^{a' i}$, so the defining set with respect to $\beta$ is $a'T$. It contains $a'b, a'b + 1, \dots, a'b + \delta - 2$. Now use @thm:rsb-bch-bound for $\beta$.
2. The longest runs with step 1 have two exponents, for example $1, 2$, so $d \ge 3$. With step 3 we have $15, 1, 4$, so $d \ge 4$.
3. The words of even weight form the cyclic code with $T \cup \{0\}$. It has the run $15, 16, 0, 1, 2$, so its nonzero words have weight at least 6. A word of odd weight has weight at least 4 by part 2, so at least 5.
:::

::: solution exr:rsb-delsarte-bch
1. By @prop:rsb-bch-subfield, $C$ is the subfield subcode of $\operatorname{RS}_{2^m}[n, n - 2t]$. The dual of this code is spanned by the words $(\alpha^{ij})_i$ for $1 \le j \le 2t$. By @thm:rsb-delsarte the words of $C^{\perp}$ are $(\operatorname{Tr} F(\alpha^i))_i$ with $F = \sum_{j=1}^{2t} b_j x^j$. Write $j = 2^s j'$ with $j'$ odd, and $b_j = c^{2^s}$. Then $\operatorname{Tr}(b_j x^j) = \operatorname{Tr}(c x^{j'})$ at each point, so only odd exponents remain.
2. For $a \ne 0$ the elements $a \alpha^i$ run through $\mathbb{F}_{2^m}^\times$. The trace is linear and onto $\mathbb{F}_2$, so it is 1 for exactly $2^{m-1}$ elements.
3. The word of $f$ is 0 for $f = a x^5$ with $a \in \mathbb{F}_4$. For $z = \alpha^{5i} \in \mathbb{F}_4$ we have $\operatorname{Tr}(az) = az + (az)^2 + (az)^4 + (az)^8$, and $(az)^4 = az$, so the sum is 0. These are 4 polynomials. The map from $f$ to the word is linear with $2^{12}/2^{10} = 4$ elements in its kernel, so there are no others.
:::

::: solution exr:rsb-wozencraft
1. A nonzero word $(x, \alpha^i x)$ has $x \ne 0$ and determines $\alpha^i$, so it lies in one code only. By @thm:chan-ball-entropy with $r = \lfloor 2m\omega \rfloor$, there are at most $2^{2m h(r/2m)} \le 2^{2m h(\omega)}$ words of weight at most $2m\omega$.
2. The maps $x \mapsto (x, \alpha^i x)$ are linear and one to one. So the code is linear with length $2mN$ and rate $mK/(2mN)$, which goes to $R$. A nonzero outer word has at least $N - K + 1 > (1 - 2R)N$ nonzero letters. At most $B = 2^{2m h(\omega)}$ of their inner words have weight at most $2m\omega$. So the relative distance is at least
$$ \frac{((1 - 2R)N - B) \, 2m\omega}{2mN} = \Bigl( 1 - 2R - \frac{B}{N} \Bigr) \omega . $$
For $\omega < h^{-1}(1/2)$ we have $2h(\omega) < 1$, so $B/N \to 0$ as $m \to \infty$. Choose $\omega$ so near to $h^{-1}(1/2)$ that $(1 - 2R)\omega$ is within $\varepsilon/2$ of the claim, and then $m$ large.
:::

::: solution exr:rsb-compute-bch
The numbers for length 31 are in the table of Section 7.4. For length 15:

| $\delta$ | $k$ | $d$ |
| --- | --- | --- |
| 3 | 11 | 3 |
| 5 | 7 | 5 |
| 7 | 5 | 7 |
| 9 to 15 | 1 | 15 |

An even $\delta$ gives the code of $\delta + 1$. So $d = \delta$ holds for $\delta = 3, 5, 7, 15$ at length 15, and for $\delta = 3, 5, 7, 11, 15, 31$ at length 31.

`TestShortRun` goes through the unions of cosets for length 15. The code with $T = K_3 \cup K_5 = \{3, 5, 6, 9, 10, 12\}$ has $k = 9$. Its longest run is $5, 6$, which gives $d \ge 3$, but $d = 4$. Its even weight subcode, with 0 added to $T$, also has $d = 4$. For all other codes of length 15 the longest run gives $d$.
:::

::: hint exr:rsb-paper
1. A set of $k$ positions votes for $g \ne f$ only if $y$ agrees with $g$ there. At most $k - 1$ of the $n - e$ correct positions agree with $g$, and at most $e$ of the wrong ones.
2. $e \le (n - k)/2$ gives $n - e > e + k - 1$, and $\binom{x}{k}$ increases for $x \ge k$. If $e + k - 1 < k$, the other polynomials get no vote.
3. $\binom{15}{5} = 3003$, and $\binom{255}{223} = \binom{255}{32}$ is about $5 \cdot 10^{40}$. For the first code and $e = 5$ the votes are at least 252 against at most 126.
4. Look at the first section. The number of points is the number of elements of the field.
:::
