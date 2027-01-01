---
title: Solutions
---

## Check yourself

::: answer chk:clfm-opening
1. By @eq:clfm-model-groups, $\delta\chi \mapsto \chi(F)$ is an isomorphism $H^2(G, \mathbb{Z}) \to \frac16\mathbb{Z}/\mathbb{Z}$. So $\delta\chi$ is a generator exactly when $\chi(F)$ generates $\frac16\mathbb{Z}/\mathbb{Z}$, that is, when $\chi(F) = \frac16$ or $\chi(F) = \frac56$.
2. The subgroup $H$ has order $2$, so it belongs to the subextension of degree $6/2 = 3$, which is $k_3$. Restriction commutes with $\delta$, so $\operatorname{res}\delta\chi_0 = \delta(\chi_0|_H)$. Here $\chi_0(F^3) = \frac36 = \frac12$, so $\chi_0|_H$ is the nonzero character of $H$, and $\operatorname{res}\delta\chi_0$ generates $H^2(H, \mathbb{Z}) \cong \mathbb{Z}/2$.
3. By @def:tcoh-tate-low, $\widehat{H}^{-1}(G, M)$ is the kernel of $N_G$ on $M$ modulo $I_GM$. With the trivial action, $N_G$ is multiplication by $n$, with the kernel $\frac1n\mathbb{Z}/\mathbb{Z}$, and $(g - 1)m = 0$ for all $g$ and $m$. So $I_GM = 0$.
:::

::: answer chk:clfm-cup
1. By @prop:clfm-character-cup with $n = 3$ and the lift $\tilde\chi(\sigma^2) = \frac23$, we get $\overline{\sigma^2} \cup \delta\chi = 3 \cdot \frac23 + 3\mathbb{Z} = 2 + 3\mathbb{Z}$.
2. The norm $1 + \tau$ acts on $\mathbb{Z}^-$ as $x \mapsto x - x = 0$, and $I_G\mathbb{Z}^- = (\tau - 1)\mathbb{Z}^- = 2\mathbb{Z}$. So $\widehat{H}^{-1}(G, \mathbb{Z}^-) = \mathbb{Z}/2$, and $b = 1$ gives a class. Put $f(1) = 0$ and $f(\tau) = 1$. The only rule to check is $f(\tau^2) = f(\tau) + \tau f(\tau) = 1 - 1 = 0 = f(1)$, so $f$ is a crossed homomorphism. The group $G$ acts on $\mathbb{Z}^- \otimes \mathbb{Z}^-$ by $(-1)(-1) = 1$, so this module is $\mathbb{Z}$ with the trivial action, and its $\widehat{H}^0$ is $\mathbb{Z}/2$. By @eq:clfm-low, $[b] \cup [f] = -[1 \otimes f(1) + \tau 1 \otimes f(\tau)] = -[(-1) \otimes 1] = [1]$. This is the nonzero element of $\mathbb{Z}/2$.
3. Use the second sequence, $0 \to I_G \otimes A_k \to \mathbb{Z}[G] \otimes A_k \to A_k \to 0$. Its connecting map goes from degree $-3$ to degree $-2$, so it moves the class toward $0$. The induction gives $\delta\mu = \delta\mu'$ on the class, and we want $\mu = \mu'$. This step needs $\delta$ to be injective. It is, since the middle term has no Tate cohomology.
:::

::: answer chk:clfm-tate-theorem
1. Let $\sigma$ generate $G$. The classes are $u = \delta\chi$ with $\chi(\sigma) = \frac bn$ and $\gcd(b, n) = 1$, that is, the generators of $H^2(G, \mathbb{Z})$. Each subgroup $H$ is cyclic, $H^1(H, \mathbb{Z}) = \operatorname{Hom}(H, \mathbb{Z}) = 0$, and $H^2(H, \mathbb{Z})$ has order $\lvert H \rvert$ by @eq:grco-characters. So @rem:clfm-tate-generator shows that every generator $u$ satisfies the hypotheses. A class that is not a generator fails hypothesis 2 for $H = G$.
2. The module $\mathbb{Z}[G]$ is induced, so the connecting map of $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ gives $H^2(H, I_G) \cong H^1(H, \mathbb{Z})$. This group is $\operatorname{Hom}(H, \mathbb{Z})$, and it is $0$ since $H$ is finite.
3. Lift $\chi_\tau$ to $\tilde\chi(1) = 0$ and $\tilde\chi(\tau) = \frac12$. Then $\varphi(\tau, \tau) = \tilde\chi(\tau) - \tilde\chi(1) + \tilde\chi(\tau) = 1$, and $\varphi = 0$ at the other pairs. By @eq:clfm-splitting-action, $\tau x_\tau = x_1 - x_\tau + \varphi(\tau, \tau) = 1 - x_\tau$.
:::

