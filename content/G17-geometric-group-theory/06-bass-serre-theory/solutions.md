---
title: Solutions
---

## Check yourself

::: answer chk:bsth-opening
1. Before the subdivision no vertex is fixed, and the generator inverts the edge. Then it fixes the new vertex in the middle and exchanges the two halves. The quotient graph is one edge.
2. The index of $H$ is $2$. So $H \backslash T$ has $2$ vertices and $4$ edges, and the rank is $4 - 2 + 1 = 3$.
3. No. An element $g$ of order $3$ inverts no edge, since otherwise $g = (g^2)^2$ would fix the ends of this edge. So a free action would be without inversions, and by @thm:bsth-free the group would be free.
:::

::: answer chk:bsth-amalgam
1. The group is $B$. The vertex $B$ is joined to one vertex $bA$ for each coset, and these have valence $1$. So the tree is a star with $[B : A]$ edges.
2. The elements of the conjugate $s \langle u \rangle s^{-1} = \{ 1, sus, su^2s \}$.
3. $bab^{-1}a^{-1} = b \cdot a \cdot b^2z^{-1} \cdot az^{-1} = bab^2a \, z^{-2}$. The normal form is $(b, a, b^2, a; z^{-2})$.
:::

::: answer chk:bsth-hnn
1. The first word is reduced, since $a^2 \notin D = \langle a^3 \rangle$. So it is not $1$. In the second word $ta^2t^{-1}$ is a pinch, and it is replaced by $a^3$. So the word is $1$.
2. At each vertex one edge starts and one ends. So the tree is a line, $t$ moves it by one step, and $a$ fixes all its points.
3. $C$ and $D$ have index $2$ in $B$. So two edges start and two end at each vertex, and all valences are $4$.
:::

::: answer chk:bsth-graphs
1. The group is $\mathbb{Z}/2 * \mathbb{Z}/2 = D_\infty$, and all valences are $2$. So the tree is a line.
2. All letters $t_e$ are $1$, and there are no other relations. So the group is $G_{v_1} * G_{v_2} * G_{v_3}$.
3. It is the sum of all $[G_v : \alpha_e(G_e)]$ for the edges $e$ that start at $v$ and of all $[G_v : \omega_e(G_e)]$ for the edges that end at $v$. A loop at $v$ gives two terms.
:::

::: answer chk:bsth-structure
1. The quotient graph has one vertex and two loops with trivial edge groups. So $G = G_v * F_2$.
2. $H$ meets each conjugate of a factor only in $1$, so $H$ is free. Let $T$ be the tree in the proof of @thm:bsth-kurosh. The index of $H$ is $2$. So $H \backslash T$ has $6$ edges, $2$ vertices over the centre, and for each factor one more vertex, since the factor acts transitively on the two cosets of $H$. By @eq:bsth-rank the rank is $6 - 5 + 1 = 2$.
3. No. By @thm:bsth-kurosh such a subgroup is the free product of a free group and of finite groups. $\mathbb{Z}^2$ is torsion-free, so it would be free. But a free group in which all elements commute has rank at most $1$.
:::

::: answer chk:bsth-modular
1. The third vector is $(1, 0) + (2, 1) = (3, 1)$ or $(2, 1) - (1, 0) = (1, 1)$, up to sign.
2. A free group is torsion-free, so by @cor:bsth-sl2-free its index is divisible by $12$ or infinite.
3. It is $R^2 = (-SU)^2 = SUSU$.
:::

::: answer chk:bsth-stallings
1. Over $\{ \pm I \} \cong \mathbb{Z}/2$. The group contains $F_2$ with finite index, so it has infinitely many ends.
2. $\mathbb{Z}^2$ has one end (@prop:gend-product), so by @thm:bsth-stallings it does not split over a finite group. It is an HNN extension of $\langle a \rangle \cong \mathbb{Z}$ with $C = D = \langle a \rangle$. So it splits over $\mathbb{Z}$.
3. The finite group over which $G$ splits is trivial only because $G$ is torsion-free. $SL(2, \mathbb{Z})$ splits over $\{ \pm I \}$. It is not a free product of two nontrivial groups, since such a product has trivial centre by @exr:bsth-centre, but $-I$ is central. So @thm:bsth-kurosh does not apply.
:::

