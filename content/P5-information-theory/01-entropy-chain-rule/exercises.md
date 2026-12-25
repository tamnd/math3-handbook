---
title: Exercises
---

::: exercise exr:entr-loaded-die {level=1}
A loaded die shows 6 with the chance $\frac12$, and each other number with the chance $\frac1{10}$. Compute its entropy, first from the definition and then with the grouping rule. How far is it below $\log 6$?
:::

::: exercise exr:entr-heads {level=1}
Let $K$ be the number of heads in two flips of a fair coin. Compute $H(K)$. Do the same for three flips. Explain why the results are below 2 and 3.
:::

::: exercise exr:entr-function-equality {level=1}
Let $X$ be uniform on $\{-2, -1, 0, 1, 2\}$. Compute $H(X^3)$, $H(X^2)$ and $H(X \mid X^2)$. Then describe all laws on this set for which $H(X^2) = H(X)$.
:::

::: exercise exr:entr-sum-pair {level=1}
Let $X$ and $Y$ be independent, with values in finite sets of numbers. Show that $H(X, X + Y) = H(X) + H(Y)$. For two fair dice, deduce the value of $H(X \mid X + Y)$.
:::

::: exercise exr:entr-submodular {level=2}
Prove with the chain rule that $H(X, Y, Z) + H(Y) \le H(X, Y) + H(Y, Z)$. When does equality hold?
:::

::: exercise exr:entr-twelve-coins {level=2}
One of twelve coins is false, and it is either lighter or heavier than the others. A balance compares two groups of coins. Its result is "left is heavier", "right is heavier" or "equal". The difference in weight is not known, and it can be as small as you like. A method must name the false coin and say if it is light or heavy.

1. All 24 cases are equally likely. Show that two weighings never suffice.
2. Three weighings suffice for a certain method. Show that its first weighing must compare four coins with four coins.
3. Find a method with three weighings that are fixed in advance.
:::

::: exercise exr:entr-given-mean {level=2}
Let $X$ have values in $\{0, 1, 2, \ldots\}$ and the mean $\mu > 0$. Show that $H(X) \le (\mu + 1) \log (\mu + 1) - \mu \log \mu$, and find the only law with equality.
:::

::: exercise exr:entr-sum {level=2}
Let $X$ and $Y$ be independent, with values in finite sets of numbers. Prove that $H(X + Y) \ge \max(H(X), H(Y))$. Give a pair that is not independent, with $H(X) = H(Y) = 1$ and $H(X + Y) = 0$.
:::

::: exercise exr:entr-determined {level=2}
Let $X$, $Y$ and $Z$ have finitely many values.

1. Show that $H(Y \mid X) = 0$ exactly if there is a function $f$ with $\mathbb{P}(Y = f(X)) = 1$.
2. Prove that $H(X \mid Z) \le H(X \mid Y) + H(Y \mid Z)$.
3. What do parts 1 and 2 say if $H(X \mid Y) = H(Y \mid Z) = 0$?
:::

::: exercise exr:entr-transpositions {level=2}
A deck has $n \ge 2$ cards. In one step, two places are chosen among the $\binom n2$ pairs with equal chances, and their cards are exchanged. The steps are independent. Let $\Pi_t$ be the order of the deck after $t$ steps, from a fixed first order.

1. Show that $H(\Pi_t) \le t \log \binom n2$ and that $H(\Pi_t) \le \log (n!/2)$ for each $t \ge 1$.
2. For $n = 52$, how many steps are needed at least before $H(\Pi_t)$ can be larger than $\log(n!/2) - 1$?
3. Now exchange, for $i = 1, 2, \ldots, n - 1$, the card at place $i$ with the card at a uniform random place in $\{i, \ldots, n\}$, independently of the earlier choices. Show that the order at the end is uniform, and compare the entropy of the choices with $\log n!$.
:::

::: exercise exr:entr-doubly-stochastic {level=2}
Let $M$ be a doubly stochastic matrix on the finite set $\mathcal{X}$, and let $p$ be a law on $\mathcal{X}$.

1. Prove that $H(pM) \ge H(p)$.
2. Suppose that $H(pM) = H(p)$ for each law $p$. Show that $M$ has one entry 1 in each row and in each column.
:::

::: exercise exr:entr-largest-atom {level=2}
Let $X$ have values in a finite alphabet, and let $P = \max_x p(x)$ be the best chance to guess $X$.

1. Prove that $H(X) \ge \log(1/P)$, and find the cases of equality.
2. So the best guess is right with a chance of at least $2^{-H(X)}$. Show that it can be much better: for each number $B$ find a law with $P = \frac12$ and $H(X) \ge B$.
:::

::: exercise exr:entr-log-moment {level=3}
Let $X$ have values in $\{1, 2, 3, \ldots\}$ and the law $p$.

