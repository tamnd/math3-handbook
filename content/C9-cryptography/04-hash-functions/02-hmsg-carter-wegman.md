---
title: Codes from polynomials
---

A code that may be used for one message only can be perfectly secure, as the one-time pad is for secrecy. Wegman and Carter built such codes in 1981 from the universal families of their paper of 1979, and their idea is in two codes in wide use today, Poly1305 and the GHASH of GCM. The idea is to read the message as a polynomial and to evaluate it at a secret point.

Let $F$ be a [[finite-field|finite field]]. A message is a list $m = (m_1, \ldots, m_s)$ of blocks in $F$. We add one block that holds the length $s$, read as an element of $F$, and we need $s < \lvert F \rvert$ so that different lengths give different elements. We call
$$ P_m(x) = m_1 x^{s+1} + m_2 x^{s} + \cdots + m_s x^2 + s\,x $$ {#eq:hmsg-message-polynomial}
the message polynomial of $m$. It has degree at most $s + 1$, the number of blocks with the length block, and its constant term is zero. Horner's rule computes $P_m(k)$ with $s + 1$ multiplications: start with $a = m_1$, replace $a$ by $a k + m_{i}$ for $i = 2, \ldots, s$, then by $a k + s$, and multiply by $k$ at the end.

Two different messages give different polynomials. If their lengths differ, the coefficients of $x$ differ. If their lengths are equal, some block differs, and so does the coefficient of the same power. So $P_m - P_{m'}$ is a nonzero polynomial with constant term zero, and for each $\delta \in F$ the polynomial $P_m - P_{m'} - \delta$ is nonzero too: for $\delta \ne 0$ its constant term is $-\delta$, and for $\delta = 0$ it is $P_m - P_{m'}$.

::: definition def:hmsg-polynomial-code (Polynomial authentication code)
Let $F$ be a finite field and $l \ge 2$ an integer. The **polynomial authentication code** on messages of at most $l - 1$ blocks has as key a pair $(k, r) \in F \times F$ drawn uniformly. The tag of $m$ is
$$ \mathrm{Mac}((k, r), m) = P_m(k) + r , $$ {#eq:hmsg-polynomial-code}
and $\mathrm{Vrfy}$ computes the tag again and compares. The element $r$ is the pad and $k$ is the point.
:::

So $l$ bounds the number of blocks with the length block, and the degree of $P_m$. The adversary of the next theorem sees one message with its tag, which it may choose, and then sends one pair $(m^*, t^*)$. It wins if $(m^*, t^*) \ne (m, t)$ and $t^*$ is the tag of $m^*$. Its time is not bounded.

::: theorem thm:hmsg-carter-wegman (Carter and Wegman)
For the polynomial authentication code over $F$ on messages of at most $l - 1$ blocks, every adversary that sees one tag wins with probability at most $l / \lvert F \rvert$.
:::

::: proof
If $m^* = m$, the code is deterministic and the only valid tag is $t$, so $t^* \ne t$ loses. Let $m^* \ne m$. The tag $t = P_m(k) + r$ is uniform on $F$ and independent of $k$, because $r$ is uniform and independent of $k$. So $k$ is still uniform on $F$ when the adversary has seen $t$, and $m^*$ and $t^*$ are functions of $t$ and of the random choices of the adversary only. The adversary wins exactly when $P_{m^*}(k) + r = t^*$. Subtract $P_m(k) + r = t$:
$$ P_{m^*}(k) - P_m(k) - (t^* - t) = 0 . $$
The left side is a nonzero polynomial in $k$ of degree at most $l$, as we saw above. By @prop:idom-roots it has at most $l$ roots in $F$. For each fixed $t$ and each fixed choice of the adversary, the uniform point $k$ hits one of them with probability at most $l / \lvert F \rvert$. The average over $t$ and these choices keeps the bound.
:::

The bound does not depend on the time of the adversary. For $\lvert F \rvert = 2^{128}$ and messages of up to 1023 blocks, so that $l = 1024$ with the length block, a forgery succeeds with probability at most $2^{10} / 2^{128} = 2^{-118}$. A gigabyte of 16-byte blocks has $l \approx 2^{26}$, and the bound is still $2^{-102}$.

The proof also says what the code is as a family of functions. Fix the pad. For two different messages the values $P_m(k)$ and $P_{m'}(k)$ agree for at most $l$ points $k$, so a uniform $k$ makes them equal with probability at most $l / \lvert F \rvert$. Carter and Wegman called a family of functions universal when this probability is at most one over the number of values, here $1 / \lvert F \rvert$ [@carter1979]. With a larger bound $\varepsilon$ the family is $\varepsilon$-almost universal, and here $\varepsilon = l / \lvert F \rvert$. D12 uses universal families for hash tables, where nobody attacks the function. Here the pad hides the value, and the adversary sees nothing of $k$.

::: example ex:hmsg-poly-code (A polynomial code over a field of 1019 elements)
Take $F = \mathbb{F}_{1019}$, the point $k = 345$, the pad $r = 712$ and the message $m = (3, 141)$. Its length block is 2, so $P_m(x) = 3x^3 + 141x^2 + 2x$ and $l = 3$ is enough. Horner's rule gives $a = 3$, then $3 \cdot 345 + 141 = 1176 \equiv 157$, then $157 \cdot 345 + 2 = 54167 \equiv 160$, and at the end $160 \cdot 345 = 55200 \equiv 174$. The tag is $174 + 712 = 886$. In the same way $m' = (500, 27)$ gets the tag $993$.

The adversary who sees only $(m, 886)$ knows nothing about $k$. It has to guess $P_{m^*}(k)$ for its new message, and @thm:hmsg-carter-wegman bounds its chance by $3/1019$.
:::

The key $(k, r)$ serves one message. For many messages the pad must change and the point may stay. The code of Wegman and Carter [@wegman1981] takes the pad from a pseudorandom function $F_{k'}$ and a nonce $n$ that never repeats: the tag of $m$ is $(n, P_m(k) + F_{k'}(n))$. If the pads were truly random, each tag would be one use of the code of @def:hmsg-polynomial-code with the same point, and the proof above would bound each attempt at a forgery by about $l / \lvert F \rvert$. With a pseudorandom function the advantage against $F$ adds to this bound [@bonehshoup2023, Chapter 7]. Poly1305 works in the field of the prime $2^{130} - 5$, with blocks of 16 bytes and a pad from a cipher [@rfc8439]. GHASH works in the field with $2^{128}$ elements [@dworkin2007]. Section 4.8 returns to both.

Everything rests on one condition: no nonce may repeat. If two different messages get tags with the same pad, the difference of the tags removes the pad.

::: proposition prop:hmsg-nonce-reuse (A repeated nonce gives the point)
Let $m \ne m'$ be messages of at most $l - 1$ blocks with the tags $t = P_m(k) + r$ and $t' = P_{m'}(k) + r$ under the same key $(k, r)$. Then $k$ is a root of the nonzero polynomial
$$ D(x) = P_m(x) - P_{m'}(x) - (t - t') $$ {#eq:hmsg-nonce-difference}
of degree at most $l$. An adversary that knows $m$, $m'$, $t$ and $t'$ can forge a tag for any new message with probability at least $1/l$.
:::

The proof is @exr:hmsg-nonce-reuse. The roots of $D$ can be found in time polynomial in $l$ and $\log \lvert F \rvert$ by the algorithms for factoring polynomials over finite fields. In a small field the adversary tries all points.

::: example ex:hmsg-nonce-reuse (The point after a repeated nonce)
In @ex:hmsg-poly-code the two tags used the same pad. The adversary forms $D(x) = P_m(x) - P_{m'}(x) - (886 - 993)$. Modulo 1019 this is
$$ D(x) = 522 x^3 + 114 x^2 + 107 , $$
since $3 - 500 \equiv 522$, $141 - 27 = 114$ and $993 - 886 = 107$. The linear terms cancel because both messages have two blocks. Trying all 1019 points gives the three roots $345$, $490$ and $664$, as many as the degree allows, and @fig:hmsg-polynomials shows them. Each root gives a pad, $r = t - P_m(x)$, namely $712$, $1016$ and $433$. The adversary picks one of the three pairs and tags any message with it; it is right with probability $1/3$. A third message with the same pad leaves one candidate in general.
:::

::: figure fig:hmsg-polynomials {fig=c9-hmsg-polynomials width=0.95}
Two message polynomials over the field with 1019 elements: $P_m(x)$ for $m = (3, 141)$ as small blue dots, and $P_{m'}(x) + \delta$ for $m' = (500, 27)$ and $\delta = 912$ as larger orange dots, for all 1019 points $x$. Both have degree 3. They agree at the three ringed points $x = 345, 490, 664$, and at no other point.
:::

The attack does not need a weak field. It works the same in the field with $2^{128}$ elements, where two messages of one block give the equation $c x^2 = \delta$ with $c \ne 0$. Squaring is a bijection of this field, so the equation has one solution, and the adversary has the point. This is why the standards for GCM and ChaCha20-Poly1305 forbid a second use of a nonce under one key [@dworkin2007; @rfc8439].

::: pitfall pit:hmsg-one-time (A code for one message)
@thm:hmsg-carter-wegman speaks of one tag. Two tags with the same pad reveal the point, by @prop:hmsg-nonce-reuse, even when both messages are honest and the adversary chose neither of them.
:::

::: check chk:hmsg-carter-wegman
1. Compute the tag of $m = (1, 1)$ in @ex:hmsg-poly-code, with $k = 345$ and $r = 712$.
2. Why does the polynomial code need the length block? Drop it, and give two messages of different lengths with the same polynomial, so the same tag.
3. A field has $2^{64}$ elements and messages have at most $2^{20}$ blocks. Bound the chance of one forgery.
:::