::: answer chk:bsth-fa
1. $\mathbb{Q}$ is not finitely generated. $\mathbb{Z}^2$ has a map onto $\mathbb{Z}$. $SL(2, \mathbb{Z})$ is an amalgam (@thm:bsth-sl2), so condition 3 fails.
2. In the subdivided line of @ex:bsth-three let $a(x) = -x$ and $b(x) = 1 - x$. They fix the vertices $0$ and $\frac12$, so $k = 1$. The product $ab$ is $x \mapsto x - 1$, a translation by $\ell = 2$ edges.
3. In the circle with three vertices take the three edges with their ends. Two edges have one common vertex, and no vertex lies on all three.
:::

::: answer chk:bsth-computing
1. The word so far is $t^{-1}a^3$ when the letter $t$ comes. Since $3$ divides $3$, we replace $t^{-1}a^3t$ by $a^2$. With the next $a^2$ we get $a^4$, and then $a^4t^{-1}$. This is the output.
2. The same word, since each element has only one normal form (@thm:bsth-amalgam-normal).
:::

## Exercises

::: solution exr:bsth-circle
There are three orbits of vertices, those of $0$, $1$ and $2$, and three orbits of edges. The quotient graph is a circle with three vertices and three edges. The action is free, and @eq:bsth-rank gives the rank $3 - 3 + 1 = 1$, as it must be for $\mathbb{Z}$.
:::

::: solution exr:bsth-five-letters
We have $u^5 = u^2$, $s^3 = s$, $u^{-2} = u$ and $u^3 = 1$. So the word is $su^2su \cdot s1s \cdot us = su^2s \cdot u \cdot us = su^2su^2s$, with five letters. The inverse is $su^{-2}su^{-2}s = susus$.
:::

::: solution exr:bsth-valences
The valences are the indices $[\mathbb{Z}/4 : \mathbb{Z}/2] = 2$ and $[\mathbb{Z}/6 : \mathbb{Z}/2] = 3$. The tree of $A *_C B$ is a line exactly if all valences are $2$, so exactly if $[A : C] = [B : C] = 2$.
:::

::: solution exr:bsth-fa-quotient
Let $q \colon G \to Q$ be surjective, and let $Q$ act without inversions on a tree. Then $G$ acts by $g \cdot x = q(g)x$, also without inversions. So $G$ fixes a vertex, and $Q = q(G)$ fixes the same vertex.
:::

::: solution exr:bsth-free-in-amalgam
Let $x = bab'^{-1}$ and $y = axa^{-1}$. We claim that they are a basis of a free group.

For $k \geq 1$ the power $x^k$ is the product
$$ b \, a \, (b'^{-1}b) \, a \, (b'^{-1}b) \cdots a \, b'^{-1} . $$
Since $bC \neq b'C$, the element $b'^{-1}b$ is not in $C$. So this is a reduced product, and it begins and ends with a factor from $B \setminus C$. Its inverse $x^{-k}$ is also a reduced product of this kind. Now take a nonempty reduced word in $x$ and $y$. It is a product of powers $x^k$ and $y^l = ax^la^{-1}$ in turn, with $k, l \neq 0$. After an $x^k$ comes the factor $a$ or the end, and between two powers of $x$ there is $ax^la^{-1}$. So we get a reduced product of positive length, with the factors $a^{\pm 1}$ from $A \setminus C$. By @cor:bsth-amalgam-reduced it is not $1$.
:::

::: solution exr:bsth-centre
Let $z$ be in the centre and not in $C$. Write $z = g_1 \cdots g_n$ as a reduced product. By symmetry we may assume $g_1 \in A \setminus C$.

- Let $g_n \in A \setminus C$. Take $b \in B \setminus C$. Then $bz$ is a reduced product of length $n + 1$ that begins in $B$, and $zb$ is one that begins in $A$. By @cor:bsth-amalgam-reduced they are different.
- Let $g_n \in B \setminus C$. Then $n \geq 2$. Take $a \in A \setminus C$. The product $za$ is reduced of length $n + 1$. In $az$ the factors $a$ and $g_1$ join, so $az$ is a reduced product of length $n$ or $n - 1$. So $az \neq za$.

