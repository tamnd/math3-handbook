---
title: Collisions
---

The codes of Section 4.2 need a block of the field for each block of the message, and a code from a pseudorandom function handles one short block. Long messages need a tool that turns a text of any length into a short value first. A hash function does this, and it is public: everybody can compute it. Then a code, or a signature in Chapter 8, works on the short value. This is safe only if nobody can find two texts with the same value, since a tag for one would then be a tag for the other.

Such pairs always exist. A function from all texts to strings of 256 bits sends infinitely many texts to a finite set, so some two texts have the same value, by the pigeonhole principle (@exr:hmsg-lean). So security cannot mean that there is no such pair. It must mean that no efficient algorithm finds one.

For one fixed function this is hard to state. A pair with the same value exists, so the algorithm that prints this pair exists too, and it is fast, even if nobody knows which algorithm it is. The asymptotic definition therefore uses a family of functions with a key that is drawn at random and then given to the adversary. The key is public, unlike the key of a code: it only selects the function.

::: definition def:hmsg-collision-resistant (Collision resistance)
A hash function is a pair of efficient algorithms $(\mathrm{Gen}, H)$ and a polynomial $\ell$. On input $1^\lambda$, $\mathrm{Gen}$ outputs a key $s$. Then $H$ takes $s$ and a string $x \in \{0,1\}^*$ and outputs $H^s(x) \in \{0,1\}^{\ell(\lambda)}$. In the collision game the challenger draws $s \leftarrow \mathrm{Gen}(1^\lambda)$ and gives $s$ to the adversary $\mathcal{A}$, which outputs two strings $x$ and $x'$. It wins if $x \ne x'$ and $H^s(x) = H^s(x')$; such a pair is a collision. The hash function has **collision resistance** if every efficient adversary wins with negligible probability. We then also call it a collision-resistant hash function.
:::

The functions in use, such as SHA-256, have no key and a fixed output of 256 bits. For them the claim is concrete: nobody has published a collision, and the best known method needs about $2^{128}$ evaluations, the cost of the generic attack below. Katz and Lindell treat the keyed definition and its relation to real functions in detail [@katzlindell2020, Chapter 6].

Two weaker properties are also in use. In the second preimage game the adversary gets $s$ and a uniform $x$ of $n$ bits, and must find $x' \ne x$ with $H^s(x') = H^s(x)$. In the preimage game it gets $s$ and $y = H^s(x)$ for a uniform $x$ of $n$ bits, and must find any $x'$ with $H^s(x') = y$. A second preimage is a collision, so collision resistance gives second preimage resistance at once.

Collision resistance also gives preimage resistance when the function shrinks its input enough, say $n \ge \ell + \lambda$. Run a preimage finder on $y = H^s(x)$. Its answer $x'$ depends on $y$ only, and given $y$, the input $x$ is uniform on the set $H^{-1}(y)$ of the $n$-bit inputs with value $y$. So $x' = x$ with probability at most
$$ \sum_{y} \Pr[H^s(x) = y] \cdot \frac{1}{\lvert H^{-1}(y) \rvert} = \sum_{y} \frac{\lvert H^{-1}(y) \rvert}{2^n} \cdot \frac{1}{\lvert H^{-1}(y) \rvert} \le \frac{2^{\ell}}{2^{n}} \le 2^{-\lambda} , $$
where the sum is over the values $y$ that occur. Each success of the finder with $x' \ne x$ gives the collision $(x, x')$. Neither property means that the value hides its input. @exr:hmsg-half-input gives a collision-resistant function whose value shows half of the input.

Each of the three properties falls to a generic attack, which works for every function and uses it as a black box. For a preimage of an $\ell$-bit value, try inputs until one hits $y$; each try succeeds with probability about $2^{-\ell}$, so this takes about $2^{\ell}$ tries. A collision is much cheaper.

## The birthday attack

Hash distinct inputs $x_1, x_2, \ldots$ and keep the pairs $(H^s(x_i), x_i)$ in a table sorted by value, until a value comes a second time. This search is the **birthday attack**. If the function behaves like a random one, its values on distinct inputs are independent and uniform, and the birthday problem of D1 gives the number of tries.

