---
title: Uniform numbers from words
---

A [[pseudorandom-generator|pseudorandom generator]] (P1, @def:pseudorandom-generator) is a deterministic map from a state to the next state, with an output for each state. P1 assumed from then on that a program draws independent uniform numbers on $(0, 1)$ (@rem:sim-ideal). This section looks under that assumption. First we see what a uniform number of the computer is. Then we study three kinds of generators: the linear congruential generators, the generators that are linear over the field $\mathbb{F}_2$ of two elements, and the counter-based generators.

## The uniform double

A number of type double has 53 significant bits. So every number $k \, 2^{-53}$ with $k$ an integer and $0 \le k < 2^{53}$ is a double, with no rounding. Most libraries, Go among them, make a uniform number from a word in this way.

::: definition def:rvgn-float-uniform (Uniform double) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $B$ be uniform on $\{0, 1, \dots, 2^{64} - 1\}$. The **uniform double** made from $B$ is
$$ U = 2^{-53} \lfloor B / 2^{11} \rfloor . $$
It takes values in the grid $G = \{ k \, 2^{-53} : k = 0, 1, \dots, 2^{53} - 1 \}$.
:::

The next result says how close $U$ is to a uniform number on $[0, 1]$, and where it differs.

::: proposition prop:rvgn-float-uniform (The uniform double) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $U$ be the uniform double of @def:rvgn-float-uniform, and put $h = 2^{-53}$.

1. $U$ is uniform on $G$: $\mathbb{P}(U = kh) = h$ for each $k = 0, 1, \dots, 2^{53} - 1$.
2. Let $g : [0, 1] \to \mathbb{R}$ satisfy $\lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert$. Then
$$ \Big\lvert \mathbb{E} g(U) - \int_0^1 g(x) \, dx \Big\rvert \le \frac{L h}{2} = L \, 2^{-54} , $$
with equality for $g(x) = x$ and $L = 1$.
3. $U$ never takes the value $1$, and it never takes a value in the interval $(0, 2^{-53})$. It takes the value $0$ with the probability $2^{-53}$.
:::

::: proof
1. The integer $\lfloor B / 2^{11} \rfloor$ equals $k$ exactly when $B$ lies in $\{k \, 2^{11}, \dots, k \, 2^{11} + 2^{11} - 1\}$. These are $2^{11}$ of the $2^{64}$ equally likely words, so $\mathbb{P}(U = kh) = 2^{11} / 2^{64} = h$.
2. Cut $[0, 1)$ into the cells $I_k = [kh, (k + 1)h)$, one for each point of $G$. Each cell has the length $h$, so by part 1
$$ \mathbb{E} g(U) - \int_0^1 g(x) \, dx = \sum_{k=0}^{2^{53} - 1} \Big( h \, g(kh) - \int_{I_k} g(x) \, dx \Big) = \sum_{k} \int_{I_k} \big( g(kh) - g(x) \big) \, dx . $$
For $x \in I_k$ the term is at most $L (x - kh)$ in absolute value, and $\int_{I_k} L (x - kh) \, dx = L h^2 / 2$. There are $2^{53} = 1/h$ cells, so the sum is at most $L h / 2$ in absolute value. For $g(x) = x$, part 1 gives $\mathbb{E} U = h (0 + 1 + \dots + (2^{53} - 1)) = h \cdot \frac{(2^{53} - 1) 2^{53}}{2} = \frac12 - \frac{h}{2}$, while $\int_0^1 x \, dx = \frac12$. The difference is $h/2$.
3. The largest point of $G$ is $1 - h$, and the smallest positive point is $h$. The point $0$ has the probability $h$ by part 1.
:::

So for smooth functions the uniform double is as good as an exact uniform number: the error $L \, 2^{-54} \approx 5.6 \cdot 10^{-17} L$ is far below any Monte Carlo error. The trouble sits at the ends. The function $-\log u$ is not Lipschitz near $0$, and $-\log U$ is infinite with the probability $2^{-53}$. This is why @sec:rvgn-opening used $-\log(1 - U)$: it is finite, and at most $53 \log 2 = 36.7368$. An exact exponential number exceeds $36.7368$ with the probability $2^{-53}$, so the cut-off is harmless. Where a method needs a number in $(0, 1]$, the code uses $1 - U$.