In both cases $z$ is not in the centre, a contradiction.
:::

::: solution exr:bsth-trefoil
The group is the amalgam of $\langle a \rangle$ and $\langle b \rangle$ over $C = \langle z \rangle$ with $z = a^2 = b^3$ (@ex:bsth-normal-forms). $C$ is different from both factors, so by @exr:bsth-centre the centre lies in $C$. Conversely, $z$ is a power of $a$ and of $b$, so it commutes with both generators. So the centre is $\langle z \rangle$. It is infinite, since $\langle a \rangle \cong \mathbb{Z}$ is a subgroup of the amalgam.
:::

::: solution exr:bsth-hnn-torsion
Let $g$ have finite order in $G = A *_\varphi$. Among all words for all conjugates of $g$ take one with the least number $n$ of stable letters. Suppose that $n \geq 1$. After one more conjugation by an element of $A$ the word is
$$ w = t^{\varepsilon_1}g_1t^{\varepsilon_2}g_2 \cdots t^{\varepsilon_n}g_n . $$
It has no pinch, since a pinch could be removed. For some $k \geq 1$ we have $w^k = 1$ in $G$. By @thm:bsth-britton the word $ww \cdots w$ has a pinch. It must lie at a place where two copies of $w$ meet, so it is $t^{\varepsilon_n}g_nt^{\varepsilon_1}$. The two signs in a pinch are different, so $n \geq 2$. The conjugate
$$ t^{-\varepsilon_1}wt^{\varepsilon_1} = g_1t^{\varepsilon_2}g_2 \cdots t^{\varepsilon_n}g_nt^{\varepsilon_1} $$
has the same number $n$ of stable letters and a pinch at its end. After we remove it, $n - 2$ stable letters remain. This contradicts the choice of $w$. So $n = 0$, and $g$ is conjugate to an element of $A$.
:::

::: solution exr:bsth-bs-finite
Suppose that $|m| \neq 1$, $|n| \neq 1$ and $|m| \neq |n|$. Then $m$ does not divide $n$, or $n$ does not divide $m$. The relation $ta^mt^{-1} = a^n$ is the same as $t^{-1}a^nt = a^m$, so we can exchange $m$ and $n$ if we replace $t$ by $t^{-1}$. So we may assume that $m$ does not divide $n$. Let $d$ be the greatest common divisor of $m$ and $n$. Then $m$ does not divide $d$. We look at
$$ w = [ta^dt^{-1}, a] = ta^dt^{-1} \, a \, ta^{-d}t^{-1} \, a^{-1} . $$

*$w \neq 1$ in $BS(m, n)$.* We have $a^{\pm d} \notin \langle a^m \rangle$, and $a \notin \langle a^n \rangle$ since $|n| \neq 1$. So the word has no pinch, and @thm:bsth-britton applies.

*$w = 1$ in each finite quotient.* We write $a$ and $t$ also for the images. The elements $a^m$ and $a^n$ are conjugate, so they have the same order. A finite cyclic group has only one subgroup of each possible order. So $\langle a^m \rangle = \langle a^n \rangle$. This group contains $a^d$, since $d$ is a combination of $m$ and $n$. So $a^d = a^{mj}$ for some $j$, and $ta^dt^{-1} = a^{nj}$ commutes with $a$.

So no finite quotient shows that $w$ is not $1$, and the group is not residually finite.
:::

::: solution exr:bsth-fa-amalgam
$H$ acts on the tree of $A *_C B$ (@thm:bsth-amalgam-tree) without inversions. So it fixes a vertex $gA$ or $gB$, and it lies in the stabilizer $gAg^{-1}$ or $gBg^{-1}$.

Let $f \colon SL(3, \mathbb{Z}) \to SL(2, \mathbb{Z})$ be a homomorphism. By @thm:bsth-sl3 and @exr:bsth-fa-quotient the image has property FA. By the first part and @thm:bsth-sl2 it lies in a conjugate of $\langle S \rangle$ or $\langle U \rangle$. So the image is commutative. But each of the matrices $e_{ij}$ is a commutator, so $f(e_{ij}) = 1$. They generate $SL(3, \mathbb{Z})$, so $f$ is trivial.
:::

