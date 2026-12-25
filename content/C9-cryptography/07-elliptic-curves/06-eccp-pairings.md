---
title: Pairings as a tool
---

In @sec:eccp-mov a small embedding degree was a weakness. The same pairing also builds things that no group without it gives. There is one obstacle. On a cyclic group $\langle P \rangle$ the Weil pairing is useless: $e_n(aP, bP) = e_n(P, P)^{ab} = 1$ by part 2 of @thm:isog-weil-properties. To pair two points of $\langle P \rangle$ we must first move one of them out of the group. @thm:eccp-mov says that the second point has to come from an extension field. On special curves a formula does it.

## A symmetric pairing

::: definition def:eccp-distortion (Distortion map)
Let $E$ be an elliptic curve over $\mathbb{F}_p$, and let $P \in E(\mathbb{F}_p)$ have prime order $n \ne p$. A **distortion map** for $P$ is an endomorphism $\phi$ of $E$, defined over an extension of $\mathbb{F}_p$, with $\phi(P) \notin \langle P \rangle$. The **modified pairing** is
$$ \hat{e}(Q, R) = e_n\bigl(Q, \phi(R)\bigr) \qquad (Q, R \in \langle P \rangle) . $$ {#eq:eccp-modified}
:::

The supersingular running curve has a distortion map. Let $p \equiv 3 \pmod 4$. Then $-1$ is not a square modulo $p$, so $\mathbb{F}_{p^2} = \mathbb{F}_p(i)$ with $i^2 = -1$. On $y^2 = x^3 + x$ put
$$ \phi(x, y) = (-x, iy) , \qquad \phi(O) = O . $$ {#eq:eccp-distortion}
The point $\phi(x, y)$ lies on the curve, since $(iy)^2 = -(x^3 + x) = (-x)^3 + (-x)$. The map is the admissible change of variables $[i, 0, 0, 0]$ of @def:glaw-change, which leaves the equation as it is, so it respects the group law.

::: proposition prop:eccp-modified-pairing (The modified pairing on $y^2 = x^3 + x$)
Let $p \equiv 3 \pmod 4$ be a prime, $E : y^2 = x^3 + x$ over $\mathbb{F}_p$, $n > 2$ a prime that divides $p + 1$, and $P \in E(\mathbb{F}_p)$ a point of order $n$. Let $\phi$ be as in @eq:eccp-distortion.

1. $\phi$ is an automorphism of the group $E(\mathbb{F}_{p^2})$, and $\phi(\phi(R)) = -R$.
2. $\phi$ is a distortion map for $P$.
3. The modified pairing $\hat{e} : \langle P \rangle \times \langle P \rangle \to \mu_n \subseteq \mathbb{F}_{p^2}^\times$ is bilinear and symmetric, and $\hat{e}(P, P)$ has order $n$.

For $p = 1019$, $n = 17$ and $P = (568, 136)$ this gives $\hat{e}(P, P) = 498 + 885i$.
:::

@exr:eccp-modified-pairing-proof asks for the proof. In brief: part 1 follows because $\phi$ is linear in $x$ and $y$, so it maps lines to lines and $O$ to $O$. For part 2, $\phi(P)$ has a second coordinate in $i\mathbb{F}_p$ that is not 0, so it is not in $E(\mathbb{F}_p)$, and part 1 of @thm:eccp-mov applies, since $n \nmid p - 1$. Part 3 then follows from part 3 of @thm:eccp-mov. The value for $p = 1019$ is the number $\zeta$ of @ex:eccp-mov: the point $T$ there was $\phi(P)$.

@fig:eccp-distortion shows the whole group $E[17]$ over $\mathbb{F}_{1019^2}$. The Frobenius map fixes the group of $P$ and multiplies the group of $\phi(P)$ by $1019 \equiv -1 \pmod{17}$, as in the proof of @thm:eccp-mov.

::: figure fig:eccp-distortion {fig=c9-eccp-distortion width=0.7}
The 289 points $aP + b\,\phi(P)$ of $E[17]$ for $y^2 = x^3 + x$ over $\mathbb{F}_{1019^2}$, with $P = (568, 136)$ and $\phi(P) = (451, 136i)$. The bottom row is the group of $P$, with coordinates in $\mathbb{F}_{1019}$. The distortion map takes it to the left column. The Frobenius map conjugates both coordinates and sends $aP + b\,\phi(P)$ to $aP - b\,\phi(P)$.
:::

A pairing is cheap. Miller's algorithm (@eq:eccp-miller-step) computes $\hat{e}(Q, R)$ with $O(\log n)$ operations in $\mathbb{F}_{p^k}$. In @ex:eccp-mov each of the two Miller functions took 4 doublings and 1 addition.

```go file=examples/C9/curves/joux.go region=modified
```

## The decisional problem becomes easy

Write the group of points additively, so that a Diffie-Hellman triple of @def:dlgc-ddh is $(aP, bP, abP)$. With a pairing anyone can test a triple $(X, Y, Z)$: it is a Diffie-Hellman triple exactly when
$$ \hat{e}(X, Y) = \hat{e}(P, Z) . $$ {#eq:eccp-ddh-test}
Indeed, for $X = aP$, $Y = bP$ and $Z = cP$ the two sides are $\hat{e}(P, P)^{ab}$ and $\hat{e}(P, P)^{c}$, and $\hat{e}(P, P)$ has order $n$, so they agree exactly when $c \equiv ab \pmod n$. A distinguisher that returns 1 when @eq:eccp-ddh-test holds says 1 with probability 1 in the real world and with probability $1/n$ in the random world, so its advantage is $1 - 1/n$. @exr:eccp-ddh-pairing writes this out. The program confirms it on the group of order 17: of the $17^3$ triples $(aP, bP, cP)$ the test accepts exactly the $17^2$ with $c = ab$.

Chapter 6 showed a group where the decisional problem is easy (@prop:dlgc-ddh-fails), and it said that this chapter gives a second example. Here it is, and it is of a different kind. In the group modulo $p$ the Legendre symbol saw one bit of the logarithm, and a subgroup of prime order removes it. Here the group already has prime order $n$, and the decisional problem is still easy. For the computational problem in such groups no efficient algorithm is known as of 2026, if $n$ and $p^k$ are large enough for the generic methods and for index calculus. This is an assumption. A group in which the decisional problem is easy and the computational problem is assumed hard is what the short signatures of Chapter 8 need.

## Three parties in one round

The decisional problem is lost, but a new computational problem appears. In this chapter pairings are symmetric, as in @prop:eccp-modified-pairing; @sec:eccp-ibe meets the form with two groups that real curves use.

::: definition def:eccp-bdh (Bilinear Diffie-Hellman problem)
A **pairing group generator** $\mathrm{Gen}$ is an efficient algorithm that on input $1^\lambda$ returns $(q, \mathbb{G}, \mathbb{G}_T, P, \hat{e})$: a prime $q$, a group $\mathbb{G}$ of order $q$ with generator $P$, written additively, a group $\mathbb{G}_T$ of order $q$, written multiplicatively, and an efficiently computable map $\hat{e} : \mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ that is bilinear and has $\hat{e}(P, P) \ne 1$. In the **bilinear Diffie-Hellman problem** an algorithm $\mathcal{A}$ gets this output and $(aP, bP, cP)$ for independent uniform $a, b, c \in \mathbb{Z}/q$, and it must find $\hat{e}(P, P)^{abc}$. Its advantage is
$$ \mathrm{Adv}_{\mathrm{BDH}}(\mathcal{A}) = \Pr\bigl[\mathcal{A}(q, \mathbb{G}, \mathbb{G}_T, P, \hat{e}, aP, bP, cP) = \hat{e}(P, P)^{abc}\bigr] , $$ {#eq:eccp-bdh}
over the choices of $\mathrm{Gen}$, of $a, b, c$ and of $\mathcal{A}$. The bilinear Diffie-Hellman assumption for $\mathrm{Gen}$ says that each efficient $\mathcal{A}$ has a negligible advantage.
:::

The bilinear problem is at least as easy as the computational problem in each of the two groups. A solver for the computational problem in $\mathbb{G}$ finds $abP$, and then $\hat{e}(abP, cP) = \hat{e}(P, P)^{abc}$. A solver for the computational problem in $\mathbb{G}_T$ with generator $g = \hat{e}(P, P)$ finds $g^{ab}$ from $\hat{e}(aP, P) = g^a$ and $\hat{e}(bP, P) = g^b$, and then $g^{abc}$ from $g^{ab}$ and $\hat{e}(cP, P) = g^c$. So the bilinear assumption implies the computational assumption in both groups, and in particular that logarithms in both are hard, as @sec:eccp-mov demands.

Joux used the pairing for an exchange of keys among three parties in a single round [@joux2004]. Each party $A$, $B$, $C$ draws a secret $a$, $b$, $c$ in $\mathbb{Z}/q$ and sends $aP$, $bP$, $cP$ to the two others, all at the same time. Then
$$ A \text{ computes } \hat{e}(bP, cP)^a , \qquad B \text{ computes } \hat{e}(aP, cP)^b , \qquad C \text{ computes } \hat{e}(aP, bP)^c . $$ {#eq:eccp-joux}
The exchange of Diffie and Hellman needs two rounds for three parties: one to agree on $g^{ab}$, and one more to bring in $c$.

::: proposition prop:eccp-joux (The exchange of Joux)
Let $\mathrm{Gen}$ be a pairing group generator.

1. The three values of @eq:eccp-joux are equal to $K = \hat{e}(P, P)^{abc}$.
2. Let $\mathcal{E}$ be an eavesdropper that gets the output of $\mathrm{Gen}$ and the three messages $aP$, $bP$, $cP$, and returns $K$ with probability $\varepsilon$. Then there is an algorithm for the bilinear Diffie-Hellman problem with the same running time and advantage $\varepsilon$.
:::

@exr:eccp-joux-proof asks for the proof; both parts are one line each, from bilinearity and from the fact that the eavesdropper sees exactly an instance of the bilinear problem. The key $K$ is an element of $\mathbb{G}_T$. To use it as a key of bits the parties hash it, and that the hash looks uniform is an argument in the random oracle model of @def:hmsg-random-oracle, not a consequence of the proposition. The exchange also has no authentication: an active adversary in the middle defeats it as it defeats the exchange of Diffie and Hellman.

::: example ex:eccp-joux (The exchange on the group of order 17)
Take the pairing of @prop:eccp-modified-pairing with $p = 1019$ and $P = (568, 136)$, and the secrets $a = 3$, $b = 5$ and $c = 11$. The messages are
$$ 3P = (672, 683) , \qquad 5P = (969, 555) , \qquad 11P = (824, 157) . $$
Party $A$ computes $\hat{e}(5P, 11P)^3$, party $B$ computes $\hat{e}(3P, 11P)^5$, and party $C$ computes $\hat{e}(3P, 5P)^{11}$. All three get
$$ K = \hat{e}(P, P)^{3 \cdot 5 \cdot 11} = (498 + 885i)^{12} = 130 + 960i , $$
since $165 = 9 \cdot 17 + 12$.
:::

::: figure fig:eccp-joux {fig=c9-eccp-joux width=0.75}
The exchange of Joux on the group of order 17 of $y^2 = x^3 + x$ over $\mathbb{F}_{1019}$. Each party sends one point to both others in the same round, then pairs the two points that it received and raises the result to its own secret. All three keys are $130 + 960i$ in $\mathbb{F}_{1019^2}$.
:::

```go file=examples/C9/curves/joux.go region=joux
```

::: check chk:eccp-pairings
1. Show that $\hat{e}(Q, R) = \hat{e}(R, Q)$ for all $Q, R \in \langle P \rangle$, using only bilinearity and the fact that $\langle P \rangle$ is cyclic.
2. Why does the plain Weil pairing $e_n$ not decide the decisional problem in $\langle P \rangle$?
3. Four parties want a common key in one round. What would a map with four arguments need to do, and why does a pairing not give it?
:::
