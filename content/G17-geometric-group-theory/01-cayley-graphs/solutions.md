---
title: Solutions
---

## Check yourself

::: answer chk:wmet-opening
1. $10 = 3 + 3 + 2 + 2$ in $4$ steps, and $\lceil \frac{10}{3} \rceil = 4$.
2. $4 \cdot 3^3 = 108$.
3. $5$ steps, for example $5 + 5 + 1 + 1 + 1$ or $5 + 5 + 5 - 1 - 1$.
:::

::: answer chk:wmet-length
1. $7$. The letters $0$ and $-1$ change nothing.
2. Each two different elements have the distance $1$.
3. $(1\ 3) = (1\ 2)(2\ 3)(1\ 2)$ has length $3$. It is odd, so its length is odd, and it is not a generator.
:::

::: answer chk:wmet-graph
1. If $s \ne 1$ has order $2$, or if $s^{-1}$ is another element of $S$.
2. $3.5$.
3. $\binom{4}{2} = 6$.
4. $S = \{ 2, 3 \}$. The generator $2$ gives the two triangles $\{0, 2, 4\}$ and $\{1, 3, 5\}$, and $3$ gives the three edges between them.
:::

::: answer chk:wmet-loops
1. Two, the squares on its two sides.
2. $5$ vertices, $5$ edges and $5$ discs.
3. It ends at $gr_i$, and the rest of $r$ leads back to $g$.
4. Here $\beta(u) = a^2$, $\beta(v) = a^3$ and $\alpha(a) = u^{-1}v$. So $\mathbb{Z} = \langle u, v \mid u^{-1}(u^{-1}v)^2, \ v^{-1}(u^{-1}v)^3 \rangle$.
:::

::: answer chk:wmet-dehn
1. $2$. By @eq:wmet-commutator-powers two relators are enough. In the proof of @prop:wmet-area-square the word goes to $Z^2$, so one is not enough.
2. $k$, for $k \ge 0$. In the free group $\langle a \rangle$ a product of $N$ conjugates of $a^{\pm 3}$ is $a^{3j}$ with $|j| \le N$.
3. Yes, by @thm:wmet-word-problem with $f(n) = 5n + 3$.
:::

::: answer chk:wmet-index
1. One with $3 \cdot 1 + 1 = 4$ generators and $3$ relators.
2. No. A subgroup of finite index in $\mathbb{Z}^2$ is isomorphic to $\mathbb{Z}^2$, and in $\mathbb{Z}$ to $\mathbb{Z}$.
3. Three, the kernels of the three homomorphisms onto $\mathbb{Z}/2$.
:::

::: answer chk:wmet-gallery
1. It is $z^2$: the two letters $x$ make $p = 2$ when $y$ is read.
2. $l = 0$, $r = 4$ and $p = 0$, so the length is $2 + 4 + 4 = 10$.
3. $u \mapsto \frac12(2u + 1) = u + \frac12$.
4. No. Sending $t$ to $1$ and $a$ to $0$ gives a homomorphism to $\mathbb{Z}$, so $|t^k| = |k|$.
:::

::: answer chk:wmet-residual
1. For example $(\mathbb{Z}/4)^2$, since $6$ is not divisible by $4$.
2. Permutations of $\{0, 1, 2\}$ with $\sigma_a(1) = 0$ and $\sigma_b(2) = 1$, for example the transpositions $(0\ 1)$ and $(1\ 2)$.
3. No. The map $(v_0, v_1, v_2, \dots) \mapsto (v_1, v_2, \dots)$ is surjective, and it is not injective.
:::

::: answer chk:wmet-computing
1. $4 \cdot b(2) = 4 \cdot 17 = 68$.
2. Different words can name one element. The search would count each of them.
3. $l = -2$ and $r = 5$, so the length is $3 + 7 + \min(9, 5) = 15$.
:::

## Exercises

::: solution exr:wmet-two-five
The ball has $13$ elements: $0$, $\pm 2$, $\pm 5$ of length at most $1$, and $\pm 4$, $\pm 3$, $\pm 7$, $\pm 10$ of length $2$. The number $1$ is not in it. It has length $3$, since $1 = 5 - 2 - 2$.
:::

