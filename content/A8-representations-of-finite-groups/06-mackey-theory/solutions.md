---
title: Solutions
---

## Check yourself

::: answer chk:mck-opening
1. Since $C_3$ is normal, $C_3gC_3 = gC_3C_3 = gC_3$. So the double cosets are the two cosets $C_3$ and $(1\ 2)C_3$.
2. Both double cosets have $12$ elements. For $g = 1$, $H \cap Y = \{1, (1\ 2)\}$, so $|HY| = 6 \cdot 4/2 = 12$. The other double coset has the remaining $12$ elements.
3. The double coset of $1$ is $HK$. There is one double coset exactly when it is all of $G$.
:::

::: answer chk:mck-formula
1. Here $K \backslash G / 1$ is the set of the right cosets $Ks$, and $K_s = 1$. So $\operatorname{Res}_K\chi_{\mathrm{reg}} = [G : K]\operatorname{Ind}_1^K 1$, which is $[G : K]$ times the regular character of $K$.
2. Since $H$ is normal, $HsH = sH$ and $H_s = H \cap sHs^{-1} = H$. Each term is $\operatorname{Ind}_H^H{}^s\psi = {}^s\psi$, one for each coset $sH$.
3. There are two double cosets $S_3 \backslash S_4 / Y$ (Section 6.1, check question 2). Each term is $\langle 1, 1 \rangle = 1$, so the answer is $2$. Indeed $\operatorname{Ind}_Y 1 = 1 + \chi_2 + \chi_3$ and $\operatorname{Ind}_{S_3}1 = 1 + \chi_3$.
:::

::: answer chk:mck-criterion
1. Here $H$ is normal, and the elements outside $H$ form one coset $sH$. Since ${}^{sh}\psi = {}^s({}^h\psi) = {}^s\psi$ for $h \in H$, the test of @prop:mck-normal-criterion for one $s$ covers all of them.
2. In $D_6$, ${}^s\lambda_k = \lambda_{-k}$, and $\lambda_{-k} \ne \lambda_k$ exactly when $2k \not\equiv 0 \pmod 6$. So $\operatorname{Ind}\lambda_k$ is irreducible for $k = 1, 2, 4, 5$, and reducible for $k = 0, 3$.
3. Take $s \notin H$. On $H_s$ both restrictions in condition 2 are the trivial character, so they are not disjoint.
:::

::: answer chk:mck-clifford
1. Each irreducible character of an abelian group is linear, so $\theta(1) = 1$.
2. With $\lambda_1(r) = i$ and $srs^{-1} = r^{-1}$, ${}^s\lambda_1(r) = \lambda_1(r^{-1}) = -i$. So ${}^s\lambda_1 \ne \lambda_1$, and $I_{D_4}(\lambda_1) = C_4$.
3. By @cor:mck-index-two, $\chi$ splits exactly when it is $0$ outside $A_3$. This holds for the character $2, 0, -1$ of degree $2$, which restricts to the two linear characters of $A_3$ other than $1$. The characters $1$ and $\operatorname{sgn}$ stay irreducible.
:::

::: answer chk:mck-little-group
1. Write $D_4 = C_4 \rtimes \langle s \rangle$. The orbits on $\hat C_4$ are $\{\lambda_0\}$, $\{\lambda_2\}$ and $\{\lambda_1, \lambda_3\}$. The two fixed characters have the little group $C_2$, and give $4$ linear characters. The pair gives one character of degree $2$.
2. Here $H$ fixes each $\lambda \in \hat A$. Each orbit is one character $\lambda$ with the little group $H$, so the irreducible characters are the products $\lambda\rho$, with $\lambda \in \hat A$ and $\rho \in \operatorname{Irr}(H)$.
3. It has $q$ irreducible characters. Conjugation by $x \mapsto x + c$ sends $x \mapsto ax + b$ to $x \mapsto ax + b + (1 - a)c$, and conjugation by $x \mapsto dx$ sends it to $x \mapsto ax + db$. So the classes are $\{1\}$, the $q - 1$ translations other than $1$, and for each $a \ne 1$ the $q$ maps with this $a$. That is $1 + 1 + (q - 2) = q$ classes.
:::