1. Show that $H(X) \le 1 + 2 \, \mathbb{E}[\log X]$. So the entropy is finite if $\mathbb{E}[\log X]$ is.
2. Find one law with $H(X) = \infty$ and $\mathbb{E}[(\log X)^s] < \infty$ for each $s$ with $0 < s < 1$.
3. Let $p(1) \ge p(2) \ge \cdots$. Show that $\mathbb{E}[\log X] \le H(X)$. Show with an example that the condition on $p$ is needed.
:::

::: exercise exr:entr-two-letters {level=3}
Let $F$ give a real number to each list $(p_1, \ldots, p_m)$, $m \ge 2$, of numbers $p_i \ge 0$ with the sum 1. Assume: $F$ does not depend on the order of the list; $F(t, 1 - t)$ is a continuous function of $t \in [0, 1]$; $F(\frac12, \frac12) = 1$; and for $m \ge 3$ and $s = p_1 + p_2 > 0$,
$$ F(p_1, p_2, p_3, \ldots, p_m) = F(s, p_3, \ldots, p_m) + s \, F\Big( \frac{p_1}s, \frac{p_2}s \Big) . $$
There is no condition that $F$ grows for uniform laws. Prove that $F = H$ in five steps. Let $A(m)$ be the value for the uniform law, with $A(1) = 0$.

1. Show that $F(1, 0) = 0$, that letters with the chance 0 can be left out, and that the grouping rule holds for each cut into groups. Deduce $A(mn) = A(m) + A(n)$.
2. Let $\delta_n = F(\frac1n, 1 - \frac1n)$. Show that $n A(n) = \sum_{k=2}^n k \delta_k$, and deduce that $A(n) - A(n - 1) \to 0$.
3. Let $g(n) = A(n) - \log n$. Show that $g(n)/\log n \to 0$. *Hint:* compare $g(n)$ with $g(\lfloor n/2 \rfloor)$.
4. Deduce that $A(n) = \log n$ for each $n$.
5. Finish the proof.
:::

::: exercise exr:entr-optimal-tree {level=3}
Let a tree make the law $p$, and let $c_k(x)$ be the number of its leaves with the letter $x$ at the depth $k$.

1. Show that the letter $x$ adds $\sum_{j \ge 0} t_j(x)$ to the mean number of flips, where $t_j(x) = \sum_{k > j} c_k(x) 2^{-k}$.
2. Show that $t_j(x) \ge p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor$, with equality for the tree of the digits.
3. Deduce that no tree for $p$ has a smaller mean number of flips than a tree of the digits. If its mean is finite, which trees reach it?
:::

::: exercise exr:entr-unknown-bias {level=4 source=elias1972}
A coin shows heads with an unknown chance $p$, where $0 < p < 1$, and the flips are independent. All methods below must work for each $p$ without a change.

1. (John von Neumann [@vonneumann1951]) Flip two times. For heads, tails write 0, for tails, heads write 1, and otherwise flip two times again. Show that the letter is a fair bit, and that the mean number of flips is $\frac1{p(1-p)}$.
2. Let $n \ge 2$. Describe a method that ends with probability 1 and gives a uniform letter from an alphabet with $n$ letters.
3. Flip $N$ times, and let $K$ be the number of heads. Given $K = k$, all $\binom Nk$ words are equally likely. Write $\binom Nk$ as a sum of different powers of 2, cut the words into blocks of these sizes, and write $j$ bits if the word lies in the block of size $2^j$. Show that, given the number $J$ of bits, the bits are fair and independent.
4. Prove that $N h(p) - \log (N + 1) - 2 \le \mathbb{E}[J] \le N h(p)$. So the method gets nearly $h(p)$ fair bits from each flip when $N$ is large. *Hint:* the entropy of $J$ given $K = k$ is at most 2, and $H(K) \le \log(N + 1)$.
:::

::: exercise exr:entr-text {level=2 compute=true}
The file `examples/P5/entropy/entropy.go` holds the Gettysburg Address, an English text in the public domain. Count only its letters, without a difference between capitals and small letters. Let $p$ be the law of the 26 frequencies in the whole text.

1. Compute $H(p)$. Then compute the entropy of the frequencies in the first 25, 100 and 400 letters.
2. Draw $n$ independent letters from $p$, and compute the entropy of their frequencies. Repeat this many times for $n = 25$, 100, 400 and 1600. What is the mean error?
3. Prove that the mean of this estimate is at most $H(p)$ for each law $p$ and each $n$.
:::

::: exercise exr:entr-lean-bound {level=2 lean=true}
Prove in Lean the upper bound of @thm:entr-bounds with the natural logarithm. Useful names are `Real.log_le_sub_one_of_pos` and `Finset.sum_le_sum`. The function `Real.negMulLog` is $-x \ln x$.

```lean
example (n : ℕ) (p : Fin n → ℝ) (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log n := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the eight horses why a likely horse should get a short list of questions. Then let your classmate find a race for which method A is the best one.
- **Discuss.** A news text is long but says what all expect. A message of one word can change your life. Which of the two has more entropy, and what does the entropy leave out?
- **Project.** Play twenty questions with ten friends, and write down how often each object is chosen. Estimate the entropy of the choice. By @exr:entr-text, is your estimate too small or too large?