::: solution exr:wmet-plane-sphere
For $(1, 0)$ and $(0, 1)$ the length of $(p, q)$ is $|p| + |q|$. The points with $|p| + |q| = n$ lie on the four sides of a square, $n$ on each side if each corner counts for one side. So there are $4n$.

With $(1, 1)$, a step changes $p$, $q$ and $p - q$ by at most $1$ each. So the length of $(p, q)$ is at least $m = \max(|p|, |q|, |p - q|)$. It is $m$: if $p$ and $q$ have one sign, use the diagonal step as often as possible, and otherwise only the other steps. The points with $m = n$ and $p, q \ge 0$ are $2n + 1$, the same number has $p, q \le 0$, and $2(n - 1)$ points have $p$ and $q$ of opposite signs. Together there are $6n$. The ball of radius $2$ is a square with $13$ points in the first case, and a hexagon with $1 + 6 + 12 = 19$ points in the second.
:::

::: solution exr:wmet-six
For $(1, 0)$ and $(0, 1)$ the graph is a triangular prism: two triangles for the two values of the first entry, and three edges between them. The element $(1, 1)$ has order $6$, so it generates the group, and the graph is a hexagon.
:::

::: solution exr:wmet-loop-eight
Take $x^2y^2x^{-2}y^{-2}$. By @prop:wmet-area-square with $n = 2$ its area is $4$.
:::

::: solution exr:wmet-triangle-tree
The edges for $u$ join $g$, $gu$ and $gu^2$, so they form one triangle for each coset $g\langle u \rangle$, and different cosets are disjoint. At each vertex $g$ there is one more edge, from $g$ to $gc$. It leads to another coset, since $c \notin \langle u \rangle$.

Let $T$ be the graph after the triangles are shrunk. It is connected, since the Cayley graph is. Suppose that $T$ has a closed path of $k \ge 1$ edges in which no edge is followed by itself, except perhaps at the start point. Lift it to the Cayley graph. Between two edges with the label $c$ the lift moves along one side of a triangle, since otherwise it would use the same edge again. So it reads
$$ c \, u^{e_1} c \, u^{e_2} \cdots c \, u^{e_{k-1}} c , \quad e_i = \pm 1 , $$
and it ends in the triangle where it began. So this word lies in $\langle u \rangle$. But it is a normal form of the free product with first letter $c$ (@prop:svk-reduced-words), so it is not in $\langle u \rangle$. This is a contradiction, and $T$ is a tree.
:::

::: solution exr:wmet-more-isometries
The map $n \mapsto -n$ keeps $|m - n|$ and fixes $0$. A left multiplication $n \mapsto k + n$ that fixes $0$ has $k = 0$ and is the identity.

Let $\varphi$ be an isometry and $c = \varphi(0)$. Then $\varphi(1) = c + \varepsilon$ with $\varepsilon = \pm 1$. The map $\psi(n) = \varepsilon(\varphi(n) - c)$ is an isometry that fixes $0$ and $1$. So $|\psi(n)| = |n|$ and $|\psi(n) - 1| = |n - 1|$. For $\psi(n) = -n$ the second equation gives $n = 0$. So $\psi(n) = n$, and $\varphi(n) = c + \varepsilon n$. The isometries are the maps $n \mapsto \pm n + c$.
:::

::: solution exr:wmet-heisenberg-plane
A letter $x^{\pm 1}$ or $y^{\pm 1}$ changes the entry $p$ by at most $1$, so $|x^k| \ge |k|$, and $|x^k| = |k|$. So $\Delta(n) = n$ for $\langle x \rangle$.

The elements $x$ and $z$ commute, and $x^iz^j = (i, 0, j)$. So $\langle x, z \rangle \cong \mathbb{Z}^2$, and $z^k$ has the length $k$ in it for the generators $x, z$. In $H(\mathbb{Z})$ we have $|z^{n^2}| \le 4n$ by @prop:wmet-heisenberg-centre. So $\Delta(4n) \ge n^2$, and no bound $\Delta(n) \le Cn$ holds.
:::

