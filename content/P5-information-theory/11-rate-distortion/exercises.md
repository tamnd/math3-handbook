---
title: Exercises
---

::: exercise exr:ratd-quarter {level=1}
You toss a fair coin a million times and accept a share of errors of $\frac14$.

1. Store the results of every second toss, and guess the others. Which rate and which share of errors does this plan have?
2. How many bits does $R(\frac14)$ allow? Which part of the storage of the first plan is this?
3. Find the test channel that is best for $D = \frac14$, and check its mutual information.
:::

::: exercise exr:ratd-dmin {level=1}
The source has three letters with the chances $\frac12$, $\frac14$, $\frac14$, and there are three answers. The table of $d$ has the rows $(1, 2, 4)$, $(3, 1, 1)$ and $(2, 3, 0)$.

1. Find $D_{\min}$ and $D_{\max}$.
2. Let $d'$ be the table in which each row is lowered by its smallest entry. Write $R'$ for its function. Show that $R(D) = R'(D - D_{\min})$.
:::

::: exercise exr:ratd-zero {level=1}
1. Let $d$ be the share of errors. Show that $R(0) = H(X)$.
2. Find a table $d$ with $D_{\min} = 0$ and $R(0) < H(X)$ for a uniform letter on $\{1, 2, 3\}$.
3. Let a table have $D_{\min} = 0$ and let the law of $X$ have no zeros. Which zeros of $d$ decide if $R(0) = H(X)$? Give the exact condition.
:::

::: exercise exr:ratd-hamming {level=2}
Let $r \ge 2$ and $n = 2^r - 1$. The matrix $H$ has the $n$ nonzero words of $r$ bits as its columns. The code $K$ consists of the words $x$ of $n$ bits with $H x = 0$ modulo 2.

1. Show that $K$ has $2^{n - r}$ words, and that each word of $n$ bits has a distance of at most 1 from exactly one word of $K$.
2. Use $K$ as a quantizer for fair bits. Find the rate and the share of errors.
3. For this share, how many bits does the code use for each *block* beyond $n R(D)$? Find the limit for $r \to \infty$.
:::

::: exercise exr:ratd-erasure-sign {level=2}
A decoder may answer "?" at the cost 1, but it must never give a wrong letter. So we allow only test channels with $\hat X \in \{X, ?\}$. Let $R_?(D)$ be the least $I(X; \hat X)$ over these channels with $\mathbb{P}(\hat X = {?}) \le D$.

1. Show that $R_?(D) = (1 - D) \log m$ for a uniform letter with $m$ values and $0 \le D \le 1$.
2. For the coin with $p = 0.2$ find $R_?(0.4)$. Compare it with $0.6 \cdot h(0.2)$, the price for telling each toss with the chance 0.6.
:::

::: exercise exr:ratd-shift {level=2}
1. The distortion $d(x, \hat x) = g(\hat x)$ does not depend on $x$. Find $R$.
2. Let $d'(x, \hat x) = d(x, \hat x) + g(x)$. Express the function $R'$ of $d'$ by the function $R$ of $d$.
3. Is there such a rule for $d(x, \hat x) + g(\hat x)$? Let $X$ be a fair bit, $d$ the share of errors, $g(0) = 0$ and $g(1) = 1$. Show that $R(\frac12) = 0$ for the new table, and find $D_{\min}$.
:::

::: exercise exr:ratd-dmax {level=2}
Show that $R(D) = 0$ if and only if $D \ge D_{\max}$. For which sources and tables is $R(D) = 0$ for all $D \ge D_{\min}$?
:::

::: exercise exr:ratd-two-sources {level=2}
Let $X_1$ and $X_2$ be independent, with their own answers, distortion functions $d_1$, $d_2$ and functions $R_1$, $R_2$. For the pair take the distortion $d_1(x_1, \hat x_1) + d_2(x_2, \hat x_2)$.