::: answer chk:clfm-class-formations
1. By @eq:clfm-zhat-inv, $\operatorname{inv}_{K_{12}/K_2}(\delta\chi) = \chi(F_{K_2}) = \frac56$. The group $\operatorname{Gal}(K_{12}/K_2)$ has order $6$, and $\frac56$ generates $\frac16\mathbb{Z}/\mathbb{Z}$ since $\gcd(5, 6) = 1$. So $\delta\chi$ is a generator, and it is $5u_{K_{12}/K_2}$.
2. Let $\sigma = F_{K_1}$. The class $u_{K_2/K_1}$ is $\delta\chi$ with $\chi(\sigma) = \frac12$, and $u_{K_4/K_1}$ is $\delta\psi$ with $\psi(\sigma) = \frac14$. Take the lifts $\tilde\psi(\sigma^k) = \frac k4$ and $\tilde\chi(\sigma^k) = \frac{r}{2}$, with $0 \leq k < 4$ and $r$ the remainder of $k$ modulo $2$. Let $\varphi_4 = d\tilde\psi$ and $\varphi_2 = d\tilde\chi$ be the two cocycles. Then $2\tilde\psi - \tilde\chi \circ \pi$ is the cochain $c(\sigma^k) = \lfloor k/2 \rfloor$, with integer values. So $2\varphi_4 - \inf\varphi_2 = dc$, and $\inf u_{K_2/K_1} = 2u_{K_4/K_1} = [K_4 : K_2]\,u_{K_4/K_1}$.
3. The proofs of Sections 2.5 and 2.6 use Tate's theorem for every layer. Its hypothesis 2 needs $H^2(L/K)$ to be cyclic of order $[L : K]$, with a generator. An injection into $\mathbb{Q}/\mathbb{Z}$ gives only a cyclic group of some order. In @exr:clfm-qz this group is $0$.
:::

::: answer chk:clfm-reciprocity
1. By @ex:clfm-zhat-rec, $\operatorname{rec}_{K_6/K_1}(4) = 4F_{K_1} = 4 + 6\widehat{\mathbb{Z}}$. Also $\operatorname{rec}_{K_6/K_2}(4) = 4F_{K_2} = 8 + 6\widehat{\mathbb{Z}} = 2 + 6\widehat{\mathbb{Z}}$.
2. Let $a = N_{L/K}b$ with $b \in C_L$. Then the class $[a]$ in $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$ is $0$. The cup product is bilinear, so $a \cup \delta\chi = [a] \cup \delta\chi = 0 \cup \delta\chi = 0$.
3. The group $\mathbb{Q}/\mathbb{Z}$ is abelian, so each character $\chi$ is $1$ on the commutator subgroup. So the characters cannot tell apart two elements with the same image in $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. The characters of the finite abelian group $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ do separate its elements.
:::

::: answer chk:clfm-functoriality
1. With $K' = L$ and $a \in C_L$, the rule says $\operatorname{rec}_{L/K}(N_{L/K}a) = \iota\big(\operatorname{rec}_{L/L}(a)\big) = 1$, since $\operatorname{Gal}(L/L) = 1$. So the norm group lies in the kernel of $\operatorname{rec}_{L/K}$. This agrees with @thm:clfm-reciprocity.
2. The element $\sigma$ need not normalize $G_K$ or $G_L$, so it does not act on $\operatorname{Gal}(L/K)$. The group $G_\Omega$ is the intersection of the finitely many conjugates of $G_L$, so it is open and normal in $G$. Then $\Omega/K$ and $\Omega/\sigma K$ are both normal layers. Conjugation by $\sigma$ in $\Pi = G/G_\Omega$ maps $\operatorname{Gal}(\Omega/K)$ onto $\operatorname{Gal}(\Omega/\sigma K)$, and part 1 brings the result down to $L$.
3. The index of $\operatorname{Gal}(K_{12}/K_6)$ in $\operatorname{Gal}(K_{12}/K_2)$ is $3$. For an abelian group the transfer is multiplication by the index, in the additive notation. So $\operatorname{Ver}(F_{K_2}) = 3(2 + 12\widehat{\mathbb{Z}}) = 6 + 12\widehat{\mathbb{Z}} = F_{K_6}$.
:::

