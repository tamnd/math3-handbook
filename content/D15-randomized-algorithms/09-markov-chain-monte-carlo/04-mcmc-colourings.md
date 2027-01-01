---
title: Colourings with more than twice the degree
---

Let $G = (V, E)$ be a graph with $n$ vertices and the largest degree $\Delta \ge 1$, and let $q > \Delta$. We extend Glauber dynamics for colourings to the set $S = [q]^V$ of all maps $V \to [q]$, proper or not. From $x \in S$ the chain picks a vertex $w$ uniformly and gives it a uniform colour from $A_w(x)$, the set of colours that no neighbour of $w$ has under $x$. This set has at least $q - \Delta \ge 1$ colours, so the rule makes sense on all of $S$. The set $\Omega$ of proper colourings is closed, since the new colour of $w$ differs from the colours of its neighbours. On $\Omega$ this is the chain of @sec:mcmc-rules. The first bound of this kind is due to Jerrum [@jerrum1995]. We follow the proof by path coupling in Levin, Peres and Wilmer [@levin2017, Theorem 14.10].

::: theorem thm:mcmc-colourings (Glauber dynamics for colourings) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
If $q > 2\Delta$, then Glauber dynamics on the proper $q$-colourings of $G$ satisfies
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n \big(\ln n
    + \ln \tfrac1\varepsilon\big) \Big\rceil .
$$
:::

::: proof
We check the hypotheses of @thm:mcmc-path-coupling. As $q \ge 2\Delta + 1 \ge \Delta + 2$, the chain is irreducible on $\Omega$ by @prop:mcmc-colouring-irreducible. Its stationary law is the uniform law on $\Omega$ by @prop:mcmc-glauber-reversible. Let $H$ join two maps in $S$ that differ at exactly one vertex. It is connected, $\rho$ is the Hamming distance, and $D \le n$.

Let $x, y \in S$ differ only at the vertex $v$. Both copies pick the same vertex $w$. Then we choose the new colours as follows.

1. If $w = v$, then $A_v(x) = A_v(y)$, since $x$ and $y$ agree at the neighbours of $v$. Both copies take the same uniform colour from this set. Now they agree everywhere.
2. If $w \ne v$ and $w$ is not a neighbour of $v$, then again $A_w(x) = A_w(y)$, and both take the same colour. They still differ only at $v$.
3. Let $w$ be a neighbour of $v$. The neighbours of $w$ have the same colours under $x$ and $y$, except $v$. So $A_w(y) \setminus A_w(x) \subseteq \{x(v)\}$ and $A_w(x) \setminus A_w(y) \subseteq \{y(v)\}$. By the symmetry of $x$ and $y$ we may assume $|A_w(x)| \le |A_w(y)|$. Draw $U$ uniformly from $A_w(y)$ and give it to $y$. If $U \ne x(v)$, then $U \in A_w(x)$, and $x$ also takes $U$.

In the case 3 with $U = x(v)$, the colour $x(v)$ is in $A_w(y)$ but not in $A_w(x)$. If the two sets have the same size, then $A_w(x) = B \cup \{y(v)\}$ and $A_w(y) = B \cup \{x(v)\}$ for a set $B$. Here $x$ takes $y(v)$. The map that sends $x(v)$ to $y(v)$ and fixes $B$ is a bijection from $A_w(y)$ onto $A_w(x)$, so the colour of $x$ is uniform on $A_w(x)$. Otherwise $A_w(x) = A_w(y) \setminus \{x(v)\}$ has $k$ colours and $A_w(y)$ has $k + 1$. Here $x$ takes a new uniform colour from $A_w(x)$. Each $c \in A_w(x)$ then has the chance
$$
\frac{1}{k + 1} + \frac{1}{k + 1} \cdot \frac1k = \frac1k .
$$
So in all cases each copy makes one step of the chain, and we have a coupling of $P(x, \cdot)$ and $P(y, \cdot)$.

In the case 3 the copies differ at $w$ only if $U = x(v)$. This has the chance at most $1/|A_w(y)| \le 1/(q - \Delta)$. The vertex $v$ has at most $\Delta$ neighbours. So
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac1n + \frac{\Delta}{n}
    \cdot \frac{1}{q - \Delta} = 1 - \frac{q - 2\Delta}{n (q - \Delta)} .
$$
Put $\alpha = (q - 2\Delta)/(n(q - \Delta))$. Then $0 < \alpha \le 1$, and @thm:mcmc-path-coupling with $D \le n$ gives the bound.
:::

The proof uses the maps that are not proper. On all of $S$ the Hamming distance is the path metric of $H$, but not on $\Omega$. On one edge with $3$ colours, $ab$ and $ba$ differ at $2$ vertices, but a path inside $\Omega$ needs $3$ moves, for example $ab, cb, ca, ba$. With fewer colours, two proper colourings need not be joined inside $\Omega$ at all (@exr:mcmc-outside).

::: example ex:mcmc-c6-five (The cycle with six vertices and five colours)
For $C_6$ with $q = 5$ we have $n = 6$, $\Delta = 2$ and $\alpha = \frac{1}{18}$. The bound at $\varepsilon = \frac14$ is $\lceil 18 \ln 24 \rceil = \lceil 57.205 \rceil = 58$. The chain has $4^6 + 4 = 4100$ states. The program `TestNumbersCycleMixing` computes $d(t)$ exactly from one start in each of the $11$ classes of colourings under the rotations, the reflections and the permutations of the colours. It finds $d(16) \approx 0.2604$ and $d(17) \approx 0.2378$, so $t_{\mathrm{mix}}(\frac14) = 17$. For $C_5$ with $q = 5$ the bound is $\lceil 15 \ln 20 \rceil = 45$, and the exact value is $13$.
:::

The program `TestColouringCoupling` builds the coupling of the proof as an exact joint law. For $C_4$ and $C_5$ with $5$ colours, and for $K_4$ with $7$ colours, it checks that both marginals are rows of the chain on $S$. The largest value of $\mathbb{E} \rho(X_1, Y_1)$ over all pairs is $\frac{11}{12}$, $\frac{14}{15}$ and $\frac{15}{16}$. These are the bounds of the proof, so the proof loses nothing in one step. It loses in the use of $D \le n$ and of the worst pair in each step.

The theorem gives a sampler. Start from a proper colouring, which the greedy method finds, and run the chain for $T$ steps, with $T$ the bound for a given $\varepsilon$. Each step reads the colours of at most $\Delta$ neighbours and draws one colour, in $O(q)$ time. This is a Monte Carlo algorithm: it always stops after $T$ steps, and the law of its output is within $\varepsilon$ of the uniform law in total variation. For $q \ge 3\Delta$ the factor $(q - \Delta)/(q - 2\Delta)$ is at most $2$, so $T \le \lceil 2 n \ln(n/\varepsilon) \rceil$.

::: check chk:mcmc-colourings

1. In the case 3 of the proof, with $x(v) \notin A_w(y)$, what do the two copies do?
2. Give the bound of @thm:mcmc-colourings for $C_{100}$ with $q = 6$ and $\varepsilon = \frac14$.
:::