::: solution exr:wmet-rationals
Let $\varphi$ be a homomorphism from $\mathbb{Q}$ to a finite group with $m$ elements. For $g \in \mathbb{Q}$ we have $g = m \cdot \frac{g}{m}$, so $\varphi(g) = \varphi(\frac{g}{m})^m = 1$. So all homomorphisms to finite groups are trivial, and $\mathbb{Q}$ is not residually finite.

Let $\varphi \colon \mathbb{Q} \to \mathbb{Q}$ be a homomorphism and $c = \varphi(1)$. From $n \varphi(\frac{m}{n}) = \varphi(m) = mc$ we get $\varphi(q) = cq$. If $\varphi$ is surjective, then $c \ne 0$, and $\varphi$ is injective. So $\mathbb{Q}$ is Hopfian. @thm:wmet-malcev goes only in one direction: it does not say that a Hopfian group is residually finite.
:::

::: solution exr:wmet-finite-dehn
Let $\langle S \mid R \rangle$ be the presentation. For each $g \in G$ choose a word $v_g$ that names $g$, with $v_1$ empty. Let $w = x_1 \cdots x_n$ be a word with $w = 1$ in $G$, and let $g_i$ be the element that $x_1 \cdots x_i$ names. Then $g_0 = g_n = 1$ and
$$ w = \prod_{i=1}^{n} v_{g_{i-1}} x_i v_{g_i}^{-1} \quad \text{in } F(S) . $$
Each factor names $1$, and it is one of the at most $2|S| \cdot |G|$ words $v_g x v_{gx}^{-1}$ with $g \in G$ and a letter $x$. Let $C$ be the largest of their areas. Then $\operatorname{Area}(w) \le Cn$, so $\delta(n) \le Cn$.
:::

::: solution exr:wmet-extension
Let $N = \langle X \mid P \rangle$ and $G/N = \langle Y \mid Q \rangle$ be finite presentations. Choose for each $y \in Y$ an element of $G$ in its coset, and write $y$ for it too. For $q \in Q$ the word $q$ names an element of $N$ in $G$. Choose a word $v_q$ in $X$ for it. For $x \in X$, $y \in Y$ and $\varepsilon = \pm 1$ choose a word $w_{x,y,\varepsilon}$ in $X$ that names $y^{\varepsilon} x y^{-\varepsilon} \in N$. Let $\Gamma$ be the group with the generators $X \cup Y$ and the finitely many relators
$$ P , \quad q v_q^{-1} , \quad y^{\varepsilon} x y^{-\varepsilon} w_{x,y,\varepsilon}^{-1} . $$
All relators name $1$ in $G$, so there is a homomorphism $\pi \colon \Gamma \to G$. It is surjective, since $X$ generates $N$ and $Y$ generates $G$ modulo $N$.

Let $\pi(\gamma) = 1$, and let $M$ be the subgroup of $\Gamma$ that $X$ generates. By the last relators $M$ is normal. The group $\Gamma/M$ is generated by $Y$, and the relators $Q$ hold in it. So by @thm:pres-dyck there is a surjective homomorphism $G/N \to \Gamma/M$ that keeps the letters $y$. Its composite with $\Gamma/M \to G/N$ is the identity, so $\Gamma/M \to G/N$ is an isomorphism. So $\gamma \in M$. In the same way the relators $P$ hold in $M$, so there is a surjective homomorphism $N \to M$ that keeps the letters $x$, and $\pi \colon M \to N$ is an isomorphism. So $\gamma = 1$, and $\pi$ is an isomorphism.

For the last claim let $H \le G$ have finite index and a finite presentation. By @lem:wmet-finitely-many it contains a normal subgroup $N$ of $G$ of finite index. By @thm:wmet-finite-index $N$ is finitely presented. The finite group $G/N$ is finitely presented too, so the first part applies.
:::

::: solution exr:wmet-simple-group
Let $G = \langle S \mid R \rangle$ be simple with $S$ and $R$ finite, so $G \ne 1$. Let $w$ be a word. The group $\langle S \mid R \cup \{w\} \rangle$ is $G$ if $w = 1$ in $G$. If $w \ne 1$, it is trivial, since the normal closure of $w$ in $G$ is $G$. So run two searches in turns. The first lists the products of conjugates of elements of $R$ and their inverses, and it stops if the reduced form of $w$ appears. The second lists the products of conjugates of elements of $R \cup \{w\}$ and their inverses, and it stops when each letter $s \in S$ has appeared. If $w = 1$ in $G$, only the first stops. If $w \ne 1$, only the second stops.
:::

