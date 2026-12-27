---
title: States and measurements
---

A machine with $m$ bits is in one of $2^m$ positions. A quantum machine has an amplitude for each of them.

## States

::: definition def:bqpc-state (Qubits and states) {lean="none: the states are unit vectors in a real space with the words as a basis; Mathlib has no quantum states"}
Let $m \geq 0$. A *state of $m$ qubits* is a vector
$$ \lvert \psi \rangle = \sum_{x \in \{0, 1\}^m} a_x \lvert x \rangle , \qquad a_x \in \mathbb{R} , \qquad \sum_x a_x^2 = 1 . $$ {#eq:bqpc-state}
Here the $2^m$ vectors $\lvert x \rangle$ are the standard basis of the space $\mathbb{R}^{2^m}$, with one basis vector for each word $x$. The number $a_x$ is the *amplitude* of $x$. The letter number $j$ of the words belongs to the *qubit* number $j$.
:::

So a [[quantum-state|**quantum state**]] is a vector of length $1$, and a [[qubit|**qubit**]] is one of the $m$ places of the words. The sign $\lvert \cdot \rangle$ marks a vector and has no other meaning. In this chapter $\langle x, y \rangle$ is still the code of a pair of words. We write the scalar product of two states with a dot: $\lvert \psi \rangle \cdot \lvert \varphi \rangle = \sum_x a_x b_x$.

A state of one qubit is $\cos \alpha \, \lvert 0 \rangle + \sin \alpha \, \lvert 1 \rangle$ for some angle $\alpha$. So these states form a circle. Physics takes complex amplitudes. Real numbers are simpler, and at the end of the chapter we see that they are enough: one more qubit carries the imaginary parts.

## Measurements

To *measure* all qubits of $\lvert \psi \rangle$ gives the result $x$ with probability $a_x^2$. By @eq:bqpc-state these numbers have the sum $1$. We often look at only some of the qubits.

::: definition def:bqpc-measurement (Measurement of some qubits) {lean="none: Mathlib has no quantum measurements"}
Let $\lvert \psi \rangle$ be a state of $m$ qubits with the amplitudes $a_{uv}$, where $u$ consists of the first $k$ letters and $v$ of the others. A [[quantum-measurement|**quantum measurement**]], or *measurement*, of the first $k$ qubits gives the result $u \in \{0, 1\}^k$ with the probability
$$ p(u) = \sum_v a_{uv}^2 . $$
After the result $u$ the state is $\frac{1}{\sqrt{p(u)}} \sum_v a_{uv} \lvert uv \rangle$. A result with $p(u) = 0$ does not occur, and it has no state after it. The same definition holds for each other choice of $k$ qubits.
:::

@fig:bqpc-measure shows the rule for two qubits. The measurement selects a part of the vector and stretches it to the length $1$. If we measure first some qubits and then the others, each word $x$ has the probability $a_x^2$, as if we measure them at once. This is a product of two probabilities: $p(u) \cdot a_{uv}^2 / p(u) = a_{uv}^2$.

::: figure fig:bqpc-measure {fig=d14-bqpc-measure width=1}
Measurement of the first qubit of $\frac{1}{\sqrt{10}} (2 \lvert 00 \rangle + \lvert 01 \rangle - \lvert 10 \rangle + 2 \lvert 11 \rangle)$. The bars are the amplitudes. The result selects two bars, and both are divided by $\sqrt{p}$.
:::

The states $\lvert \psi \rangle$ and $- \lvert \psi \rangle$ have the same probabilities for all measurements. A linear map keeps the common sign, so no later step shows a difference. The sign of one single amplitude is different: we saw its effect in @ex:bqpc-two-steps.

## Products and entangled states

Let $\lvert \psi \rangle$ be a state of $k$ qubits with the amplitudes $a_u$, and $\lvert \varphi \rangle$ a state of $l$ other qubits with the amplitudes $b_v$. If the two groups have nothing to do with each other, then together they have the *product state*
$$ \lvert \psi \rangle \lvert \varphi \rangle = \sum_{u, v} a_u b_v \lvert uv \rangle . $$ {#eq:bqpc-product}
Its length is $1$, since $\sum_{u,v} a_u^2 b_v^2 = 1$. For words this gives $\lvert u \rangle \lvert v \rangle = \lvert uv \rangle$. The results $u$ and $v$ of the two groups are independent, with the probabilities $a_u^2 b_v^2$. Scalar products multiply:
$$ \lvert \psi \rangle \lvert \varphi \rangle \cdot \lvert \psi' \rangle \lvert \varphi' \rangle = \bigl( \lvert \psi \rangle \cdot \lvert \psi' \rangle \bigr) \bigl( \lvert \varphi \rangle \cdot \lvert \varphi' \rangle \bigr) . $$ {#eq:bqpc-product-dot}

A state of two groups of qubits that is not a product of a state of the first and a state of the second group is an [[entangled-state|**entangled state**]].

::: example ex:bqpc-entangled (A state that is not a product)
Let $\lvert \beta \rangle = \frac{1}{\sqrt2} (\lvert 00 \rangle + \lvert 11 \rangle)$. Suppose that it is a product with the amplitudes $a_0, a_1$ and $b_0, b_1$. The word $01$ has the amplitude $a_0 b_1 = 0$, so $a_0 = 0$ or $b_1 = 0$. But then $a_0 b_0 = 0$ or $a_1 b_1 = 0$, and both products must be $\frac{1}{\sqrt2}$. So $\lvert \beta \rangle$ is entangled.

A measurement of the first qubit gives $0$ or $1$ with probability $\frac12$. After the result $0$ the state is $\lvert 00 \rangle$, and after the result $1$ it is $\lvert 11 \rangle$. A later measurement of the second qubit gives always the same bit as the first.
:::

## No copies

A program copies a variable without a thought. For quantum states this is impossible. We ask for one fixed linear map that copies. The gates of the next section are linear maps that keep the length of each vector, and these are the maps with an orthogonal matrix. So a product of gates is of this kind. The map may use further qubits, which start in a fixed state and may end in any state.

::: proposition prop:bqpc-no-cloning (No cloning) {lean="none: Mathlib has no quantum states; @exr:bqpc-lean states a case for matrices"}
Let $m \geq 1$ and $r \geq 0$. Let $U$ be a linear map with an orthogonal matrix on the space of $2m + r$ qubits, and let $\lvert e \rangle$ be a state of $m + r$ qubits. Let $\lvert \psi \rangle$ and $\lvert \varphi \rangle$ be two states of $m$ qubits with
$$ U \, \lvert \psi \rangle \lvert e \rangle = \lvert \psi \rangle \lvert \psi \rangle \lvert g \rangle , \qquad U \, \lvert \varphi \rangle \lvert e \rangle = \lvert \varphi \rangle \lvert \varphi \rangle \lvert h \rangle $$ {#eq:bqpc-clone}
for some states $\lvert g \rangle$ and $\lvert h \rangle$ of $r$ qubits. Then $\lvert \psi \rangle = \pm \lvert \varphi \rangle$, or the two states are orthogonal.
:::

This is the [[no-cloning-theorem|**no-cloning theorem**]] of W. K. Wootters and W. H. Zurek [@wootterszurek1982].

::: proof
Let $s = \lvert \psi \rangle \cdot \lvert \varphi \rangle$ and $t = \lvert g \rangle \cdot \lvert h \rangle$. An orthogonal matrix keeps scalar products. So we take the scalar product of the two equations and use @eq:bqpc-product-dot on both sides. The left sides give $s \cdot \lvert e \rangle \cdot \lvert e \rangle = s$, and the right sides give $s^2 t$. If $s \neq 0$, then $s t = 1$. By the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz) $|s| \leq 1$ and $|t| \leq 1$, so $|s| = 1$. For two vectors of length $1$ this means $\lvert \psi \rangle = \pm \lvert \varphi \rangle$: with $s = \pm 1$ we have $\bigl| \lvert \psi \rangle - s \lvert \varphi \rangle \bigr|^2 = 1 - 2 s^2 + s^2 = 0$.
:::

What does the proposition exclude? No map copies two states that are neither orthogonal nor equal up to the sign, for example $\lvert 0 \rangle$ and $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$. Copies of the basis states are possible. The map with $\lvert a \rangle \lvert b \rangle \mapsto \lvert a \rangle \lvert a \oplus b \rangle$, where $\oplus$ is the sum modulo $2$, copies $a \in \{0, 1\}$ if $b = 0$. It is linear, so it sends $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle) \lvert 0 \rangle$ to the entangled state $\lvert \beta \rangle$ and not to two copies. Also, one can prepare a known state many times.

::: check chk:bqpc-qubits
1. Measure the second qubit in the state of @fig:bqpc-measure. What are the probabilities, and what is the state after the result $1$?
2. Is $\frac{1}{\sqrt2} (\lvert 00 \rangle - \lvert 01 \rangle)$ entangled?
3. In @eq:bqpc-clone let $\lvert \psi \rangle$ and $\lvert \varphi \rangle$ be two different basis states. What does the proof say about $t$?
:::