::: answer chk:mck-gl2
1. $|B| = q(q - 1)^2 = 36$, $|T| = (q - 1)^2 = 9$ and $|U| = q = 4$, and $9 \cdot 4 = 36$.
2. The fixed lines are $\langle e_1 \rangle$, with the eigenvalue $a$, and $\langle e_2 \rangle$, with the eigenvalue $b$. Since $\det = ab$, $W(\alpha, \beta) = \alpha(a)\beta(b) + \alpha(b)\beta(a)$.
3. There are $q(q - 1)/2 = 6$ cuspidal characters, each of degree $q - 1 = 3$.
:::

## Exercises

::: solution exr:mck-s3-double-cosets
The double coset of $1$ is $H$, with $2$ elements, and $|H| \cdot |H|/|H \cap H| = 2$. For $g = (1\ 3)$, $H \cap gHg^{-1} = \{1, (1\ 2)\} \cap \{1, (2\ 3)\} = 1$, so $|HgH| = 4$. It is the complement $\{(1\ 3), (2\ 3), (1\ 2\ 3), (1\ 3\ 2)\}$ of $H$. So there are two double cosets, with $2 + 4 = 6$ elements.
:::

::: solution exr:mck-a4-inertia
Conjugation by $(1\ 2\ 3)$ permutes the three characters other than $1$ cyclically (Section 6.4). So $A_4/V_4 \cong C_3$ moves $\mu$, and $I_{A_4}(\mu) = V_4$. By @prop:mck-normal-criterion, $\operatorname{Ind}\mu$ is irreducible, and its degree is $[A_4 : V_4] = 3$.
:::

::: solution exr:mck-gl2-order
The first column is one of the $8$ nonzero vectors, and the second column is one of the $9 - 3 = 6$ vectors off the line of the first. So $|G| = 48$. Also $|B| = q(q - 1)^2 = 12$, and there are $q + 1 = 4 = 48/12$ lines. By @thm:mck-gl2-degrees there are $2$ characters of degree $1$, $2$ of degree $3$, $1$ of degree $4$ and $3$ of degree $2$. As a check, $2 + 18 + 16 + 12 = 48$.
:::

::: solution exr:mck-s4-s3
The map $gS_3 \mapsto g(4)$ matches $S_4/S_3$ with $\{1, 2, 3, 4\}$, so the double cosets match the orbits $\{4\}$ and $\{1, 2, 3\}$ of $S_3$. They are $S_3$, with $6$ elements, and $S_3(3\ 4)S_3$, with $6 \cdot 6/2 = 18$ elements, since $S_3 \cap (3\ 4)S_3(3\ 4) = \{1, (1\ 2)\}$. The formula gives
$$ \operatorname{Res}_{S_3}\operatorname{Ind}_{S_3}^{S_4}1 = 1 + \operatorname{Ind}_{\{1, (1\ 2)\}}^{S_3}1 = 2 \cdot 1 + \chi, $$
with the values $4, 2, 1$ at $1$, $(1\ 2)$ and $(1\ 2\ 3)$. These are the numbers of fixed points of these elements on $\{1, 2, 3, 4\}$.
:::

::: solution exr:mck-size-fibers
The map is onto. Let $h'gk' = hgk$. Then $h^{-1}h' = g(kk'^{-1})g^{-1}$, so $x = h^{-1}h'$ lies in $H \cap gKg^{-1}$. Conversely, each $x \in H \cap gKg^{-1}$ gives the pair $(hx, g^{-1}x^{-1}gk)$, which maps to $hxg \cdot g^{-1}x^{-1}gk = hgk$. These two rules are inverse to each other. So each fiber has $|H \cap gKg^{-1}|$ elements, and $|H|\,|K| = |HgK| \cdot |H \cap gKg^{-1}|$.
:::

::: solution exr:mck-normal-norm
By reciprocity and check question 2 of Section 6.2,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \operatorname{Res}_H\operatorname{Ind}\psi, \psi \rangle_H = \sum_{sH \in G/H}\langle {}^s\psi, \psi \rangle_H. $$
If $\psi$ is irreducible, so is each ${}^s\psi$, and the term is $1$ when ${}^s\psi = \psi$ and $0$ otherwise (@thm:chor-orthogonality). The cosets with ${}^s\psi = \psi$ are the cosets of $H$ in $I_G(\psi)$. So the norm is $[I_G(\psi) : H]$, and it is $1$ exactly when $I_G(\psi) = H$. If $\psi$ is reducible, the term for $sH = H$ is $\langle \psi, \psi \rangle \ge 2$, and the other terms are at least $0$ (@cor:chor-multiplicity). So $\operatorname{Ind}\psi$ is reducible. With @thm:chor-irreducibility, this proves @prop:mck-normal-criterion.
:::