::: solution exr:bsth-area
Let $G = BS(1, 2) = \langle a, t \mid r \rangle$ with $r = tat^{-1}a^{-2}$, and let $w_n = [t^nat^{-n}, a]$. The elements of the group ring $\mathbb{Z}[G]$ are finite sums $\sum k_g g$ with integers $k_g$, and the group multiplies them from both sides.

*The account.* A word $w$ in $a$ and $t$ is a path in the Cayley graph that starts at $1$. Let $\alpha(w) \in \mathbb{Z}[G]$ be the sum of $+g$ for each forward passage and of $-g$ for each backward passage through the edge from $g$ to $ga$. If letters cancel in the word, then $\alpha(w)$ does not change. We have $\alpha(vw) = \alpha(v) + v\alpha(w)$. So $\alpha(uru^{-1}) = u\alpha(r)$, since $uru^{-1}$ runs through the path of $u$ forward and backward. The path of $r$ runs forward through the edge at $t$, and then backward through the edges at $a$ and at $1$. So
$$ \alpha(r) = t - a - 1 . $$

*The account knows the discs.* Let $w = \prod_{i=1}^N u_ir^{\varepsilon_i}u_i^{-1}$ in the free group. Then $\alpha(w) = c \, (t - a - 1)$ for $c = \sum_i \varepsilon_iu_i \in \mathbb{Z}[G]$. For $c = \sum k_g g$ let $\|c\| = \sum |k_g|$. So $\|c\| \leq N$. We claim that $c$ depends only on $\alpha(w)$. If $c(t - a - 1) = c'(t - a - 1)$ and $c \neq c'$, then let $h$ be the largest height of an element in $c - c'$. The *height* of a group element is the sum of the exponents of $t$. In $(c - c')(t - a - 1)$ only the terms with $t$ have the height $h + 1$, and they do not cancel each other. So the product is not $0$, a contradiction. So $\operatorname{Area}(w) \geq \|c\|$ for the one element $c$ with $\alpha(w) = c(t - a - 1)$.

*The word $v_n = t^nat^{-n}a^{-2^n}$.* Its path gives $\alpha(v_n) = t^n - \sum_{i=0}^{2^n-1} a^i$. For $0 \leq j < n$ let
$$ q_j = \sum_{i=0}^{2^{n-1-j}-1} a^{i2^{j+1}} , \qquad c_n = \sum_{j=0}^{n-1} q_jt^j . $$
In $G$ we have $t^ja = a^{2^j}t^j$. So $q_jt^j(a + 1) = q_j(1 + a^{2^j})t^j$. For $j \geq 1$ this is $q_{j-1}t^j$, and for $j = 0$ it is $\sum_{i=0}^{2^n-1} a^i$. In the sum $c_n(t - a - 1) = \sum_j q_jt^{j+1} - \sum_j q_jt^j(a + 1)$ most terms cancel, and $q_{n-1}t^n = t^n$ and $-\sum_i a^i$ remain. So $c_n(t - a - 1) = \alpha(v_n)$. The number of terms is $\|c_n\| = \sum_{j=0}^{n-1} 2^{n-1-j} = 2^n - 1$.

*Lower bound.* In the free group $w_n = v_n \cdot av_n^{-1}a^{-1}$, since $a^{-2^n}$ and $a^{2^n}$ cancel around the letter $a$. So $\alpha(w_n) = (1 - a)\alpha(v_n)$, and the element for $w_n$ is $(1 - a)c_n$. The terms of $c_n$ are $a^kt^j$ with even $k$, and those of $ac_n$ have odd $k$. The elements $a^kt^j$ are all different. So nothing cancels, and $\operatorname{Area}(w_n) \geq 2(2^n - 1)$.

*Upper bound.* We show $\operatorname{Area}(v_n) \leq 2^n - 1$ by induction on $n$. For $n = 1$ we have $v_1 = r$. In the free group
$$ v_n = \bigl( tv_{n-1}t^{-1} \bigr) \bigl( ta^{2^{n-1}}t^{-1}a^{-2^n} \bigr) . $$
The second factor is $f_k = (tat^{-1})^k a^{-2k}$ for $k = 2^{n-1}$. We have $f_1 = r$ and $f_k = \bigl( tat^{-1} \, f_{k-1} \, ta^{-1}t^{-1} \bigr) r$, so $f_k$ is a product of $k$ conjugates of $r$. So the area of $v_n$ is at most $2^{n-1} - 1 + 2^{n-1} = 2^n - 1$, and $\operatorname{Area}(w_n) \leq 2(2^n - 1) = 2^{n+1} - 2$.
:::