The generator of @sec:rvgn-opening is SplitMix64 of Steele, Lea and Flood [@steele2014]. Its state is one word $s$. Each step adds the odd constant $\gamma = \mathtt{9e3779b97f4a7c15}$ modulo $2^{64}$ and returns a mixed copy of the new state.

```go file=examples/C13/rng/splitmix.go region=splitmix
// Uint64 returns the next 64-bit word.
func (g *SplitMix64) Uint64() uint64 {
    g.state += 0x9e3779b97f4a7c15
    return Mix64(g.state)
}

// Mix64 is the output bijection of SplitMix64.
func Mix64(z uint64) uint64 {
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
    z = (z ^ (z >> 27)) * 0x94d049bb133111eb
    return z ^ (z >> 31)
}

// Uniform returns 2^-53 floor(B / 2^11) for the next word B: one of the
// 2^53 numbers k 2^-53 with 0 <= k < 2^53, each with probability 2^-53.
func Uniform(s Source) float64 {
    return float64(s.Uint64()>>11) * 0x1p-53
}
```

Since $\gamma$ is odd, the states $s + j \gamma \bmod 2^{64}$ for $j = 1, \dots, 2^{64}$ run through all words once. Each line of Mix64 is a bijection of the words: the map $z \mapsto z \oplus (z \gg 30)$ is undone from the top bits down, and multiplication by an odd number is invertible modulo $2^{64}$. So in one period every word appears exactly once. The test file checks the code against a second program in exact integer arithmetic, and it fixes the first output $\mathtt{e220a8397b1dcdaf}$ for the seed $0$.

## Linear congruential generators

P1 met the oldest family, in @eq:sim-lcg. We now prove its main defect.

::: definition def:rvgn-lcg (Linear congruential generator) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $m \ge 2$, $a$ and $b$ be integers. The **linear congruential generator** with the modulus $m$, the multiplier $a$ and the increment $b$ maps a seed $x_0 \in \{0, \dots, m - 1\}$ to the sequence
$$ x_{k+1} = (a x_k + b) \bmod m , \qquad u_k = x_k / m . $$
It is **multiplicative** when $b = 0$.
:::

For $d \ge 1$, the points $(u_k, u_{k+1}, \dots, u_{k+d-1})$ lie in the cube $[0, 1)^d$. For a multiplicative generator they lie on few parallel hyperplanes. Marsaglia proved this in 1968 for the multiplicative generators with $0 < x_k < m$ for all $k$ [@marsaglia1968, Theorem 1]. Marsaglia proved part 2 below with the theorem of Minkowski on convex bodies. That theorem is not in this series, so we prove the case that we need. Fix $d \ge 1$ and the multiplier $a$. The proof uses the integer vectors $c = (c_1, \dots, c_d)$ with
$$ c_1 + c_2 a + c_3 a^2 + \dots + c_d a^{d-1} \equiv 0 \pmod m . $$ {#eq:rvgn-lattice-congruence}
They form a set $\Lambda \subseteq \mathbb{Z}^d$. It is the kernel of the homomorphism $c \mapsto c_1 + c_2 a + \dots + c_d a^{d-1} \bmod m$ from $\mathbb{Z}^d$ onto $\mathbb{Z}/m\mathbb{Z}$. The map is onto because the vector $(j, 0, \dots, 0)$ goes to $j \bmod m$. So $\Lambda$ is a subgroup, and $\mathbb{Z}^d$ is the union of exactly $m$ disjoint cosets $z + \Lambda$. We write $\lambda$ for Lebesgue measure on $\mathbb{R}^d$.

::: lemma lem:rvgn-blichfeldt (Two points that differ by a vector of the lattice) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $S \subseteq \mathbb{R}^d$ be measurable with $\lambda(S) > m$. Then there are $s \ne s'$ in $S$ with $s - s' \in \Lambda$.
:::

::: proof
Let $Q = [0, 1)^d$. For $z \in \mathbb{Z}^d$ put $S_z = (S \cap (z + Q)) - z$, a subset of $Q$. The cubes $z + Q$ are disjoint and cover $\mathbb{R}^d$, and $\lambda$ is invariant under translations (N6, @prop:omeas-dilation). So $\sum_z \lambda(S_z) = \lambda(S) > m$. Sort the $z$ into the $m$ cosets of $\Lambda$. For at least one coset $C$ we get $\sum_{z \in C} \lambda(S_z) > 1$. By monotone convergence, the function $\phi = \sum_{z \in C} \mathbf{1}_{S_z}$ has the integral $\int_Q \phi \, d\lambda = \sum_{z \in C} \lambda(S_z) > 1 = \lambda(Q)$. So $\phi(y) \ge 2$ for some $y \in Q$: there are $z \ne z'$ in $C$ with $y \in S_z \cap S_{z'}$. Then $s = y + z$ and $s' = y + z'$ lie in $S$, and $s - s' = z - z'$ is a nonzero vector of $\Lambda$, since $z$ and $z'$ lie in the same coset.
:::