::: solution exr:wmet-automorphisms
Let $\alpha \ne \mathrm{id}$ be an automorphism. Choose $g$ with $\alpha(g) \ne g$, and let $h = g^{-1}\alpha(g) \ne 1$. Since $G$ is residually finite, some subgroup of finite index $m$ does not contain $h$. Let $K$ be the intersection of all subgroups of index $m$ in $G$. By @lem:wmet-finitely-many there are only finitely many, so $K$ has finite index. Each automorphism of $G$ permutes the subgroups of index $m$, so it maps $K$ onto $K$. In particular $K$ is normal, by the automorphisms $x \mapsto kxk^{-1}$.

So each automorphism of $G$ gives an automorphism of the finite group $G/K$, and this is a homomorphism $\operatorname{Aut}(G) \to \operatorname{Aut}(G/K)$ to a finite group. The image of $\alpha$ sends $gK$ to $\alpha(g)K$. This is not $gK$, since $g^{-1}\alpha(g) = h \notin K$. So $\alpha$ does not go to the identity.
:::

::: solution exr:wmet-heisenberg-spheres
The program in `examples/G17/cayley/` uses @alg:wmet-ball with the normal form $(p, q, r)$.

| Length | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x, y$ | 1 | 4 | 12 | 36 | 82 | 164 | 294 | 476 | 724 | 1052 |
| $x, y, z$ | 1 | 6 | 22 | 54 | 106 | 190 | 318 | 502 | 754 | 1086 |

The second list is larger from length $1$ on, since $z$ is a new short cut, but the ratio is largest at length $2$, where it is $\frac{22}{12} \approx 1.83$, and then it falls to $\frac{1086}{1052} \approx 1.03$. Since $|z| = 4$ for $x$ and $y$, @prop:wmet-change-generators gives $C = 4$. For the balls $b$ of the first list and $b'$ of the second this means $b(n) \le b'(n) \le b(4n)$. For example the balls of radius $2$ have $17$ and $29$ elements, and $b(8) = 1793$.
:::

::: solution exr:wmet-lean-heisenberg
The first three theorems give the powers of the matrices, by induction. In the last step of each `simp` multiplies two matrices and compares the nine entries. The fourth theorem multiplies the powers.

```lean
import Mathlib

abbrev M3 := Matrix (Fin 3) (Fin 3) ℤ
def X : M3 := !![1, 1, 0; 0, 1, 0; 0, 0, 1]
def Y : M3 := !![1, 0, 0; 0, 1, 1; 0, 0, 1]
def Z : M3 := !![1, 0, 1; 0, 1, 0; 0, 0, 1]

theorem X_pow (n : ℕ) : X ^ n = !![1, (n : ℤ), 0; 0, 1, 0; 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, X]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem Y_pow (n : ℕ) : Y ^ n = !![1, 0, 0; 0, 1, (n : ℤ); 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, Y]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem Z_pow (n : ℕ) : Z ^ n = !![1, 0, (n : ℤ); 0, 1, 0; 0, 0, 1] := by
  induction n with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [pow_succ, ih, Z]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, add_comm]

theorem X_pow_mul_Y_pow (n m : ℕ) :
    X ^ n * Y ^ m = Z ^ (n * m) * Y ^ m * X ^ n := by
  rw [X_pow, Y_pow, Z_pow]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_three]

theorem commutator_pow {G : Type*} [Group G] (x y z : G) (n m : ℕ)
    (h : x ^ n * y ^ m = z ^ (n * m) * y ^ m * x ^ n) :
    x ^ n * y ^ m * (x ^ n)⁻¹ * (y ^ m)⁻¹ = z ^ (n * m) := by
  rw [h]; group
```

The matrices have the determinant $1$, so they lie in the group $\mathrm{GL}(3, \mathbb{Z})$. There the last theorem applies, and with the fourth one it gives $X^nY^mX^{-n}Y^{-m} = Z^{nm}$.
:::