::: solution exr:bsth-two-generators
Let $C$ be a countable group, and let $c_1, c_2, \dots$ be a list of its elements, with repetitions if $C$ is finite. Let $F$ be the free group with the basis $x, y$, and let $A = C * F$. We put
$$ u_n = x^nyx^{-n} \quad (n \geq 0) , \qquad v_0 = x , \qquad v_n = c_n \, y^nxy^{-n} \quad (n \geq 1) . $$

*The $u_n$ are a basis of a free subgroup.* Take a nonempty reduced word in the $u_n$. It is $x^{n_1}y^{\pm 1}x^{-n_1}x^{n_2}y^{\pm 1}x^{-n_2} \cdots$. Between two letters $y^{\pm 1}$ stands a power of $x$. If its exponent is $0$, then $n_i = n_{i+1}$, and the two signs are equal, since the word is reduced. So no letter $y^{\pm 1}$ cancels, and the word is not $1$.

*The $v_n$ are a basis of a free subgroup.* The homomorphism $A \to F$ that is trivial on $C$ and the identity on $F$ sends $v_n$ to $y^nxy^{-n}$. By the first step, with $x$ and $y$ exchanged, these elements are a basis of a free group. A relation between the $v_n$ would give the same relation between their images. So there is none.

So $u_n \mapsto v_n$ defines an isomorphism $\varphi$ between the two subgroups. Let $G = A *_\varphi$, with $tu_nt^{-1} = v_n$ for all $n$. By @thm:bsth-britton, $A$ is a subgroup of $G$, and so is $C$.

*$y$ and $t$ generate $G$.* Let $K = \langle y, t \rangle$. For $n = 0$ we get $x = tyt^{-1} \in K$. So all $u_n$ lie in $K$, and all $v_n = tu_nt^{-1}$ too. So $c_n = v_n \cdot (y^nxy^{-n})^{-1} \in K$ for each $n \geq 1$. So $K$ contains $C$, $x$, $y$ and $t$, and $K = G$.
:::

::: solution exr:bsth-random-matrices
The function `Factor` in `examples/G17/trees` is @alg:bsth-sl2, and the test `TestLengths` does this exercise. For each matrix it chooses two random numbers from $1$ to $10^6$ without a common divisor as the first column. The extended Euclidean algorithm gives a second column with determinant $1$. Then the test writes the matrix as a word and multiplies the word again. All $200$ products are correct.

The shortest word has $64$ letters, the one in the middle of the sorted list has $114$, and the longest has $2131$. The matrices $R$ and $L$ have two letters each. So the length is about twice the sum of the quotients in the Euclidean algorithm for the first column. One large quotient is enough for a long word, as in $R^q$, which has $2q$ letters.
:::

::: solution exr:bsth-lean-orders
The matrices are elements of `SpecialLinearGroup (Fin 2) ℤ`, and equations between them can be decided by computing.

```lean
import Mathlib
open Matrix

def S : SpecialLinearGroup (Fin 2) ℤ := ⟨!![0, -1; 1, 0], by decide⟩
def U : SpecialLinearGroup (Fin 2) ℤ := ⟨!![0, -1; 1, 1], by decide⟩

theorem S_sq : S ^ 2 = -1 := by decide
theorem U_cube : U ^ 3 = -1 := by decide

theorem orderOf_S : orderOf S = 4 := by
  refine orderOf_eq_prime_pow (p := 2) (n := 1) ?_ ?_ <;> decide

theorem orderOf_U : orderOf U = 6 := by
  rw [orderOf_eq_iff (by norm_num)]
  refine ⟨by decide, fun m hm hm0 => ?_⟩
  interval_cases m <;> decide
```

For $S$ the lemma needs $S^2 \neq 1$ and $S^4 = 1$, since $4$ is a power of the prime $2$. For $U$ we check $U^6 = 1$ and $U^m \neq 1$ for $0 < m < 6$.
:::
