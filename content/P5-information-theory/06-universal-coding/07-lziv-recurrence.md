---
title: The time until a word comes back
---

The method of 1977 has no list of phrases [@zivlempel1977]. It looks for the next word in the text that is already there, and it sends the distance to the place where it found it. How far must we look back? A rare word is far away and a common word is near. So the distance tells us the probability, without any count.

## Kac's lemma

First we follow a single letter. Let $X_1, X_2, \ldots$ be a stationary source, and let $R$ be the least $r \ge 1$ with $X_{1 + r} = X_1$, or $\infty$ if there is none.

::: theorem thm:lziv-kac (Kac's lemma) {lean="none: not in Mathlib in this form"}
Let $X_1, X_2, \ldots$ be a stationary source, and let $\mathbb{P}(X_1 = a) > 0$. Then $\mathbb{P}(R = \infty \mid X_1 = a) = 0$, and
$$ \mathbb{P}(X_1 = a) \, \mathbb{E}(R \mid X_1 = a) = \mathbb{P}(X_i = a \text{ for some } i \ge 1) \le 1 . $$ {#eq:lziv-kac}
If the source is ergodic, then $\mathbb{E}(R \mid X_1 = a) = \frac1{\mathbb{P}(X_1 = a)}$.
:::

::: proof
Let $u_0 = 1$, and let $u_k$ be the probability that none of the first $k$ letters is $a$. For $k \ge 0$ the event that $X_1 = a$ and $R > k$ says that $X_1 = a$ and that the next $k$ letters are not $a$. Without the condition on $X_1$ the event for the next $k$ letters has the probability $u_k$, since the source is stationary. Take away the case $X_1 \ne a$, which has the probability $u_{k+1}$. So
$$ \mathbb{P}(X_1 = a, \, R > k) = u_k - u_{k+1} . $$ {#eq:lziv-kac-step}
The numbers $u_k$ fall to a limit $u$, so the right side tends to 0. This gives $\mathbb{P}(X_1 = a, R = \infty) = 0$. The mean of a whole number $R \ge 1$ is the sum of its tails (@prop:tail-formula). The sum over $k$ of the right sides is $u_0 - u = 1 - u$, and $u$ is the probability that $a$ never occurs. In an ergodic source $a$ has a positive frequency with probability one, so $u = 0$.
:::

The lemma is due to Kac [@kac1947]. It asks for no independence and no chain. Only the mean is so simple. The law of $R$ depends on the memory of the source.

::: example ex:lziv-kac (The chain with two states)
Take the chain of @ex:aepr-chain with $\pi(1) = 0.2$. The mean time from a 1 to the next 1 is 5. The next letter is 1 with the chance 0.6, so $\mathbb{P}(R = 1) = 0.6$. Otherwise the chain waits in the state 0, and $\mathbb{P}(R = r) = 0.4 \cdot 0.9^{r - 2} \cdot 0.1$ for $r \ge 2$. The mean is $0.6 + 0.4 \cdot (1 + 10) = 5$. For independent letters with the chance 0.2 the mean is 5 as well, but there $\mathbb{P}(R = 1) = 0.2$. In a text of a million letters from the chain the mean of the 199,963 times was 5.001. The longest was 115.
:::

## A code for whole numbers

To send a distance we need a code for all integers $k \ge 1$, large and small. Let $k$ have $d$ binary digits, and let $d$ have $e$ binary digits. The word $E(k)$ consists of $e - 1$ zeros, then the digits of $d$, then the digits of $k$ without the first one, which is always 1. For example, $1000 = 1111101000_2$ has ten digits, and $10 = 1010_2$ has four. So $E(1000)$ is 000, 1010, 111101000, in all 16 bits.

::: proposition prop:lziv-integers (Code of Elias) {lean="none: not in Mathlib"}
The words $E(1), E(2), \ldots$ form a prefix-free code, and for each $k \ge 1$ the length of $E(k)$ is
$$ \lfloor \log k \rfloor + 2 \lfloor \log (\lfloor \log k \rfloor + 1) \rfloor + 1 \le \log k + 2 \log(1 + \log k) + 1 . $$ {#eq:lziv-integers}
:::

::: proof
A reader counts the zeros up to the first 1. Then he knows $e$, reads $d$, and then reads $d - 1$ digits. So he knows where the word ends, and no word is the start of another one. We have $d = \lfloor \log k \rfloor + 1$ and $e = \lfloor \log d \rfloor + 1$. The length is $(e - 1) + e + (d - 1)$.
:::

This is one of the codes in [@elias1975]. The first bits say how long the rest is, so $E(k)$ can stand before any other word. In the program the whole code is four lines.

```go file=examples/P5/universal/universal.go region=integer
// Integer returns the code word of the integer k >= 1.
func Integer(k int) string {
    digits := func(v int) string { return new(big.Int).SetInt64(int64(v)).Text(2) }
    d := digits(k)
    e := digits(len(d))
    return strings.Repeat("0", len(e)-1) + e + d[1:]
}
```

@exr:lziv-integers shows that a code with $\log k + c$ bits for all $k$ is impossible.

## Pointers into the past

Coder and reader share a window of $N$ letters, $X_1, \ldots, X_N$. The next word is $W = X_{N+1} \ldots X_{N+n}$. Let $R$ be the least $r$ with $1 \le r \le N$ such that $W$ also stands $r$ places earlier, so that $X_{i - r} = X_i$ for $i = N + 1, \ldots, N + n$. The two places may overlap: the reader copies letter by letter, and each letter that he needs is there in time. If there is no such $r$, put $R = N + 1$.

The code word is $E(R)$. If $R = N + 1$, the $n$ letters follow in $\lceil n \log m \rceil$ bits.

::: theorem thm:lziv-past (Code with a window) {lean="none: not in Mathlib"}
Let the source be stationary with the entropy rate $\overline H$ and $m \ge 2$ letters. For all $n, N \ge 1$ the mean length $L$ of this code satisfies
$$ n \overline H \le L \le H(X^n) + 2 \log \big( 1 + H(X^n) \big) + 1 + \frac{m^n \lceil n \log m \rceil}{N + 1} . $$ {#eq:lziv-past}
So $\frac Ln \to \overline H$ if first $N \to \infty$ and then $n \to \infty$.
:::

::: proof
*Upper bound.* Fix a word $w$ of $n$ letters with $p(w) = \mathbb{P}(X^n = w) > 0$. The blocks of $n$ letters that start at the places $1, 2, \ldots$ form a stationary source. Let $u_k$ be the probability that $w$ does not start at any of the first $k$ places. We read the time backwards. For $0 \le k \le N$ the event $W = w$, $R > k$ says that $w$ starts at the place $N + 1$ and not at the $k$ places before it. As in @eq:lziv-kac-step
$$ \mathbb{P}(W = w, \, R > k) = u_k - u_{k+1} . $$
Add this for $k = 0, \ldots, N$. The sum is at most 1, so $p(w) \, \mathbb{E}(R \mid W = w) \le 1$. The logarithm is concave, so by @thm:jensen
$$ \mathbb{E}(\log R \mid W = w) \le \log \mathbb{E}(R \mid W = w) \le \log \frac1{p(w)} . $$ {#eq:lziv-log-return}
The mean over $w$ gives $\mathbb{E} \log R \le H(X^n)$. The function $t + 2 \log (1 + t) + 1$ rises and is concave for $t \ge 0$. So by @eq:lziv-integers and Jensen's inequality the mean length of $E(R)$ is at most $H(X^n) + 2 \log(1 + H(X^n)) + 1$.

The numbers $u_k - u_{k+1}$ do not rise with $k$, since the events $R > k$ get smaller. Their sum is at most 1, so the last one, $\mathbb{P}(W = w, R > N)$, is at most $\frac1{N+1}$. Add this over at most $m^n$ words. So the letters are sent with a probability of at most $\frac{m^n}{N + 1}$.

*Lower bound.* For each value of the window the code words are a prefix-free code for $W$. By @thm:srcd-entropy-bound for each value of the window and by @thm:entr-chain-rule, $L \ge H(W \mid X^N) = \sum_{i=1}^n H(X_{N+i} \mid X^{N+i-1})$. By @thm:aepr-rate-exists each term is at least $\overline H$.

For $N \to \infty$ the last term of @eq:lziv-past goes to 0. Divide by $n$, and use $\frac1n H(X^n) \to \overline H$.
:::

The source need not be ergodic here. The window of the proof has about $m^n$ letters. For a typical word $\log R$ is near $n \overline H$, so a window of more than $2^{n \overline H}$ letters finds most words. More is true for ergodic sources. Let $R_n$ be the time until the first $n$ letters of the text come back. Then $\frac1n \log R_n$ tends to $\overline H$ in probability [@wynerziv1989] and with probability one [@ornsteinweiss1993]. @exr:lziv-return proves the first statement for independent letters. A test with a coin is in @fig:lziv-return.

::: figure fig:lziv-return {fig=p5-lziv-return panels=2 width=1.0}
Left: the law of the time from a 1 to the next 1 in the chain of @ex:lziv-kac (bars), and the relative frequencies in a text of a million letters (points). Right: a coin with the chance 0.1 and a window of 100,000 letters. Points: the mean of $\frac1n \log R$ over 2000 words of length $n$. Circles: bits for each letter of the code. The dashed line is the entropy 0.469.
:::

For $n = 16$ the mean of $\frac1n \log R$ is 0.418, less than the entropy, and the whole code has 0.741 bits for each letter. The difference has two reasons. $E(R)$ is longer than $\log R$, and 38 of the 2000 words were not found. A real program sends the length of the match too, and it uses the longest match instead of a fixed $n$.

::: check chk:lziv-recurrence
1. A stationary ergodic source has the letter $a$ with the probability 0.01. What is the mean time from one $a$ to the next?
2. Write the code words $E(1)$, $E(2)$, $E(3)$ and $E(4)$.
3. The window is 0000 and the next word is 0000. What is $R$, and how does the reader decode it?
:::
