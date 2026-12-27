---
title: Three problems
---

A listener to the exchange of @sec:dlgc-opening sees $g$, $g^a$ and $g^b$, and wants the shared value $g^{ab}$. There are three ways to state what she must not be able to do. She must not find $a$. She must not find $g^{ab}$. And, the strongest demand, she must not even tell $g^{ab}$ apart from a random element. This section states the three problems, puts them in order, and shows a group where the third one is easy.

To speak of efficient adversaries we need a family of groups. A group generator is an efficient algorithm $\mathrm{Gen}$ that on input $1^\lambda$ returns a description of a cyclic group $\mathbb{G}$, its order $q$ and a generator $g$. Here $q$ is a prime of $\lambda$ bits, and products, inverses and tests of equality in $\mathbb{G}$ take time polynomial in $\lambda$. The squares modulo a safe prime $p = 2q + 1$ are such a family, if safe primes of each size exist and can be found fast. Nobody has proved that there are infinitely many safe primes, although in practice a search finds them quickly. The groups of points of T4 are also such a family when the number of points is prime. Since $q$ is prime, every element other than $1$ generates $\mathbb{G}$ (@cor:cos-prime-order), and the map $a \mapsto g^a$ is a bijection from $\mathbb{Z}/q\mathbb{Z}$ onto $\mathbb{G}$. So a uniform exponent gives a uniform element.

The first problem is the [[discrete-logarithm|discrete logarithm problem]] of T1 and T4 (@def:ord-index, @def:eccr-dlp). In it an algorithm $\mathcal{A}$ gets $(\mathbb{G}, q, g, h)$, where $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}(1^\lambda)$ and $h \leftarrow \mathbb{G}$, and it must find $a \in \mathbb{Z}/q\mathbb{Z}$ with $g^a = h$. This is a game where $\mathcal{A}$ must find a string, so by @def:secd-advantage its advantage $\mathrm{Adv}_{\mathrm{DL}}(\mathcal{A})$ is the probability that its answer is right, over the choices of $\mathrm{Gen}$, of $h$ and of $\mathcal{A}$. The discrete logarithm assumption for $\mathrm{Gen}$ says that each efficient $\mathcal{A}$ has a negligible advantage. Since $a \mapsto g^a$ is a bijection, we can also draw a uniform $a$ and give $h = g^a$.

