---
title: Exercises
---

::: exercise exr:srcd-read {level=1}
Read 0011001111110 with code A and 01101110010 with code B of @sec:srcd-opening. Then change the first bit of the second text from 0 to 1 and read it again. What happens to the letters?
:::

::: exercise exr:srcd-lists {level=1}
Which lists of lengths belong to a uniquely decodable code with two digits? Give a prefix-free code if there is one.

1. 1, 3, 3, 3, 3
2. 2, 2, 2, 3, 3, 3
3. 1, 3, 3, 4, 4, 4, 4
:::

::: exercise exr:srcd-horses {level=1}
Find Huffman's code for the eight horses of @sec:entr-opening, with the chances $\frac12, \frac14, \frac18, \frac1{16}$ and four times $\frac1{64}$. Compare its mean length with the entropy and with the Shannon code.
:::

::: exercise exr:srcd-equality {level=1}
1. Find a law on five letters and a code with three digits such that $L = H_3(X)$. Compute $H(X)$ in bits.
2. For which $m$ does the uniform law on $m$ letters have a code with two digits and $L = H(X)$?
:::

::: exercise exr:srcd-uniform {level=2}
Let $m \ge 2$, let $k = \lfloor \log m \rfloor$, and let $X$ be uniform on $m$ letters.

1. Show that Huffman's code with two digits has $2^{k+1} - m$ words of length $k$ and $2(m - 2^k)$ words of length $k + 1$.
2. Show that $L = k + 2 - 2^{k+1}/m$. Compute $L - H$ for $m = 3$, $5$ and $6$.
:::

::: exercise exr:srcd-delay {level=2}
Let $a, b, c$ have the words 0, 01, 11.

1. Describe how to read a text from the front. Show that no bound on the waiting time exists: for each $k$ find two texts with different first letters whose code words agree in the first $k$ bits.
2. Find the rests of the code $\{0, 001, 11\}$. Is there a bound on the waiting time?
:::

::: exercise exr:srcd-places {level=2}
A code for $X^n$ is made of one code for each place: for each past $x^{i-1}$ of positive chance there is a prefix-free code with two digits for the next letter. The word of $x^n$ is the list of the $n$ words that belong to $x_1$, $x_2$ after $x_1$, and so on.

1. Show that this is a prefix-free code for the texts of length $n$.
2. Show that its mean length is at least $H(X^n)$ and at least $n$. When is it equal to $H(X^n)$?
:::

::: exercise exr:srcd-near-one {level=2}
1. Show that for each $\varepsilon > 0$ there is a law such that the best code with two digits has $L > H + 1 - \varepsilon$.
2. A best code has $L - H \ge 0.9$. What does @eq:srcd-gallager say about the largest chance?
:::

::: exercise exr:srcd-fibonacci {level=2}
The letters of a file have the counts $n_x \ge 1$ with the sum $N$. Let the tree of Huffman's code with two digits have the depth $k$. The Fibonacci numbers are $F_1 = F_2 = 1$ and $F_{i+2} = F_{i+1} + F_i$.

1. Show that the counts of the joined letters never decrease from one join to the next.
2. Follow the way from a deepest leaf to the root. Let $w_i$ be the count of the node after $i$ joins. Show that $w_{i+1} \ge w_i + w_{i-1}$ and $N \ge F_{k+2}$.
3. Find counts with $N = F_{k+2}$. Which files can have a code word with more than 32 bits?
:::

::: exercise exr:srcd-order {level=2}
A code keeps the order if $x < y$ implies that $c(x)$ comes before $c(y)$ in a dictionary. Let the letters $a < b < c$ have the chances $\varepsilon, 1 - 2\varepsilon, \varepsilon$. Show that each prefix-free code with two digits that keeps the order has $L \ge 2 - 2\varepsilon$. Deduce that 2 is the smallest constant $C$ such that $L < H + C$ is possible for each law with a code that keeps the order.
:::

::: exercise exr:srcd-inner {level=2}
Let a prefix-free code be drawn as a tree. The chance of an inner node is the sum of the chances of the leaves below it. Show that $L$ is the sum of the chances of all inner nodes, with the root. Check it for code B of @sec:srcd-opening.
:::

