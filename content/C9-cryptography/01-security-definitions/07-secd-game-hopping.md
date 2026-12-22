---
title: Moving between games
---

## Moving between games {#sec:secd-game-hopping}

A challenger should send $q$ different random words of $\lambda$ bits, but it is lazy and draws them independently. Does the adversary notice? Only when a word comes twice. Until then the two challengers do the same. The next lemma turns this remark into a bound.

::: lemma lem:secd-difference (Difference lemma)
Let $A$, $B$ and $F$ be events in one probability space with $A \setminus F = B \setminus F$. Then $\lvert \Pr[A] - \Pr[B] \rvert \le \Pr[F]$.
:::

The proof is @exr:secd-difference. In use, $A$ and $B$ are the events that $\mathcal{A}$ answers 1 in two games. The two games run on the same random choices, and they behave in the same way as long as the bad event $F$ does not happen.

::: example ex:secd-repeats (Different words and independent words)
In game 0 the challenger draws $q$ independent uniform words of $\lambda$ bits. In game 1 it does the same, but when a word repeats an earlier one, it draws again until the word is new. Let $F$ be the event that a word repeats in the first draws. Outside $F$ both games send the same words. For a pair of draws the probability of a repeat is $2^{-\lambda}$, and there are $q(q - 1)/2$ pairs. The union bound and @lem:secd-difference give, for every adversary,
$$ \lvert \Pr[A] - \Pr[B] \rvert \le \Pr[F] \le \frac{q(q - 1)}{2^{\lambda + 1}} . $$ {#eq:secd-repeats}
For $\lambda = 128$ and $q = 2^{32}$ words the bound is about $2^{-65}$.
:::

A proof by games is a list of games $\mathsf{G}_0, \ldots, \mathsf{G}_r$. The first is the game of the definition, and in the last one the advantage can be read off, often as 0. Each step is of one of three sorts. It writes the same law in another way. Or it changes something outside a bad event, and costs $\Pr[F]$. Or it replaces one law by an indistinguishable one, and costs the advantage of a distinguisher. The triangle inequality adds the costs.

The second method of this section makes a weak adversary strong. An algorithm answers yes or no, and it is right with probability $0.6$. Ask it many times and take the answer of the majority.

::: theorem thm:secd-amplify (Amplification by a majority vote)
Let $x$ be a fixed input whose right answer is $a \in \{0, 1\}$, and let $\mathcal{D}$ be a probabilistic algorithm with $\Pr[\mathcal{D}(x) = a] \ge \frac12 + \varepsilon$, where $0 < \varepsilon \le \frac12$. Run $\mathcal{D}(x)$ for $n$ times with independent random choices. Then the probability that at most half of the runs return $a$ is at most
$$ e^{-2\varepsilon^2 n} . $$ {#eq:secd-amplify}
For $0 < \delta < 1$ and $n \ge \log(1/\delta) / (2\varepsilon^2)$ this is at most $\delta$.
:::

::: proof
Let $Z_i = 1$ if run $i$ is wrong and $Z_i = 0$ if it is right. The $Z_i$ are independent with values in $[0, 1]$, and their sum $S$ has the mean $\mathbb{E}[S] \le n(\frac12 - \varepsilon)$. If at most half of the runs are right, then $S \ge n/2$, and so $S - \mathbb{E}[S] \ge \varepsilon n$. Hoeffding's inequality (@thm:hoeffding) bounds the probability of this by $e^{-2(\varepsilon n)^2/n} = e^{-2\varepsilon^2 n}$. The last claim solves $e^{-2\varepsilon^2 n} \le \delta$ for $n$.
:::

::: algorithm alg:secd-majority (Majority vote)
1. input: an algorithm $\mathcal{D}$ that returns a bit, an input $x$, a number $\varepsilon > 0$, and an error bound $\delta$
2. $n := \lceil \log(1/\delta)/(2\varepsilon^2) \rceil$ and $s := 0$
3. repeat $n$ times:
4. $\quad$ add $\mathcal{D}(x)$ to $s$, with new random choices
5. return 1 if $2s > n$, and 0 otherwise
:::

```go file=examples/C9/games/games.go region=majority
// Majority runs a guess n times and returns the answer of more than
// half of the runs, or 0 when there is a tie.
func Majority(guess func() int, n int) int {
    ones := 0
    for i := 0; i < n; i++ {
        ones += guess()
    }
    if 2*ones > n {
        return 1
    }
    return 0
}

// Runs returns the number of runs that Hoeffding's bound needs for an
// error of at most 2^-bits, when a guess is right with 1/2 + eps.
func Runs(eps float64, bits int) int {
    return int(math.Ceil(float64(bits) * math.Ln2 / (2 * eps * eps)))
}
```

::: example ex:secd-majority (How many runs)
Let $\varepsilon = 0.1$ and $\delta = 2^{-40}$. Then $n \ge 40 \log 2 / 0.02 = 1386.3$, so 1387 runs are enough. The bound @eq:secd-amplify is then $8.97 \cdot 10^{-13}$, and $2^{-40} = 9.09 \cdot 10^{-13}$. The exact error with 1387 runs is $2.6 \cdot 10^{-14}$, and 1217 is the least number of runs that is enough. @fig:secd-majority compares the exact error with the bound. The cost grows with $1/\varepsilon^2$ and only with the logarithm of $1/\delta$.
:::

::: figure fig:secd-majority {fig=c9-secd-majority width=0.86}
The error of the majority vote against the odd number $n$ of runs, when one run is right with probability $0.6$. The scale of the error is logarithmic. The straight line is Hoeffding's bound $e^{-n/50}$, which reaches $2^{-40}$ at $n = 1387$. The exact error lies below it.
:::

If $\varepsilon \ge 1/p(\lambda)$ for a polynomial $p$, then $\lambda\, p(\lambda)^2$ runs bring the error under $e^{-2\lambda}$. This is polynomial time, and it is one reason why the definitions ask for a negligible advantage.

::: pitfall pit:secd-average (The average over instances)
@thm:secd-amplify speaks of one fixed input $x$. The advantage in a game is an average over keys and other choices of the challenger. An adversary that is always right on a fraction $2\varepsilon$ of the keys, and tosses a coin on the rest, is right with probability $\frac12 + \varepsilon$. Repetition does not help it on the rest. What remains true is this: a fraction of at least $\varepsilon$ of the instances has success at least $\frac12 + \frac{\varepsilon}{2}$. On these the vote works, if the instance can be asked again. To see it, let $g$ be this fraction. Then $\frac12 + \varepsilon \le g + (1 - g)(\frac12 + \frac{\varepsilon}{2})$, and for $\varepsilon < 1$ this gives $g \ge \varepsilon/(1 - \varepsilon) \ge \varepsilon$.
:::

::: check chk:secd-game-hopping
1. In @ex:secd-repeats let $\lambda = 64$ and $q = 2^{32}$. What does the bound give, and is it of use?
2. A proof has five games. The four steps cost $2^{-80}$, $0$, $2^{-80}$ and $2^{-79}$. Bound the difference of the first and the last game.
3. How does the number of runs in @thm:secd-amplify change when $\varepsilon$ is divided by 10, and how when $\delta$ is squared?
:::