::: answer chk:clfm-norm-groups
1. It uses it in the index of $N_{E/K}C_E$. Since $\operatorname{Gal}(E/K)$ is abelian, $\lvert\operatorname{Gal}(E/K)^{\mathrm{ab}}\rvert = \lvert\operatorname{Gal}(E/K)\rvert = \lvert\Gamma^{\mathrm{ab}}\rvert$.
2. The index is $\lvert S_3^{\mathrm{ab}} \rvert = 2$, since the commutator subgroup of $S_3$ is the alternating group $A_3$ of order $3$.
3. The field is $E = K_3$, since $\mathcal{N}(K_3) = 3\mathbb{Z}$. It lies in $K_{12}$ since $3 \mid 12$.
:::

## Exercises

::: solution exr:clfm-graded-one
Let $m\colon \mathbb{Z}/n \otimes \mathbb{Z}/n \to \mathbb{Z}/n$ be the map $x \otimes y \mapsto xy$. It is $G$-linear, and $m \circ t = m$ for the exchange map $t$.

1. By part 2 of @prop:clfm-cup-rules with $p = q = 1$, $t_*(b \cup a) = -\,a \cup b$. We apply $m_*$, which is allowed by property 1 of @thm:clfm-cup. Since $m_*t_* = m_*$, we get $b \cup a = -\,a \cup b$ in $H^2(G, \mathbb{Z}/n)$.
2. Put $b = a$ in part 1. Then $a \cup a = -\,a \cup a$, so $2(a \cup a) = 0$. The group $H^2(G, \mathbb{Z}/n)$ is killed by $n$. When $n$ is odd, $2$ is invertible modulo $n$, so $a \cup a = 0$.
:::

::: solution exr:clfm-zhat-rec
1. By @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{12}/K_2}(5) = 5F_{K_2} = 5(2 + 12\widehat{\mathbb{Z}}) = 10 + 12\widehat{\mathbb{Z}}$.
2. The left side is $\chi(\operatorname{rec}_{K_{12}/K_2}(5))$. The right side is $\operatorname{inv}(5 \cup \delta\chi)$. By bilinearity and part 1 of @prop:clfm-cup-rules, $5 \cup \delta\chi = 5\,\delta\chi$. By @eq:clfm-zhat-inv its invariant is $5\chi(F_{K_2}) = \frac56$. So $\chi(\operatorname{rec}_{K_{12}/K_2}(5)) = \frac56$. The character $\chi$ is injective, and $\chi(5F_{K_2}) = \frac56$, so this agrees with part 1.
3. For $a \in C_{K_2} = \mathbb{Z}$, @ex:clfm-zhat-rec gives $\operatorname{rec}_{K_{12}/K_2}(a) = 2a + 12\widehat{\mathbb{Z}}$. This is $0$ exactly when $12 \mid 2a$, that is, when $a \in 6\mathbb{Z}$. The norm $N_{K_{12}/K_2}$ is multiplication by $6$, so $N_{K_{12}/K_2}C_{K_{12}} = 6\mathbb{Z}$. The two groups are equal, as @thm:clfm-reciprocity says.
:::

::: solution exr:clfm-cyclic-pairing
1. The norm $N_G$ is multiplication by $n$, which is $0$ on $\mathbb{Z}/n$. With the trivial action $I_GB = 0$. So $\widehat{H}^{-1}(G, B) = \mathbb{Z}/n$ and $\widehat{H}^0(G, A \otimes B) = (\mathbb{Z}/n)/n(\mathbb{Z}/n) = \mathbb{Z}/n$. With the trivial action, crossed homomorphisms are homomorphisms and principal ones are $0$. So $H^1(G, A) = \operatorname{Hom}(G, \mathbb{Z}/n)$, and $f \mapsto f(\sigma)$ identifies it with $\mathbb{Z}/n$.
2. By @eq:clfm-low, $[f] \cup [b] = \big[\sum_{k=0}^{n-1} f(\sigma^k)\, b\big]$. Since $f(\sigma^k) = kf(\sigma)$, the sum is $\frac{n(n-1)}{2} f(\sigma)b$ in $\mathbb{Z}/n$.
3. For $n$ odd, $\frac{n-1}{2}$ is an integer, so $\frac{n(n-1)}{2} \equiv 0$ and the pairing is zero. For $n$ even, $\frac{n(n-1)}{2} = \frac n2(n - 1) \equiv -\frac n2 \equiv \frac n2$ modulo $n$. So $[f] \cup [b] = \frac n2 f(\sigma)b$, which is $\frac n2 \neq 0$ for $f(\sigma) = b = 1$. The pairing $(x, y) \mapsto \frac n2 xy$ on $\mathbb{Z}/n$ has $2$ in its left kernel. So it identifies each group with the dual of the other exactly when $2 = 0$ in $\mathbb{Z}/n$, that is, when $n = 2$.
:::