1. Show that $R(D) = \min \big( R_1(D_1) + R_2(D_2) \big)$ over all $D_1 + D_2 = D$ for which both terms are defined.
2. Let $X_1$ be a fair coin and $X_2$ the coin with the chance 0.2, both with the share of errors. Find $R(0.3)$ and $R(0.5)$. How are the errors divided?
:::

::: exercise exr:ratd-lower-bound {level=2}
Let $X_1, X_2, \ldots$ be independent real numbers with one density $f$, and let $\int f \lvert \log f \rvert$ be finite. The bound of part 1 is known as the Shannon lower bound [@polyanskiywu2025].

1. Change the proof of the converse of @thm:ratd-gaussian and show for each $D > 0$: a code with $M$ words of length $n$ and a mean squared error of at most $D$ has
$$ \frac{\log M}n \ge h(X_1) - \frac12 \log (2 \pi e D) . $$
2. Let $X_1$ be uniform on $[0, 1]$, and divide $[0, 1]$ into $k$ equal cells. How far is this quantizer from the bound?
:::

::: exercise exr:ratd-uniform-cells {level=2}
Let $X$ be uniform on $[0, 1]$.

1. Show that a quantizer with $k$ cells has a mean squared error of at least $\frac1{12 k^2}$. When is there equality?
2. Take two points and Lloyd's method. After a round the two cells meet at $t$. Where do they meet after the next round? Where does the method go?
:::

::: exercise exr:ratd-laplace {level=2}
A variable has the *Laplace law* with the scale $b > 0$ if its density is $\frac1{2b} e^{-\lvert x \rvert / b}$. The damage is now the absolute error $\lvert x - \hat x \rvert$.

1. Show that $\mathbb{E} \lvert X \rvert = b$. Show that a code with $M$ words of length $n$ for independent letters with this law and a mean absolute error of at most $D \le b$ has $\frac{\log M}n \ge \log \frac bD$.
2. Let $0 < D < b$, and let $Z$ have the Laplace law with the scale $D$. Let $V$ be independent of $Z$, with $V = 0$ with the chance $\frac{D^2}{b^2}$ and the Laplace law with the scale $b$ otherwise. Show that $V + Z$ has the Laplace law with the scale $b$. Which part of the proof of @thm:ratd-gaussian does this pair replace?
:::

::: exercise exr:ratd-iteration {level=2}
A coin shows 1 with the chance $\frac13$. Take the share of errors and the slope $s = 2$, so $2^{-s} = \frac14$.

1. Start with $r_1 = (\frac12, \frac12)$ and make one step of the iteration by hand. Give $F(r_1)$ and the lower bound of @eq:ratd-stop.
2. Compute $F(r_2)$.
3. Use @thm:ratd-binary to guess the best law. Prove with @thm:ratd-kkt that it is the best one, and compute $A(2)$.
:::

::: exercise exr:ratd-over-erasure {level=2}
Fair bits go over the erasure channel with $\alpha = 0.3$. The damage is the share of errors.

1. We use the channel once for each bit. Which mean share of errors is the limit for long codes?
2. Send each bit as it is, and guess the lost ones. Which share do you get? Why is this plan worse here, but the best one in @ex:ccth-uncoded?
3. Now the channel may be used twice for each bit. Compare the limit with the plan that sends each bit twice.
:::

::: exercise exr:ratd-water {level=3}
A machine measures $k$ independent normal numbers with the means 0 and the variances $\sigma_1^2, \ldots, \sigma_k^2 > 0$, and it repeats this $n$ times, all independent. A code with $M$ words stores all $kn$ numbers. Let $E$ be the mean over the $n$ rounds of the expected sum of the $k$ squared errors. For $0 < E \le \sum_i \sigma_i^2$ choose $\theta$ with $\sum_i \min(\theta, \sigma_i^2) = E$, and put $D_i = \min(\theta, \sigma_i^2)$.