::: exercise exr:srcd-markov {level=2}
A Markov chain on $\{a, b\}$ starts with the chances 0.8 and 0.2. After $a$ the next letter is $a$ with the chance 0.9. After $b$ it is $a$ with the chance 0.4.

1. Find the interval and the code word of $abb$ for the arithmetic code with this model.
2. Bound the mean length of the code for 1000 letters. Compare it with a code that writes each letter with at least one bit.
:::

::: exercise exr:srcd-two-fifths {level=3}
Let $p_1$ be the largest chance.

1. Show: if $p_1 > \frac25$, then Huffman's algorithm for two digits gives a letter with the chance $p_1$ a word of length 1, for each choice at equal chances.
2. Show with the opening of the chapter that $\frac25$ cannot be replaced by a smaller number.
3. Show: if $p_1 < \frac13$, no letter has a word of length 1.
:::

::: exercise exr:srcd-rare {level=3}
A coin shows 1 with the chance $p$, and $L_n(p)$ is the mean length of a best code for blocks of $n$ flips.

1. Fix $n$. Show that $L_n(p) \to 1$ for $p \to 0$. So the quotient of the cost for each flip and the entropy tends to infinity.
2. Let $n$ depend on $p$. Show that $\frac{L_n(p)}{n h(p)} \to 1$ for $p \to 0$ exactly if $n h(p) \to \infty$.
3. Give a block length $n$ for $p = 0.001$ such that the extra cost is at most 1 percent.
:::

::: exercise exr:srcd-carry {level=3}
1. Let the left end $S$ be uniform in $[0, 1)$, and add $\theta \, 2^{-s}$ to it, where $0 < \theta < 1$ is fixed. Show that with the probability $\theta \, 2^{-k}$ a carry goes to the digit at the place $s$ and finds at least $k$ ones at the places $s, s - 1, \ldots, s - k + 1$, for $0 \le k < s$.
2. How many digits does such a carry change in the mean, for large $s$?
3. Let three letters $a, b, c$ have the chance $\frac13$ each. Show that the text $b^k c$ in exact arithmetic makes a carry through a run of about $k \log 3$ ones.
:::

::: exercise exr:srcd-morse {level=4 source=shannon1948}
Words are made of dots and dashes. A dot needs 1 second and a dash needs 2 seconds. Let $t(u)$ be the time of the word $u$, and let $r = \frac{\sqrt5 - 1}2$ be the positive root of $r + r^2 = 1$.

1. Show that $\sum_x r^{t(c(x))} \le 1$ for each prefix-free code.
2. Deduce that the mean time of a code word is at least $H(X)/\log \frac1r = 1.440 \, H(X)$.
3. Cut $[0, 1)$ into a left part of length $r$ for the dot and a right part of length $r^2$ for the dash, and so on. Show that for each law with positive chances on a finite alphabet there is a prefix-free code with a mean time below $\frac{H(X) + 1}{\log(1/r)} + 2$.
:::

::: exercise exr:srcd-file {level=2 compute=true}
Take a long text file. For $k = 0, 1, 2$ count how often each byte follows each block of $k$ bytes.

1. Compute the entropy of a byte given the $k$ bytes before it, for these frequencies.
2. Compress the file with an integer arithmetic coder. Its model of order $k$ starts with the count 1 for each byte after each block and learns from the bytes before. Compare the sizes with the entropies, and explain the difference.
3. What happens for $k = 3$?
:::

::: exercise exr:srcd-lean-kraft {level=2 lean=true}
Mathlib states Kraft's inequality for a set of words. Prove it in Lean for the lengths of a code, that is, for a map from letters to words.

```lean
import Mathlib.InformationTheory.Coding.Kraft
import Mathlib.Tactic

theorem kraft_lengths {ι : Type*} [Fintype ι] {D : ℕ} (hD : 0 < D)
    (c : ι → List (Fin D)) (hc : ∀ i j, c i <+: c j → i = j) :
    ∑ i, (1 / (D : ℝ)) ^ (c i).length ≤ 1 := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the unit interval why a short code word is expensive. Let your classmate find a code with the lengths 1, 2, 3, 4, 4.
- **Discuss.** A company sells a program that makes every file smaller. What does McMillan's inequality say about it? Why do real programs still work well?
- **Project.** Write an arithmetic coder for pictures with black and white points. The model uses the colours of the points above and to the left. How does the size change with the number of these points?