::: solution exr:mck-rank-pairs
The rank is $\langle \pi, \pi \rangle$ for $\pi = \operatorname{Ind}_H^G 1$ (@prop:indr-rank). By @cor:mck-intertwining with $K = H$ and $\psi = \varphi = 1$, each term is $\langle 1, 1 \rangle = 1$, so the rank is $|H \backslash G / H|$. For $S_n$ on pairs, let $H = S_2 \times S_{n-2}$ fix the pair $\{1, 2\}$. The double cosets match the orbits of $H$ on the pairs. A pair meets $\{1, 2\}$ in $2$, $1$ or $0$ points, and $H$ is transitive on the pairs of each kind. For $n \ge 4$ all three kinds occur, so the rank is $3$.
:::

::: solution exr:mck-affine-seven
The group has order $42$. By check question 3 of Section 6.5, the classes are $\{1\}$, the $6$ translations other than $1$, and for each $a \in \{3, 2, 6, 4, 5\}$ the $7$ maps $x \mapsto ax + b$. The sizes are $1, 6, 7, 7, 7, 7, 7$. The element $3$ generates $(\mathbb{Z}/7)^{\times}$, with $3^k = 3, 2, 6, 4, 5$ for $k = 1, \dots, 5$. Let $\omega = e^{2\pi i/6}$. By @prop:mck-affine-group the table is

| | $1$ | $x + b$ | $3x + b$ | $2x + b$ | $6x + b$ | $4x + b$ | $5x + b$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\chi_j$ | $1$ | $1$ | $\omega^j$ | $\omega^{2j}$ | $\omega^{3j}$ | $\omega^{4j}$ | $\omega^{5j}$ |
| $\psi_6$ | $6$ | $-1$ | $0$ | $0$ | $0$ | $0$ | $0$ |

