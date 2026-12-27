---
title: Exercises
---

::: exercise exr:lziv-cut {level=1}
Cut 0001101001 into phrases. Write the pairs and the code word. How many bits does it have?
:::

::: exercise exr:lziv-decode {level=1}
1. Read the pairs $(0, a), (1, b), (0, b), (2, a), (4, b), (3, \cdot)$, where the dot means that no letter follows.
2. Read the code word 1100110000111 of a text of 9 bits.
:::

::: exercise exr:lziv-by-hand {level=1}
Compute the chances of the estimator for the texts 001, 010 and 100. What is the regret of these texts, and what is the bound?
:::

::: exercise exr:lziv-zeros {level=1}
Show with @eq:lziv-kt-zeros and without Stirling's formula that $\frac1{4n} \le \kappa(n, 0)^2 \le \frac1{2n + 1}$. Deduce bounds of the regret for a text of $n$ zeros. *Hint:* compare $(2i - 1)^2$ with $4 i (i - 1)$ and $(2i)^2$ with $(2i - 1)(2i + 1)$.
:::

::: exercise exr:lziv-round {level=2}
A code sends a rounded chance first. Let $M = \lceil \sqrt n \, \rceil$ and $\theta_j = (j - \frac12)/M$ for $j = 1, \ldots, M$. For a text with $k$ ones it sends the number $j$ of a $\theta_j$ that is nearest to $\frac kn$, and then it codes the text for the coin $\theta_j$.

1. Show that $D(p \,\Vert\, q) \le \log e \cdot \frac{(t - \theta)^2}{\theta (1 - \theta)}$ for two coins $p$ and $q$ with the chances $t$ and $\theta$.
2. Show that the rounding costs at most $\frac{\log e}{4 \theta_j (1 - \theta_j)}$ bits for the whole text. Compute the cost for $n = 1000$ and $k = 100$.
3. What goes wrong for the text of $n$ zeros?
:::

::: exercise exr:lziv-letters {level=2}
Let the alphabet be $\{1, \ldots, m\}$. A code replaces each letter by the answers to the questions "is it 1?", "is it 2?" and so on up to $m - 1$, until the first yes. Each question has its own estimator.

1. Show that the regret of this code, compared with all sources of independent letters, is at most $(m - 1)(\frac12 \log n + 1)$.
2. Another code gives the letter $a$ the chance $\frac{c_a + 1/2}{n + m/2}$, where $c_a$ is the count of $a$ among the $n$ letters so far. Show that the product of the chances does not depend on the order of the text.
:::

::: exercise exr:lziv-rule-one {level=2}
Compare the estimator with the rule that adds 1, for texts with $k$ ones and large $n$.

1. What is the regret of both rules for $k = 0$?
2. Let $\frac kn \to t$ with $0 < t < 1$. Show that the rule that adds 1 is better for large $n$ if $t (1 - t) > \frac1{\pi^2}$, and worse if $t (1 - t) < \frac1{\pi^2}$. For which $t$ is this?
:::

::: exercise exr:lziv-one-letter {level=2}
1. Show that a text of $n$ zeros has $\big\lceil \frac{\sqrt{8n + 1} - 1}2 \big\rceil$ phrases, and that no text of length $n$ has fewer.
2. Find a bound of its cost for each letter that tends to 0.
:::

::: exercise exr:lziv-period {level=2}
A source sends $0101 \ldots$ or $1010 \ldots$, each with the chance $\frac12$.

1. Show that a text of $n$ letters has fewer than $2 \sqrt n + 1$ phrases. What is the limit of the cost for each letter?
2. What is the cost of the estimator without contexts?
:::

::: exercise exr:lziv-clock {level=2}
1. A walker on the 12 hours of a clock goes one hour forward with the chance $p$ and one hour back with the chance $1 - p$, where $0 < p < 1$. What is the mean time until he comes back to his start?
2. Compute $\mathbb{E}(R \mid X_1 = 0)$ for the chain of @ex:lziv-kac from the law of $R$, and compare it with Kac's lemma.
:::

::: exercise exr:lziv-integers {level=2}
1. Write $k \ge 1$ as $E(d)$ followed by the digits of $k$ without the first one, where $d$ is the number of digits of $k$. Bound the length.
2. Show that no uniquely decodable code for the integers has at most $\log k + c$ bits for each $k$, with a constant $c$.
3. Show the same for $\log k + \log \log k + c$ and $k \ge 2$.
:::

::: exercise exr:lziv-betting {level=2}
A player starts with 1 coin of money and bets on each bit of a text. Before each bit he puts a part $t$ of his money on 1 and the rest on 0. The part on the right bit is doubled, and the other part is lost.

