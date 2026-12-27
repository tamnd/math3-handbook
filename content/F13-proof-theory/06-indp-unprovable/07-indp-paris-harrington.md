---
title: A colouring from ordinals
---

To show that $\mathsf{PA}$ does not prove the principle we need colourings for which $N$ must be enormous. So we need a long interval of numbers and a colouring of its $k$-subsets in which no homogeneous set is relatively large. The numbers in such an interval must have some structure that a colour can see. We have a source of such structure: a Goodstein sequence. It gives each base $x$ an ordinal, these ordinals fall, and the sequence is as long as we want.

This is the longest proof of the chapter. The plan has four parts.

1. Look at two codes and name the exponent at which they differ first.
2. Do this again and again with neighbours in a list of codes. The signs $<$, $=$, $>$ that come up are the colour.
3. Show that a homogeneous set with the smallest member $x$ has fewer than $x + 2d$ members, where $d$ is the height of the tower at the start.
4. Shift the numbers by $2d$, choose $d$, and compare with $F_{\varepsilon_0}$.

## The first difference

We write a code as a sum $\omega^{\xi_1} \cdot a_1 + \dots + \omega^{\xi_r} \cdot a_r$ with exponents that go down and coefficients $a_i \ge 1$. An exponent that does not occur has the coefficient 0. Let $\alpha$ and $\beta$ be two codes. If they are different, let $\delta(\alpha, \beta)$ be the largest exponent whose coefficients in $\alpha$ and in $\beta$ differ. We put $\delta(\alpha, \alpha) = 0$. So
$$ \delta(\omega^2 \cdot 2 + \omega + 1, \; \omega^2 \cdot 2 + \omega) = 0 , \qquad \delta(\omega^2 \cdot 2 + \omega, \; \omega^2 \cdot 2) = 1 . $$ {#eq:indp-two-differences}
@fig:indp-first-difference shows these three codes. By the rule for the comparison of codes, the larger code is the one with the larger coefficient at $\delta(\alpha, \beta)$. So if $\alpha > \beta$ and $\delta = \delta(\alpha, \beta)$, then

- (D1) the coefficient of $\omega^\delta$ in $\alpha$ is larger than the one in $\beta$, and at all larger exponents the coefficients are equal;
- (D2) $\delta$ occurs as an exponent in $\alpha$. So if $\alpha < \omega^\zeta$, then $\delta < \zeta$, and $K(\delta) \le K(\alpha)$.

Here $K$ is the largest coefficient at any depth, as in @sec:indp-cichon.

::: figure fig:indp-first-difference {fig=f13-indp-first-difference width=0.95}
Three codes with their coefficients at the exponents 2, 1 and 0. They are the ordinals of the sequence from 4 in the bases 10, 11 and 23. The first two codes differ first at the exponent 0, the last two at the exponent 1. The first exponent is smaller than the second one, so the colour of the three bases is the sign $<$.
:::

Why do we look at exponents? A code below $\omega^{\omega^\omega}$ has exponents below $\omega^\omega$. These have exponents below $\omega$, and those are numbers. With each round of differences the codes lose one floor of the tower. After enough rounds we arrive at numbers. And numbers between 0 and a bound cannot go up or down for long.

## The colour of a set

Let $d \ge 1$ and $n \ge 2$. Take the number that has the hereditary form $e_d$ in base $n$, a tower of $d + 1$ numbers $n$, and let the Goodstein sequence start from it in base $n$. For each base $x$ from $n$ to the last base $L$ let $\alpha_x$ be the ordinal of the term in base $x$. We know:

- $\alpha_n = e_d$ and $\alpha_n > \alpha_{n + 1} > \dots > \alpha_L = 0$, so $\alpha_x < e_d$ for $x > n$;
- $K(\alpha_x) \le x - 1$, because $\alpha_x$ comes from a form in base $x$;
- $L = H_{e_d}(n) = F_{e_{d - 1}}(n)$, by @thm:indp-cichon and @thm:ptot-hardy.

We colour the subsets with $d + 2$ members of the set $Q = \{n + 1, \dots, L\}$. Let $x_1 < x_2 < \dots < x_h$ be numbers in $Q$, for any $h \ge 2$. From them we make rows of codes. Row 0 has the $h$ codes $c^0_j = \alpha_{x_j}$. Each row after it has the differences of the neighbours in the row before:
$$ c^{r + 1}_j = \delta(c^r_j, \; c^r_{j + 1}) . $$ {#eq:indp-rows}
So row $r$ has $h - r$ entries. For a set with $h = d + 2$ members row $d$ has two entries. The *colour* of the set consists of $d$ signs. Sign number $r$, for $r = 1, \dots, d$, is $<$, $=$ or $>$ according to the comparison of $c^r_1$ with $c^r_2$. This makes $3^d$ colours.

::: example ex:indp-colours (Two walks below $\omega^\omega$)
Let $d = 1$. The sets are triples, and there are three colours. For $n = 2$ the sequence begins with $2^2 = 4$, and for $n = 3$ it begins with $3^3 = 27$. Here are some terms, written as codes.

| Base $x$ | From 4 in base 2 | Base $x$ | From 27 in base 3 |
| --- | --- | --- | --- |
| 3 | $\omega^2 \cdot 2 + \omega \cdot 2 + 2$ | 4 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$ |
| 4 | $\omega^2 \cdot 2 + \omega \cdot 2 + 1$ | 7 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3$ |
| 5 | $\omega^2 \cdot 2 + \omega \cdot 2$ | 8 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 2 + 7$ |
| 6 | $\omega^2 \cdot 2 + \omega + 5$ | 9 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 2 + 6$ |
| 11 | $\omega^2 \cdot 2 + \omega$ | 16 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega + 15$ |

In the left sequence the triple $\{3, 4, 5\}$ has the differences 0 and 0, so its colour is $=$. The triple $\{3, 4, 6\}$ has 0 and 1 and the colour $<$. The triple $\{4, 6, 11\}$ has 1 and 0 and the colour $>$. In the right sequence $\{4, 7, 8\}$ has 0 and 1 and the colour $<$. The triple $\{4, 8, 9\}$ has 1 and 0 and the colour $>$, and $\{7, 8, 16\}$ has 1 and 1 and the colour $=$.

Is there a large homogeneous set? In the left sequence the bases $6, 7, \dots, 11$ have the codes $\omega^2 \cdot 2 + \omega + i$ for $i = 5, 4, \dots, 0$. All differences are 0, so each triple has the colour $=$. The set has 6 members, and it cannot go on, because the coefficient at the exponent 0 has gone down to 0. A homogeneous set of the colour $=$ uses up one coefficient. A homogeneous set of the colour $>$ or $<$ uses up exponents.
:::

For $d = 2$ the sets have 4 members and the colour has two signs. Take four codes that fall:
$$ \omega^{\omega^2} + \omega^\omega + \omega , \quad \omega^{\omega^2} + \omega^\omega + 5 , \quad \omega^{\omega^2} + \omega^3 , \quad \omega^{\omega \cdot 2} . $$
Row 1 is $1, \omega, \omega^2$, and row 2 is $1, 2$. Both begin with a step up, so the colour is $(<, <)$. The codes of row 0 are below $\omega^{\omega^\omega}$, those of row 1 below $\omega^\omega$, and those of row 2 are numbers. Row 1 goes up, and all its entries are exponents in the first code of row 0. The proof uses this.

::: lemma lem:indp-colouring (Homogeneous sets are short) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Let $d \ge 1$ and $n \ge 2$, and let $H \subseteq Q$ be homogeneous for this colouring of the subsets with $d + 2$ members. If $H$ has at least $d + 2$ members and $x_1$ is the smallest one, then $|H| \le x_1 - 1 + 2d$.
:::

::: proof
Let $H = \{x_1 < \dots < x_h\}$. If $h < 2d$ there is nothing to prove, since $x_1 \ge 1$. So let $h \ge 2d$. Let $c^r_j$ be the entries of the rows @eq:indp-rows for the whole set $H$, and let $K_0 = K(\alpha_{x_1}) \le x_1 - 1$. We show $h \le K_0 + 2d$.

*Step 1: each row goes in one direction.* Let $1 \le r \le d$ and $1 \le j \le h - d - 1$. The entries $c^r_j$ and $c^r_{j + 1}$ depend only on the members $x_j, \dots, x_{j + r + 1}$. So they are the first two entries of row $r$ for the set $\{x_j, x_{j + 1}, \dots, x_{j + d + 1}\}$. All these sets have the same colour. So the sign between $c^r_j$ and $c^r_{j + 1}$ is the same for all $j \le h - d - 1$. The entries $c^r_1, \dots, c^r_{h - d}$ go strictly up, or strictly down, or are all equal. We say that row $r$ is *rising*, *falling* or *constant*.

In the following we lose one entry in each row. Put $h_0 = h$ and $h_r = h - d - r + 1$ for $1 \le r \le d$, and look only at the first $h_r$ entries of row $r$. Then $h_{r + 1} + 1 \le h_r$, and $h_d = h - 2d + 1 \ge 1$.

*Step 2: the claim about the rows.* Let $r \le d$, and suppose that no row from 1 to $r$ is constant. We claim: *the first $h_r$ entries of row $r$ are below $e_{d - r}$, and one of two cases holds.*

- (a) *They go strictly down, and $K(c^r_1) \le K_0$.*
- (b) *They go strictly up, and $K(c^r_j) \le K_0$ for all $j \le h_r$.*

We use induction on $r$. In row 0 the codes $\alpha_{x_j}$ are below $e_d$ and go strictly down, and $K(c^0_1) = K_0$. So case (a) holds.

Now let the claim hold for $r < d$, and let row $r + 1$ not be constant. For $j \le h_{r + 1}$ the entry $c^{r + 1}_j$ is the difference of $c^r_j$ and $c^r_{j + 1}$, which are both among the first $h_r$ entries of row $r$. They are different codes below $e_{d - r} = \omega^{e_{d - r - 1}}$. So $c^{r + 1}_j < e_{d - r - 1}$ by (D2).

*Row $r$ is in case (b).* Then $c^r_{j + 1}$ is the larger one of the two codes, and $c^{r + 1}_j$ is an exponent in it. So $K(c^{r + 1}_j) \le K(c^r_{j + 1}) \le K_0$ for all $j \le h_{r + 1}$. This gives (a) or (b) for row $r + 1$.

*Row $r$ is in case (a).* Then $c^r_1$ is larger than $c^r_2$, and $c^{r + 1}_1$ is an exponent in $c^r_1$. So $K(c^{r + 1}_1) \le K(c^r_1) \le K_0$. If row $r + 1$ is falling, this is (a). Let row $r + 1$ be rising, and write $\delta_j = c^{r + 1}_j$, so $\delta_1 < \delta_2 < \dots$. We show that $\delta_j$ is an exponent in the first code $c^r_1$, for each $j \le h_{r + 1}$. By (D1) the codes $c^r_1$ and $c^r_2$ have the same coefficients at all exponents above $\delta_1$, and $c^r_2$ and $c^r_3$ at all exponents above $\delta_2$, and so on. So $c^r_1$ and $c^r_j$ have the same coefficients at all exponents above $\delta_{j - 1}$. The exponent $\delta_j$ is above $\delta_{j - 1}$, and it occurs in $c^r_j$ by (D2). So it occurs in $c^r_1$ with the same coefficient. Hence $K(\delta_j) \le K(c^r_1) \le K_0$, and this is (b).

*Step 3: a constant row.* Suppose that some row is constant, and let $r + 1$ be the number of the first such row. Let $\xi$ be the value of its first $h_{r + 1}$ entries. By (D1) the coefficients of $\omega^\xi$ in the codes $c^r_1, \dots, c^r_{h_{r + 1} + 1}$ go strictly down if row $r$ is in case (a), and strictly up in case (b). In case (a) the first one is at most $K_0$, and in case (b) all of them are. So these are $h_{r + 1} + 1$ different numbers between 0 and $K_0$, and
$$ h - d - (r + 1) + 2 = h_{r + 1} + 1 \le K_0 + 1 , \quad \text{so} \quad h \le K_0 + d + r < K_0 + 2d . $$

*Step 4: no constant row.* Then the claim holds for $r = d$. The first $h_d$ entries of row $d$ are below $e_0 = \omega$, so they are numbers. For a number $c$ we have $K(c) = c$. In both cases the entries are different numbers between 0 and $K_0$. So $h - 2d + 1 = h_d \le K_0 + 1$, and $h \le K_0 + 2d$.
:::

In step 2 we used what is special about ordinals: the largest exponent decides. In steps 3 and 4 we used what is special about Goodstein sequences: the coefficients in the code for the base $x$ are smaller than $x$. The number $x_1$ bounds everything that comes after it, because the later codes are smaller and the differences can be read in the first code. This is where the condition "relatively large" has its origin. The size of the set is compared with its smallest member.

## The lower bound

The lemma allows homogeneous sets with $x_1 - 1 + 2d$ members, and this is a little too much. We remove the $2d$ by a shift. A subset of $\{n + 1 + 2d, \dots, L + 2d\}$ gets the colour of the set that comes out if we subtract $2d$ from each member. Let $H$ be homogeneous for the new colouring, with at least $d + 2$ members and the smallest member $y_1$. The lemma holds for the shifted set, whose smallest member is $y_1 - 2d$. So
$$ |H| \le (y_1 - 2d) - 1 + 2d = y_1 - 1 < y_1 , $$ {#eq:indp-too-short}
and $H$ is not relatively large. So the interval up to $L + 2d$ is too short for the principle.

| $d$ | Sets of size | Colours | First number | $N$ is larger than |
| --- | --- | --- | --- | --- |
| 1 | 3 | 3 | $n + 3$ | $F_\omega(n)$ |
| 2 | 4 | 9 | $n + 5$ | $F_{\omega^\omega}(n)$ |
| 3 | 5 | 27 | $n + 7$ | $F_{e_2}(n)$ |
| $n + 1$ | $n + 3$ | $3^{n + 1}$ | $3n + 3$ | $F_{\varepsilon_0}(n)$ |

Look at the first line. With triples and three colours $N$ already grows faster than each primitive recursive function, by @prop:ptot-primitive-recursive. The last line is the one that we need.

::: theorem thm:indp-paris-harrington (The principle has no proof in $\mathsf{PA}$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $n \ge 2$, and let $N$ be a number with
$$ [3n + 3, \; N] \to_* (n + 4)^{n + 3}_{c} , \qquad c = 3^{n + 1} . $$
Then $N > F_{\varepsilon_0}(n)$.

The Paris-Harrington principle is true, and $\mathsf{PA}$ does not prove it.
:::

::: proof
Take $d = n + 1$. Then $L = F_{e_{d - 1}}(n) = F_{e_n}(n) = F_{\varepsilon_0}(n)$, the sets have $d + 2 = n + 3$ members, and the first number is $n + 1 + 2d = 3n + 3$. By @eq:indp-too-short the colouring of the $(n + 3)$-subsets of $\{3n + 3, \dots, L + 2d\}$ has no homogeneous set that is relatively large and has at least $n + 3$ members. So it has none with at least $n + 4$ members. The same is true for its restrictions to shorter intervals. So $N > L + 2d > F_{\varepsilon_0}(n)$.

Now suppose that $\mathsf{PA}$ proves the principle. Let $R(n, N)$ be the formula which says that $[3n + 3, N] \to_* (n + 4)^{n + 3}_c$ with $c = 3^{n + 1}$. For given $n$ and $N$ there are finitely many colourings and finitely many sets $H$, and their code numbers have a primitive recursive bound. So $R$ can be written as a formula of $\mathsf{PRA}$ without quantifiers, and $\mathsf{PA}$ proves $\forall n \, \exists N \, R(n, N)$. By @lem:ptot-search the program that searches for $N$ and gives it out is provably total in $\mathsf{PA}$. Its output is larger than $F_{\varepsilon_0}(n)$ for each $n \ge 2$. This contradicts parts 1 and 2 of @cor:ptot-epsilon.

By @thm:indp-paris-harrington-true the principle is true.
:::

The number $m = n + 4$ plays no role here. The first number is $3n + 3$, so each relatively large set has at least $3n + 3$ members, and this is more than $n + 4$. We write $n + 4$ only because the principle asks for some $m$.

In the theorem $n$ enters at three places: the size of the sets, the number of colours and the first number. The size of the sets is the important one. For each fixed size $k$, $\mathsf{PA}$ proves the principle for all numbers of colours, all $m$ and all first numbers. @exr:indp-ph-pairs shows the method for pairs. So once more $\mathsf{PA}$ has a proof for each $k$ and no proof for all $k$.

Look back at the means. The colouring and the lemma are finite combinatorics. The induction in the lemma is on the number of a row, and there is no ordinal induction. So $\mathsf{PA}$ can follow the argument from the principle to the end of a Goodstein sequence, and @exr:indp-ph-goodstein goes this way in detail. The principle is at least as strong as the theorem of Goodstein, in the eyes of $\mathsf{PA}$.

::: check chk:indp-paris-harrington

1. Compute $\delta(\omega^\omega + \omega^3 \cdot 2, \; \omega^\omega + \omega^3 + \omega^2 \cdot 5)$ and $\delta(\omega^{\omega + 1}, \omega^\omega \cdot 7)$.
2. In the sequence from 4, what is the colour of $\{5, 6, 7\}$ and of $\{3, 5, 6\}$?
3. Why do we colour the bases from $n + 1$ on and leave out the base $n$?
4. The proof of the lemma looks at the colours of only some subsets of $H$ with $d + 2$ members. Which ones?
:::
