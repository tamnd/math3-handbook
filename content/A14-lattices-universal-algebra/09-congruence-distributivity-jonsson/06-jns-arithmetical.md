---
title: Arithmetical varieties
---

The ring $\mathbb{Z}$ has two properties of its congruences that make the Chinese remainder theorem work. Two congruences permute, and the lattice of congruences is distributive. This section studies the varieties in which both properties hold.

::: definition def:jns-arithmetical (Arithmetical variety) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
An algebra is *arithmetical* when it is congruence permutable and its congruence lattice is distributive. A variety is an **arithmetical variety** when it is congruence permutable and congruence distributive.
:::

::: definition def:jns-pixley-term (Pixley term) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
A term $p \in T(\{x, y, z\})$ is a **Pixley term** for a class $\mathcal{K}$ when
$$ \mathcal{K} \models p(x, y, y) \approx x, \qquad \mathcal{K} \models p(x, y, x) \approx x, \qquad \mathcal{K} \models p(x, x, y) \approx y . $$ {#eq:jns-pixley}
:::

A Pixley term is a Mal'cev term with the extra identity $p(x, y, x) \approx x$. For the Boolean algebras, the Mal'cev term $p = (x \wedge y') \vee (x \wedge z) \vee (y' \wedge z)$ of @ex:mlc-boolean satisfies this identity too:
$$ p(x, y, x) = (x \wedge y') \vee (x \wedge x) \vee (y' \wedge x) = x , $$
since $x \wedge x = x$ and the other two joinands lie below $x$. So $p$ is a Pixley term for the Boolean algebras.

The plan of the next proof is short. In an arithmetical variety, the two congruences permute, so the chain of @thm:jns-jonsson-terms (b) needs only two steps. The middle element of the chain is a Pixley term. Conversely, a Pixley term gives a Mal'cev term and a majority term, and these give the two properties.

::: theorem thm:jns-pixley (Pixley's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{V}$ be a variety. These are equivalent:

(a) $\mathcal{V}$ is arithmetical;

(b) $\mathcal{V}$ has a Mal'cev term and a majority term;

(c) $\mathcal{V}$ has a Pixley term.
:::

::: proof
(a) $\Rightarrow$ (c). Let $F = F_{\mathcal{V}}(\{x, y, z\})$, and define $\eta_{xy}$, $\eta_{xz}$ and $\eta_{yz}$ as in @sec:jns-cd-varieties. As in the proof of @thm:jns-jonsson-terms, distributivity gives
$$ (\bar{x}, \bar{z}) \in \xi \vee \zeta , \qquad \xi = \eta_{xz} \cap \eta_{xy} , \quad \zeta = \eta_{xz} \cap \eta_{yz} . $$
The congruences $\xi$ and $\zeta$ of $F$ permute, since $F \in \mathcal{V}$. So $\xi \vee \zeta = \zeta \circ \xi$ by @prop:mlc-join, and there is $w \in F$ with $\bar{x} \mathrel{\zeta} w \mathrel{\xi} \bar{z}$. Write $w = \bar{p}$ with $p \in T(\{x, y, z\})$. We read three identities off this chain with @lem:mlc-substitution.

- $(\bar{x}, \bar{p}) \in \zeta \subseteq \eta_{yz}$. The homomorphism that sends $x, y, z$ to $x, y, y$ gives $\mathcal{V} \models x \approx p(x, y, y)$.
- $(\bar{p}, \bar{z}) \in \xi \subseteq \eta_{xy}$. The homomorphism that sends $x, y, z$ to $x, x, z$ gives $\mathcal{V} \models p(x, x, z) \approx z$. Rename $z$ to $y$ by @lem:hsp-renaming.
- $(\bar{x}, \bar{p}) \in \zeta \subseteq \eta_{xz}$. The homomorphism that sends $x, y, z$ to $x, y, x$ gives $\mathcal{V} \models x \approx p(x, y, x)$.

So $p$ is a Pixley term.

(c) $\Rightarrow$ (b). Let $p$ be a Pixley term. Its first and third identities say that $p$ is a Mal'cev term. Put $m = p(x, p(x, y, z), z)$. Then, by @eq:jns-pixley,
$$ m(x, x, y) = p(x, p(x, x, y), y) = p(x, y, y) = x , $$
$$ m(x, y, x) = p(x, p(x, y, x), x) = p(x, x, x) = x , $$
$$ m(y, x, x) = p(y, p(y, x, x), x) = p(y, y, x) = x . $$
So $m$ is a majority term.

(b) $\Rightarrow$ (a). A Mal'cev term makes $\mathcal{V}$ congruence permutable, by @thm:mlc-malcev. A majority term makes it congruence distributive, by @prop:jns-majority-cd.
:::

Pixley proved the theorem in 1963 [@pixley1963]; this book did not open that paper. Burris and Sankappanavar prove the theorem by a slightly different route [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80]. They choose the chain so that its middle element is a majority term $M$. Then they use $p(x, M, z)$ with a Mal'cev term $p$, as in @exr:jns-pixley-from-two. They also give a Pixley term for the Heyting algebras, so these form an arithmetical variety too [@burrissankappanavar1981, Chapter II, §12, Examples, p. 80]. @exr:jns-pixley-from-two builds a Pixley term from a Mal'cev term and a majority term directly.

The Chinese remainder theorem for the integers gives its name to the next condition. For an algebra $A$, the *Chinese remainder condition* asks the following. Let $n \ge 1$, let $\varphi_1, \dots, \varphi_n \in \operatorname{Con} A$, and let $a_1, \dots, a_n \in A$ with
$$ (a_i, a_j) \in \varphi_i \vee \varphi_j \qquad (1 \le i, j \le n) . $$ {#eq:jns-crt-hyp}
Then some $a \in A$ has $(a, a_i) \in \varphi_i$ for $i = 1, \dots, n$. Such an $a$ can exist only when @eq:jns-crt-hyp holds: $a_i \mathrel{\varphi_i} a \mathrel{\varphi_j} a_j$ gives $(a_i, a_j) \in \varphi_i \vee \varphi_j$.

@fig:jns-crt shows the case $n = 3$.

::: figure fig:jns-crt {fig=a14-jns-crt width=0.6}
The Chinese remainder condition for $n = 3$. Each two of the points $a_1$, $a_2$, $a_3$ are related by the join $\varphi_i \vee \varphi_j$ on the side between them. A solution $a$ in the centre is related to each $a_i$ by $\varphi_i$.
:::

::: proposition prop:jns-crt (The Chinese remainder condition) {lean="none: this book found no form for general algebras at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
An algebra is arithmetical exactly when it satisfies the Chinese remainder condition.
:::

::: proof
Let $A$ be arithmetical, and let $\varphi_i$ and $a_i$ satisfy @eq:jns-crt-hyp. We use induction on $n$. For $n = 1$ take $a = a_1$. For $n = 2$, $(a_1, a_2) \in \varphi_1 \vee \varphi_2 = \varphi_1 \circ \varphi_2$ by @prop:mlc-join. So some $a$ has $a_1 \mathrel{\varphi_1} a \mathrel{\varphi_2} a_2$.

Let $n \ge 2$, and let the claim hold for $n$. Let $\varphi_1, \dots, \varphi_{n+1}$ and $a_1, \dots, a_{n+1}$ satisfy @eq:jns-crt-hyp. By the claim for $n$, some $b$ has $b \mathrel{\varphi_i} a_i$ for $i \le n$. Put $\varphi = \varphi_1 \cap \dots \cap \varphi_n$. The second distributive law holds in $\operatorname{Con} A$ by @prop:mdi-distributive-dual, and induction on $n$ extends it to
$$ \varphi \vee \varphi_{n+1} = (\varphi_1 \vee \varphi_{n+1}) \cap \dots \cap (\varphi_n \vee \varphi_{n+1}) . $$
For $i \le n$ we have $b \mathrel{\varphi_i} a_i$ and $(a_i, a_{n+1}) \in \varphi_i \vee \varphi_{n+1}$, so $(b, a_{n+1}) \in \varphi_i \vee \varphi_{n+1}$. Hence $(b, a_{n+1}) \in \varphi \vee \varphi_{n+1} = \varphi \circ \varphi_{n+1}$. So some $a$ has $b \mathrel{\varphi} a \mathrel{\varphi_{n+1}} a_{n+1}$. Then $a \mathrel{\varphi_i} b \mathrel{\varphi_i} a_i$ for each $i \le n$, and $a$ is the element we want.

Conversely, let $A$ satisfy the Chinese remainder condition, and let $\theta, \varphi, \psi \in \operatorname{Con} A$. First let $(a, c) \in \theta \vee \varphi$. The case $n = 2$ with $\varphi_1 = \theta$, $\varphi_2 = \varphi$, $a_1 = a$, $a_2 = c$ gives $b$ with $a \mathrel{\theta} b \mathrel{\varphi} c$. So $\theta \vee \varphi \subseteq \theta \circ \varphi$. The other inclusion always holds, so $\theta \circ \varphi = \theta \vee \varphi$, and $\theta$ and $\varphi$ permute by @prop:mlc-join.

Next let $(a, c) \in \theta \cap (\varphi \vee \psi)$. Take $n = 3$, with $\varphi_1 = \varphi$, $\varphi_2 = \psi$, $\varphi_3 = \theta$ and $a_1 = a$, $a_2 = c$, $a_3 = a$. Here @eq:jns-crt-hyp holds: $(a, c) \in \varphi \vee \psi$, and $(c, a) \in \theta \subseteq \psi \vee \theta$. So some $b$ has $b \mathrel{\varphi} a$, $b \mathrel{\psi} c$ and $b \mathrel{\theta} a$. Then also $b \mathrel{\theta} c$, since $a \mathrel{\theta} c$. So $a \mathrel{(\theta \cap \varphi)} b \mathrel{(\theta \cap \psi)} c$, and $(a, c) \in (\theta \cap \varphi) \vee (\theta \cap \psi)$. This is @eq:jns-cd-inclusion, so $\operatorname{Con} A$ is distributive.
:::

So each member of an arithmetical variety satisfies the Chinese remainder condition. The condition concerns one algebra, not a variety. Baker and Pixley put the Chinese remainder theorem into the title of their paper on interpolation [@bakerpixley1975], the subject of @sec:jns-baker-pixley.

::: example ex:jns-integers (The integers)
Let $A = \mathbb{Z}$ as a ring. Rings form a congruence permutable variety, with the Mal'cev term $x - y + z$. By @prop:alc-rings-ideals, $\operatorname{Con} \mathbb{Z}$ is isomorphic to the lattice of the ideals $m\mathbb{Z}$ with $m \ge 0$. Here $m\mathbb{Z} \cap k\mathbb{Z} = \operatorname{lcm}(m, k)\mathbb{Z}$ and $m\mathbb{Z} + k\mathbb{Z} = \gcd(m, k)\mathbb{Z}$. Let $\mathbb{P}$ be the set of the primes. For $m \ge 1$ and $q \in \mathbb{P}$, let $v_q(m)$ be the exponent of $q$ in $m$. The map $m\mathbb{Z} \mapsto (v_q(m))_{q \in \mathbb{P}}$ is a bijection from the nonzero ideals onto the sequences in $\mathbb{N}^{\mathbb{P}}$ with finitely many nonzero terms. It reverses the order, since $m\mathbb{Z} \subseteq k\mathbb{Z}$ exactly when $k$ divides $m$. The exponent of $q$ in $\operatorname{lcm}(m, k)$ is $\max(v_q(m), v_q(k))$, and in $\gcd(m, k)$ it is the minimum. So the map turns $\cap$ into the coordinatewise maximum, and $+$ into the coordinatewise minimum. In each coordinate, @eq:mdi-d1 becomes
$$ \max(a, \min(b, c)) = \min(\max(a, b), \max(a, c)) . $$
This holds on the chain $\mathbb{N}$. If $a \ge \min(b, c)$, both sides are $a$. If $a < \min(b, c)$, both sides are $\min(b, c)$. So the nonzero ideals satisfy @eq:mdi-d1.

The ideal $0$ lies in each ideal, so it is the least element. If one of $x$, $y$, $z$ is $0$, @eq:mdi-d1 holds too. If $x = 0$, both sides are $0$. If $y = 0$, both sides are $x \cap z$. If $z = 0$, both sides are $x \cap y$. So $\operatorname{Con} \mathbb{Z}$ is distributive, and $\mathbb{Z}$ is arithmetical.

By @prop:jns-crt, a system $x \equiv a_i \pmod{m_i}$ with $m_1, \dots, m_n \ge 1$ has a solution exactly when $a_i \equiv a_j \pmod{\gcd(m_i, m_j)}$ for all $i, j$. For pairwise coprime $m_i$ the condition always holds, and we get back the existence part of the Chinese remainder theorem for $\mathbb{Z}$ (@thm:rcrt-crt). But the variety of rings is not arithmetical: @exr:jns-rings-not-cd gives a ring whose congruence lattice has a sublattice isomorphic to $M_3$.
:::

::: check chk:jns-arithmetical

1. Show that $p(x, y, z) = x - y + z$ is not a Pixley term for the rings.
2. Does $x \equiv 1 \pmod 4$, $x \equiv 3 \pmod 6$ have a solution? Use the condition of @prop:jns-crt.
:::