for $j = 0, \dots, 5$. For $j \ne j'$, $42\langle \chi_j, \chi_{j'} \rangle = 1 + 6 + 7\sum_{k=1}^{5}\omega^{(j - j')k} = 7 - 7 = 0$. Also $42\langle \chi_j, \psi_6 \rangle = 6 - 6 = 0$, $42\langle \psi_6, \psi_6 \rangle = 36 + 6 = 42$, and $42\langle \chi_j, \chi_j \rangle = 7 + 35 = 42$.
:::

::: solution exr:mck-steinberg-norm
Sum $|\mathrm{St}|^2$ times the class sizes over the four families of the table in Section 6.6:
$$ |G|\,\langle \mathrm{St}, \mathrm{St} \rangle = (q - 1)q^2 + \frac{(q - 1)(q - 2)}{2}q(q + 1) + \frac{q(q - 1)}{2}q(q - 1). $$
This is $\frac{q(q - 1)}{2}\bigl(2q + (q^2 - q - 2) + (q^2 - q)\bigr) = q(q - 1)(q^2 - 1) = |G|$. The family of one block adds $0$.
:::

::: solution exr:mck-index-two-induction
Let $s \notin N$. Since ${}^s\psi = \psi$, the norm of $\operatorname{Ind}\psi$ is $[I_G(\psi) : N] = 2$ by @exr:mck-normal-norm. So $\operatorname{Ind}\psi = \chi_1 + \chi_2$ with distinct irreducible $\chi_1, \chi_2$. By @prop:indr-push-pull, $\varepsilon \cdot \operatorname{Ind}\psi = \operatorname{Ind}(\psi \cdot \operatorname{Res}\varepsilon) = \operatorname{Ind}\psi$, so multiplying by $\varepsilon$ permutes $\{\chi_1, \chi_2\}$. Now $\operatorname{Res}_N\operatorname{Ind}\psi = 2\psi$ by @thm:mck-formula, and $\langle \operatorname{Res}\chi_i, \psi \rangle = \langle \chi_i, \operatorname{Ind}\psi \rangle = 1$. So $\operatorname{Res}\chi_1 = \operatorname{Res}\chi_2 = \psi$. Since $\operatorname{Res}\chi_1$ is irreducible, $\chi_1\varepsilon \ne \chi_1$ by @cor:mck-index-two. So $\chi_1\varepsilon = \chi_2$.
:::

::: solution exr:mck-compute
The test `TestGL2` in `examples/A8/mackey/mackey_test.go` calls `Principal` for $p = 3, 5, 7$ and sorts the degrees from `Degrees`. It finds $8$, $24$ and $48$ characters. For $q = 3$ the degrees are $1, 1, 2, 2, 2, 3, 3, 4$. For $q = 5$ they are $1$ four times, $4$ ten times, $5$ four times and $6$ six times, and $4 + 160 + 100 + 216 = 480$. For $q = 7$ they are $1$ six times, $6$ twenty-one times, $7$ six times and $8$ fifteen times, and $6 + 756 + 294 + 960 = 2016$. The cuspidal counts are $3$, $10$ and $21$, which is $q(q - 1)/2$. `Principal` checks inside that the kept characters are orthonormal, and that the cuspidal degree squared times their number is the rest.
:::

::: solution exr:mck-lean-double-coset
```lean
import Mathlib.GroupTheory.DoubleCoset

example {G : Type*} [Group G] (H K : Subgroup G) (a : G) :
    a ∈ DoubleCoset.doubleCoset a (H : Set G) K := by
  exact DoubleCoset.mem_doubleCoset_self H K a
```
The lemma writes $a = 1 \cdot a \cdot 1$ with $1 \in H$ and $1 \in K$. The lemma `DoubleCoset.doubleCoset_eq_of_mem` says that $HbK = HaK$ for $b \in HaK$, so two double cosets are equal or disjoint.
:::

::: solution exr:mck-intertwining-direct
By @def:indr-induced-character,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\varphi \rangle = \frac{1}{|G|\,|H|\,|K|}\sum_{g, x, y \in G}\psi^{\circ}(x^{-1}gx)\overline{\varphi^{\circ}(y^{-1}gy)}. $$
Put $g = xhx^{-1}$ and $z = y^{-1}x$. For each $z$ there are $|G|$ pairs $(x, y)$, so the sum is $\frac{1}{|H|\,|K|}\sum_{z \in G}f(z)$, where $f(z) = \sum_{h \in H}\psi(h)\overline{\varphi^{\circ}(zhz^{-1})}$. Since $\psi$ and $\varphi$ are class functions, $f(kzh') = f(z)$ for $k \in K$ and $h' \in H$. So $f$ is constant on each $KsH$, which has $|K|\,|H|/|K_s|$ elements by @prop:mck-double-coset-size. Also $shs^{-1} \in K$ exactly when $shs^{-1} \in K_s$, so $f(s) = |K_s|\,\langle {}^s\psi, \varphi \rangle_{K_s}$. Summing gives @cor:mck-intertwining.

For the formula, let $\varphi \in \operatorname{Irr}(K)$. By reciprocity, the inner product of $\operatorname{Res}_K\operatorname{Ind}\psi$ with $\varphi$ is the left side, and that of $\sum_s\operatorname{Ind}_{K_s}^K\operatorname{Res}{}^s\psi$ with $\varphi$ is the right side. Two class functions on $K$ with the same inner products with all of $\operatorname{Irr}(K)$ are equal (@thm:chor-basis).
:::

::: solution exr:mck-clifford-module
For $n \in N$ and $w \in W$, $n(gw) = g(g^{-1}ng)w \in gW$, since $g^{-1}ng \in N$. So $gW$ is $N$-stable. The map $w \mapsto gw$ is linear and bijective from ${}^gW$ to $gW$, and it carries the action ${}^g\sigma(n)w = (g^{-1}ng)w$ to the action of $n$ on $gW$. So $gW \cong {}^gW$, and $gW$ is irreducible. The sum $\sum_g gW$ is nonzero and $G$-stable, so it is $V$. By Maschke's theorem (@thm:msk-maschke) for $N$, a sum of irreducible $N$-subspaces is a direct sum of some of them, so $\operatorname{Res}_N V = \bigoplus_{g \in R}gW$ for a set $R$.

For $\theta \in \operatorname{Irr}(N)$ let $V_\theta$ be the sum of the $N$-subspaces with the character $\theta$. By the first step, $g$ maps $V_\theta$ onto $V_{{}^g\theta}$. Each summand $gW$ has the character ${}^g\theta_W$, where $\theta_W$ is the character of $W$. So the nonzero parts are the $V_{{}^g\theta_W}$, and $G$ permutes them transitively. The stabilizer of $V_{\theta_W}$ is $I_G(\theta_W)$. This is @thm:mck-clifford for modules.
:::

::: solution exr:mck-little-group-count
Part 1 is proved as in the text. Each element of $A$ fixes each character in $\hat A$, so $G_i$ is the stabilizer of $\lambda_i$ in $G$. Apply @thm:mck-formula to $\operatorname{Res}_A\operatorname{Ind}_{G_i}^G$. Since $A$ is normal and $A \subseteq G_i$, $AsG_i = sG_i$ and $A_s = A$. So $\operatorname{Res}_A\theta_{i, \rho} = \rho(1)\sum_{sG_i}{}^s\lambda_i$, which is $\rho(1)$ times the sum over the orbit of $\lambda_i$. Each constituent of $\theta_{i, \rho}$ has its restriction to $A$ inside this orbit. So for $i \ne j$, $\theta_{i, \rho}$ and $\theta_{j, \rho'}$ have no common constituent, and $\langle \theta_{i, \rho}, \theta_{j, \rho'} \rangle = 0$.

Now let $i = j$, and write $\eta = \tilde\lambda_i\tilde\rho$ and $\eta' = \tilde\lambda_i\tilde\rho'$. By reciprocity $\langle \theta_{i, \rho}, \theta_{i, \rho'} \rangle = \langle \operatorname{Res}_{G_i}\operatorname{Ind}\eta, \eta' \rangle$. By @thm:mck-formula with $H = K = G_i$, the term for $s = 1$ is $\eta$. For $s \notin G_i$, $A \subseteq K_s$, and the same argument shows that the restriction of the term to $A$ is a sum of characters ${}^{xs}\lambda_i$ with $xs \notin G_i$, so it is not $\lambda_i$. But $\operatorname{Res}_A\eta' = \rho'(1)\lambda_i$. So these terms are orthogonal to $\eta'$, and
$$ \langle \theta_{i, \rho}, \theta_{i, \rho'} \rangle = \langle \eta, \eta' \rangle_{G_i} = \langle \tilde\rho, \tilde\rho' \rangle_{G_i} = \langle \rho, \rho' \rangle_{H_i}, $$
since $|\tilde\lambda_i| = 1$ and $\tilde\rho\overline{\tilde\rho'}$ is constant on the cosets of $A$. So the $\theta_{i, \rho}$ are orthonormal: they are irreducible and distinct, of the degrees $[G : G_i]\rho(1) = [H : H_i]\rho(1)$. The count after the proof gives $\sum\theta_{i, \rho}(1)^2 = |G|$. By @cor:chor-sum-squares, no irreducible character of $G$ is missing.
:::

::: solution exr:mck-borel
Write $u(b) = \begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$ and $t = \operatorname{diag}(a, d)$. Then $tu(b)t^{-1} = u(ab/d)$. With $\tau_c(u(b)) = \tau(cb)$ as in the proof of @prop:mck-affine-group, ${}^t\tau_c = \tau_{cd/a}$. So $T$ has two orbits on $\hat U$. The orbit $\{\tau_0\}$ has the little group $T$, and gives $(q - 1)^2$ linear characters of $B$, all $1$ on $U$. The orbit of the $q - 1$ characters $\tau_c$ with $c \ne 0$ has the little group $Z = \{aI\}$, of order $q - 1$, and gives $q - 1$ characters of degree $[T : Z] = q - 1$. As a check, $(q - 1)^2 + (q - 1)(q - 1)^2 = |B|$.

Let $\chi$ be cuspidal. A linear constituent of $\operatorname{Res}_B\chi$ is $1$ on $U$, so it gives a vector fixed by $U$. This is false, so each constituent has degree $q - 1$. Since $\chi(1) = q - 1$, $\operatorname{Res}_B\chi$ is one irreducible character.
:::

::: solution exr:mck-cuspidal-values
Use the class table of Section 6.6. Each elliptic class is the set of the conjugates of an element $\zeta \in E^{\times} \setminus F^{\times}$, and it meets $E^{\times}$ in $\{\zeta, \zeta^q\}$. So a sum over the elliptic classes of a function of $\{\zeta, \zeta^q\}$ is half the sum over $E^{\times} \setminus F^{\times}$. For $a \in F$, $a^q = a$, so $\varphi^q = \varphi$ on $F^{\times}$.

Norm. Put $\mu = \varphi\,\overline{\varphi^q}$, a linear character of $E^{\times}$ other than $1$, with $\mu = 1$ on $F^{\times}$. Then $|\varphi(\zeta) + \varphi(\zeta^q)|^2 = 2 + 2\operatorname{Re}\mu(\zeta)$, and $\sum_{E^{\times} \setminus F^{\times}}\mu = 0 - (q - 1)$. So the elliptic sum is $\frac{1}{2}\bigl(2(q^2 - q) - 2(q - 1)\bigr) = (q - 1)^2$, and
$$ |G|\,\langle \chi_{\varphi}, \chi_{\varphi} \rangle = (q - 1)(q - 1)^2 + (q - 1)(q^2 - 1) + q(q - 1)(q - 1)^2 = q(q - 1)^2(q + 1). $$

The list 1 to 3. By part 4 of @thm:mck-principal-series, $W(\alpha, \beta)$ is $(q + 1)\alpha\beta(a)$ at $aI$, $\alpha\beta(a)$ at $J(a)$ and $0$ at elliptic classes, and $\chi_{\varphi}$ is $0$ at split classes. With $s = \sum_{a \in F^{\times}}\varphi(a)\overline{\alpha\beta(a)}$, the inner product times $|G|$ is $(q - 1)(q + 1)s - (q^2 - 1)s = 0$. For $\alpha(\det)$, put $s' = \sum_a\varphi(a)\overline{\alpha(a^2)}$. The scalar and one block classes give $(q - 1)s' - (q^2 - 1)s'$. The norm $N(\zeta) = \zeta^{q+1}$ satisfies $\det\zeta = N(\zeta)$, and $\varphi \ne \alpha \circ N$ since $\alpha \circ N$ is fixed by $\zeta \mapsto \zeta^q$. So $\sum_{E^{\times}}\varphi\,\overline{\alpha \circ N} = 0$, and the elliptic classes give $-q(q - 1)(0 - s') = q(q - 1)s'$. The total is $0$. Since $\alpha(\det)\mathrm{St} = W(\alpha, \alpha) - \alpha(\det)$, it is orthogonal too.

Two characters. Let $\varphi' \notin \{\varphi, \varphi^q\}$ and $s = \sum_{F^{\times}}\varphi\overline{\varphi'}$. Then $\varphi'^q \notin \{\varphi, \varphi^q\}$ either, since $x^{q^2} = x$ on $E$. So the four products $\varphi\overline{\varphi'}$, $\varphi\overline{\varphi'^q}$, $\varphi^q\overline{\varphi'}$, $\varphi^q\overline{\varphi'^q}$ sum to $0$ over $E^{\times}$, and each sums to $s$ over $F^{\times}$. The total is $(q - 1)^2s + (q^2 - 1)s + q(q - 1)\frac{1}{2}(-4s) = (q - 1)s\bigl((q - 1) + (q + 1) - 2q\bigr) = 0$.

The source shows that $\chi_{\varphi}$ is an integer combination of characters. With norm $1$ and $\chi_{\varphi}(1) = q - 1 > 0$, it is then irreducible by @prop:chor-virtual-irreducible, and it is cuspidal since it is not on the list.
:::

::: solution exr:mck-tensor
By @prop:indr-push-pull for $K \le G$, $\operatorname{Ind}_K\varphi \cdot \operatorname{Ind}_H\psi = \operatorname{Ind}_K(\varphi \cdot \operatorname{Res}_K\operatorname{Ind}_H\psi)$. Expand $\operatorname{Res}_K\operatorname{Ind}_H\psi$ with @thm:mck-formula. By @prop:indr-push-pull for $K_s \le K$, $\varphi \cdot \operatorname{Ind}_{K_s}^K\operatorname{Res}{}^s\psi = \operatorname{Ind}_{K_s}^K(\operatorname{Res}_{K_s}\varphi \cdot \operatorname{Res}{}^s\psi)$. Then @prop:indr-transitivity gives the theorem.

For $\psi = \varphi = 1$, the left side is $\pi_{G/H}\pi_{G/K}$, the permutation character of $G$ on $G/H \times G/K$, since $g$ fixes a pair exactly when it fixes both entries. Each orbit of $G$ on the pairs contains a pair $(sH, K)$, and two pairs $(sH, K)$ and $(s'H, K)$ lie in one orbit exactly when $KsH = Ks'H$. The stabilizer of $(sH, K)$ is $K \cap sHs^{-1} = K_s$. So the theorem splits the action into its orbits, each isomorphic to $G/K_s$, with the permutation character $\operatorname{Ind}_{K_s}^G 1$.
:::
