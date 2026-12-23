---
title: The map is ergodic
---

The doubling map is ergodic because $T^n$ stretches each binary interval evenly onto the whole space. The branches of $G^n$ are not straight. But they are bent only a little, and by an amount that does not grow with $n$.

::: definition def:gkm-distortion (Bounded distortion)
Let $T$ be a map of an interval, and let $C \ge 1$. The iterates of $T$ have **bounded distortion** with the constant $C$ if for each $n \ge 1$ and each interval $J$ on which $T^n$ is a branch, $\lvert (T^n)'(x) \rvert \le C \, \lvert (T^n)'(x') \rvert$ for all $x, x'$ in the interior of $J$.
:::

::: lemma lem:gkm-distortion (Distortion of the Gauss map)
Let $I = I(a_1, \dots, a_n)$ be an interval of rank $n \ge 1$, and let $r = \frac{q_{n-1}}{q_n} \in [0, 1]$.

1. On $I$ the derivative of $G^n$ has absolute values between $q_n^2$ and $4 q_n^2$. So the iterates of $G$ have bounded distortion with the constant $4$.
2. Take a random point of $I$ with the uniform law. Then $G^n x$ has the density
$$ h(t) = \frac{1 + r}{(1 + rt)^2} \qquad (0 < t < 1) , $$ {#eq:gkm-density}
and $\frac12 \le h \le 2$.
3. For each Borel set $E \subseteq [0, 1)$,
$$ \tfrac12 \, m(E) \, m(I) \le m(I \cap G^{-n}E) \le 2 \, m(E) \, m(I) . $$ {#eq:gkm-quasi}
:::

::: proof
1. At $x = \psi_w(t)$ the derivative of $G^n$ is $\psi_w'(t)^{-1}$, so by @eq:gkm-derivative its absolute value is $(q_n + q_{n-1}t)^2$ with $0 < t < 1$.
2. The density at $t$ is $\frac{\lvert \psi_w'(t) \rvert}{m(I)} = \frac{q_n (q_n + q_{n-1})}{(q_n + q_{n-1} t)^2}$ by @eq:gkm-length. Divide the numerator and the denominator by $q_n^2$. The function $h$ does not increase in $t$, so $h \le h(0) = 1 + r \le 2$ and $h \ge h(1) = \frac{1}{1 + r} \ge \frac12$.
3. The middle term is $m(I) \int_E h \, dm$.
:::

The bounds in 3 are the same for all intervals of all ranks (@fig:gkm-distortion). So the digits after place $n$ depend only weakly on the digits before. We use this in place of independence.

::: figure fig:gkm-distortion {fig=n16-gkm-distortion width=0.75}
The density $h$ of $G^n x$ for a random $x$ in one interval of rank $n$: for the words $(1)$, $(1, 1)$, $(3)$ and $(7, 15, 1)$. All densities lie between the dashed lines $\frac12$ and $2$.
:::

::: theorem thm:gkm-ergodic (Ergodicity of the Gauss map)
The system $([0, 1), \mu, G)$ is ergodic.
:::

::: proof
Let $B$ be a Borel set with $G^{-1}B = B$ and $\mu(B) > 0$. Then $m(B) > 0$ by @eq:gkm-compare. For an interval $I$ of rank $n$ we have $B = G^{-n}B$, and @eq:gkm-quasi gives $m(I \cap B) \ge \frac12 \, m(B) \, m(I)$. By @eq:gkm-open we can add such inequalities and get $m(U \cap B) \ge \frac12 m(B) m(U)$ for each open set $U \subseteq (0, 1)$.

Let $C = (0, 1) \setminus B$ and $\varepsilon > 0$. By @thm:omeas-regularity there is an open set $U$ with $C \subseteq U \subseteq (0, 1)$ and $m(U \setminus C) < \varepsilon$. Since $U \cap B \subseteq U \setminus C$, we get $\frac12 m(B) m(C) \le \frac12 m(B) m(U) \le m(U \cap B) < \varepsilon$. This holds for each $\varepsilon$, so $m(C) = 0$. By @eq:gkm-compare $\mu(C) = 0$ and $\mu(B) = 1$.
:::

Section 6.6 proves that the system is even mixing (@cor:gkm-mixing).

::: corollary cor:gkm-unique (Only one invariant density)
Let $\nu$ be a probability on $[0, 1)$ with $\nu(G^{-1}E) = \nu(E)$ for each Borel set $E$, and suppose that $\nu$ has a density with respect to $m$. Then $\nu = \mu$.
:::

::: proof
Let $E$ be a Borel set. By @cor:bkh-time-space the averages $\frac1N \sum_{n < N} 1_E(G^n x)$ tend to $\mu(E)$ outside a set $Z$ with $m(Z) = 0$. Since $\nu$ has a density, $\nu(Z) = 0$. The integral of each average against $\nu$ is $\nu(E)$, and the averages are at most $1$. So $\nu(E) = \mu(E)$ by dominated convergence (@thm:mct-dominated).
:::

There are other invariant probabilities without a density, for instance the point mass at $[0; 1, 1, 1, \dots]$.

::: check chk:gkm-ergodic
1. Find $h$ for $w = (1)$ and check that $\int_0^1 h \, dt = 1$.
2. Give a lower bound for the length of $\{ x \in I(5, 5, 5) : a_4(x) = 1 \}$ from @eq:gkm-quasi, without the exact number.
:::
