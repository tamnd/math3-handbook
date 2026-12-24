---
title: Random walks
---

A walker stands at the vertex $1$ of the Cayley graph. In each step he takes one of the $|S|$ generators, each with the same chance, and moves from $x$ to $xs$. In the plane lattice he comes back again and again. In the tree there are three ways away from $1$ and only one way back.

::: definition def:amen-walk (Simple random walk on a group)
The **simple random walk on a group** $G$ for $S$ starts at $X_0 = 1$ and has $X_n = s_1s_2 \cdots s_n$, where the letters $s_i$ are chosen independently and uniformly from $S$. So
$$ p_n(x) = P(X_n = x) = \frac{1}{|S|^n} \, \big| \{ (s_1, \dots, s_n) \in S^n : s_1 \cdots s_n = x \} \big| . $$ {#eq:amen-walk}
The number $p_n(1)$ is the *return chance* after $n$ steps.
:::

Let $\delta_x$ be the function that is $1$ at $x$ and $0$ at all other points. In particular, $\delta_1$ belongs to the element $1$ of the group. By @eq:amen-average $(A^n\delta_1)(x)$ is the chance that $xs_1 \cdots s_n = 1$, so it is $p_n(x^{-1})$. Read the word $s_1 \cdots s_n$ backwards with inverse letters. Since $S$ is symmetric, this shows $p_n(x^{-1}) = p_n(x)$. Hence
$$ p_n(x) = (A^n\delta_1)(x) , \qquad p_n(1) = \langle A^n\delta_1, \delta_1 \rangle . $$ {#eq:amen-return}
In a bipartite Cayley graph, such as that of $\mathbb{Z}^2$ or $F_2$, there is no return after an odd number of steps. So we look at even numbers.

::: example ex:amen-return-free (Returns in the free group)
In $F_2$ there are $4$ words of length $2$ with the value $1$. For the length $4$ there are $28$: after $sts'$ with $|sts'| = 1$ the last letter is fixed. If $t = s^{-1}$, then $s'$ is free, which gives $16$ words. If $t \neq s^{-1}$, there are $4 \cdot 3$ choices and $s' = t^{-1}$. For the length $6$ there are $232$. The return chances are
$$ p_2(1) = \tfrac{4}{16} = \tfrac14 , \qquad p_4(1) = \tfrac{28}{256} = \tfrac{7}{64} , \qquad p_6(1) = \tfrac{232}{4096} . $$
In $\mathbb{Z}^2$ the counts are $4$, $36$ and $400$.
:::

::: theorem thm:amen-return (Return chances give the norm)
The sequence $p_{2n}(1)^{1/2n}$ converges, and
$$ \lim_{n \to \infty} p_{2n}(1)^{1/2n} = \|A\| . $$ {#eq:amen-return-limit}
So $G$ is amenable exactly if the return chances $p_{2n}(1)$ do not decrease exponentially.
:::

The number $\langle A^{2n}\delta_1, \delta_1 \rangle$ is at most $\|A\|^{2n}$. The other direction is the point of the theorem: one vector, $\delta_1$, must see the whole norm. This works because all vectors $\delta_x$ look alike.

::: proof
For $f \in \ell^2(G)$ put $r_n(f) = \|A^nf\|$. Since $A$ is self-adjoint, $\|A^nf\|^2 = \langle A^{n-1}f, A^{n+1}f \rangle$, so
$$ r_n(f)^2 \leq r_{n-1}(f) \, r_{n+1}(f) \qquad \text{for } n \geq 1 . $$ {#eq:amen-convex}
If $Af \neq 0$, then no $r_n(f)$ is $0$: from $r_{n+1}(f) = 0$ and @eq:amen-convex we get $r_n(f) = 0$, and so on down to $r_1(f) = 0$. In this case @eq:amen-convex says that the quotients $r_{n+1}(f) / r_n(f)$ increase.

*The limit.* We have $A\delta_1 \neq 0$ and $r_n(\delta_1)^2 = \langle A^{2n}\delta_1, \delta_1 \rangle = p_{2n}(1)$. The quotients $r_{n+1}(\delta_1) / r_n(\delta_1)$ increase and are at most $\|A\|$. Let $r \leq \|A\|$ be their limit. The number $r_n(\delta_1)$ is the product of the first $n$ quotients, since $r_0(\delta_1) = 1$. So $r_n(\delta_1) \leq r^n$, and $r_n(\delta_1)^{1/n} \to r$. This is $p_{2n}(1)^{1/2n} \to r$.

*The limit is not too small.* We show that $\|Af\| \leq r\|f\|$ for each $f$ with finite support. This gives $\|A\| \leq r$. The operator $A$ commutes with the translations $(g \cdot f)(x) = f(g^{-1}x)$, since they act from the other side. They do not change norms, and $x \cdot \delta_1 = \delta_x$. So $r_n(\delta_x) = r_n(\delta_1) \leq r^n$ for each $x$. For $f = \sum f(x)\delta_x$ the triangle inequality gives
$$ r_n(f) \leq \sum_x |f(x)| \, r_n(\delta_x) \leq C r^n , \qquad C = \sum_x |f(x)| . $$
Suppose that $\|Af\| = q\|f\|$ with $q > r$. Then the first quotient $r_1(f) / r_0(f)$ is $q$, and the later ones are at least $q$. So $r_n(f) \geq q^n\|f\|$, which is more than $Cr^n$ for large $n$. This is a contradiction.

*Amenable groups.* By @thm:amen-kesten $G$ is amenable exactly if the limit is $1$. If it is less than $1$, then $p_{2n}(1) \leq \|A\|^{2n}$ decreases exponentially.
:::

So for $F_2$ the chance to be at home after $2n$ steps is at most $(\frac34)^n$, and the base $\frac34$ is exact. For $\mathbb{Z}$ the chance is about $1/\sqrt{\pi n}$ (@exr:amen-return-integers). In $L_2$ the number of vertices in a ball grows exponentially, and still the return chance is not exponentially small, since $L_2$ is amenable. @fig:amen-return shows how slowly the roots tell these groups apart.

::: figure fig:amen-return {fig=g17-amen-return width=1.0}
The roots $p_{2n}(1)^{1/2n}$ from exact counts, for the generators $\pm e_1, \pm e_2$ of $\mathbb{Z}^2$, for $x^{\pm 1}, y^{\pm 1}$ in the Heisenberg group, for $a, t^{\pm 1}$ in $L_2$ and for the basis of $F_2$. Three of the sequences go to $1$. The one for $F_2$ goes to $\frac{\sqrt3}{2}$, the horizontal dashed line.
:::

::: check chk:amen-walks
1. Compute $p_2(1)$ for each group and each symmetric $S$.
2. Let $G$ be finite with $S = G$. Compute $p_n(1)$ for all $n \geq 1$ and check @eq:amen-return-limit.
3. The first roots for $F_2$ are $0.5$, $0.5751$ and $0.6197$. What do they prove about $\|A\|$? Can finitely many roots prove that a group is not amenable?
:::
