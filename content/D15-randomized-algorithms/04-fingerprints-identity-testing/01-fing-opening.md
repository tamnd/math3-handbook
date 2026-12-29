---
title: Are these two files the same?
---

Alice lives in one city and Bob in another. Each has a file of $n = 10^6$ bits, and they want to know if the two files are equal. They can talk over a line that carries bits, and each bit costs money. Alice can send her whole file, and then Bob compares it with his. This costs a million bits. Is there a better way? Think about it before you read on.

If the answer must always be right, there is no better way. @sec:fing-fingerprints proves that every deterministic method needs $n + 1$ bits, the last one for the answer. With random choices the cost falls from a million bits to $83$. Alice reads her file $a_1 a_2 \cdots a_n$ as the polynomial
$$ A(z) = a_1 z^{n-1} + a_2 z^{n-2} + \dots + a_{n-1} z + a_n , $$
and Bob reads his file as $B(z)$ in the same way. They agree in advance on a prime $p$ with $n^2 < p \le 2n^2$. Alice chooses a number $r$ uniformly at random from $\{0, 1, \dots, p - 1\}$. She sends $r$ and the remainder of $A(r)$ modulo $p$. Bob computes $B(r)$ modulo $p$ and says "equal" if the two remainders agree.

If the files are equal, Bob always says "equal". If they differ, then $A - B$ is a nonzero polynomial of degree less than $n$ over the field with $p$ elements. It has fewer than $n$ roots, so Bob wrongly says "equal" with probability less than $n/p < 1/n$. Each of the two numbers is less than $2 \cdot 10^{12} < 2^{41}$, so Alice sends $82$ bits, and Bob sends one bit for the answer. @fig:fing-alice-bob shows the exchange.

::: figure fig:fing-alice-bob {fig=d15-fing-alice-bob width=0.85}
Alice and Bob each hold a file of $10^6$ bits. Alice sends two numbers of $41$ bits: a random point $r$ and the value $A(r) \bmod p$ of her polynomial. Bob compares this value with $B(r) \bmod p$ and sends back one bit.
:::

The value $A(r) \bmod p$ is a fingerprint of the file in the sense of D12 Chapter 10: it is short, and two different files rarely have the same one. The same idea gives fast random tests for three other questions. To check a product of matrices $AB = C$, multiply both sides by a random vector (@sec:fing-freivalds). To check whether a formula computes the zero polynomial, evaluate it at a random point modulo a random prime (@sec:fing-pit). To check whether a bipartite graph has a perfect matching, evaluate a determinant at a random point (@sec:fing-matching-test). In each test one answer is always right. If the test finds a point where the two sides differ, they really differ. The test of Miller and Rabin for primes in T1 Chapter 11 has the same kind of one-sided error [@rabin1980].

The last part of the chapter finds a perfect matching, not only decides that one exists. @sec:fing-isolation proves the isolation lemma: random weights make the lightest perfect matching unique with high probability. @sec:fing-mvv uses this matching to find it with determinants, which a parallel machine computes fast. @sec:fing-known states what is known on removing the random choices.

::: check chk:fing-opening

1. For $n = 1000$, the prime $p$ lies between $10^6$ and $2 \cdot 10^6$. How many bits does Alice send, and what bound on the error do you get?
2. Can the protocol say "different" when the files are equal?
3. Why must the point $r$ be random? What goes wrong if Alice always uses $r = 2$?
:::
