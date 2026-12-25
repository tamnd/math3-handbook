---
title: Solutions
---

## Check yourself

::: answer chk:ldec-opening
1. It has none. For $e = 0$ the answer for $y = c$ must contain $c$, and the empty set does not. So no $e$ has the property in @def:ldec-radius.
2. For $e \le \lfloor (d - 1)/2 \rfloor$. If $2e \ge d$, there is a word $y$ at distance at most $e$ from both of two codewords at distance $d$.
3. For example, by a checksum in the message, or by the smallest distance to $y$. One can also use how sure the receiver is of each letter.
:::

::: answer chk:ldec-johnson
1. $J_2(3/8) = \frac12(1 - \sqrt{1/4}) = 1/4$. Here $d = 6 \le 8 = \theta n$, and $e < 4$. For $e = 3$ the bound is $6/(6 - 6 + 9/8) = 16/3$, so there are at most 5 codewords.
2. In the estimate of $S \cdot S$. The products with $i \ne j$ are at most $\theta n - d$ because $c_i \ne c_j$.
3. $64 - \sqrt{192} \approx 50.14$, so $0 \le e \le 50$.
:::

::: answer chk:ldec-capacity
1. $L = \lceil 33.3 \rceil = 34$. The rate is about $1 - 0.469 - 0.03 = 0.501$, since $(\log_2 L)/n$ tends to 0.
2. Two of the random words can be equal. The independence is a property of the $X_i$ with their indices.
3. No. By @eq:ldec-large-q, $1 - h_q(0.5) \le 0.5$. With $\varepsilon = 0.1$ the rate $0.6$ is at least $1 - h_q(0.5) + \varepsilon$. So for large $n$ some ball holds at least $q^{0.05n}$ codewords.
:::

::: answer chk:ldec-sudan
1. $N_3(4) = 5 + 3 + 1 = 9$. So $D = 4$ is enough for $n \le 8$.
2. $Q = xy - x^2$ has weighted degree 2 and is 0 at all points with $y = x$. Its only factor of the form $y - f(x)$ is $y - x$. The algorithm returns $f = x$, which agrees in 5 places.
3. The $g(\alpha_i) = 0$ give more than $D$ different roots of $g$ only if the $\alpha_i$ are distinct.
:::

::: answer chk:ldec-multiplicity
1. It is 2 at $(0, 0)$. At $(1, 1)$, $Q(x + 1, y + 1)$ has the linear part $2y - 3x$ and no constant term, so it is 1. At $(1, 2)$ it is 0, since $Q(1, 2) = 3$.
2. $g^{[1]} = 3x^2 = 0$, $g^{[2]} = 3x = 0$ and $g^{[3]} = 1$. The usual derivatives are all 0.
3. $32 \cdot 6 = 192$, the row $r = 3$.
:::

::: answer chk:ldec-gs
1. There are 15 equations. $N_2(4) = 15$ is not enough, and $N_2(5) = 21$ is. So $D = 5$, $t = 3$, and the radius is 2.
2. $e = 50$, against $\lfloor 60/2 \rfloor = 30$.
3. Count how often each element occurs in $y$, and return the elements that occur at least $t$ times.
:::

::: answer chk:ldec-roots
1. One call for $s = 0$ and one for $s = 1$, since $Q(0, y) = y^2$ has the root 0 only. Then $Q(x, xy) = x^2(y^2 - 1)$ gives the roots 1 and 4, so there are two calls for $s = 2$. The list is $x$ and $-x$.
2. After division by $x$ the polynomial is $y - 1$, and the only answer is 1. Without step 4 we have $Q(0, y) = 0$, and step 5 tries all $q$ elements. For larger $k$ this can grow like $q^k$.
3. At most $\lfloor 32/3 \rfloor = 10$.
:::

::: answer chk:ldec-limits
1. $63/128 \approx 0.49$, then $1 - 1/8 = 0.875$, and $1 - (1/32)^{2/3} \approx 0.90$.
2. Errors at 0, 1, 2 and 3 make only the first letter wrong. Errors at 0, 4, 8 and 12 make all four letters wrong.
3. Through more than $\sqrt{64 \cdot 3} \approx 13.86$ points, so 14.
:::

## Exercises

::: solution exr:ldec-weight
The degree is $3 + 3 \cdot 2 = 9$. The monomials $x^3$ and $y$ have the weighted degree 3.
:::

::: solution exr:ldec-count-six
For $j = 0, 1, 2, 3$ there are $7, 5, 3, 1$ values of $i$. The sum is 16. The estimate is $49/4 = 12.25$.
:::

::: solution exr:ldec-johnson-sixteen
$16 - \sqrt{16} = 12$, and $e$ must be smaller, so $e \le 11$. For $q = 16$ we have $\theta = 15/16$ and $J_{16}(15/16) = \theta = 15/16$. So @thm:ldec-johnson allows $e < 15$, that is $e \le 14$. For $e = 14$ its bound is $15/(15 - 28 + 196/15) = 225$. The first radius is smaller because it holds for all $q$.
:::