::: lemma lem:rvgn-minkowski (A convex body holds a point of the lattice) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $K \subseteq \mathbb{R}^d$ be compact and convex, with $-x \in K$ for every $x \in K$, and with $\lambda(K) \ge 2^d m$. Then $K$ contains a nonzero vector of $\Lambda$.
:::

::: proof
First let $\lambda(K) > 2^d m$. The set $S = \frac12 K$ has $\lambda(S) = 2^{-d} \lambda(K) > m$ by @prop:omeas-dilation. By @lem:rvgn-blichfeldt there are $s \ne s'$ in $S$ with $s - s' \in \Lambda$. Write $s = \frac12 x$ and $s' = \frac12 y$ with $x, y \in K$. Then $-y \in K$, and $s - s' = \frac12 x + \frac12 (-y)$ lies in $K$ by convexity.

Now let $\lambda(K) = 2^d m$. For $0 < \varepsilon \le 1$ the set $(1 + \varepsilon) K$ is convex and symmetric, with a volume above $2^d m$. So it contains a nonzero $c_\varepsilon \in \Lambda$. All these vectors lie in the bounded set $2K$, which holds only finitely many integer vectors. So one vector $c$ equals $c_\varepsilon$ for a sequence $\varepsilon \to 0$. Then $c / (1 + \varepsilon) \in K$ along the sequence, and $K$ is closed, so $c \in K$.
:::

::: theorem thm:rvgn-lcg-lattice (Marsaglia: the points lie on few hyperplanes) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $x_{k+1} = a x_k \bmod m$ be a multiplicative linear congruential generator with $x_k \ne 0$ for all $k$, and let $d \ge 1$. Put $P_k = (u_k, u_{k+1}, \dots, u_{k+d-1})$, a point of the open cube $(0, 1)^d$.

1. Let $c \in \Lambda$, $c \ne 0$. Then every point $P_k$ lies on one of the hyperplanes $c_1 x_1 + \dots + c_d x_d = j$, $j \in \mathbb{Z}$, and at most $\lvert c_1 \rvert + \dots + \lvert c_d \rvert - 1$ of these hyperplanes meet the open cube.
2. There is such a $c$ with $\lvert c_1 \rvert + \dots + \lvert c_d \rvert \le (d! \, m)^{1/d}$. So all the points $P_k$ lie on fewer than $(d! \, m)^{1/d}$ parallel hyperplanes.
:::

Marsaglia's statement says "at most $\lvert c_1 \rvert + \dots + \lvert c_d \rvert$" in part 1. The bound with $-1$ comes from the open cube, and it gives the strict "fewer than" of part 2 at once.

::: proof
Plan: part 1 holds because $c \cdot P_k$ is an integer and the open cube bounds $c \cdot x$; part 2 applies @lem:rvgn-minkowski to a cross-polytope of volume $2^d m$.