::: proposition prop:hmsg-birthday-attack (The birthday attack)
Let $y_1, y_2, \ldots$ be independent and uniform on a set of $N$ elements, and let $T$ be the least $n$ such that $y_n$ is equal to an earlier $y_i$. Then for every $n \ge 0$
$$ \Pr[T \le n] \ge 1 - e^{-n(n-1)/(2N)} \quad \text{and} \quad \Pr[T \le n] \le \frac{n(n-1)}{2N} , $$ {#eq:hmsg-birthday}
and the mean number of tries is $\mathrm{E}[T] \le \sqrt{\pi N / 2} + 2$.
:::

::: proof
The event $T > n$ says that $y_1, \ldots, y_n$ are all different. By @prop:birthday it has probability $q_n \le e^{-n(n-1)/(2N)}$, which gives the first bound. The event $T \le n$ says that some pair among $y_1, \ldots, y_n$ is equal. Its probability is at most the expected number of equal pairs, which is $\binom{n}{2} / N$ by the same proposition. This gives the second bound.

For the mean, use $\mathrm{E}[T] = \sum_{n \ge 0} \Pr[T > n]$, which holds for every random variable with values in the positive integers. Here $q_0 = q_1 = 1$, and $n(n-1) \ge (n-1)^2$ gives $q_n \le e^{-(n-1)^2/(2N)}$ for $n \ge 1$. With $j = n - 1$,
$$ \mathrm{E}[T] \le 1 + \sum_{j \ge 0} e^{-j^2/(2N)} \le 1 + 1 + \int_0^\infty e^{-u^2/(2N)}\, du = 2 + \sqrt{\pi N / 2} , $$
because the terms for $j \ge 1$ are at most the integral of the decreasing function $e^{-u^2/(2N)}$ over $[j - 1, j]$.
:::

A finer computation gives $\mathrm{E}[T] = \sqrt{\pi N / 2} + 2/3 + O(N^{-1/2})$ [@flajolet2009, Example II.10]. So the attack needs about $\sqrt{\pi/2}\,\sqrt{N} \approx 1.2533 \sqrt{N}$ tries on average, and by the first bound of @eq:hmsg-birthday it succeeds with probability at least $1/2$ after $\sqrt{2 \ln 2}\,\sqrt{N} + 1 \approx 1.1774 \sqrt{N} + 1$ tries. The second bound says that fewer tries do not help much: $2^{\ell/2 - 10}$ tries find a collision of an $\ell$-bit random function with probability below $2^{-21}$.

For 32 bits, $N = 2^{32}$ and $\sqrt{\pi N / 2} = 82137.2$. The exact mean $\sum_n q_n$ is $82137.86$, and the probability of a collision passes $1/2$ at $77164$ tries. @fig:hmsg-birthday shows the whole curve. For SHA-256 the attack needs about $1.25 \cdot 2^{128}$ evaluations, which nobody can carry out.

::: figure fig:hmsg-birthday {fig=c9-hmsg-birthday width=0.9}
The probability of a collision among $n$ uniform values of 32 bits. It passes $1/2$ at $n = 77164$, and the mean number of tries is $82138$. The dashed curve is the upper bound $n(n-1)/(2N)$ of @eq:hmsg-birthday.
:::

The proposition assumes uniform values. A real function may hit some values more often than others, but this only makes collisions come sooner. Let $p_y$ be the probability of the value $y$. For one pair of tries, the probability of equal values is $\sum_y p_y^2$. By the inequality of Cauchy and Schwarz this is at least $1/N$, with equality exactly for uniform values.

::: pitfall pit:hmsg-half-bits (Half of the bits)
A hash value of $\ell$ bits resists collisions only up to about $2^{\ell/2}$ steps, not $2^{\ell}$. A function of 128 bits, such as MD5, gives at most 64 bits of security against collisions, even with no weakness of its own. And $2^{64}$ evaluations are within reach today: the collision of SHA-1 in Section 4.5 took about $2^{63}$ [@stevens2017]. This is why the functions for new systems have outputs of 256 bits or more. @exr:hmsg-birthday-160 computes the numbers for 160 bits.
:::

## Collisions with little memory

The table of the birthday attack holds about $\sqrt{N}$ entries. For a hash of 160 bits, $N = 2^{160}$, the attack makes about $2^{80}$ evaluations and stores about $2^{80}$ entries. Many machines can share the evaluations, but nobody has so much memory. The rho method of Pollard, which T1 uses to factor numbers (@alg:prt-pollard-rho), finds a collision with two stored values.

Restrict the hash function to inputs of $\ell$ bits, so that it becomes a map $f$ of a finite set to itself, and follow the sequence $x_{i+1} = f(x_i)$ from a start $x_0$. Since the set is finite, some value repeats. Let $x_t$ be the first value that recurs, with $x_{t+c} = x_t$ for the least $c \ge 1$. Then $x_0, \ldots, x_{t-1}$ is a tail and $x_t, \ldots, x_{t+c-1}$ is a cycle, and the picture of the sequence looks like the Greek letter $\rho$ (@fig:hmsg-rho). If $t \ge 1$, the point $x_t$ has two different predecessors: $x_{t-1}$ on the tail and $x_{t+c-1}$ on the cycle. They form a collision, since $f(x_{t-1}) = x_t = x_{t+c} = f(x_{t+c-1})$.

::: figure fig:hmsg-rho {fig=c9-hmsg-rho width=0.95}
The sequence $x_{i+1} = f(x_i)$ for the map $f$ that sends $x$ to the first 12 bits of SHA-256 of the three hexadecimal digits of $x$, from $x_0 = \mathtt{000}$. The tail has 34 points and the cycle has 7. The last point of the tail, $x_{33} = \mathtt{b56}$, and the last point of the cycle, $x_{40} = \mathtt{5b1}$, both go to $x_{34} = \mathtt{497}$.
:::

Floyd's idea finds an index $i$ with $x_i = x_{2i}$ and stores two values only (@prop:prt-rho-birthday). Since $x_i = x_{2i}$, the point $x_i$ is on the cycle and $c$ divides $i$, so $i \ge t$ and $x_a = x_{a+i}$ for every $a \ge t$. For $a < t$ the two points differ, because $x_a$ is on the tail and $x_{a+i}$ is on the cycle. A second walk uses this to reach the point where the tail meets the cycle.

::: algorithm alg:hmsg-rho-collision (The rho method for a collision)
1. given a map $f$ of a finite set to itself and a start $x_0$, let $x = f(x_0)$ and $y = f(f(x_0))$
2. while $x \ne y$: replace $x$ with $f(x)$ and $y$ with $f(f(y))$
3. let $x = x_0$
4. while $f(x) \ne f(y)$: replace $x$ with $f(x)$ and $y$ with $f(y)$
5. return the collision $(x, y)$ if $x \ne y$, else "failure", and then try another start
:::

At the end of step 2, $x = x_i$ and $y = x_{2i}$ for an index $i$ as above. In step 4, $x = x_j$ and $y = x_{j+i}$, so the loop stops at the first $j$ with $x_{j+1} = x_{j+1+i}$, that is, $j + 1 = t$ when $t \ge 1$. Then $x = x_{t-1}$ is on the tail and $y = x_{t-1+i}$ is on the cycle, they differ, and both go to $x_t$. If $t = 0$, the start is on the cycle, the loop stops at once with $x = y = x_0$, and the method fails. Step 2 makes $i \le t + c$ rounds with three evaluations of $f$, and step 4 makes $t$ rounds with two. For a random map, $t + c$ is the number of distinct values before the first repeat, $T - 1$ in the language of @prop:hmsg-birthday-attack, so the method makes about $5 \cdot 1.25 \sqrt{N}$ evaluations at most on average. It needs a few times the time of the birthday attack and almost no memory.

```go file=examples/C9/hashing/rho.go region=rho-collision
// RhoCollision looks for a collision of a map f of a finite set to itself by
// the rho method from the start x0, and it stores two values only. It returns
// two different inputs with the same value, or false when x0 lies on a cycle.
func RhoCollision(f func(uint64) uint64, x0 uint64) (uint64, uint64, bool) {
    x, y := f(x0), f(f(x0))
    for x != y { // x = x_i and y = x_2i
        x, y = f(x), f(f(y))
    }
    x = x0 // from now on x = x_j and y = x_(j+i)
    for {
        fx, fy := f(x), f(y)
        if fx == fy {
            return x, y, x != y
        }
        x, y = fx, fy
    }
}
```

::: example ex:hmsg-rho-sha256 (A collision of 32 bits of SHA-256)
Let $f(x)$ be the first 32 bits of SHA-256 of the eight lower case hexadecimal digits of $x$, a map of the 32-bit words to themselves. From $x_0 = \mathtt{00000000}$ the sequence has a tail of $t = 8368$ points and a cycle of $c = 18781$ points. Floyd's walk in step 2 meets at $i = 18781$, the least multiple of $c$ that is at least $t$. Step 4 then runs $8368$ rounds and returns
$$ x = \mathtt{6b7690d5}, \qquad y = \mathtt{7dab59cd} . $$
Indeed SHA-256 of the text `6b7690d5` begins with `933d034c1dfcc935`, and SHA-256 of `7dab59cd` begins with `933d034cd55c9047`: the first 32 bits agree. The search made $3 \cdot 18781 + 2 \cdot 8368 = 73079$ evaluations of SHA-256 and stored two words. This start was lucky, since the mean of $t + c$ is about $82137$. The birthday attack on the same function stores about $82000$ words.
:::

The same method would find a collision of the full SHA-256 after about $2^{131}$ evaluations, so the memory is not what protects it; the time is. Real searches for collisions of short hashes run variants of the rho method on many processors at once. The multicollisions of @exr:hmsg-multicollision repeat the birthday attack, and @exr:hmsg-compute asks for the first collision of 32 bits with a table.

::: check chk:hmsg-collisions
1. About how many evaluations does the birthday attack need on average for a hash of 64 bits, and about how many does a preimage need?
2. Why does @alg:hmsg-rho-collision fail when the start $x_0$ lies on the cycle?
3. Show that a hash function with output length $\ell(\lambda) = \lceil 2 \log_2 \lambda \rceil$ is never collision-resistant.
:::