::: solution exr:ldec-count-lower
Let $a = k - 1$ and $\ell = \lfloor D/a \rfloor$. The right side is $\sum_{j=0}^{m} (D + 1 - aj)$, and $N_k(D)$ is this sum for $m = \ell$. For $m < \ell$ the terms with $m < j \le \ell$ are missing, and they are positive. For $j > \ell$ we have $aj \ge D + 1$, so the additional terms are at most 0. Equality holds for $m = \ell$. If $a(\ell + 1) = D + 1$, it also holds for $m = \ell + 1$.
:::

::: solution exr:ldec-welch
Let $Q = N - yE$ and $D = t + k - 1$. Then $Q \ne 0$, since $E$ is monic. The weighted degree of $N$ is at most $t + k - 1$, and that of $yE$ is $t + k - 1$. Also $Q(\alpha_i, y_i) = 0$ for all $i$. The polynomial $f$ agrees with $y$ in at least $n - t \ge t + k > D$ places. By @prop:ldec-divides, $y - f$ divides $Q$. Put $y = f(x)$. Then $N - fE = 0$.
:::

::: solution exr:ldec-product
Write $P(x + a, y + b) = P_r + P'$, where $P_r \ne 0$ is the sum of the terms of total degree $r$ and $P'$ has only terms of higher degree. Write $Q(x + a, y + b) = Q_s + Q'$ in the same way. The product is $P_r Q_s$ plus terms of total degree larger than $r + s$. The ring $F[x, y]$ is a domain, so $P_r Q_s \ne 0$, and all its terms have total degree $r + s$.
:::

::: solution exr:ldec-range-better
Let $s = \delta/\theta \in [0, 1]$ and $w = 1 - s/2 - s^2/8$. Then $w > 0$, and $w^2 = 1 - s + s^3/8 + s^4/64 \ge 1 - s$. So $\sqrt{1 - s} \le w$, and $J_q(\delta) = \theta(1 - \sqrt{1 - s}) \ge \theta(s/2 + s^2/8) = \delta/2 + \delta^2/(8\theta)$.
:::

::: solution exr:ldec-tree
$Q(0, y) = (y - 1)^2(y - 3)$ has the roots 1 and 3, so there are two calls for $s = 1$.

For $\gamma = 1$ we get $Q(x, xy + 1) = x^2(y - 1)(y - 2)(xy - 2)$. After division by $x^2$, the value at $x = 0$ is $-2(y - 1)(y - 2)$, with the roots 1 and 2. For $\gamma = 3$ we get $(xy + 2 - x)(xy + 2 - 2x) \, xy$. After division by $x$, the value at $x = 0$ is $4y$, with the root 0.

So there are three calls for $s = 2$. All pass the test, and the list is $1 + x$, $1 + 2x$ and $3$.
:::

::: solution exr:ldec-unfold
Write the columns one after another. This gives a word of $\operatorname{RS}_q[n, k]$ with the points $1, \gamma, \dots, \gamma^{n-1}$. A wrong column has at most $m$ wrong values. So there are at most $em$ errors, and $em < n(1 - \sqrt{(k - 1)/n}) = n - \sqrt{n(k - 1)}$. By @thm:ldec-guruswami-sudan the algorithm finds $f$ for a suitable $r$. So folding never makes the radius smaller. The gain comes from decoders that use the columns.
:::

::: solution exr:ldec-lean
```lean
import Mathlib.Algebra.Polynomial.RingDivision

open Polynomial

theorem pow_dvd_of_multiplicity {F : Type*} [Field F] {p : F[X]} (hp : p ≠ 0)
    {a : F} {r : ℕ} (h : r ≤ p.rootMultiplicity a) : (X - C a) ^ r ∣ p :=
  (le_rootMultiplicity_iff hp).mp h
```

For $p = 0$ every power of $x - a$ divides $p$, but the root multiplicity is 0. So the direction from the division to $r \le 0$ is false for $r \ge 1$.
:::

::: solution exr:ldec-mean
In the proof of @thm:ldec-johnson the distances to $y$ occur only in $S \cdot \varphi(y) = \sum_i (\theta n - d(c_i, y))$. This is $M(\theta n - e)$ if $e$ is the mean. The rest of the proof uses only $e < n J_q(d/n)$, so @eq:ldec-johnson-count and the first inequality hold.

The bound $qdn$ needs that $q(\theta n d - 2\theta n e + e^2)$ is a positive integer. If $e$ is not an integer, this number can be near 0.
:::

::: solution exr:ldec-random-linear
Suppose that a ball $B(y, \lfloor \rho n \rfloor)$ contains $mG$ for at least $q^s$ messages $m$. These messages span a space of dimension at least $s$, since a space of dimension $s - 1$ has only $q^{s-1}$ elements. So $s$ of them are linearly independent.