1. By induction $x_{k+i} \equiv a^i x_k \pmod m$. So
$$ c_1 x_k + c_2 x_{k+1} + \dots + c_d x_{k+d-1} \equiv x_k (c_1 + c_2 a + \dots + c_d a^{d-1}) \equiv 0 \pmod m , $$
and $c \cdot P_k = (c_1 x_k + \dots + c_d x_{k+d-1}) / m$ is an integer $j$. Let $p$ be the sum of the positive $c_i$ and $q$ the sum of $\lvert c_i \rvert$ over the negative $c_i$, so that $p + q = \sum_i \lvert c_i \rvert$. For $x$ in the open cube, $-q < c \cdot x < p$: both inequalities are strict, because $c \ne 0$ and every $x_i$ lies strictly between $0$ and $1$. So $j$ is one of the $p + q - 1$ integers in the open interval $(-q, p)$.
2. Let $t > 0$ and $K_t = \{ x : \lvert x_1 \rvert + \dots + \lvert x_d \rvert \le t \}$. It is compact, convex and symmetric. Its part in the orthant $x_i \ge 0$ is the simplex $T_t = \{ x \ge 0 : x_1 + \dots + x_d \le t \}$. By the theorem of Tonelli (N6, @thm:fub-tonelli) and induction on $d$,
$$ \lambda(T_t) = \int_0^t \frac{(t - s)^{d-1}}{(d - 1)!} \, ds = \frac{t^d}{d!} . $$
The $2^d$ orthants meet only on the coordinate hyperplanes, which have measure zero, so $\lambda(K_t) = 2^d t^d / d!$. For $t = (d! \, m)^{1/d}$ this is $2^d m$, and @lem:rvgn-minkowski gives a nonzero $c \in \Lambda \cap K_t$. With part 1, the number of hyperplanes is at most $\sum_i \lvert c_i \rvert - 1 \le (d! \, m)^{1/d} - 1$.
:::

The theorem bounds the number of hyperplanes for every multiplier. For $m = 2^{31} - 1$ and $d = 3$ the bound is $(6 m)^{1/3} = 2344.37$. Our search finds the fewest planes for some multipliers of this modulus: $69621$ needs $2154$ planes, $48271$ needs $1975$, and $16807$ needs only $764$, with $c = (90, -44, 631)$. For an increment $b \ne 0$ we get $x_{k+i} \equiv a^i x_k + b (1 + a + \dots + a^{i-1}) \pmod m$. So $c \cdot P_k$ lies in $e/m + \mathbb{Z}$ for an integer $e$ that does not depend on $k$, and the points lie on at most $\sum_i \lvert c_i \rvert$ shifted hyperplanes.

::: example ex:rvgn-randu (RANDU lies on 15 planes)
RANDU (P1, @alg:randu) has $m = 2^{31}$ and $a = 65539 = 2^{16} + 3$. Then $a^2 = 2^{32} + 6 \cdot 2^{16} + 9 \equiv 6 a - 9 \pmod{2^{31}}$, so $c = (9, -6, 1)$ satisfies @eq:rvgn-lattice-congruence. P1 found from this the 15 planes of @eq:sim-randu-planes. @thm:rvgn-lcg-lattice gives the same count: $\sum_i \lvert c_i \rvert - 1 = 15$, namely
$$ 9 u_k - 6 u_{k+1} + u_{k+2} \in \{-5, -4, \dots, 9\} . $$
Our program checks the relation $9 x_k - 6 x_{k+1} + x_{k+2} \equiv 0 \pmod{2^{31}}$ over the whole period from the seed $1$. The period has $2^{29} = 536\,870\,912$ steps, and all 15 planes hold points. The planes $1$, $2$ and $3$ hold the largest share, $0.11111$ each, and the planes $-5$ and $9$ hold the smallest, $0.00926$ each. A search over all $c$ with $\lvert c_2 \rvert + \lvert c_3 \rvert \le 2345$ finds no vector with fewer than 15 planes. The neighbouring planes are $1 / \lvert c \rvert = 1/\sqrt{118} = 0.0921$ apart. For a good multiplier the fewest planes come close to the bound $2344.37$ of part 2, and RANDU is far from it.
:::

