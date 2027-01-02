---
title: Taylor's theorem
---

A Taylor term is a term that no projection can imitate. The Mal'cev terms of Chapter 8 and the near-unanimity terms of Chapter 9 are Taylor terms. Each algebra that generates a congruence modular variety has one too. This section proves a theorem on idempotent algebras. Such an algebra has a Taylor term exactly when its clone has no map of a weak kind into the projection clone $\mathcal{J}_{\{0, 1\}}$. These weak maps keep only the minors of operations, that is, the operations obtained by a change of variables.

## Minors and height-one identities

::: definition def:cln-minor (Minor) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $f \in \mathcal{O}_A^{(m)}$, let $k \geq 1$, and let $\pi \colon [m] \to [k]$ be a map. The *minor* $f^\pi \in \mathcal{O}_A^{(k)}$ of $f$ is the operation
$$ f^\pi(a_1, \dots, a_k) = f(a_{\pi(1)}, \dots, a_{\pi(m)}) , \qquad \text{that is,} \qquad f^\pi = f(p^k_{\pi(1)}, \dots, p^k_{\pi(m)}) . $$ {#eq:cln-minor}
:::

A minor can permute the variables of $f$, identify some of them, and add variables that it ignores. For example, if $\pi(1) = \pi(2) = 1$ and $\pi(3) = 2$, then $f^\pi(a_1, a_2) = f(a_1, a_1, a_2)$. Each clone contains the minors of its members, by @eq:cln-minor. Let $\tau \colon [k] \to [l]$ be a second map, and $a \in A^l$. Then
$$ (f^\pi)^\tau(a) = f^\pi(a_{\tau(1)}, \dots, a_{\tau(k)}) = f(a_{\tau(\pi(1))}, \dots, a_{\tau(\pi(m))}) = f^{\tau \circ \pi}(a) . $$
So $(f^\pi)^\tau = f^{\tau \circ \pi}$. Also $f^{\mathrm{id}} = f$ for the identity map of $[m]$. A set of operations that contains the minors of its members is a *minion*. Each clone is a minion, and the next maps use only this structure.

::: definition def:cln-minion-hom (Minion homomorphism) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $C$ be a clone on $A$ and $D$ a clone on $B$. A map $\xi \colon C \to D$ is a **minion homomorphism** when $\xi(C^{(m)}) \subseteq D^{(m)}$ for each $m \geq 1$, and
$$ \xi(f^\pi) = \xi(f)^\pi \qquad \text{for all } f \in C^{(m)} \text{ and all maps } \pi \colon [m] \to [k] . $$
:::

Each clone homomorphism $\xi$ is a minion homomorphism. Indeed, by @eq:cln-minor and @def:cln-clone-hom,
$$ \xi(f^\pi) = \xi\big(f(p^k_{\pi(1)}, \dots, p^k_{\pi(m)})\big) = \xi(f)(p^k_{\pi(1)}, \dots, p^k_{\pi(m)}) = \xi(f)^\pi . $$
A minion homomorphism into a projection clone also keeps the projections. Let $\xi \colon C \to \mathcal{J}_B$ be one. The only unary member of $\mathcal{J}_B$ is $p^1_1$, so $\xi(p^1_1) = p^1_1$. For $\pi \colon [1] \to [n]$ with $\pi(1) = i$, the minor $(p^1_1)^\pi$ is $p^n_i$. So $\xi(p^n_i) = \xi\big((p^1_1)^\pi\big) = (p^1_1)^\pi = p^n_i$.

::: definition def:cln-height-one (Height-one identity) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $\varphi$ and $\psi$ be operation symbols of arities $m$ and $n$, possibly equal. Let $\alpha \colon [m] \to [k]$ and $\beta \colon [n] \to [k]$ be maps. The identity
$$ \varphi(x_{\alpha(1)}, \dots, x_{\alpha(m)}) \approx \psi(x_{\beta(1)}, \dots, x_{\beta(n)}) $$ {#eq:cln-height-one}
is a **height-one identity** over $X_k$. Operations $f \in \mathcal{O}_A^{(m)}$ and $g \in \mathcal{O}_A^{(n)}$ *satisfy* it, for $\varphi$ and $\psi$, when $f^\alpha = g^\beta$, and when $f = g$ in the case $\varphi = \psi$. Let $\Sigma$ be a set of height-one identities in symbols $\varphi_1, \dots, \varphi_r$. It *holds* in a clone $C$ when $C$ has operations $f_1, \dots, f_r$ that satisfy each member of $\Sigma$, with $\varphi_j$ read as $f_j$. Here $f_j$ has the arity of $\varphi_j$.
:::

Each side of a height-one identity is one symbol applied to variables, with no nesting. Barto, Opršal and Pinsker call these identities of height $1$ [@bartooprsalpinsker2018, Definition 5.2, p. 14]. A finite set $\Sigma$ of them, with its symbols, is a strong Mal'cev condition over $X_k$. Here $k$ is the largest index of a variable that occurs in $\Sigma$. By @eq:cln-evaluate, the left side of @eq:cln-height-one gives $f(p^k_{\alpha(1)}, \dots, p^k_{\alpha(m)}) = f^\alpha$. So $\Sigma$ holds in $C$ exactly when $C$ satisfies this condition.

On a set $B$ with $|B| \geq 2$, the projections satisfy a height-one identity in a simple way. For $p^m_c$ and $a \in B^k$ we have $(p^m_c)^\alpha(a) = a_{\alpha(c)}$, so
$$ (p^m_c)^\alpha = p^k_{\alpha(c)} . $$ {#eq:cln-projection-minor}
The projections $p^k_i$ and $p^k_j$ on $B$ are equal only when $i = j$. So $p^m_c$ and $p^n_d$ satisfy @eq:cln-height-one exactly when $\alpha(c) = \beta(d)$.

::: lemma lem:cln-minion-preserves (Minion homomorphisms keep height-one identities) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $\xi \colon C \to D$ be a minion homomorphism. If $f, g \in C$ satisfy a height-one identity, then $\xi(f)$ and $\xi(g)$ satisfy it. So each set of height-one identities that holds in $C$ holds in $D$.
:::

::: proof
Let $f^\alpha = g^\beta$. Then $\xi(f)^\alpha = \xi(f^\alpha) = \xi(g^\beta) = \xi(g)^\beta$, and $\xi$ keeps arities.
:::

::: remark rem:cln-h1 (The converse)
Let $\xi \colon C \to D$ keep arities, and let $\xi(f), \xi(g)$ satisfy each height-one identity that $f, g \in C$ satisfy. Let $f \in C^{(m)}$ and $\pi \colon [m] \to [k]$. The operations $f^\pi$ and $f$ satisfy $\varphi(x_1, \dots, x_k) \approx \psi(x_{\pi(1)}, \dots, x_{\pi(m)})$, since $(f^\pi)^{\mathrm{id}} = f^\pi$. So $\xi(f^\pi) = \xi(f^\pi)^{\mathrm{id}} = \xi(f)^\pi$, and $\xi$ is a minion homomorphism. Barto, Opršal and Pinsker call the maps that keep height-one identities h1 clone homomorphisms [@bartooprsalpinsker2018, Definition 5.1, p. 13]. By this remark and @lem:cln-minion-preserves, they are the minion homomorphisms between clones.
:::

## Taylor terms

::: definition def:cln-taylor-term (Taylor term) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an algebra and $n \geq 1$, and write $x = x_1$ and $y = x_2$. A term $t \in T(X_n)$ is a **Taylor term** of $A$ when $A \models t(x, \dots, x) \approx x$, and for each $i \in [n]$ there are $u^i, v^i \in \{x, y\}^n$ with
$$ u^i_i = x, \qquad v^i_i = y, \qquad A \models t(u^i) \approx t(v^i) . $$ {#eq:cln-taylor-identity}
Here $t(u^i)$ is the term that we get from $t$ when we put $u^i_j$ in the place of each $x_j$.
:::

This is the definition of Barto and Kozik [@bartokozik2012, p. 5]. Define $\alpha_i \colon [n] \to [2]$ by $\alpha_i(j) = 1$ when $u^i_j = x$ and $\alpha_i(j) = 2$ otherwise, and define $\beta_i$ from $v^i$ in the same way. Then $\alpha_i(i) = 1$ and $\beta_i(i) = 2$. By @lem:cln-substitution, the term operation of $t(u^i)$ is $t^A(p^2_{\alpha_i(1)}, \dots, p^2_{\alpha_i(n)}) = (t^A)^{\alpha_i}$. So $t$ is a Taylor term exactly when $f = t^A$ has these two properties:

1. $f$ is idempotent;
2. for each $i \in [n]$ there are maps $\alpha_i, \beta_i \colon [n] \to [2]$ with $\alpha_i(i) = 1$, $\beta_i(i) = 2$ and $f^{\alpha_i} = f^{\beta_i}$.

An operation with these two properties is a *Taylor operation*. So an algebra $A$ has a Taylor term exactly when $\operatorname{Clo}(A)$ contains a Taylor operation. The identities @eq:cln-taylor-identity are height-one identities with one symbol on both sides. Barto, Krokhin and Willard call an operation of arity at least $2$ with such identities a Taylor operation, and they do not ask for idempotency [@bartokrokhinwillard2017, Definition 39, p. 17].

::: example ex:cln-taylor-first (First Taylor operations)
1. A unary Taylor operation exists only on a one-element set. Here $\alpha_1(1) = 1$ and $\beta_1(1) = 2$, so $f^{\alpha_1} = f^{\beta_1}$ says $f(a) = f(b)$ for all $a, b \in A$. Idempotency then gives $a = b$.
2. If $|A| \geq 2$, then no projection $p^n_c$ is a Taylor operation. By @eq:cln-projection-minor, the identity for $i = c$ would give $p^2_{\alpha_c(c)} = p^2_{\beta_c(c)}$, that is, $p^2_1 = p^2_2$.
3. On a lattice, $x \vee y$ is a Taylor operation. It is idempotent, and $x \vee y \approx y \vee x$ serves both places: $u^1 = (x, y)$ with $v^1 = (y, x)$, and $u^2 = (y, x)$ with $v^2 = (x, y)$.
:::

## Star composition

::: definition def:cln-star (Star composition) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $f \in \mathcal{O}_A^{(n)}$ and $g \in \mathcal{O}_A^{(m)}$. Index the coordinates of $A^{nm}$ by the pairs $(i, l) \in [n] \times [m]$, with $(i, l)$ at the place $(i - 1)m + l$. The *star composition* $f \star g \in \mathcal{O}_A^{(nm)}$ is
$$ (f \star g)(a) = f\big( g(a_{1,1}, \dots, a_{1,m}), \ \dots, \ g(a_{n,1}, \dots, a_{n,m}) \big) . $$ {#eq:cln-star}
:::

The arguments of $f \star g$ fall into $n$ blocks of $m$, and each copy of $g$ reads one block, as @fig:cln-star shows. Let $\pi_i \colon [m] \to [nm]$ be the map $\pi_i(l) = (i - 1)m + l$. Then $f \star g = f(g^{\pi_1}, \dots, g^{\pi_n})$, so each clone contains $f \star g$ when it contains $f$ and $g$. If $f$ and $g$ are idempotent, so is $f \star g$, since the idempotent operations form a clone.

::: figure fig:cln-star {fig=a14-cln-star width=0.75}
The star composition $f \star g$ of a binary $f$ and a ternary $g$. The six arguments fall into two blocks of three, and each copy of $g$ reads one block.
:::

The star composition is associative. Let $h \in \mathcal{O}_A^{(q)}$, and index the coordinates of $A^{nmq}$ by the triples $(i, l, s)$ in lexicographic order. Both $(f \star g) \star h$ and $f \star (g \star h)$ send $a$ to
$$ f\Big( g\big(h(a_{1,1,\cdot}), \dots, h(a_{1,m,\cdot})\big), \ \dots, \ g\big(h(a_{n,1,\cdot}), \dots, h(a_{n,m,\cdot})\big) \Big) , $$
where $a_{i,l,\cdot} = (a_{i,l,1}, \dots, a_{i,l,q})$. Indeed, in both the triple $(i, l, s)$ sits at the place $(i - 1)mq + (l - 1)q + s$. So we write $g_1 \star \dots \star g_r$ with no brackets. If $g_j$ has arity $n_j$, this operation has arity $N = n_1 \cdots n_r$. By induction on $r$, its coordinates are the tuples $c = (c_1, \dots, c_r) \in [n_1] \times \dots \times [n_r]$, in lexicographic order.

::: lemma lem:cln-collapse (A star collapses) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $g_1, \dots, g_r$ be idempotent operations on $A$ of arities $n_1, \dots, n_r$, and let $T = g_1 \star \dots \star g_r$. Let $j \in [r]$ and $z \in A^{n_j}$. If $w \in A^N$ has $w_c = z_{c_j}$ for each coordinate $c$, then $T(w) = g_j(z)$.
:::

::: proof
By induction on $r$. For $r = 1$ we have $j = 1$ and $w = z$, so $T(w) = g_1(z)$. Let $r \geq 2$, and put $T' = g_2 \star \dots \star g_r$, so that $T = g_1 \star T'$. The operation $T'$ is idempotent. For $i \in [n_1]$, let $w^{(i)}$ be the block of $w$ at the coordinates $(i, c')$ with $c' \in [n_2] \times \dots \times [n_r]$. Then
$$ T(w) = g_1\big(T'(w^{(1)}), \dots, T'(w^{(n_1)})\big) . $$
Let $j = 1$. Each entry of the block $w^{(i)}$ is $z_i$, so $T'(w^{(i)}) = z_i$, since $T'$ is idempotent. Hence $T(w) = g_1(z)$. Let $j \geq 2$. Each block $w^{(i)}$ satisfies the hypothesis for $T'$ and its factor $g_j$. By the hypothesis of the induction, $T'(w^{(i)}) = g_j(z)$ for each $i$. So $T(w) = g_1(g_j(z), \dots, g_j(z)) = g_j(z)$, since $g_1$ is idempotent.
:::

For example, let $T = f \star g$ with $f$ binary, $g$ ternary, and both idempotent. For $j = 1$ and $w = (z_1, z_1, z_1, z_2, z_2, z_2)$ the lemma gives $T(w) = f(z_1, z_2)$. For $j = 2$ and $w = (z_1, z_2, z_3, z_1, z_2, z_3)$ it gives $T(w) = g(z_1, z_2, z_3)$.

## The theorem

The next theorem is **Taylor's theorem**, in a form with minion homomorphisms. Taylor proved a form with projection algebras, which @thm:cln-taylor-step states.

::: theorem thm:cln-taylor (Taylor's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an idempotent algebra. These are equivalent:

(a) $A$ has a Taylor term;

(b) some finite set of height-one identities holds in $\operatorname{Clo}(A)$ and does not hold in $\mathcal{J}_{\{0, 1\}}$;

(c) there is no minion homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$.
:::

::: proof
(a) implies (b). Let $f = t^A$ be a Taylor operation of arity $n$. Let $\Sigma$ be the set of the identities $\varphi(x_{\alpha_i(1)}, \dots, x_{\alpha_i(n)}) \approx \varphi(x_{\beta_i(1)}, \dots, x_{\beta_i(n)})$ for $i \in [n]$, in one $n$-ary symbol $\varphi$. The operation $f$ satisfies each of them. The only $n$-ary members of $\mathcal{J}_{\{0, 1\}}$ are the projections $p^n_c$. By @eq:cln-projection-minor, $p^n_c$ fails the identity for $i = c$, since $\alpha_c(c) = 1 \neq 2 = \beta_c(c)$. So $\Sigma$ does not hold in $\mathcal{J}_{\{0, 1\}}$.

(b) implies (c). A minion homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$ would carry the set of (b) to $\mathcal{J}_{\{0, 1\}}$, by @lem:cln-minion-preserves.

(c) implies (b). We prove the contrapositive. Assume that each finite set of height-one identities that holds in $C = \operatorname{Clo}(A)$ holds in $\mathcal{J}_{\{0, 1\}}$. For $f \in C$, let $n_f$ be its arity. Let
$$ X = \prod_{f \in C} [n_f] , $$
where each factor $[n_f]$ has the discrete topology and $X$ has the product topology. For $c \in X$, define $\xi_c \colon C \to \mathcal{J}_{\{0, 1\}}$ by $\xi_c(f) = p^{n_f}_{c(f)}$. This map keeps arities. Let $f \in C$ and $\pi \colon [n_f] \to [k]$. By @eq:cln-projection-minor, $\xi_c(f)^\pi = p^k_{\pi(c(f))}$, while $\xi_c(f^\pi) = p^k_{c(f^\pi)}$. So $\xi_c$ is a minion homomorphism when $c$ lies in each of the sets
$$ K_{f, \pi} = \{ c \in X : c(f^\pi) = \pi(c(f)) \} = \bigcup_{i \in [n_f]} \big( \{ c : c(f) = i \} \cap \{ c : c(f^\pi) = \pi(i) \} \big) . $$
The set $\{ c : c(g) = i \}$ is the preimage of the point $i$ under the projection $X \to [n_g]$, which is continuous. So it is closed, and $K_{f, \pi}$ is closed as a finite union of closed sets.

The family of the sets $K_{f, \pi}$ has the finite intersection property. Let $(f_1, \pi_1), \dots, (f_s, \pi_s)$ be finitely many pairs, with $\pi_q \colon [n_{f_q}] \to [k_q]$. Let $H$ be the finite set of the operations $f_q$ and $f_q^{\pi_q}$. Take a symbol $\varphi_h$ of arity $n_h$ for each $h \in H$, and let $\Sigma$ be the set of the identities
$$ \varphi_{f_q^{\pi_q}}(x_1, \dots, x_{k_q}) \approx \varphi_{f_q}(x_{\pi_q(1)}, \dots, x_{\pi_q(n_{f_q})}) \qquad (q \in [s]) . $$
With $\varphi_h$ read as $h$, each identity holds in $C$, since $(f_q^{\pi_q})^{\mathrm{id}} = f_q^{\pi_q}$. By the assumption, $\Sigma$ holds in $\mathcal{J}_{\{0, 1\}}$, with projections $p^{n_h}_{i_h}$ for $h \in H$. By @eq:cln-projection-minor, this says $i_{f_q^{\pi_q}} = \pi_q(i_{f_q})$ for each $q$. Let $c(h) = i_h$ for $h \in H$ and $c(g) = 1$ for $g \notin H$. Then $c$ lies in each $K_{f_q, \pi_q}$.

Each factor $[n_f]$ is finite and discrete, so it is compact and Hausdorff. By Tychonoff's theorem (@thm:tych-tychonoff), $X$ is compact. By @thm:tcpt-fip, some $c \in X$ lies in every $K_{f, \pi}$. Then $\xi_c$ is a minion homomorphism $C \to \mathcal{J}_{\{0, 1\}}$.

(b) implies (a). Let $\Sigma$ hold in $\operatorname{Clo}(A)$ and fail in $\mathcal{J}_{\{0, 1\}}$. The empty set holds in every clone, so $\Sigma$ is not empty. Let $\varphi_1, \dots, \varphi_r$ be the symbols that occur in $\Sigma$, of arities $n_1, \dots, n_r$, and let $g_1, \dots, g_r \in \operatorname{Clo}(A)$ satisfy $\Sigma$. Put $T = g_1 \star \dots \star g_r$. It lies in $\operatorname{Clo}(A)$, and it is idempotent, since $A$ is an idempotent algebra. We find a Taylor identity for each coordinate $c = (c_1, \dots, c_r)$ of $T$.

The projections $p^{n_1}_{c_1}, \dots, p^{n_r}_{c_r}$ on $\{0, 1\}$ do not satisfy $\Sigma$. So they fail some member of $\Sigma$, say
$$ \varphi_L(x_{\alpha(1)}, \dots, x_{\alpha(n_L)}) \approx \varphi_R(x_{\beta(1)}, \dots, x_{\beta(n_R)}) , $$
with $\alpha \colon [n_L] \to [k]$ and $\beta \colon [n_R] \to [k]$. By @eq:cln-projection-minor, $a = \alpha(c_L)$ and $b = \beta(c_R)$ differ. Define $e \colon [k] \to \{x, y\}$ by $e(a) = x$ and $e(l) = y$ for $l \neq a$. For each coordinate $d$ of $T$, put
$$ u_d = e(\alpha(d_L)), \qquad v_d = e(\beta(d_R)) . $$
Then $u_c = e(a) = x$ and $v_c = e(b) = y$. We show that $T(u) = T(v)$ holds in $A$ for all values of $x$ and $y$. Fix $x, y \in A$, and let $z_l \in A$ be the value of $e(l)$ for $l \in [k]$. The tuple $u$ has $u_d = w_{d_L}$, where $w_i = z_{\alpha(i)}$ for $i \in [n_L]$. By @lem:cln-collapse with $j = L$, $T(u) = g_L(w) = g_L^\alpha(z)$. In the same way, $T(v) = g_R^\beta(z)$. The operations $g_L$ and $g_R$ satisfy the identity, so $g_L^\alpha = g_R^\beta$, and $T(u) = T(v)$.

So $T$ is a Taylor operation in $\operatorname{Clo}(A)$, and $A$ has a Taylor term.
:::

The step from (c) to (b) uses a form of choice. The proof of @thm:tych-tychonoff in G1 uses the ultrafilter lemma (@thm:club-ultrafilter-exists). It also chooses limits, and this step needs choice only when a factor is not Hausdorff. Here each factor is finite and discrete. So this step uses the ultrafilter lemma, and no other form of choice. The other steps use no choice. @fig:cln-taylor-compactness shows one closed set $K_{f, \pi}$.

::: figure fig:cln-taylor-compactness {fig=a14-cln-taylor-compactness width=0.8}
A point $c$ of $X = \prod_{f \in C} [n_f]$ picks one coordinate in each column. Here $f$ is ternary and $\pi = (1, 1, 2)$, so $f^\pi$ is binary. The point $c$ lies in $K_{f, \pi}$, since $c(f) = 3$ and $c(f^\pi) = 2 = \pi(3)$.
:::

Only the step from (b) to (a) uses idempotency. So (a) implies (b), (b) implies (c), and (c) implies (b) for every algebra $A$. For an algebra that is not idempotent, the idempotent reduct of @def:cln-idempotent takes its place.

::: corollary cor:cln-taylor-reduct (The idempotent reduct) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
An algebra $A$ has a Taylor term exactly when there is no minion homomorphism from the clone of its idempotent term operations to $\mathcal{J}_{\{0, 1\}}$.
:::

::: proof
Let $A_0$ be the idempotent reduct of $A$. Its clone is the clone $I$ of the idempotent term operations of $A$. A Taylor operation is idempotent, so $\operatorname{Clo}(A)$ contains one exactly when $I$ contains one. So $A$ has a Taylor term exactly when $A_0$ has one. Apply @thm:cln-taylor to the idempotent algebra $A_0$.
:::

## Projection algebras again

Let $A$ have a Taylor term. By @thm:cln-taylor, (a) implies (c) for every algebra, so there is no minion homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$. Each clone homomorphism is a minion homomorphism, so there is no clone homomorphism either. By @cor:cln-projection-algebra, $\mathsf{V}(A)$ contains no projection algebra. For idempotent varieties, Taylor proved the converse.

::: theorem thm:cln-taylor-step (Taylor's theorem with projection algebras) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $\mathcal{V}$ be a variety whose members are idempotent algebras. Then $\mathcal{V}$ has a Taylor term, a term that is a Taylor term of each member, exactly when $\mathcal{V}$ contains no projection algebra.
:::

::: proof
Let $t$ be a Taylor term of $\mathcal{V}$ of arity $n$, and let $B \in \mathcal{V}$ be a projection algebra. Then $t^B \in \operatorname{Clo}(B) = \mathcal{J}_B$ is a Taylor operation on a set with at least two elements. This contradicts @ex:cln-taylor-first (2).

The converse is a theorem of Taylor. He proves it for an idempotent variety in two steps. Each of the two conditions is equivalent to a third condition, on the groups in the variety, which this chapter does not treat [@taylor1977, Corollaries 5.2 and 5.3, p. 516]. Barto and Kozik state the result with two-element projection algebras [@bartokozik2012, Theorem 1.2, p. 5]. This book states the converse without a proof.
:::

Let $A$ be an idempotent algebra. The three conditions of @thm:cln-taylor are also equivalent to a fourth, which this book states without a proof: there is no clone homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$. The paragraph before @thm:cln-taylor-step proves that (a) gives the fourth condition. The converse goes through @cor:cln-projection-algebra, with $\mathcal{V} = \mathsf{V}(A)$, and the stated converse of @thm:cln-taylor-step. The members of $\mathsf{V}(A)$ are idempotent, since $\mathsf{V}(A)$ satisfies each identity $F(x, \dots, x) \approx x$ that $A$ satisfies (@lem:hsp-identities-preserved).

## Where Taylor terms come from

::: proposition prop:cln-taylor-sources (Sources of Taylor terms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an algebra.

1. Each Mal'cev operation and each near-unanimity operation on $A$ is a Taylor operation.
2. If $\mathsf{V}(A)$ is congruence modular, then $A$ has a Taylor term.
:::

::: proof
(1) Let $p$ be a Mal'cev operation. Then $p(a, a, a) = a$, from $p(a, b, b) = a$ with $b = a$. Each side of $p(x, y, y) \approx p(y, y, x)$ has the value $x$. Read from left to right, this identity serves the place $1$; read from right to left, it serves the place $3$. For the place $2$, both sides of $p(x, x, y) \approx p(y, y, y)$ have the value $y$. Let $m$ be a near-unanimity operation of arity $d + 1$, as in @def:jns-nu-term. It is idempotent: put $y = x$ in @eq:jns-nu. For the place $i$, take $u^i = (x, \dots, x)$, and let $v^i$ have $y$ at the place $i$ and $x$ elsewhere. Both sides have the value $x$.

(2) By @thm:mlc-day (1), $\mathsf{V}(A)$ has Day terms $m_0, \dots, m_n$, in the variables $x, y, z, u$ in this order. So $A$ satisfies @eq:mlc-day. Each $m_i$ is idempotent, by $m_i(x, y, y, x) \approx x$ with $y = x$. Let $f_i = m_i^A$, a member of the clone $I$ of the idempotent term operations of $A$. Suppose that $\xi \colon I \to \mathcal{J}_{\{0, 1\}}$ is a minion homomorphism, with $\xi(f_i) = p^4_{c_i}$.

By @lem:cln-substitution, an identity $m_i(x_{\alpha(1)}, \dots, x_{\alpha(4)}) \approx x_1$ of $A$ says $f_i^\alpha = p^2_1$, and a minion homomorphism into a projection clone keeps projections. First, $m_0 \approx x$ and $m_n \approx u$ give $f_0 = p^4_1$ and $f_n = p^4_4$, so $c_0 = 1$ and $c_n = 4$. Next, let $\alpha = (1, 2, 2, 1)$. The identity $m_i(x, y, y, x) \approx x$ gives $p^2_1 = \xi(f_i^\alpha) = \xi(f_i)^\alpha = p^2_{\alpha(c_i)}$, by @eq:cln-projection-minor. So $\alpha(c_i) = 1$, and $c_i \in \{1, 4\}$ for each $i$.

For odd $i < n$, the identity $m_i(x, y, y, u) \approx m_{i+1}(x, y, y, u)$ gives $f_i^\beta = f_{i+1}^\beta$ with $\beta = (1, 2, 2, 3)$. Its image under $\xi$ gives $\beta(c_i) = \beta(c_{i+1})$. Since $\beta(1) = 1$ and $\beta(4) = 3$ differ, $c_i = c_{i+1}$. For even $i < n$, the map $\gamma = (1, 1, 2, 2)$ has $\gamma(1) = 1 \neq 2 = \gamma(4)$, and the same argument gives $c_i = c_{i+1}$. Hence $c_0 = c_1 = \dots = c_n$, which contradicts $c_0 = 1$ and $c_n = 4$. So there is no such $\xi$, and $A$ has a Taylor term by @cor:cln-taylor-reduct.
:::

A congruence distributive variety is congruence modular, since each distributive lattice is modular. A variety with a Mal'cev term is congruence permutable (@thm:mlc-malcev), and then each congruence lattice is modular (@cor:mlc-cp-modular). A variety with a near-unanimity term is congruence distributive (@prop:jns-nu-cd), and so is a variety with a majority term (@prop:jns-majority-cd). So each of these conditions gives a Taylor term, as @fig:cln-hierarchy shows.

::: figure fig:cln-hierarchy {fig=a14-cln-hierarchy width=0.9}
Conditions on a variety $\mathsf{V}(A)$, with an arrow from each condition to one that it implies. Taylor terms sit at the bottom. Each arrow is a result of Chapters 8, 9 or 10.
:::

## Finite idempotent algebras

For a finite idempotent algebra $A$, the search for the projection algebras of @thm:cln-taylor-step can stay in $\mathsf{HS}(A)$, with no products. The next theorem gives one direction of this. Its proof uses neither finiteness nor idempotency, so this direction holds for each algebra. @rem:cln-bjk-converse states the converse.

::: theorem thm:cln-bjk (Finite idempotent algebras) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be a finite idempotent algebra with a Taylor term. Then $\mathsf{HS}(A)$ contains no projection algebra.
:::

::: proof
By the paragraph before @thm:cln-taylor-step, $\mathsf{V}(A)$ contains no projection algebra. Also $\mathsf{HS}(A) \subseteq \mathsf{V}(A)$.
:::

::: remark rem:cln-bjk-converse (The converse)
This book states the converse without a proof. Let $A$ be a finite idempotent algebra, and let $\mathsf{HS}(A)$ contain no projection algebra. Then $A$ has a Taylor term. The source is a theorem of Bulatov on finite idempotent algebras [@bulatov2017, Theorem 4, p. 8]. Here we read his theorem, and we show how its condition (2) gives a Taylor term. This is an explanation, not a proof, since it rests on the stated theorem.

Condition (3) of the theorem says that each algebra of $\mathsf{HS}(A)$ has a term operation that is not a projection. The class $\mathsf{HS}(A)$ always contains a one-element algebra, the quotient of $A$ by $A \times A$. On a one-element set each operation is a projection. So we read condition (3) for the algebras of $\mathsf{HS}(A)$ with at least two elements. Let $B$ be such an algebra. If each term operation of $B$ were a projection, then $B$ would be a projection algebra. So our hypothesis gives condition (3) in this reading.

Condition (2) says that $A$ has a weak near-unanimity term $w$ of some arity $k$. Bulatov defines a weak near-unanimity operation by the identities
$$ w(y, x, \dots, x) \approx w(x, y, x, \dots, x) \approx \dots \approx w(x, \dots, x, y) $$
[@bulatov2017, p. 6]. For $k = 1$ this list has no identity at all, and each algebra has such a term. So we read condition (2) with $k \geq 2$, as Barto and Kozik define these terms. They also ask for idempotency [@bartokozik2012, p. 5]. Here $w^A$ is idempotent, since $A$ is idempotent. Let $i \in [k]$, and pick $j \neq i$. Let $u^i$ have $y$ at the place $j$ and $v^i$ have $y$ at the place $i$, with $x$ elsewhere. Then $u^i_i = x$, $v^i_i = y$, and $w(u^i) \approx w(v^i)$ is one of the identities above. So $w$ would be a Taylor term.

Bulatov credits the equivalence of (2) and (3) to Bulatov and Jeavons, and to Maróti and McKenzie [@bulatov2017, p. 8]. This book did not open these papers. Bulatov cites the paper of Bulatov, Jeavons and Krokhin of 2005 for the hardness part of his Theorem 4 [@bulatov2017, p. 8]. Barto and Kozik credit their Theorem 1.4 to the same three authors [@bartokozik2012, Theorem 1.4, p. 6]. This book names that paper only through these two sources, and it did not open it.
:::

::: example ex:cln-star-majority (The proof on two majority operations)
Let $\operatorname{maj}$ be the majority operation on $\{0, 1\}$, and let $\Sigma$ consist of the height-one identities
$$ \varphi_j(x, y, y) \approx \varphi_j(y, x, y), \qquad \varphi_j(y, x, y) \approx \varphi_j(y, y, x) \qquad (j = 1, 2) , $$
in two ternary symbols. They hold in $\operatorname{Clo}(\operatorname{maj})$ with $\varphi_1$ and $\varphi_2$ read as $\operatorname{maj}$, since each side has the value $y$. For a projection $p^3_{c_1}$, the first identity for $\varphi_1$ fails when $c_1 = 1$ or $c_1 = 2$, and the second fails when $c_1 = 3$. The proof of @thm:cln-taylor takes $T = \operatorname{maj} \star \operatorname{maj}$, of arity $9$, with the coordinates $c = (c_1, c_2) \in [3]^2$. For $c$ it uses an identity for $\varphi_1$ that fails at $c_1$, so $L = R = 1$, and $u_d$ and $v_d$ depend only on the block $d_1$. Write $(p, q, r)$ for the tuple with the value $p$ on the first block of three, $q$ on the second and $r$ on the third. The proof returns
$$ \begin{aligned} T(x, y, y) &\approx T(y, x, y) && \text{for } c_1 = 1, \\ T(y, x, x) &\approx T(x, y, x) && \text{for } c_1 = 2, \\ T(x, y, x) &\approx T(x, x, y) && \text{for } c_1 = 3 , \end{aligned} $$
in this notation for blocks. By @lem:cln-collapse with $j = 1$, the two sides of the first identity are $\operatorname{maj}(x, y, y)$ and $\operatorname{maj}(y, x, y)$. The Go test `TestTaylor` in `examples/A14/clones` checks these three identities for $T$. The test `TestTaylorWitness` runs the whole construction of the proof on random idempotent operations on $\{0, 1, 2\}$ and checks each coordinate.
:::

The operation $T$ of the example is in fact a near-unanimity operation of arity $9$. If one argument differs from the rest, then two of the three blocks are constant, and the outer $\operatorname{maj}$ returns their value. Here the construction gives more than a Taylor operation.

::: check chk:cln-taylor

1. Is the minority operation $x \oplus y \oplus z$ on $\{0, 1\}$ a Taylor operation?
2. Compute the minor $(p^3_2)^\pi$ for the map $\pi \colon [3] \to [2]$ with $\pi(1) = \pi(2) = 2$ and $\pi(3) = 1$.
:::
