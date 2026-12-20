---
title: Incompressible strings
---

Short programs are scarce. There are $2^k$ programs of length $k$, so the programs shorter than $n$ number
$$ 1 + 2 + 4 + \dots + 2^{n - 1} = 2^n - 1 , $$
one fewer than the strings of length $n$. Each program prints at most one string. So some string of length $n$ has no description shorter than itself.

::: definition def:kolm-incompressible (Incompressible string)
Let $c \ge 0$. A string $x$ is *$c$-incompressible* if $C(x) \ge |x| - c$. It is an **incompressible string** if $C(x) \ge |x|$.
:::

::: theorem thm:kolm-incompressible (Incompressible strings exist)
Let $0 \le c \le n$. At least $2^n - 2^{n - c} + 1$ strings of length $n$ are $c$-incompressible. In particular, for each $n$ some string of length $n$ is incompressible.
:::

::: proof
A string $x$ with $C(x) < n - c$ has a $U$-description of length less than $n - c$. There are $2^{n - c} - 1$ strings of length less than $n - c$, and each is a description of at most one string. So at most $2^{n - c} - 1$ strings of length $n$ fail to be $c$-incompressible. For $c = 0$ the bound is $2^n - 2^n + 1 = 1$.
:::

The proof never uses what $U$ is: it holds for every machine. So it can be checked on $D$, by listing every program and running it.

::: algorithm alg:kolm-count (The counting argument by listing)
Input: a length $n$ and a deficit $c$ with $0 \le c \le n$.

1. For each string $p$ of length less than $n - c$, in order: if $D(p)$ is defined and has length $n$, put $D(p)$ in a set $S$.
2. Return $|S|$, the number of strings of length $n$ with $C_D(x) < n - c$, and the bound $2^{n - c} - 1$.
:::

```go file=examples/F5/kolm/count.go region=count
seen := map[string]bool{}
for _, p := range Programs(n - c) {
    if x, ok := RunD(p); ok && len(x) == n {
        seen[x] = true
    }
}
return CountRow{N: n, C: c, Short: len(seen), Bound: 1<<(n-c) - 1}
```

`Count` runs the algorithm for every $n \le 16$ and $c \le n$, and the test checks each count against the bound and against `DescribeD`. For $n = 16$ and $c = 0$ it finds $256$ strings, the strings $uu$ with $|u| = 8$, against the bound $65535$. So $65280$ of the $65536$ strings of length $16$ have $C_D(x) \ge 16$. For $c = 4$ it finds $16$ strings, the strings $u^4$ with $|u| = 4$, against the bound $4095$. @fig:kolm-counting shows both sides.

::: figure fig:kolm-counting {fig=f5-kolm-counting width=1.0}
Left: the $7$ strings of length less than $3$ and the $8$ strings of length $3$. Even if every short program printed a different string of length $3$, the string $111$ would be left. Right: for $n = 1, \dots, 16$, the bound $2^n - 1$ and the number of strings of length $n$ with $C_D(x) < n$, from `Count`, on a scale of powers of $2$.
:::

The theorem says more than existence. Take $c = 10$: at least $1 - 2^{-10}$ of the strings of each length satisfy $C(x) \ge |x| - 10$. So a string drawn by $n$ fair coin flips is $c$-incompressible with probability at least $1 - 2^{-c}$. Kolmogorov proposed to call the incompressible strings random [@kolmogorov1965]. A pattern that a program can find, such as many more $0$s than $1$s, gives a short description, so an incompressible string passes every such test up to a constant.

This view changes the question "is this string random?" into a question with an answer, but not one that a program can find. @sec:kolm-uncomputable shows that no program decides which strings are incompressible. For infinite sequences Martin-Löf gave a definition by effective tests [@martinlof1966], and @sec:kolm-prefix states its link with complexity.

::: check chk:kolm-incompressible
1. How many strings of length $20$ have $C(x) < 15$, at most?
2. Show that $C$ is unbounded, using @thm:kolm-incompressible.
3. Why does the count give no string of length $n$ with $C_D(x) < n$ for $n \le 9$?
:::
