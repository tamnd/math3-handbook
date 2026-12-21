---
title: Solutions
---

## Check yourself

::: answer chk:indr-opening
1. The elements $1$, $(1\ 2)$ and $(1\ 2\ 3)$ of $S_3$ lie in the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$ of $S_4$. So $\operatorname{Res}\chi_3 = 3, 1, 0$. This is the character of $S_3$ on $\{1, 2, 3\}$, which is $1 + \chi$.
2. A linear character is a homomorphism $G \to \mathbb{C}^{\times}$. Its restriction to $H$ is a homomorphism $H \to \mathbb{C}^{\times}$, so it is a linear character of $H$.
3. Since $|G| = 2|H|$ and $\langle \chi, \chi \rangle = 1$,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\Bigl(|G| - \sum_{g \notin H}|\chi(g)|^2\Bigr) = 2 - \frac{1}{|H|}\sum_{g \notin H}|\chi(g)|^2. $$
If $\chi(g) \ne 0$ for some $g \notin H$, the norm is less than $2$. It is a positive integer, so it is $1$, and $\operatorname{Res}\chi$ is irreducible by @thm:chor-irreducibility.
:::

::: answer chk:indr-induced
1. The class of $(1\ 2)(3\ 4)$ has $3$ elements, all in $V_4$. So the value there is $\frac{24}{4 \cdot 3} \cdot 3 = 6$. The value at $1$ is $6$, and the other classes do not meet $V_4$. So $\operatorname{Ind}1 = 6, 0, 6, 0, 0$, which is $1 + \operatorname{sgn} + 2\chi_2$.
2. If $H$ is normal and $g \notin H$, then $x^{-1}gx \notin H$ for all $x$. So each term $\psi^{\circ}(x^{-1}gx)$ is $0$.
3. No. The degree of $\operatorname{Ind}\psi$ is $2\psi(1)$, which is even.
:::

::: answer chk:indr-reciprocity
1. The only edge at $\bar\lambda$ goes to $\chi$, so $\operatorname{Ind}\bar\lambda = \chi$. The class formula gives $2$ at $1$, $\frac{6}{3 \cdot 2}(\omega^2 + \omega) = -1$ at $r$, and $0$ at the reflections.
2. If $\psi = \psi_1 + \psi_2$ with characters $\psi_1$ and $\psi_2$, then $\operatorname{Ind}\psi = \operatorname{Ind}\psi_1 + \operatorname{Ind}\psi_2$ is a sum of two characters, so it is reducible.
3. All irreducible characters $\mu$ of $G$ are linear. By reciprocity, $\langle \operatorname{Ind}\lambda, \mu \rangle_G = \langle \lambda, \operatorname{Res}\mu \rangle_H$, which is $1$ if $\operatorname{Res}\mu = \lambda$ and $0$ otherwise. So $\operatorname{Ind}\lambda$ is the sum of the $\mu$ with $\operatorname{Res}\mu = \lambda$, and its degree $[G : H]$ is their number.
:::

::: answer chk:indr-permutation
1. The element $(1\ 2)$ fixes $\{\{1, 2\}, \{3, 4\}\}$ and exchanges the pairs $\{\{1, 3\}, \{2, 4\}\}$ and $\{\{1, 4\}, \{2, 3\}\}$. So the stabilizer has $2$ orbits, and the rank is $2$ by @prop:indr-rank.
2. The stabilizer of a point is trivial, so it has $n$ orbits on $C_n$, and the rank is $n$. Also $\pi = n, 0, \dots, 0$ and $\langle \pi, \pi \rangle = n^2/n = n$.
3. The group is transitive on the $n(n - 1)$ ordered pairs of distinct points. The size of an orbit divides $|G|$ by the orbit-stabilizer theorem.
:::

::: answer chk:indr-tables
1. The class of $(1\ 2)(3\ 4)$ does not meet $C_3$. The class of $(1\ 2\ 3)$ in $A_4$ has $4$ elements and meets $C_3$ in $(1\ 2\ 3)$ only, so the value there is $\frac{12}{3 \cdot 4} = 1$, and the same holds for $(1\ 3\ 2)$. So $\operatorname{Ind}1 = 4, 0, 1, 1 = 1 + \psi$.
2. The subgroup $\langle i \rangle$ is abelian of index $2$, so each degree is at most $2$. With $8 = \sum \chi(1)^2$ and $5$ classes, the degrees are $1, 1, 1, 1, 2$.
3. Both are $4$ at $1$ and $0$ outside $T$. On the translations, the values are $\frac{20}{5 \cdot 4}$ times the sum of $\zeta^{2b}$ over $b \ne 0$, which is $\zeta^2 + \zeta^4 + \zeta + \zeta^3 = -1$.
:::