Fix $y$ and independent messages $m_1, \dots, m_s$. Then $m_1 G, \dots, m_s G$ are independent and uniform in $\mathbb{F}_q^n$. To see this, extend the $m_i$ to a basis; the map from $G$ to the products with the basis is a bijection. All $s$ products lie in the ball with probability at most $q^{(h_q(\rho) - 1)ns}$ (@thm:chan-ball-entropy). There are $q^n$ centers and at most $q^{ks}$ choices of the messages. So the probability of a bad ball is at most
$$ q^{n + ks + (h_q(\rho) - 1)ns} \le q^{n - \varepsilon n s} \le q^{-\varepsilon n} , $$
since $\varepsilon s \ge 1 + \varepsilon$. The lists have fewer than $q^s$ elements. This is a constant, but it is exponential in $1/\varepsilon$, while @thm:ldec-capacity gives $\lceil 1/\varepsilon \rceil$.
:::

::: solution exr:ldec-list-count
Suppose that there are more than $2n/t$ such polynomials. Take $M = \lfloor 2n/t \rfloor + 1$ of them, and let $A_i$ be the set of the places where $f_i$ agrees with $y$. If $l \in A_i \cap A_j$, then $f_i(\alpha_l) = f_j(\alpha_l)$. So $|A_i \cap A_j| \le k - 1$ for $i \ne j$. For a place that lies in $m \ge 1$ of the sets, $m - \binom{m}{2} \le 1$. So
$$ n \ge \Bigl| \bigcup_i A_i \Bigr| \ge \sum_i |A_i| - \sum_{i<j} |A_i \cap A_j| \ge tM - \frac{(k - 1)M(M - 1)}{2} . $$
Now $M - 1 \le 2n/t$ gives $(k - 1)(M - 1) \le 2n(k - 1)/t < t$. So the right side is larger than $tM/2 > n$, a contradiction.
:::

::: solution exr:ldec-soft
1. Let $g(x) = Q(x, f(x))$. By @prop:ldec-composition, $(x - \alpha_i)^{m_{i, f(\alpha_i)}}$ divides $g$ for each $i$; for the exponent 0 this is trivial. The $\alpha_i$ are distinct, so the product of these powers divides $g$. Its degree is larger than $D$, and $\deg g \le D$ or $g = 0$. So $g = 0$, and $y - f$ divides $Q$.
2. There are $\sum_{i, \beta} m_{i\beta}(m_{i\beta} + 1)/2$ conditions. For @thm:ldec-multiplicity take $m_{i, y_i} = r$ and all others 0.
:::

::: solution exr:ldec-compute
The entry $r$: $e$ means that $r$ is the least multiplicity with the radius $e$.

| $(n, k)$ | least $r$: radius | $n - \sqrt{n(k - 1)}$ |
| --- | --- | --- |
| $(16, 2)$ | 1: 10, 2: 11 | 12 |
| $(32, 4)$ | 1: 19, 2: 20, 3: 21, 17: 22 | 22.20 |
| $(64, 4)$ | 1: 45, 2: 47, 3: 48, 5: 49, 38: 50 | 50.14 |
| $(255, 32)$ | 1: 144, 2: 153, 3: 157, 4: 159, 5: 160, 6: 161, 7: 162, 10: 163, 14: 164, 27: 165, 322: 166 | 166.09 |

In all four cases the last radius is the largest integer below the bound, so a larger $r$ is not needed. For $(16, 2)$ the number 12 itself is not allowed. With seed 1 the list for 11 errors has one element, the sent polynomial $3 + 6x$, where 3 and 6 are the numbers of the elements in the package `gf`. The function `TestEleven` does this.
:::

::: solution exr:ldec-paper
1. Let $a = k - 1$, $r = \lceil Na/(t^2 - Na) \rceil$ and $D = rt - 1$. As in @prop:ldec-parameters, with $N$ in place of $n$, $1 \le r \le Na$ and $N_k(D) > (rt)^2/(2a) \ge Nr(r + 1)/2$. The right side is the number of linear conditions, so $Q$ exists. A polynomial $f$ meets each vertical line in one point. So the points of $T$ on $y = f(x)$ have distinct first coordinates, and there are at least $t$ of them. As in @thm:ldec-multiplicity, $Q(x, f(x))$ is divisible by a product of degree at least $rt > D$. So it is 0.
2. The number of $f$ is at most $\deg_y Q \le D/a < rt/a \le Nt$.
3. In step 0 of its algorithm (in the version of the authors of May 1999) the paper takes, with $u = t^2 - Na$,
$$ r = 1 + \left\lfloor \frac{Na + \sqrt{N^2a^2 + 4u}}{2u} \right\rfloor , \qquad D = rt - 1 . $$
Its letter $k$ is our $a$, its $n$ is our $N$, and its $l$ is our $D$. The fraction is the larger root of $ux^2 - Nax - 1$, and it is larger than $Na/u$. So the $r$ of the paper is at least the $r$ of part 1. The paper uses the slightly weaker estimate $N_k(D) \ge D(D + 2)/(2a)$, and the term $-1$ comes from this.
:::