::: definition def:dlgc-cdh (Computational Diffie-Hellman problem)
Let $\mathrm{Gen}$ be a group generator. In the **computational Diffie-Hellman problem** an algorithm $\mathcal{A}$ gets $(\mathbb{G}, q, g, g^a, g^b)$, where $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}(1^\lambda)$ and $a, b \leftarrow \mathbb{Z}/q\mathbb{Z}$ are independent, and it must find $g^{ab}$. The advantage of $\mathcal{A}$ is the probability that its answer is right, over the choices of $\mathrm{Gen}$, of $a$ and $b$ and of $\mathcal{A}$:
$$ \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{A}) = \Pr[\mathcal{A}(\mathbb{G}, q, g, g^a, g^b) = g^{ab}] . $$ {#eq:dlgc-cdh}
The computational Diffie-Hellman assumption for $\mathrm{Gen}$ says that each efficient $\mathcal{A}$ has a negligible advantage (@def:secd-negligible).
:::

::: definition def:dlgc-ddh (Decisional Diffie-Hellman problem)
Let $\mathrm{Gen}$ be a group generator. A triple $(X, Y, Z) \in \mathbb{G}^3$ is a Diffie-Hellman triple if $X = g^a$, $Y = g^b$ and $Z = g^{ab}$ for some $a$ and $b$. In the **decisional Diffie-Hellman problem** a distinguisher $\mathcal{D}$ gets $(\mathbb{G}, q, g)$ from $\mathrm{Gen}(1^\lambda)$ and a triple, and it returns a bit. Let $a$, $b$ and $c$ be independent and uniform in $\mathbb{Z}/q\mathbb{Z}$. The advantage of $\mathcal{D}$ is
$$ \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}(g^a, g^b, g^{ab}) = 1] - \Pr[\mathcal{D}(g^a, g^b, g^c) = 1] \bigr\rvert , $$ {#eq:dlgc-ddh}
where we leave out the arguments $\mathbb{G}$, $q$ and $g$, and the probabilities are over the choices of $\mathrm{Gen}$, of $a$, $b$ and $c$ and of $\mathcal{D}$. The decisional Diffie-Hellman assumption for $\mathrm{Gen}$ says that each efficient distinguisher has a negligible advantage.
:::

The decisional problem is a game with two worlds, as in @def:secd-distinguisher: the real world gives a uniform Diffie-Hellman triple, and the random world gives a uniform triple. The advantage is the difference of the two probabilities, with no factor $\frac12$ (@prop:secd-two-forms). Under the decisional assumption the shared key $g^{ab}$ looks like a uniform element to everyone who sees only $g^a$ and $g^b$. That is the property that encryption needs in @sec:dlgc-elgamal.

::: proposition prop:dlgc-order (Each problem is at least as easy as the one before)
Let $\mathrm{Gen}$ be a group generator, and let $n$ be the number of bits of $q$.

1. From an adversary $\mathcal{A}$ for the discrete logarithm problem with time $t$ we get an adversary for the computational problem with time $t + O(n)$ group operations and at least the same advantage.
2. From an adversary $\mathcal{A}$ for the computational problem with time $t$ and advantage $\varepsilon$ we get a distinguisher for the decisional problem with time $t$ plus one test of equality and advantage at least $\varepsilon - 1/q$.

So the decisional assumption implies the computational one, and the computational assumption implies that the discrete logarithm problem is hard.
:::

The two reductions are short, and @fig:dlgc-problems shows them. For the first, run $\mathcal{A}$ on $g^a$ to get $a$, and return $(g^b)^a$. For the second, run $\mathcal{A}$ on $(X, Y)$ to get $Z'$, and say 1 when $Z' = Z$. In the real world this happens with probability $\varepsilon$, and in the random world $Z = g^c$ is uniform and independent of $Z'$. The details, with the cost of the power by repeated squaring, are @exr:dlgc-order.

::: figure fig:dlgc-problems {fig=c9-dlgc-problems width=1.0}
The three problems. Each box gives the input and the question. An arrow says that a solver of the problem on its left gives a solver of the problem on its right. A logarithm $a$ gives $g^{ab} = Y^a$, and a computed $Z'$ is compared with the third element $Z$. The decisional problem is easy in the full group modulo $p$, by @prop:dlgc-ddh-fails.
:::

No reduction in the other direction is part of this chapter. The next proposition shows that the gap between the last two problems can be real: there is a group where the decisional problem is easy, while nobody knows an efficient algorithm for the computational problem. Chapter 7 gives a second example, on curves with a pairing.

Let $p$ be an odd prime and $r$ a primitive root modulo $p$ (@def:ord-primitive-root). Then $(\mathbb{Z}/p\mathbb{Z})^\times$ is cyclic of order $p - 1$ with generator $r$, but its order is even. The Legendre symbol (@def:qres-legendre) of an element tells the parity of its logarithm.

::: proposition prop:dlgc-ddh-fails (The decisional problem in the full group)
Let $p$ be an odd prime and let $r$ be a primitive root modulo $p$. For each $e \in \mathbb{Z}$,
$$ \Bigl( \frac{r^e}{p} \Bigr) = (-1)^e . $$ {#eq:dlgc-legendre-parity}
Let $\mathcal{D}$ be the distinguisher that gets $(X, Y, Z)$ and returns 1 if $\bigl(\frac{Z}{p}\bigr) = -1$ exactly when $\bigl(\frac{X}{p}\bigr) = \bigl(\frac{Y}{p}\bigr) = -1$, and 0 otherwise. In the group $(\mathbb{Z}/p\mathbb{Z})^\times$ with generator $r$, the distinguisher $\mathcal{D}$ uses $O(\log p)$ multiplications modulo $p$ and has advantage $\frac12$.
:::

::: proof
Let $s = r^{(p-1)/2}$. Then $s^2 = r^{p-1} = 1$, so $s = \pm 1$, and $s \ne 1$ since $r$ has order $p - 1$. So $s = -1$. Euler's criterion (@thm:qres-euler-criterion) gives
$$ \Bigl( \frac{r^e}{p} \Bigr) \equiv (r^e)^{(p-1)/2} = s^e = (-1)^e \pmod p , $$
and both ends are $\pm 1$, while $1 \not\equiv -1$ modulo an odd prime. This proves @eq:dlgc-legendre-parity.

In the real world $X = r^a$, $Y = r^b$ and $Z = r^{ab}$. By @eq:dlgc-legendre-parity the symbol of $Z$ is $(-1)^{ab}$. It is $-1$ exactly when $ab$ is odd, that is, when $a$ and $b$ are both odd, that is, when the symbols of $X$ and $Y$ are both $-1$. So $\mathcal{D}$ returns 1 with probability 1.

In the random world $Z = r^c$ with $c$ uniform in $\{0, 1, \ldots, p - 2\}$ and independent of $a$ and $b$. Since $p - 1$ is even, this set holds as many even numbers as odd ones, so the parity of $c$ is uniform and independent of $a$ and $b$. Whatever the symbols of $X$ and $Y$ are, the symbol of $Z$ takes the value that $\mathcal{D}$ wants with probability $\frac12$. So $\mathcal{D}$ returns 1 with probability $\frac12$, and its advantage is $1 - \frac12 = \frac12$.

Each symbol is one power with exponent $(p-1)/2$, which repeated squaring computes with $O(\log p)$ multiplications. There are three of them.
:::

::: example ex:dlgc-legendre (The Legendre test modulo 2039)
Take $p = 2039$. The order of $7$ modulo $2039$ is $2038$, so $7$ is a primitive root, and it is the least one. With $a = 123$ and $b = 456$ we get $X = 7^{123} \bmod 2039 = 176$ and $Y = 7^{456} \bmod 2039 = 809$. Euler's criterion gives the symbols $-1$ and $+1$, as @eq:dlgc-legendre-parity predicts for an odd and an even exponent. The real third element is $7^{ab} \bmod 2039 = 1420$, with symbol $+1$, and $\mathcal{D}$ returns 1. A random third element $7^{1000} \bmod 2039 = 318$ also has symbol $+1$ and also passes. But $7^{1001} \bmod 2039 = 187$ has symbol $-1$, and $\mathcal{D}$ says at once that $(176, 809, 187)$ is not a Diffie-Hellman triple. @fig:dlgc-legendre shows all four cases of parity.
:::

::: figure fig:dlgc-legendre {fig=c9-dlgc-legendre width=0.85}
The Legendre symbols of $g^a$, $g^b$ and $g^{ab}$ modulo $p = 2039$ for the primitive root $g = 7$, for the four pairs of parities of $a$ and $b$. The third symbol is $-1$ only when the first two are. The last column is the symbol of a uniform element, which is $+1$ or $-1$ with probability $\frac12$ each. The marked row is the example $a = 123$, $b = 456$.
:::

The test works because $p - 1$ has the small factor 2. The same idea works for every small prime factor $\ell$ of the order $n$ of a cyclic group. The map $x \mapsto x^{n/\ell}$ sends $g^a$ to $(g^{n/\ell})^a$, a power of an element of order $\ell$, and a search over $\ell$ values gives $a \bmod \ell$. @prop:eccr-pohlig-hellman of T4 uses this to find the whole logarithm when all prime factors of $n$ are small. In a group of prime order $q$ the only prime factor is $q$ itself, and the map $x \mapsto x^{q/q} = x$ tells nothing new. This is why the chapter works in groups of prime order. The running group is the group of squares modulo $2039$. All its elements have symbol $+1$, so the test of @prop:dlgc-ddh-fails sees nothing there.

Is the decisional problem hard in groups of prime order? Nobody has proved this for any group generator, since a proof would show that $\mathrm{P} \ne \mathrm{NP}$. As of 2026 no efficient algorithm is known for it in the squares modulo a large safe prime, or in a group of points of prime order on the curves that Chapter 7 recommends. This is an assumption, and the rest of the chapter states every result as a reduction to it.

::: check chk:dlgc-assumptions
Is $(572, 1777, 348)$ a Diffie-Hellman triple in the running group? What does the distinguisher of @prop:dlgc-ddh-fails return on it, and on every other triple of this group?
:::