::: answer chk:indr-artin-brauer
1. In $E = C \times P$, the cyclic factor $C$ commutes with $C$ and with $P$, so it is central. The center of $S_3$ is trivial, so $C = 1$ and $S_3 = P$ would be a $p$-group. But $|S_3| = 6$.
2. At $1, g, g^2, g^3$, $\theta_{C_4} = 0, 4, 0, 4$, and $2 - 2\lambda_2 = 2 - 2, 2 + 2, 2 - 2, 2 + 2$.
3. $\operatorname{Ind}$ sends a character to a character, the character of the induced representation, and it is linear. So it sends a difference of characters to a difference of characters.
:::

::: answer chk:indr-functions
1. For $H = G$, $f(x) = \sigma(x)f(1)$, so $f$ is determined by $f(1)$, and each $w \in W$ gives such an $f$. Also $(g \cdot f)(1) = f(g) = \sigma(g)f(1)$, so $f \mapsto f(1)$ commutes with $G$.
2. $\dim F = [G : H]\dim W = 3$.
3. A fixed $f$ has $f(xg) = f(x)$ for all $x, g$, so it is constant, and the constants lie in $F$. The fixed space has dimension $1 = \langle \pi, 1 \rangle$.
:::

## Exercises

::: solution exr:indr-c3-trivial
The value at $1$ is $2$. At $r$, the class $\{r, r^2\}$ lies in $C_3$, and the value is $\frac{6}{3 \cdot 2}(1 + 1) = 2$. At the reflections it is $0$. So $\operatorname{Ind}1 = 2, 0, 2 = 1 + \operatorname{sgn}$. In @fig:indr-reciprocity, the edges at $1 \in \operatorname{Irr}(C_3)$ go to $1$ and $\operatorname{sgn}$.
:::

::: solution exr:indr-regular
For $H = 1$, $\operatorname{Ind}1(g) = \sum_{x \in G}1^{\circ}(x^{-1}gx)$, which is $|G|$ for $g = 1$ and $0$ otherwise. This is $\chi_{\mathrm{reg}}$. By reciprocity, $\langle \operatorname{Ind}_1^G 1, \chi \rangle_G = \langle 1, \operatorname{Res}\chi \rangle_1 = \chi(1)$.
:::

::: solution exr:indr-s4-d4
In $S_4$, $r^2 = (1\ 3)(2\ 4)$ and $(1\ 2)(3\ 4)$ are double transpositions, $r$ is a $4$-cycle and $(1\ 3)$ is a transposition. So the restrictions are
$$ 1 \mapsto 1, \quad \operatorname{sgn} \mapsto 1, 1, -1, -1, 1 = \lambda_3, \quad \chi_2 \mapsto 2, 2, 0, 0, 2 = 1 + \lambda_3, $$
$$ \chi_3 \mapsto 3, -1, -1, 1, -1 = \rho + \lambda_2, \qquad \chi_3' \mapsto 3, -1, 1, -1, -1 = \rho + \lambda_1. $$
Reciprocity reads the same multiplicities from the side of $D_4$:
$$ \operatorname{Ind}1 = 1 + \chi_2, \quad \operatorname{Ind}\lambda_1 = \chi_3', \quad \operatorname{Ind}\lambda_2 = \chi_3, \quad \operatorname{Ind}\lambda_3 = \operatorname{sgn} + \chi_2, \quad \operatorname{Ind}\rho = \chi_3 + \chi_3'. $$
The degrees are $3, 3, 3, 3, 6$, which is $[S_4 : D_4] = 3$ times the degrees in $D_4$.
:::

::: solution exr:indr-gl2-lines
Each line of $\mathbb{F}_2^2$ has one nonzero vector, so the $3$ lines are the $3$ nonzero vectors. A matrix that fixes all of them fixes a basis, so it is $I$, and the action is faithful. Since $|\mathrm{GL}_2(\mathbb{F}_2)| = (4 - 1)(4 - 2) = 6$, the action is an isomorphism onto $S_3$. Then $\pi = 3, 1, 0$ and $\pi - 1 = 2, 0, -1 = \chi$.
:::