1. Show that his money after $n$ bits is $2^n q(x^n)$ for a law $q$. So $\log$ of his money is $n$ minus the cost of the text.
2. He bets with the estimator on a text of 1000 bits with 100 ones. How often does his money double, in effect?
:::

::: exercise exr:lziv-orders {level=3}
For $j \ge 0$ let $q_j$ be the law of the estimator with contexts of length $j$ on $\{0, 1\}^n$, where the first $j$ letters have the chance $\frac12$. Let $q = \sum_{j \ge 0} 2^{-j-1} q_j$.

1. Show that the cost of each text under $q$ is at most its cost under $q_j$ plus $j + 1$ bits, for each $j$.
2. Show that the arithmetic code for $q$ is universal for all stationary sources of bits.
3. How does the coder get the chance of the next bit from the laws $q_j$?
:::

::: exercise exr:lziv-return {level=3}
Let $X_1, X_2, \ldots$ be independent with the law $p$ on a finite alphabet, and let $H = H(p) > 0$. Let $R_n$ be the least $r \ge 1$ with $X_{r+1} \ldots X_{r+n} = X_1 \ldots X_n$.

1. Let $\varepsilon > 0$. Show that $\mathbb{P}\big( \log R_n > \log \frac1{p(X^n)} + n \varepsilon \big) \le 2^{-n \varepsilon}$.
2. Show that for each $r \ge 1$ with $r < n$ the probability of $X_{r+1} \ldots X_{r+n} = X_1 \ldots X_n$ is at most $\lambda^n$, where $\lambda < 1$ is the largest chance of a letter.
3. Show that $\frac1n \log R_n \to H$ in probability.
:::

::: exercise exr:lziv-long {level=3}
Let the text $x$ consist of all words of one bit, then all words of two bits, and so on up to $k$ bits, each time in the order of the binary numbers.

1. Show that these words are the phrases of $x$. Compute $n$ and $c$.
2. Show that $c \log c > n$ for $k \ge 2$, and that $\frac{c \log c}n \to 1$.
3. Let $\varepsilon > 0$. Deduce that in @prop:lziv-individual the number $\eta_0(n)$ cannot be replaced by $\frac{2 - \varepsilon}{\log n}$ for all large $n$.
:::

::: exercise exr:lziv-best-law {level=4 source=xiebarron2000}
Let $S_n = \sum_{k=0}^n \binom nk 2^{-n h(k/n)}$.

1. Find the law $q$ on $\{0, 1\}^n$ whose largest regret, compared with all coins, is as small as possible. Show that this regret is $\log S_n$.
2. Show that $\log S_n = \frac12 \log \frac{\pi n}2 + o(1)$. *Hint:* use @thm:stirling and the integral of $\frac1{\sqrt{t (1 - t)}}$.
3. Compute $\log S_n$ for $n = 2$ and compare it with the largest regret of the estimator.
:::

::: exercise exr:lziv-files {level=2 compute=true}
Make three files:

- the numbers from 1 to 20000 with one number on each line;
- 100,000 letters 0 and 1 from the chain of @ex:aepr-chain;
- the lines "i x j = p" of the multiplication table for $i, j \le 100$.

For each file find the bits for each byte of

1. the Lempel-Ziv code with $m = 256$;
2. the estimator with 256 letters and contexts of 0, 1, 2 and 3 bytes, where each count starts with $\frac12$, and then with $\frac1{32}$.

Explain the differences.
:::

::: exercise exr:lziv-lean-order {level=2 lean=true}
Prove in Lean that the product of the chances of the estimator does not depend on the order of the bits.

```lean
import Mathlib.Data.List.Perm.Basic
import Mathlib.Tactic

def kt : ℕ → ℕ → List Bool → ℚ
  | _, _, [] => 1
  | a, b, false :: x => (a + 1 / 2) / (a + b + 1) * kt (a + 1) b x
  | a, b, true :: x => (b + 1 / 2) / (a + b + 1) * kt a (b + 1) x

theorem kt_perm {x y : List Bool} (h : x.Perm y) (a b : ℕ) :
    kt a b x = kt a b y := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Let your classmate write 30 letters of a text with many repeats. Cut it into phrases together, and draw the tree.
- **Discuss.** Two files of 1000 bits have 100 ones each. One has the ones at random places, and one has them at the front. Which codes of this chapter see the difference?
- **Project.** Change the program for the Lempel-Ziv code so that it codes the pointers and the letters with learning estimators. How much shorter do your own files get?
