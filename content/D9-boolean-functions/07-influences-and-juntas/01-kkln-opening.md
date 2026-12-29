---
title: No voting system without a leader
---

A voting rule for two candidates is a Boolean function $f \colon \{-1, 1\}^n \to \{-1, 1\}$. The influence $\operatorname{Inf}_i[f]$ of @def:infl-influence is the probability that voter $i$ decides the result when the other votes are uniform and independent. A fair rule has $\mathbb{E}[f] = 0$, so $\operatorname{Var}(f) = 1$. By the inequality of Poincaré (@thm:infl-poincare), each fair rule gives some voter an influence of at least $1/n$. Can a rule keep all the influences of this order, or must some voter have much more?

Take $n = 7090$. The inequality of Poincaré allows a fair $f$ with $\operatorname{MaxInf}[f] = 1/7090 \approx 0.000141$. The best rule of Chapter 2 is the tribes function of @def:infl-tribes with $w = 10$ and $s = s_{10} = 709$ tribes, so $n = 7090$ again. By @prop:infl-tribes, each of its bits has the influence

$$ \operatorname{Inf}_i[\mathrm{Tribes}_{10, 709}] = 2^{-9} \, (1 - 2^{-10})^{708} \approx 0.000978 , $$

about $6.9$ times the bound of Poincaré. The rule is almost fair: the value $-1$ (true) has the probability $1 - (1 - 2^{-10})^{709} \approx 0.499787$, and $\operatorname{Var}(f) > 0.9999998$. For comparison, $\ln n / n \approx 0.00125$, and the influence of tribes is about $0.78$ times this number. So the gap between the bound and the best example is a factor of about $\ln n$. Can a cleverer function come down to $1/n$, or is a factor of order $\ln n$ necessary?

@sec:kkln-kkl answers the question. Each Boolean $f$ on $n$ bits has a coordinate with influence at least $\operatorname{Var}(f) \ln n / (n \ln 81)$. For $n = 7090$ and a fair rule this is about $0.000285$, twice the bound of Poincaré. As $n$ grows the factor $\ln n / \ln 81$ grows without bound. Tribes show that no bound of a larger order holds: by part 4 of @prop:infl-tribes their influences are asymptotic to $\ln n / n$. @fig:kkln-influences shows both families.

The bound has a meaning for elections. If the rule is increasing, a voter who is bribed to vote $-1$ moves $\mathbb{E}[f]$ down by her influence, by @prop:infl-monotone. With the theorem, a coalition of order $n / \ln n$ voters can bring the probability of "true" close to $1$, and @exr:kkln-coalition makes this exact. By the notes of [@odonnell2014, Chapter 9], Ben-Or and Linial asked how small the effect of such coalitions can be, and they conjectured the order $\ln n / n$ for the largest influence.

## How many bits can matter

A second question looks at the total influence. Let $\mathbf{I}[f] = 3$ and $n = 10^6$. How many of the million bits can matter? The parity $x_1 x_2 x_3$ has $\mathbf{I}[f] = 3$ and depends on $3$ bits. The majority of $13$ bits has $\mathbf{I}[f] = 13 \binom{12}{6} 2^{-12} = 12012 / 4096 \approx 2.93$ and depends on $13$ bits. But a function can depend a little on every bit. Let $f(x) = x_1 x_2 x_3$, except at the points with $x_4 = \dots = x_n = -1$, where $f(x) = -x_1 x_2 x_3$. Then the bits $1, 2, 3$ have influence $1$, and each bit $i \ge 4$ has influence $2^{4 - n}$, since it changes $f$ only when the $n - 4$ other bits from $4$ to $n$ are $-1$. So $\mathbf{I}[f] = 3 + (n - 3) \, 2^{4 - n}$, a little above $3$, and $f$ depends on all its bits.

So the right question asks for a function of few bits that is close to $f$. Friedgut's theorem in @sec:kkln-friedgut says: for each $\varepsilon \in (0, 1]$, the function $f$ is $\varepsilon$-close to a function of at most $27^{\mathbf{I}[f]/\varepsilon}$ bits, and this number does not depend on $n$. For the example above, $f$ is $2^{-(n-3)}$-close to the parity of $3$ bits. The bound $27^{\mathbf{I}[f]/\varepsilon}$ is large: for $\mathbf{I}[f] = 3$ and $\varepsilon = 0.1$ it is $27^{30} \approx 8.7 \cdot 10^{42}$, so for $n = 10^6$ it says nothing. It says something when $n$ is larger still, and @sec:kkln-sharp shows that the size must grow exponentially with $\mathbf{I}[f]$.

Both theorems rest on one fact. For a Boolean $f$, the derivative $D_i f$ takes the values $-1$, $0$ and $1$, and it is $0$ outside a set of probability $\operatorname{Inf}_i[f]$. The hypercontractive inequality of Chapter 6 says that such a function, if the set is small, has most of its Fourier weight at high degrees. High degrees make $\mathbf{I}[f]$ large. So small influences and small total influence cannot hold together, and the chapter makes this exact in several forms.

::: check chk:kkln-opening

1. For $n = 7090$, divide the influence of tribes by $1/n$ and by $\ln n / n$.
2. In the function $f$ with $\mathbf{I}[f]$ a little above $3$, why does the bit $5$ have influence $2^{4 - n}$ and not $2^{3 - n}$?
3. For a fair rule on $n = 100$ bits, what do the inequality of Poincaré and the bound $\operatorname{Var}(f) \ln n / (n \ln 81)$ say? Which is larger?
:::
