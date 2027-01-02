---
title: Congruences that commute
---

Let $G$ be a group with normal subgroups $M$ and $N$. Then $MN \subseteq NM$, since $mn = (mnm^{-1})m$ and $mnm^{-1} \in N$. By symmetry $MN = NM$. Chapter 6 matches normal subgroups with congruences (@exr:alc-group-class), and the fact then takes the following form.

Let $\theta, \varphi \in \operatorname{Con} G$, and let $a \mathrel{\theta} b \mathrel{\varphi} c$. Put $d = ab^{-1}c$. Congruences respect the operations, so
$$ a = ab^{-1}b \mathrel{\varphi} ab^{-1}c = d \qquad\text{and}\qquad d = ab^{-1}c \mathrel{\theta} bb^{-1}c = c . $$
So $a \mathrel{\varphi} d \mathrel{\theta} c$. A path with a $\theta$-step and then a $\varphi$-step becomes a path with the two kinds of steps in the other order.

The argument uses only two facts about the expression $xy^{-1}z$. It gives $x$ when $y = z$, and it gives $z$ when $x = y$. Lattices behave differently.

::: example ex:mlc-chain-three (Two congruences of the chain 3)
Let $\mathbf{3}$ be the lattice $0 < 1 < 2$. Let $\theta$ have the classes $\{0, 1\}, \{2\}$, and let $\varphi$ have the classes $\{0\}, \{1, 2\}$. Each is the kernel of a map onto $\mathbf{2}$ that keeps the order. Such a map between chains keeps $\vee$ and $\wedge$, so $\theta, \varphi \in \operatorname{Con} \mathbf{3}$.

Now $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$. A path $0 \mathrel{\varphi} b \mathrel{\theta} 2$ needs $b = 0$, since $\{0\}$ is a class of $\varphi$. But $0$ and $2$ lie in different classes of $\theta$. So no such path exists.
:::

Suppose that a lattice term $p(x, y, z)$ gave $x$ when $y = z$ and $z$ when $x = y$. Then the argument for groups, with $p$ in place of $xy^{-1}z$, would give a path $0 \mathrel{\varphi} d \mathrel{\theta} 2$ in $\mathbf{3}$. So no lattice term has the two properties.

This chapter shows that such a term decides the question for a whole variety. Mal'cev's theorem says that the congruences of each algebra of a variety commute exactly when the variety has such a term. Hagemann and Mitschke extend the theorem to paths of $n$ steps, and Day found the terms that make congruence lattices modular. Each of these results turns a property of congruences into the existence of terms with given identities. Such statements are the Mal'cev conditions of the title.

::: check chk:mlc-opening

1. In the group $(\mathbb{Z}, +, -, 0)$, write $d$ for $a \mathrel{\theta} b \mathrel{\varphi} c$ in additive notation.
2. In @ex:mlc-chain-three, is there a path $2 \mathrel{\theta} b \mathrel{\varphi} 0$? Is there a path $2 \mathrel{\varphi} b \mathrel{\theta} 0$?
:::
