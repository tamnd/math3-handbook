---
title: Frames
---

Over a field the images of a frame determine a projective map (@thm:pmap-frame). Over a division ring this fails, because $cI$ and $\mu_c$ differ. A frame of $\mathbf{P}^n(D)$ is a list of $n + 2$ points such that any $n + 1$ of them come from independent vectors, as in @def:pmap-frame. The standard frame is $[e_1], \dots, [e_{n+1}]$ with the unit point $[e_1 + \dots + e_{n+1}]$. @fig:fprj-frame shows it for $n = 2$. For $n = 1$ a frame is a list of three distinct points of a line.

::: figure fig:fprj-frame {fig=g25-fprj-frame width=0.6}
The standard frame of $\mathbf{P}^2(D)$: the three points $[e_i]$ and the unit point $U = [e_1 + e_2 + e_3]$. The line from $[e_1]$ through $U$ meets the opposite side in $[e_2 + e_3]$, and in the same way for the other corners. A matrix that fixes the four points of the frame is a matrix $aI$.
:::

::: theorem thm:fprj-frames (The stabilizer of a frame) {lean="none: Mathlib has the action of PGL on the projective space of a field, but not over a division ring; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $D$ be a division ring and $n \ge 1$.

1. The group $\mathrm{PGL}_{n+1}(D)$ is transitive on the ordered frames of $\mathbf{P}^n(D)$.
2. The elements of $\mathrm{PGL}_{n+1}(D)$ that fix each point of the standard frame are the maps $\mathbf{P}(aI)$ with $a \in D^{\times}$. They form a group isomorphic to $D^{\times}/Z(D)^{\times}$ and to $\operatorname{Inn}(D)$. So each ordered frame goes to each other one by exactly one element of $\mathrm{PGL}_{n+1}(D)$ if and only if $D$ is a field.
3. Let $n \ge 2$. The collineations of $\mathbf{P}^n(D)$ that fix each point of the standard frame are the maps $\mathbf{P}(\tau)$ with $\tau \in \operatorname{Aut}(D)$, and $\tau \mapsto \mathbf{P}(\tau)$ is an isomorphism from $\operatorname{Aut}(D)$ onto this group.
:::

::: proof
*Part 1.* Let $[v_1], \dots, [v_{n+2}]$ be a frame. Then $v_1, \dots, v_{n+1}$ is a basis, and $v_{n+2} = \sum_i v_i\alpha_i$. Each $\alpha_i$ is nonzero, since otherwise $n + 1$ points of the frame come from dependent vectors. We replace $v_i$ by $v_i\alpha_i$, and then $v_{n+2} = v_1 + \dots + v_{n+1}$. The matrix $A$ with the columns $v_1, \dots, v_{n+1}$ is invertible, and $\mathbf{P}(A)$ maps the standard frame to the given frame. To map one frame to another, go back to the standard frame and then forward.

*Part 2.* Let $\mathbf{P}(A)$ fix the standard frame. Then $Ae_i = e_ia_i$, and $A(e_1 + \dots + e_{n+1}) = (e_1 + \dots + e_{n+1})a$. So $a_i = a$ for all $i$, and $A = aI$. Conversely each $aI$ fixes the frame. By part 2 of @thm:fprj-fundamental, a linear map $A$ with $\mathbf{P}(A) = 1$ is $\mu_c$ with $c$ central. So the homomorphism $a \mapsto \mathbf{P}(aI)$ has the kernel $Z(D)^{\times}$. The map $a \mapsto (\alpha \mapsto a\alpha a^{-1})$ from $D^{\times}$ onto $\operatorname{Inn}(D)$ also has the kernel $Z(D)^{\times}$. In coordinates
$$ \mathbf{P}(aI)\,[x_1 : \dots : x_{n+1}] = [ax_1 : \dots : ax_{n+1}] = [ax_1a^{-1} : \dots : ax_{n+1}a^{-1}] , $$
so $\mathbf{P}(aI)$ applies the inner automorphism $\alpha \mapsto a\alpha a^{-1}$ to each coordinate. The stabilizer is $1$ if and only if $D$ is commutative. By part 1 all stabilizers of ordered frames are conjugate, and the last claim follows.

*Part 3.* Let $\varphi$ be a collineation that fixes the standard frame. By @thm:fprj-fundamental and @eq:fprj-coordinates, $\varphi = \mathbf{P}(f)$ with $f(x) = A\sigma(x)$. As in part 2, $A = cI$, so $f(x)$ is the column of the $c\sigma(x_i)$. Let $\tau(\alpha) = c\sigma(\alpha)c^{-1}$. Then $\tau \in \operatorname{Aut}(D)$, and $f(x)c^{-1} = \tau(x)$. So $\varphi = \mathbf{P}(f) = \mathbf{P}(\tau)$. Conversely each $\mathbf{P}(\tau)$ fixes the frame, and $\tau \mapsto \mathbf{P}(\tau)$ is a homomorphism. If $\mathbf{P}(\tau) = 1$, then $[1 : \tau(\alpha) : 0 : \dots] = [1 : \alpha : 0 : \dots]$, so $\tau(\alpha) = \alpha$ for all $\alpha$.
:::

The inner automorphisms are the part of $\operatorname{Aut}(D)$ that lies in $\mathrm{PGL}_{n+1}(D)$: for $\tau(\alpha) = a\alpha a^{-1}$ we have $\mathbf{P}(\tau) = \mathbf{P}(aI)$.

::: example ex:fprj-conjugation (Complex conjugation)
Let $\kappa$ be complex conjugation, and let $\varphi = \mathbf{P}(\kappa)$ on $\mathbf{P}^2(\mathbb{C})$. It fixes the standard frame, and it maps $[1 : i : 0]$ to $[1 : -i : 0]$. By part 2 the only projective transformation of $\mathbf{P}^2(\mathbb{C})$ that fixes the frame is the identity. So no matrix gives $\varphi$, as in @ex:fprj-squares.
:::

::: example ex:fprj-quaternion-frame (A frame of the quaternion plane)
Let $A = iI$ on $\mathbb{H}^3$. Then $\mathbf{P}(A)$ is a projective transformation of $\mathbf{P}^2(\mathbb{H})$ that fixes the four points of the standard frame. It moves a fifth point:
$$ \mathbf{P}(A)[1 : j : 0] = [i : ij : 0] = [i : k : 0] = [1 : -j : 0] , $$
since $(1, -j, 0)i = (i, -ji, 0) = (i, k, 0)$. The two points differ, since $j \ne -j$. By part 2, $\mathbf{P}(A)$ applies $\alpha \mapsto i\alpha i^{-1}$ to each coordinate, and indeed $iji^{-1} = -j$.
:::

By parts 1 and 2, $\mathbf{P}^n(\mathbb{F}_q)$ has $|\mathrm{PGL}_{n+1}(\mathbb{F}_q)|$ ordered frames. The program confirms this for small $q$ and $n$.

::: check chk:fprj-frames
1. Are $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ and $[1 : 1 : 0]$ a frame of $\mathbf{P}^2(D)$?
2. For which $a \in \mathbb{H}^{\times}$ is $\mathbf{P}(aI)$ the identity of $\mathbf{P}^1(\mathbb{H})$?
3. How many collineations of $\mathbf{P}^2(\mathbb{F}_9)$ fix the four points of the standard frame?
:::