@fig:rvgn-randu shows the planes. The search is the function MinPlanes of examples/C13/rng/lcg.go.
::: figure fig:rvgn-randu {fig=c13-rvgn-randu-planes width=0.9}
Triples of consecutive outputs seen along the direction $c = (9, -6, 1)$. The horizontal coordinate is $c \cdot P_k$, and the vertical coordinate is the product of $P_k$ with a unit vector orthogonal to $c$. (a) RANDU from the seed $1$: all 3000 triples sit on the 15 lines $c \cdot P_k = -5, \dots, 9$. (b) SplitMix64 from the seed $2026$: the 3000 triples fill the band with no lines.
:::

## Generators linear over the two-element field

Many generators in wide use work with bits, shifts and exclusive or. They are linear maps over the field $\mathbb{F}_2 = \{0, 1\}$.

::: definition def:rvgn-f2-linear ($\mathbb{F}_2$-linear generator) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
An **$\mathbb{F}_2$-linear generator** has a state $x_k \in \mathbb{F}_2^s$, a transition matrix $A$ and an output matrix $B$ of size $w \times s$ over $\mathbb{F}_2$. It runs
$$ x_{k+1} = A x_k , \qquad y_k = B x_k , \qquad u_k = \sum_{j=1}^{w} y_{k,j} \, 2^{-j} . $$
:::

The Mersenne Twister MT19937 of Matsumoto and Nishimura is of this kind, with $s = 19937$ [@matsumoto1998]. The period of such a generator depends only on $A$. The state $0$ is fixed, so the period is at most $2^s - 1$.

::: theorem thm:rvgn-f2-period (Full period of an $\mathbb{F}_2$-linear generator) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $A$ be an invertible $s \times s$ matrix over $\mathbb{F}_2$. The sequence $x_{k+1} = A x_k$ has the period $2^s - 1$ for every seed $x_0 \ne 0$ if and only if the characteristic polynomial of $A$ is primitive over $\mathbb{F}_2$.
:::

This volume does not prove @thm:rvgn-f2-period. Matsumoto and Nishimura state it and use it in [@matsumoto1998, Section 3.1 and Appendix A]. For MT19937 they prove the period $2^{19937} - 1$ and the equidistribution of 32-bit outputs in 623 dimensions. Linearity also has a cost. By the theorem of Cayley and Hamilton for $A$, each bit of the output satisfies a linear recursion of order $s$ over $\mathbb{F}_2$. A sequence of independent fair bits satisfies no fixed recursion of this kind, so a test that looks for short linear recursions can tell the two apart once it sees enough bits.

## Counter-based generators

The generators so far run a recursion: to get the word number $k$ we must compute all the words before it. A second design computes each word from its number.

::: definition def:rvgn-counter-based (Counter-based generator) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
A **counter-based generator** has a key $\kappa$ and a function $f_\kappa$ of words. It returns the word $y_k = f_\kappa(k)$ for the counter $k = 0, 1, 2, \dots$
:::

Salmon, Moraes, Dror and Shaw proposed this design in 2011, with the functions Philox and Threefry built from a few rounds of a cipher. They report that their generators pass the battery BigCrush of the library TestU01 [@salmon2011]. SplitMix64 has the same form: its word number $k$ is $\mathrm{Mix64}(s_0 + k \gamma)$. Two features follow. A program can jump to any position at no cost. And a parallel program can give each thread its own key, so the threads need no shared state.

::: check chk:rvgn-uniform

1. Find $\mathbb{E} U^2 - \frac13$ for the uniform double $U$. Does it agree with part 2 of @prop:rvgn-float-uniform?
2. For the generator $x_{k+1} = 5 x_k \bmod 31$, show that $c = (-5, 1)$ satisfies @eq:rvgn-lattice-congruence. How many lines meet the open square?
3. Why is the state $0$ excluded in @thm:rvgn-f2-period?
:::