::: solution exr:clfm-cor-res
1. By @prop:tcoh-cor-res, $\operatorname{cor} \circ \operatorname{res}$ is multiplication by $[G_K : G_{K'}] = [K' : K]$. By part 1 of @prop:clfm-fundamental-class, $\operatorname{res} u_{L/K} = u_{L/K'}$, and by part 3, $\operatorname{cor} u_{L/K'} = [K' : K]u_{L/K}$. The two ways give the same result.
2. The group $H^2(L/K')$ is cyclic, generated by $u_{L/K'} = \operatorname{res} u_{L/K}$. So $\operatorname{res}$ is surjective. Also $\operatorname{res}(ku_{L/K}) = ku_{L/K'}$, which is $0$ exactly when $[L : K'] \mid k$. So the kernel is generated by $[L : K']u_{L/K}$, and it has order $[L : K]/[L : K'] = [K' : K]$.
3. By part 3 of @prop:clfm-fundamental-class, $\operatorname{cor}(ku_{L/K'}) = k[K' : K]u_{L/K}$. This is $0$ exactly when $[L : K] \mid k[K' : K]$, that is, when $[L : K'] \mid k$, that is, when $ku_{L/K'} = 0$. So $\operatorname{cor}$ is injective. Its image is generated by $[K' : K]u_{L/K}$, and it has order $[L : K']$.
:::

::: solution exr:clfm-transfer-extreme
1. Part 2 with $K' = L$ says $\operatorname{rec}_{L/K}(N_{L/K}a) = 1$ for $a \in C_L$. This is one half of @thm:clfm-reciprocity: the norm group lies in the kernel. Part 3 says $\operatorname{rec}_{L/L}(a) = \operatorname{Ver}(\operatorname{rec}_{L/K}(a))$ in the trivial group $\operatorname{Gal}(L/L)$. Both sides are $1$. This agrees with @thm:clfm-reciprocity for $L/L$, since $N_{L/L}$ is the identity and $C_L/N_{L/L}C_L = 0$.
2. The group $S_3^{\mathrm{ab}}$ has order $2$, and $A_3$ has order $3$. Every homomorphism from a group of order $2$ to a group of order $3$ is trivial, so $\operatorname{Ver}$ is trivial. Let $a \in C_K$. Then $a \in C_{K'}$, and by part 3 of @thm:clfm-functorial, $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}(\operatorname{rec}_{L/K}(a)) = 1$. By @thm:clfm-reciprocity for $L/K'$, $a \in N_{L/K'}C_L$.
:::

::: solution exr:clfm-s3
1. The commutator subgroup of $S_3$ is $A_3$. By Section 2.7 the largest abelian subextension belongs to $\operatorname{Gal}(L/E) = A_3$, so it is $E$. By @thm:clfm-reciprocity, $[C_K : N_{L/K}C_L] = \lvert S_3^{\mathrm{ab}} \rvert = 2$.
2. By @eq:clfm-norm-tower, $N_{L/K}C_L \subseteq N_{K''/K}C_{K''}$. Let $a \in C_K$. Then $a \in C_{K''}$, and $N_{K''/K}a = \sum_t ta = 3a$, since each of the three representatives $t$ of $G_K/G_{K''}$ fixes $a$. So $3a \in N_{K''/K}C_{K''}$. The index $2$ of part 1 gives $2a \in N_{L/K}C_L \subseteq N_{K''/K}C_{K''}$. So $a = 3a - 2a \in N_{K''/K}C_{K''}$.
3. The subgroup $\operatorname{Gal}(L/K'')$ has order $2$, and it is not normal in $S_3$. So $K''/K$ is not a normal layer, and @thm:clfm-norm-limitation does not apply to it. Also the index of the norm group is not the degree here: the norm group is all of $C_K$, but $[K'' : K] = 3$.
:::

::: solution exr:clfm-splitting-c2
1. Lift $\chi_\tau$ to the cochain $\tilde\chi(1) = 0$, $\tilde\chi(\tau) = \frac12$ with values in $\mathbb{Q}$. Then $u$ is the class of $d\tilde\chi(s, t) = \tilde\chi(t) - \tilde\chi(st) + \tilde\chi(s)$. This is $1$ at $(\tau, \tau)$ and $0$ at the other three pairs. It is $0$ at all pairs $(1, s)$ and $(s, 1)$, as @def:clfm-splitting-module asks.
2. The group $G$ acts on $C = \mathbb{Z}$ with the trivial action. By @eq:clfm-splitting-action, $\tau x_\tau = x_{\tau^2} - x_\tau + \varphi(\tau, \tau) = 1 - x_\tau$, since $x_1 = 0$.
3. The matrix of $x_\tau$, $1 - x_\tau$ in the basis $1$, $x_\tau$ has the determinant $-1$. So the two elements form a basis. By part 2, $\tau x_\tau = 1 - x_\tau$ and $\tau(1 - x_\tau) = 1 - (1 - x_\tau) = x_\tau$. So $x_\tau \mapsto 1$ and $1 - x_\tau \mapsto \tau$ give a $G$-isomorphism $C(u) \to \mathbb{Z}[G]$. The module $\mathbb{Z}[G]$ is induced, so @prop:tcoh-induced-trivial gives $\widehat{H}^q(G, C(u)) = 0$ for all $q$. This agrees with step 2 of the proof of @thm:clfm-tate.
:::

::: solution exr:clfm-tate-sylow
Build $C(u)$ and the sequence @eq:clfm-splitting-sequence as in Section 2.3. Step 2 of the proof of @thm:clfm-tate for a subgroup $H$ uses only the hypotheses for $H$. So $H^1(H, C(u)) = H^2(H, C(u)) = 0$ for each subgroup $H$ of prime power order.

Let $p$ be a prime, and let $G_p$ be a Sylow $p$-subgroup of $G$. Each subgroup of $G_p$ has prime power order. So @thm:tcoh-vanishing, applied to the group $G_p$, shows that $\widehat{H}^q(G_p, C(u)) = 0$ for all $q$. By @cor:tcoh-sylow, an element of $\widehat{H}^q(G, C(u))$ whose restrictions to all $G_p$ are $0$ is itself $0$. So $\widehat{H}^q(G, C(u)) = 0$ for all $q$.

Steps 3 and 4 of the proof use only this vanishing over $G$ and the module $\mathbb{Z}[G]$. So $a \mapsto a \cup u$ is an isomorphism $\widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C)$ for all $q$. Each subgroup $H$ of $G$ satisfies the same weaker hypotheses, so the conclusion holds for $H$ as well.
:::

::: solution exr:clfm-qz
1. By @cor:tcoh-killed, $k$ kills $\widehat{H}^q(\Gamma, \mathbb{Q})$. Multiplication by $k$ is an automorphism of the module $\mathbb{Q}$, so it induces an automorphism of $\widehat{H}^q(\Gamma, \mathbb{Q})$. A map that is both $0$ and bijective exists only on the group $0$. So $\widehat{H}^q(\Gamma, \mathbb{Q}) = 0$ for all $q$, and the long exact sequence of @thm:tcoh-long-exact gives the isomorphisms $\delta\colon \widehat{H}^q(\Gamma, \mathbb{Q}/\mathbb{Z}) \to \widehat{H}^{q+1}(\Gamma, \mathbb{Z})$.
2. By part 1 and @eq:clfm-model-groups, $H^1(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong H^2(\Gamma, \mathbb{Z}) \cong \frac1k\mathbb{Z}/\mathbb{Z}$. We can see this directly: it is $\operatorname{Hom}(\Gamma, \mathbb{Q}/\mathbb{Z})$. By part 1 and @thm:tcoh-periodic, $H^2(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong H^3(\Gamma, \mathbb{Z}) \cong H^1(\Gamma, \mathbb{Z}) = \operatorname{Hom}(\Gamma, \mathbb{Z}) = 0$. So axiom 1 fails, and there is no isomorphism from $H^2(K_n/K_m) = 0$ onto $\frac1k\mathbb{Z}/\mathbb{Z}$.
3. The module $\mathbb{Q}/\mathbb{Z}$ has the cohomology of $\mathbb{Z}$, moved down by one degree, so the groups that a class formation needs in degree $2$ sit in degree $1$.
:::

::: solution exr:clfm-cup-unique
1. Multiplication by $c$ is natural, and it commutes with $\delta$. So $c\,(a \cup b)$ has properties 1 and 3. Property 2 asks that $c\,(a \otimes b) = a \otimes b$ in $\widehat{H}^0(G, A \otimes B)$ for all $G$, $A$, $B$, $a$, $b$. Take $G$ of order $m$ and $A = B = \mathbb{Z}$ with the trivial action. Then $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/m$, and $c \cdot 1 = 1$ in $\mathbb{Z}/m$ for all $m$. So $c = 1$.
2. Property 1 holds since $\cup$ and $t_*$ are natural. For property 2, $t$ sends $b \otimes a$ to $a \otimes b$, and the sign is $1$. For property 3 in the first variable, let $a \in \widehat{H}^p(G, A'')$. Property 3 of $\cup$ in its second variable, with $b$ in degree $q$, gives
$$ \delta(a \cup' b) = (-1)^{pq}\, t_*\,\delta(b \cup a) = (-1)^{pq}(-1)^q\, t_*(b \cup \delta a) = (-1)^{pq + q + (p+1)q}\, \delta a \cup' b = \delta a \cup' b , $$
since $pq + q + (p + 1)q = 2pq + 2q$ is even. Here $t_*$ commutes with $\delta$ by the naturality of the connecting map. For the second variable, let $b \in \widehat{H}^q(G, B'')$. Property 3 of $\cup$ in its first variable gives
$$ \delta(a \cup' b) = (-1)^{pq}\, t_*(\delta b \cup a) = (-1)^{pq}(-1)^{p(q+1)}\, a \cup' \delta b = (-1)^p\, a \cup' \delta b . $$
3. By the uniqueness in @thm:clfm-cup, $\cup' = \cup$. So $(-1)^{pq}\, t_*(b \cup a) = a \cup b$, which is part 2 of @prop:clfm-cup-rules.
:::

::: solution exr:clfm-zp
1. Let $U$ be an open subgroup. The groups $p^k\mathbb{Z}_p$ form a basis of neighbourhoods of $0$, so $U \supseteq p^k\mathbb{Z}_p$ for some $k$. The subgroups of $\mathbb{Z}_p/p^k\mathbb{Z}_p \cong \mathbb{Z}/p^k$ are the groups $p^j\mathbb{Z}/p^k\mathbb{Z}$ with $j \leq k$. So $U = p^j\mathbb{Z}_p$. Conversely each $p^k\mathbb{Z}_p$ is open.
2. Follow @ex:clfm-zhat with $\mathbb{Z}_p$ in place of $\widehat{\mathbb{Z}}$ and $p^l$ in place of $n$. The group $\operatorname{Gal}(K_{p^l}/K_{p^j}) = p^j\mathbb{Z}_p/p^l\mathbb{Z}_p$ is cyclic of order $p^{l-j}$, with the generator $F$. So $H^1 = 0$, and $\delta\chi \mapsto \chi(F)$ is an isomorphism onto $\frac{1}{p^{l-j}}\mathbb{Z}/\mathbb{Z}$. Inflation maps $F$ to $F$. For $j \leq j' \leq l$, the generator of $\operatorname{Gal}(K_{p^l}/K_{p^{j'}})$ is $p^{j'-j}F$, which gives axiom 3.
3. As in @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{p^l}/K_1}(a) = aF = a + p^l\mathbb{Z}_p$ for $a \in \mathbb{Z}$. The norm is multiplication by $p^l$, so the norm group of $K_{p^l}/K_1$ is $p^l\mathbb{Z}$.
4. The subgroup $\ell\mathbb{Z}$ has the index $\ell$ in $C_{K_1} = \mathbb{Z}$. By part 3 the norm groups over $K_1$ have the indices $p^l$, and no power of $p$ equals $\ell$. So $\ell\mathbb{Z}$ is not a norm group. This fills in the remark before @ex:clfm-zhat-lattice.
:::

::: solution exr:clfm-weil
The exercise is ours.

1. We compare the two products of three elements:
$$ \begin{aligned} \big((a, \sigma)(b, \tau)\big)(c, \rho) &= \big(a + \sigma b + \varphi(\sigma, \tau) + \sigma\tau c + \varphi(\sigma\tau, \rho), \sigma\tau\rho\big) , \\ (a, \sigma)\big((b, \tau)(c, \rho)\big) &= \big(a + \sigma b + \sigma\tau c + \sigma\varphi(\tau, \rho) + \varphi(\sigma, \tau\rho), \sigma\tau\rho\big) . \end{aligned} $$
They agree by @eq:clfm-cocycle. Since $\varphi(1, \tau) = \varphi(\sigma, 1) = 0$, the element $(0, 1)$ is neutral on both sides. The element $(-\sigma^{-1}a - \sigma^{-1}\varphi(\sigma, \sigma^{-1}), \sigma^{-1})$ is a right inverse of $(a, \sigma)$. A set with an associative product, a neutral element and right inverses is a group. Also $(a, 1)(b, 1) = (a + b, 1)$. The map $(a, \sigma) \mapsto \sigma$ is a homomorphism onto $\Gamma$ with the kernel $C_L \times \{1\}$.
2. We have $(0, \sigma)(a, 1) = (\sigma a, \sigma)$ and $(\sigma a, 1)(0, \sigma) = (\sigma a, \sigma)$, since $\varphi(\sigma, 1) = \varphi(1, \sigma) = 0$. So $(0, \sigma)(a, 1)(0, \sigma)^{-1} = (\sigma a, 1)$.
3. The cocycle is $d\tilde\chi$ for the lift $\tilde\chi(\sigma^k) = \frac kn$ of the character with $\chi(\sigma) = \frac1n$. So it represents $u_{K_n/K_1}$ by @eq:clfm-zhat-inv. Here $C_L = \mathbb{Z}$ with the trivial action. Let $\psi(a, \sigma^k) = na + k$. The product $(a, \sigma^k)(b, \sigma^l)$ is $(a + b + \varphi, \sigma^r)$, where $r$ is the remainder of $k + l$ modulo $n$ and $k + l = n\varphi + r$. So $\psi$ of the product is $na + nb + n\varphi + r = \psi(a, \sigma^k) + \psi(b, \sigma^l)$. Division with remainder shows that $\psi$ is bijective. So $W \cong \mathbb{Z}$, and $C_L$ becomes $n\mathbb{Z}$.
:::

::: solution exr:clfm-periodic
1. Let $g \in \widehat{H}^n(G, \mathbb{Z})$ be as in the definition, and let $H$ be a subgroup. The cup product with $g$ maps $\widehat{H}^{-n}(G, \mathbb{Z})$ onto $\widehat{H}^0(G, \mathbb{Z})$, so there is $h$ with $g \cup h = 1$. By part 3 of @prop:clfm-cup-rules, $\operatorname{res} g \cup \operatorname{res} h = \operatorname{res} 1 = 1$. By part 2, $\operatorname{res} h \cup \operatorname{res} g = \pm 1$. For an $H$-module $A$, part 1 gives $\operatorname{res} g \cup (\operatorname{res} h \cup a) = a$ and $\operatorname{res} h \cup (\operatorname{res} g \cup a) = \pm a$. So the cup product with $\operatorname{res} g$ is bijective, and $H$ has periodic cohomology.
2. Let $P = C_p \times C_p$, and suppose that $g \in \widehat{H}^n(P, \mathbb{Z})$ gives the periodicity. If $n > 0$, then $H^n(P, \mathbb{Z}) \cong \widehat{H}^0(P, \mathbb{Z}) = \mathbb{Z}/p^2$. If $n < 0$, then $H^{-n}(P, \mathbb{Z}) \cong \widehat{H}^0(P, \mathbb{Z})$ with $-n \geq 1$. In both cases a group $H^q(P, \mathbb{Z})$ with $q \geq 1$ has an element of order $p^2$. This contradicts the given fact. A group of order $p^2$ is $C_{p^2}$ or $C_p \times C_p$. By part 1 a subgroup of order $p^2$ of a periodic group is periodic, so it is $C_{p^2}$.
3. Let $Z_0 = \mathbb{Z}$, let $Z_i$ be the kernel of $F_{i-1} \to F_{i-2}$ for $1 \leq i \leq n - 1$, with $F_{-1} = \mathbb{Z}$, and let $Z_n = \mathbb{Z}$. Then the sequences $0 \to Z_{i+1} \to F_i \to Z_i \to 0$ are exact for $0 \leq i \leq n - 1$. Each $Z_i$ is a subgroup of a free abelian group, so it is free over $\mathbb{Z}$. So the sequences stay exact after $\otimes A$. Each $F_i \otimes A$ is a sum of copies of $\mathbb{Z}[G] \otimes A$, which is induced by @lem:tcoh-diagonal. So $F_i \otimes A$ has no Tate cohomology by @prop:tcoh-induced-trivial. So the connecting maps give $\widehat{H}^k(G, Z_i \otimes A) \cong \widehat{H}^{k+1}(G, Z_{i+1} \otimes A)$. The composite of the $n$ isomorphisms is $\widehat{H}^k(G, A) \cong \widehat{H}^{k+n}(G, A)$. For the sphere, the cells form free $\mathbb{Z}[G]$-modules, since $G$ permutes them freely. The only homology groups are $H_0 = \mathbb{Z}$ and $H_{n-1} = \mathbb{Z}$, with the trivial action.
4. The Sylow subgroups $C_2$ and $C_3$ of $S_3$ are cyclic, so $S_3$ has no subgroup $C_p \times C_p$. By the theorem of Cartan and Eilenberg that [@hambleton2014, Section 2] quotes, $S_3$ has periodic cohomology. Theorem 2.1 of [@hambleton2014, Section 2], due to Milnor [@milnor1957], says the following. If a finite group acts freely by homeomorphisms on a manifold that is a mod $2$ homology sphere, then each subgroup of order $2p$ is cyclic. The group $S_3$ has order $2 \cdot 3$, and it is not cyclic. So $S_3$ acts freely by homeomorphisms on no sphere, although it has periodic cohomology.
:::

::: solution exr:clfm-compute-c6
The test `ExampleGroup_Iota` of the package `examples/T6/cup` prints the two tables, with $a$ for the rows and $b$ for the columns, from $0$ to $n - 1$. For $n = 6$ the rows with $a$ even are $0\ 0\ 0\ 0\ 0\ 0$, and the rows with $a$ odd are $0\ 3\ 0\ 3\ 0\ 3$. So the value is $3ab$ modulo $6$. For $n = 5$ every value is $0$. The test also checks that the cup product with $\bar\sigma$ gives the same value as the sum $\sum_t \varphi(\sigma, t)$ of the cocycle $\varphi$.

By bilinearity $x_a \cup x_b = ab\,(x_1 \cup x_1)$. For $n = 5$, @exr:clfm-graded-one gives $x_1 \cup x_1 = 0$. For $n = 6$ it gives $2(x_1 \cup x_1) = 0$, and the table shows the value $3$, the element of order $2$ in $\mathbb{Z}/6$. By @prop:clfm-character-cup, $\bar\sigma \cup \delta\chi_\sigma = 1$. So the cup product with $\bar\sigma$ inverts the isomorphism of @prop:clfm-periodic-cup, and $x_1 \cup x_1 \neq 0$ in $H^2(C_6, \mathbb{Z}/6)$. A hand computation agrees: $\sum_{l=0}^{n-1} ab\,l = ab\frac{n(n-1)}{2}$, which is $15ab \equiv 3ab$ modulo $6$ and $10ab \equiv 0$ modulo $5$.
:::

::: solution exr:clfm-lean-zmod
The kernel part reduces to the fact that an integer maps to $0$ in `ZMod n` exactly when $n$ divides it. The surjectivity is a lemma of Mathlib. This proof was written from the Mathlib names and was not run.

```lean
import Mathlib

example (n : ℕ) :
    (Int.castAddHom (ZMod n)).ker = AddSubgroup.zmultiples (n : ℤ) ∧
      Function.Surjective (Int.castAddHom (ZMod n)) := by
  constructor
  · ext a
    simp only [AddMonoidHom.mem_ker, Int.coe_castAddHom, Int.mem_zmultiples_iff,
      ZMod.intCast_zmod_eq_zero_iff_dvd]
  · exact ZMod.intCast_surjective
```
:::
