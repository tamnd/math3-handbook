---
title: Borders and the prefix function
---

## Borders

When the naive matcher fails at a shift, the letters that matched are a prefix of $p$. Whether a later shift can succeed depends only on that prefix. A shift by $d$ can succeed only if the last letters of the matched prefix agree with the first letters of $p$. This leads to words that are both a prefix and a suffix of a word.

::: definition def:str-border (Border)
A **border** of a word $w$ is a word that is a proper prefix of $w$ and also a suffix of $w$.
:::

::: lean def:str-border
:::

The empty word is a border of every nonempty word, and the empty word itself has no border. The word abacaba has the borders aba, a and $\varepsilon$. The word abcd has only $\varepsilon$. A word of length $n$ with a border of length $k$ overlaps itself when shifted by $n - k$ places. @fig:str-borders shows the borders of a longer word.

::: figure fig:str-borders {fig=d12-str-borders width=0.85}
The nonempty borders of $x = \text{abacabadabacaba}$, of lengths 7, 3 and 1. Each border is drawn under the first letters of $x$ and under its last letters. Each one is the longest border of the one above it.
:::

The borders of $w$ are all prefixes of $w$, so any two of them are comparable: the shorter one is a prefix of the longer one. It is also a suffix of the longer one, since both are suffixes of $w$. So a shorter border of $w$ is a border of each longer border. This gives the structure in the figure.

::: proposition prop:str-border-chain (The chain of borders)
For a nonempty word $w$ let $\beta(w)$ be its longest border. The borders of $w$ are exactly the words $\beta(w)$, $\beta(\beta(w))$, $\dots$, down to $\varepsilon$.
:::

::: proof
Each word in the chain is a border of the one before it, and the relation is transitive: a prefix of a prefix is a prefix, and a suffix of a suffix is a suffix. So each word in the chain is a border of $w$. Conversely let $u$ be a border of $w$. We show by induction on $|w|$ that $u$ is in the chain. If $u = \beta(w)$ this holds. Otherwise $|u| < |\beta(w)|$, and $u$ is a border of $\beta(w)$ by the remark above. The chain of $\beta(w)$ is the chain of $w$ without its first term. By induction $u$ is in it.
:::

::: lean prop:str-border-chain
:::

## The prefix function

The matcher needs the borders of all prefixes of the pattern. By the proposition it is enough to store the length of the longest one.

::: definition def:str-prefix-function (Prefix function)
The **prefix function** of a pattern $p$ of length $m$ is the function $\pi$ on $\{1, \dots, m\}$ such that $\pi(q)$ is the length of the longest border of the prefix $p[0:q]$.
:::

::: lean def:str-prefix-function
:::

So $0 \le \pi(q) < q$ and $\pi(1) = 0$. For $p = \text{ababaca}$ the values $\pi(1), \dots, \pi(7)$ are $0, 0, 1, 2, 3, 0, 1$. For instance $\pi(5) = 3$, since ababa has the borders aba, a and $\varepsilon$. By @prop:str-border-chain the border lengths of $p[0:q]$ are $\pi(q)$, $\pi(\pi(q))$, and so on down to 0. We write $\pi^*(q)$ for this set of lengths.

The function satisfies a recurrence. A nonempty border of $p[0:q+1]$ has the form $u\,p_q$, where $u$ is a border of $p[0:q]$ followed in $p$ by the letter $p_q$. So $\pi(q + 1) = k + 1$ for the largest $k \in \pi^*(q)$ with $p_k = p_q$, and $\pi(q + 1) = 0$ if there is no such $k$. The algorithm walks down the chain from $\pi(q)$ until it finds such a $k$ or reaches 0.

::: algorithm alg:str-prefix-function (The prefix function)
Input: a pattern $p$ of length $m \ge 1$.

1. set $\pi(1) = 0$ and $k = 0$
2. for $q = 2, \dots, m$:
3. $\quad$ while $k > 0$ and $p_k \ne p_{q-1}$: set $k = \pi(k)$
4. $\quad$ if $p_k = p_{q-1}$: set $k = k + 1$
5. $\quad$ set $\pi(q) = k$
:::

```go file=examples/D12/strings/kmp.go region=prefix-function
k := 0 // k = pi[q-1]
for q := 2; q <= m; q++ {
    for k > 0 && p[k] != p[q-1] {
        k = pi[k] // the next border in the chain
    }
    if p[k] == p[q-1] {
        k++
    }
    pi[q] = k
}
```

At the start of the loop for $q$, the variable $k$ holds $\pi(q - 1)$, the longest border of $p[0:q-1]$. Line 3 walks down $\pi^*(q - 1)$, longest first, and line 4 extends the first border that is followed by the right letter. By the recurrence the result is $\pi(q)$. The Go function stores $\pi$ in a slice of length $m + 1$ and leaves `pi[0]` unused.

## Linear time

The inner loop can run many times for one $q$. For $p = a^{m-1}b$ it runs $m - 2$ times at $q = m$, when the letter b is added after a long run of a. The total over all $q$ is still small.

::: proposition prop:str-prefix-function-linear (The prefix function in linear time) {lean="none: this library has the prefix function, but not the program that computes it with a count of its steps"}
@alg:str-prefix-function runs the loop of line 3 at most $m - 1$ times in total. So it computes $\pi$ in $O(m)$ steps.
:::

::: proof
Use the potential method (@thm:amz-potential-method) with the potential $\Phi = k$. It starts at 0 and is never negative. Each turn of line 3 costs one step and lowers $k$ by at least 1, since $\pi(k) < k$. So its amortized cost is at most 0. Line 4 raises $k$ by at most 1, once for each $q$, so the amortized cost of each turn of the outer loop, without line 3, is $O(1)$. The total rise of $k$ is at most $m - 1$, and so is the total fall, which bounds the turns of line 3.
:::

The same count gives a fact about the function itself. The value can rise by at most 1 from $q$ to $q + 1$, and its total fall is at most its total rise. @exr:str-pi-changes asks for the consequences.

::: check chk:str-prefix-function
1. Find all borders of aabaaab and of abcabcab.
2. Compute $\pi(1), \dots, \pi(9)$ for $p = \text{aabaabaaa}$ by @alg:str-prefix-function.
3. For $p = a^m$, what is $\pi(q)$, and how many times does line 3 run?
:::