::: solution exr:indr-transitivity-modules
Define $\Phi(g \otimes (h \otimes w)) = gh \otimes w$. The expression is balanced over $\mathbb{C}[K]$ in the inner tensor product and over $\mathbb{C}[H]$ in the outer one: $gh' \otimes (h \otimes w)$ and $g \otimes (h'h \otimes w)$ both go to $gh'h \otimes w$. So $\Phi$ is well defined, and it commutes with $G$. The map $\Phi'(g \otimes w) = g \otimes (1 \otimes w)$ is also well defined, since $gk \otimes (1 \otimes w) = g \otimes (k \otimes w) = g \otimes (1 \otimes kw)$. Then $\Phi\Phi' = 1$, and $\Phi'\Phi(g \otimes (h \otimes w)) = gh \otimes (1 \otimes w) = g \otimes (h \otimes w)$. For characters, the claim also follows from @prop:indr-transitivity and @cor:chor-determines.
:::

::: solution exr:indr-push-pull-modules
Let $\Phi(g \otimes (w \otimes v)) = (g \otimes w) \otimes gv$. For $h \in H$, $gh \otimes (w \otimes v)$ and $g \otimes (hw \otimes hv)$ both go to $(gh \otimes w) \otimes ghv$, so $\Phi$ is well defined. It commutes with $G$: the element $g'$ sends $g \otimes (w \otimes v)$ to $g'g \otimes (w \otimes v)$, and $\Phi$ sends this to $(g'g \otimes w) \otimes g'gv = g'\bigl((g \otimes w) \otimes gv\bigr)$. It is onto, since $(g_i \otimes w) \otimes v = \Phi(g_i \otimes (w \otimes g_i^{-1}v))$. Both sides have the dimension $[G : H]\dim W\dim V$, so $\Phi$ is an isomorphism. Its character form is @prop:indr-push-pull.
:::

::: solution exr:indr-rank-reciprocity
The element $g$ fixes $\pi_X(g)\pi_Y(g)$ points of $X \times Y$. The values are integers, so $\langle \pi_X, \pi_Y \rangle = \frac{1}{|G|}\sum_g \pi_X(g)\pi_Y(g)$, which is the number of orbits on $X \times Y$ by Burnside's lemma. With $\pi_X = \operatorname{Ind}_H^G 1$, reciprocity gives $\langle 1, \operatorname{Res}\pi_Y \rangle_H$, the number of orbits of $H$ on $Y$. For the points and the edges of $S_4$, $\frac{1}{24}(4 \cdot 6 + 6 \cdot 2 \cdot 2) = 2$. The stabilizer $S_3$ of the point $4$ has the orbits "edges through $4$" and "edges not through $4$" on the edges.
:::

::: solution exr:indr-dihedral
The commutator $srs^{-1}r^{-1} = r^{-2}$ generates $\langle r^2 \rangle$, which is normal, and $D_n/\langle r^2 \rangle$ has order $4$ with all squares trivial. So the four linear characters send $r$ and $s$ to $\pm 1$ independently, by @prop:rgal-linear-abelianization. By Section 5.5, $\operatorname{Ind}\lambda_k$ has norm $1$ exactly when $2k \not\equiv 0$, that is, for $k \ne 0, n/2$. For $1 \le k < l \le n/2 - 1$, reciprocity gives $\langle \operatorname{Ind}\lambda_k, \operatorname{Ind}\lambda_l \rangle = \langle \lambda_k, \lambda_l + \lambda_{-l} \rangle = 0$, since $k \not\equiv \pm l$. So these $n/2 - 1$ characters of degree $2$ are distinct. Since $4 + 4(n/2 - 1) = 2n$, the list is complete by @cor:chor-sum-squares.
:::

::: solution exr:indr-affine-p
The translations form a normal subgroup $T \cong C_p$ with $F/T \cong (\mathbb{Z}/p)^{\times}$, cyclic of order $p - 1$. Conjugating $x \mapsto x + b$ by $x \mapsto cx$ gives $x \mapsto x + cb$, so the nontrivial translations form one class, and the commutators fill $T$. So $F$ has $p - 1$ linear characters. A map $x \mapsto ax + b$ with $a \ne 1$ fixes $b/(1 - a)$ and is conjugate to $x \mapsto ax$. Its centralizer is $\{x \mapsto a'x\}$, so its class has $p$ elements, the maps $x \mapsto ax + b$. This gives $1 + 1 + (p - 2) = p$ classes, and one more irreducible character, of degree $d$ with $p(p - 1) = (p - 1) + d^2$, so $d = p - 1$. Let $\theta(x \mapsto x + b) = \zeta^b$ with $\zeta = e^{2\pi i/p}$. Then $\operatorname{Ind}_T\theta$ is $p - 1$ at $1$, $\frac{p(p - 1)}{p(p - 1)}\sum_{b \ne 0}\zeta^b = -1$ on the translations, and $0$ elsewhere. Its norm is $\frac{(p - 1)^2 + (p - 1)}{p(p - 1)} = 1$.
:::

::: solution exr:indr-q8
The classes are $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ and $\{\pm k\}$. The quotient $Q_8/\{\pm 1\}$ has order $4$ and all its squares are trivial, so it is $V_4$. Its four characters give $1, 1, \pm 1, \pm 1, \pm 1$ with the product of the last three equal to $1$. Let $\lambda(i) = i$ on $\langle i \rangle$. The class formula gives $\operatorname{Ind}\lambda = 2, -2, 0, 0, 0$: at $-1$ the value is $\frac{8}{4 \cdot 1}\lambda(-1) = -2$, and at $\pm i$ it is $\frac{8}{4 \cdot 2}(i - i) = 0$. Its norm is $\frac{1}{8}(4 + 4) = 1$, and $4 + 4 = 8$ completes the table.
:::

::: solution exr:indr-compute
The test `TestS5Pairs` in `examples/A8/induce/induce_test.go` does this. It extends each permutation of the points to the $10$ pairs, builds $S_5$ with `Closure`, and calls `PermRank` on the points and on the pairs. On the classes of the types $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ and $5$, of sizes $1, 10, 20, 15, 30, 20, 24$, the pairs give $\pi = 10, 4, 1, 2, 0, 1, 0$, and
$$ \langle \pi, \pi \rangle = \tfrac{1}{120}(100 + 160 + 20 + 60 + 20) = 3. $$
With $\chi_4 = 4, 2, 1, 0, 0, -1, -1$, $\langle \pi, \chi_4 \rangle = \frac{1}{120}(40 + 80 + 20 - 20) = 1$. So $\chi_5 = \pi - 1 - \chi_4 = 5, 1, -1, 1, -1, 1, 0$, with the norm $\frac{1}{120}(25 + 10 + 20 + 15 + 30 + 20) = 1$. The test checks that $1$, $\chi_4$ and $\chi_5$ are orthonormal. For $A_5$, the test `TestA5SixPoints` finds the $6$ subgroups of order $5$, lets $A_5$ act on them by conjugation, and finds the rank $2$, so the action is doubly transitive by @thm:indr-doubly-transitive.
:::

::: solution exr:indr-lean-char-tensor
```lean
import Mathlib.RepresentationTheory.Character

example {k G V W : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [AddCommGroup W] [Module k W] [FiniteDimensional k V] [FiniteDimensional k W]
    (ρ : Representation k G V) (σ : Representation k G W) (g : G) :
    (ρ.tprod σ).character g = ρ.character g * σ.character g := by
  rw [Representation.char_tensor, Pi.mul_apply]
```
The lemma `Representation.char_tensor` states the equality of functions, $\chi_{\rho \otimes \sigma} = \chi_\rho \cdot \chi_\sigma$. `Pi.mul_apply` evaluates the product of two functions at $g$.
:::

::: solution exr:indr-doubly-transitive-commutant
Let $P_g$ be the permutation matrix of $g$. Then $(P_gTP_g^{-1})_{gx, gy} = T_{x, y}$, so $T$ commutes with all $P_g$ exactly when $T_{gx, gy} = T_{x, y}$. Such a $T$ is constant on each orbit of $G$ on $X \times X$. The indicator matrices of the $r$ orbits are a basis, so the space has dimension $r$. By @prop:chor-hom-dim, this dimension is $\dim \operatorname{End}_G(\mathbb{C}X) = \langle \pi, \pi \rangle$.
:::

::: solution exr:indr-artin-span
Let $\varphi$ be a class function with $\langle \varphi, \operatorname{Ind}_A\lambda \rangle_G = 0$ for all such $A$ and $\lambda$. By reciprocity, $\langle \operatorname{Res}_A\varphi, \lambda \rangle_A = 0$ for each linear character $\lambda$ of $A$. These characters are a basis of the class functions of $A$ (@thm:chor-basis and @thm:rgal-abelian-degree-one), so $\operatorname{Res}_A\varphi = 0$. Each $g$ lies in the cyclic subgroup $\langle g \rangle$, so $\varphi(g) = 0$. The orthogonal complement of the span is $0$, so the span is all class functions.
:::

::: solution exr:indr-function-character
The cosets $Hg_i^{-1}$ cover $G$ without overlap, so $F = \bigoplus_i F_i$, and $f \mapsto f(g_i^{-1})$ identifies $F_i$ with $W$. The function $g \cdot f$ is supported on $(\text{support of } f)g^{-1}$, so $g$ maps $F_i$ to $F_j$ with $Hg_i^{-1}g^{-1} = Hg_j^{-1}$, that is, $gg_iH = g_jH$. Only the $F_i$ with $g_i^{-1}gg_i \in H$ add to the trace. For them,
$$ (g \cdot f)(g_i^{-1}) = f\bigl((g_i^{-1}gg_i)g_i^{-1}\bigr) = \sigma(g_i^{-1}gg_i)f(g_i^{-1}), $$
so the trace on $F_i$ is $\psi(g_i^{-1}gg_i)$. The sum is $\sum_i \psi^{\circ}(g_i^{-1}gg_i) = \operatorname{Ind}\psi(g)$.
:::

::: solution exr:indr-normal-restriction
For $h \in H$, every $x^{-1}hx$ lies in $H$. Write $x = g_iy$ with $y \in H$. Then
$$ \operatorname{Ind}\psi(h) = \frac{1}{|H|}\sum_i\sum_{y \in H}\psi(y^{-1}g_i^{-1}hg_iy) = \sum_i \psi(g_i^{-1}hg_i) = \sum_i \psi^{g_i}(h). $$
Each $\psi^g$ is an irreducible character of $H$, with the norm of $\psi$, and $\psi^{gy} = \psi^g$ for $y \in H$. So, by reciprocity, $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle = \langle \psi, \sum_i \psi^{g_i} \rangle$ is the number of cosets $gH$ with $\psi^g = \psi$. It is $1$ exactly when $\psi^g \ne \psi$ for all $g \notin H$. In $D_n$, $\lambda_k^s = \lambda_{-k}$, which differs from $\lambda_k$ exactly when $2k \not\equiv 0$. In $F_{20}$, conjugation by $x \mapsto ax$ sends $\theta$ to $b \mapsto \zeta^{b/a}$, which differs from $\theta$ for $a \ne 1$.
:::

::: solution exr:indr-brauer-reduction
1. $V$ is closed under sums and negatives. For $\chi \in R(G)$, @prop:indr-push-pull gives $\chi \cdot \operatorname{Ind}_E\varphi = \operatorname{Ind}_E(\varphi \cdot \operatorname{Res}\chi)$, and $\varphi \cdot \operatorname{Res}\chi \in R(E)$.
2. A cyclic group $A$ is elementary for each prime $p$: it is the product of its Sylow $p$-subgroup and a cyclic group of order prime to $p$. The proof of @thm:indr-artin writes $|G| \cdot 1 = \sum_A \operatorname{Ind}_A\theta_A$ with $\theta_A \in R(A)$.
3. No prime $p$ divides all of $|G|$ and the $m_p$, since $p \nmid m_p$ when $p$ divides $|G|$. So integers $a$ and $b_p$ exist with $a|G| + \sum_p b_pm_p = 1$, and $1 = a|G| \cdot 1 + \sum_p b_pm_p \cdot 1 \in V$. An ideal that contains $1$ is $R(G)$.
4. Each $\varphi \in R(E)$ is an integer combination of irreducible characters of $E$, each of the form $\operatorname{Ind}_{E'}^E\lambda$. A subgroup $E'$ of an elementary group is elementary. By @prop:indr-transitivity, $\operatorname{Ind}_E^G\operatorname{Ind}_{E'}^E\lambda = \operatorname{Ind}_{E'}^G\lambda$. So each character of $G$ is an integer combination as in @thm:indr-brauer. The hard part of Brauer's proof is the existence of the $m_p$ [@serre1977, Chapter 10].
:::

::: solution exr:indr-frobenius-1898
1. For $\chi \in \operatorname{Irr}(G)$, $\langle \operatorname{Ind}\psi, \chi \rangle = \langle \psi, \operatorname{Res}\chi \rangle_H$, an integer at least $0$, since both are characters of $H$ (@cor:chor-multiplicity). By @thm:chor-basis, $\operatorname{Ind}\psi = \sum_\chi \langle \operatorname{Ind}\psi, \chi \rangle\chi$, and this is a character of degree $[G : H]\psi(1) > 0$.
2. $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\bigl(|G| - \sum_{g \notin H}|\chi(g)|^2\bigr) = [G : H] - \frac{1}{|H|}\sum_{g \notin H}|\chi(g)|^2$. Equality holds exactly when $\chi(g) = 0$ for all $g \notin H$.
3. $\chi_2 = 2, 0, 2, -1, 0$ is $0$ at the odd permutations. Its restriction $\lambda + \bar\lambda$ has the norm $2 = [S_4 : A_4]$.
:::
