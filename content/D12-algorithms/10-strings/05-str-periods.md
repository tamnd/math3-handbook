---
title: Periods
---

## Periods and borders

A word such as abcabcab repeats with a step of 3. Each letter equals the letter three places further on, as long as that place is inside the word. The step is a period of the word.

::: definition def:str-period (Period)
Let $w$ be a word of length $n$, and let $p \ge 1$. Then $p$ is a **period** of $w$ if $w_i = w_{i+p}$ for all $i$ with $0 \le i < n - p$.
:::

::: lean def:str-period
:::

Each $p \ge n$ is a period, since the condition is then empty. The word abcabcab has the periods 3, 6, 8 and all larger numbers. A period need not divide the length: abcabcab is not a power of abc. Periods are borders seen from the other side.

::: proposition prop:str-period-border (Periods and borders)
Let $w$ be a word of length $n$, and let $1 \le p \le n$. Then $p$ is a period of $w$ exactly when $w[p:]$ is a border of $w$, that is, when $w$ has a border of length $n - p$. So the periods of $w$ up to $n$ are the numbers $n - k$ for $k \in \pi^*(n)$, where $\pi$ is the prefix function of $w$, and the least period is $n - \pi(n)$.
:::

::: proof
The condition $w_i = w_{i+p}$ for all $i < n - p$ says that $w[0:n-p] = w[p:n]$. This word is a suffix of $w$, and it is a prefix exactly when the condition holds. It is proper because $p \ge 1$. The rest follows from @prop:str-border-chain, which lists the border lengths of $w = w[0:n]$ as $\pi^*(n)$.
:::

::: lean prop:str-period-border
:::

The Go function `Periods` walks down the chain $\pi(n), \pi(\pi(n)), \dots$ and returns the periods $n - \pi(n) < n - \pi(\pi(n)) < \dots < n$. For abcabcab the prefix function gives $\pi(8) = 5$ and $\pi(5) = 2$ and $\pi(2) = 0$, so the periods are 3, 6 and 8. The least period also answers a question about powers. A word $w$ is a power $u^k$ with $k \ge 2$ exactly when its least period $r$ divides $n$ and $r < n$ (@exr:str-all-periods).

## Two periods

If $w$ has the periods $p$ and $q$, does it have the period $\gcd(p, q)$? For long words it does, and for short words it may fail. The word abaaba of length 6 has the periods 3 and 5 but not the period 1. The next theorem shows that 6 is the longest such word.

::: theorem thm:str-fine-wilf (Fine and Wilf)
Let $w$ be a word of length $n$ with the periods $p$ and $q$. If $n \ge p + q - \gcd(p, q)$, then $\gcd(p, q)$ is a period of $w$.
:::

::: lean thm:str-fine-wilf
:::

The result is the **theorem of Fine and Wilf**. The proof follows the Euclidean algorithm. It replaces the pair $(p, q)$ by $(p - q, q)$ and the word by a shorter one, until the two periods are equal.

::: proof
We use induction on $p + q$. If $p = q$ there is nothing to prove. Otherwise let $q < p$, and let $d = \gcd(p, q)$, which is also $\gcd(p - q, q)$, as in a step of the Euclidean algorithm.

First, the suffix $u = w[q:]$ has the periods $q$ and $p - q$. The period $q$ passes to every factor. For the other, let $0 \le i < |u| - (p - q) = n - p$. Then $i + q < i + p < n$, and the two periods of $w$ give $w_{q+i} = w_i = w_{p+i}$. So $u_i = u_{i+p-q}$. The length of $u$ is $n - q \ge p - d = (p - q) + q - d$. By induction, $u$ has the period $d$.

Second, we lift the period to $w$. Since $d$ divides $p - q > 0$, we have $p - q \ge d$, so $|u| = n - q \ge p - d \ge q$. With the period $q$, any letter $w_j$ equals $w_{q+r} = u_r$, where $r = j \bmod q$, because $q + r < 2q \le n$. Now let $j + d < n$, and let $r$ and $r'$ be the residues of $j$ and $j + d$ modulo $q$. Then $r' - r$ is $d$ or $d - q$, a multiple of $d$ in both cases, because $d$ divides $q$. Both $r$ and $r'$ are below $q \le |u|$, and $u$ has the period $d$. So $w_j = u_r = u_{r'} = w_{j+d}$.
:::

The bound $p + q - \gcd(p, q)$ is sharp. @fig:str-fine-wilf shows why with a graph on the positions of $w$. Join $i$ and $i + 3$, and $i$ and $i + 5$, whenever both are positions. A word has the periods 3 and 5 exactly when it is constant on each connected part of this graph. For $n = 6$ there are two parts, so a word can use two letters. For $n = 7$ the graph is connected, and the word has one letter only. @exr:str-fine-wilf-sharp builds such examples for $p = q + 1$.

::: figure fig:str-fine-wilf {fig=d12-str-fine-wilf width=0.9}
The positions of a word joined by solid arcs for the period 3 and by dashed arcs for the period 5. (a) For $n = 6$ the positions 1 and 4, in the accent colour, form a part of their own, and abaaba has both periods. (b) For $n = 7$ the arc from 1 to 6 joins the parts, so both periods force all letters to be equal.
:::

The theorem says that two periods that fit together in a long enough word come from one period. It is a basic tool for words with much repetition. Two occurrences of $p$ in a text at a distance $d < |p|$ give $p$ the period $d$. With the theorem, this limits how closely the occurrences of a pattern can crowd together (@exr:str-all-periods).

::: check chk:str-periods
1. Find all periods of aabaab and of abaababaab with the prefix function.
2. Check that abaaba has the periods 3 and 5. Which theorem bound does it miss, and by how much?
3. A word of length 10 has the periods 4 and 6. What period must it have?
:::