1. For a variable $X$ with the law $\mathcal{N}(0, \sigma^2)$ and $\sigma^2 \le \theta$, let $s(x, c) = \frac{\log e}{2 \theta} \big( x^2 - (x - c)^2 \big)$. Show that $\mathbb{E} \, 2^{s(X, c)} \le 1$ for each number $c$.
2. Show that each code has $\frac{\log M}n \ge \sum_i \frac12 \log \frac{\sigma_i^2}{D_i}$.
3. Show that each larger rate is enough for the error $E$ and large $n$.
4. Let the variances be 4, 1 and $\frac14$, and $E = \frac54$. How many bits for each round does each number get?
:::

::: exercise exr:ratd-two-steps {level=3}
A film for a small screen needs few bits. For a large screen the viewer loads more bits, and the first ones should not be wasted. We look at fair bits and the share of errors. Let $0 \le D_2 < D_1 \le \frac12$ and $\delta > 0$.

Show that some length $n$ has a plan with two numbers. The first number has at most $n (1 - h(D_1) + \delta)$ bits, and the second has at most $n (h(D_1) - h(D_2) + \delta)$ bits. From the first number we get a word with a mean share of errors of at most $D_1 + \delta$. From both numbers together we get one with at most $D_2 + \delta$. How many bits does the detour through $D_1$ cost?

(Look at the word of errors that the first code leaves. Its places need not be independent. Treat a whole block as one letter.)
:::

::: exercise exr:ratd-linear {level=4}
A linear code is the set of all sums modulo 2 of $k$ words $g_1, \ldots, g_k$ of $n$ bits. We store a word by the number of the closest codeword. Let $0 < D < \frac12$, and let $V$ be the share of the words of $n$ bits in a ball with the radius $\lfloor Dn \rfloor$.

1. Draw $g_1, \ldots, g_k$ at random, and fix a word $x$. Let $\mu = (2^k - 1) V$. Take the sums of at least one of the words $g_i$. Show that the chance that none of them lies within the distance $Dn$ of $x$ is at most $\frac1\mu$.
2. Show that for each $R > 1 - h(D)$ and each $\delta > 0$ there are, for all large $n$, linear codes with $k \le nR$ and a mean share of errors of at most $D + \delta$ for fair bits.
3. Let $Q$ be the share of the words that have no codeword within the distance $Dn$. Add one more random word $g$ to the generators. Show that the mean of the new share is $Q^2$.
4. Show that in part 2 *every* word can have a codeword within the distance $Dn$.
5. Let $n = 1000$ and $D = 0.11$. Here $V = 2^{-504.5}$. How many generators are enough for part 4?
:::

::: exercise exr:ratd-die {level=2 compute=true}
A fair die is thrown, the answers are $1, \ldots, 6$, and the damage is $\lvert x - \hat x \rvert$.

1. Find $D_{\max}$ and all answers that reach it.
2. Write a program for the iteration, and find the point of the curve $R$ for the slopes $-\frac12$, $-1$ and $-2$. Say how exact your numbers are.
3. For the slope $-1$ the program gives a law with simple fractions. Prove that it is the best one, and find the exact point.
:::

::: exercise exr:ratd-lean {level=2 lean=true}
Prove @eq:ratd-many-trials in Lean. The proof of @lem:ratd-many-trials uses a convex function. Find a way for Lean by induction, or use the convexity of powers.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

theorem many_trials (a b : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (M : ℕ) :
    (1 - a * b) ^ M ≤ 1 - a + Real.exp (-b * M) := by
  sorry
```

Is the statement also true for $M = 0$?
:::

## Talk about it

- **Teach a classmate.** Let your classmate toss a coin 7 times. Tell the result to a second person with 4 bits only, with a list of 16 words that both of you have. Explain why at most one toss is wrong.
- **Discuss.** A photo is saved with a loss, opened and saved again many times. Does $R(D)$ say anything about the damage after 100 rounds? Which measure $d$ would you choose for a photo, for a song and for the text of a contract?
- **Project.** Take a photo and save it as a JPEG file with ten quality levels. Plot the number of bits for each pixel against the mean squared error, with a logarithmic axis for the error. Compare the slope with the curve of a normal source, where one more bit divides the error by 4.
