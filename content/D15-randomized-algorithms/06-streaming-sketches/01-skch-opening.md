---
title: A stream of 20 items
---

Here is a stream of $20$ letters. Read it once, from left to right, and do not look back.
$$
\mathtt{a\ b\ a\ c\ a\ d\ b\ a\ e\ a\ b\ c\ a\ d\ a\ b\ a\ c\ a\ e}
$$
Suppose that you may write down only three numbers while you read. Which letter is the most frequent? How many letters were there, and how many different letters? Try it before you read on.

The length is easy: one number counts the letters, and it ends at $20$. The most frequent letter is harder, since you do not know in advance which letters to count. Now read the stream again and count exactly. The letter $\mathtt{a}$ stands at the places $1, 3, 5, 8, 10, 13, 15, 17$ and $19$, and $\mathtt{b}$ at $2, 7, 11$ and $16$. The letter $\mathtt{c}$ stands at $4, 12$ and $18$, $\mathtt{d}$ at $6$ and $14$, and $\mathtt{e}$ at $9$ and $20$. So the counts are, as @fig:skch-stream shows,
$$
f = (f_{\mathtt{a}}, f_{\mathtt{b}}, f_{\mathtt{c}},
    f_{\mathtt{d}}, f_{\mathtt{e}})
    = (9, 4, 3, 2, 2) .
$$

::: figure fig:skch-stream {fig=d15-skch-stream width=0.85}
Above: the $20$ letters of the stream in the order in which they arrive. Below: the count of each letter after the last item, $f = (9, 4, 3, 2, 2)$. Five letters occur, and $\mathtt{a}$ fills $9$ of the $20$ places.
:::

Four numbers sum up such counts. Five letters occur, so the number of distinct items is $F_0 = 5$. The length is $F_1 = 9 + 4 + 3 + 2 + 2 = 20$. The sum of the squares is
$$ F_2 = 81 + 16 + 9 + 4 + 4 = 114 , $$
and the largest count is $F_\infty = 9$. The number $F_2$ measures how uneven the counts are. Twenty letters spread evenly over five letters would give $F_2 = 5 \cdot 16 = 80$, and twenty copies of one letter would give $400$.

A table of exact counts needs one counter for each possible item. For five letters this is cheap. For the $2^{32}$ addresses of the internet it is not, and for pairs of addresses it is out of the question. The chapter asks what can be computed in one pass with memory much smaller than the number of possible items. The answers come in four kinds.

1. Without coins, the number $F_0$ needs memory linear in the number of possible items, even within a factor $1.1$ (@sec:skch-model).
2. With random signs, a few counters estimate $F_2$ within a factor $1 \pm \varepsilon$ (@sec:skch-ams). With random hash functions, a small table estimates each count $f_i$ (@sec:skch-count-min).
3. Without coins, $k$ counters find all items with more than $N/(k + 1)$ copies in a stream of length $N$ (@sec:skch-misra-gries). This does not contradict the first point, since it answers a different, weaker kind of question: the list may hold extra items, and it says nothing about $F_0$.
4. With random values, the $k$ smallest of them estimate $F_0$ (@sec:skch-distinct), and a counter of about $\log_2 \log_2 N$ bits estimates the length $N$ of a stream (@sec:skch-morris).

::: check chk:skch-opening

1. Compute $F_2$ for the stream $\mathtt{a\ a\ b\ a}$.
2. Which stream of $20$ items over five letters has the least $F_2$, and what is it?
3. Is $\mathtt{a}$ a majority of the stream of this section, that is, does it fill more than half of the places?
:::
