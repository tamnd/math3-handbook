---
title: Equations with a norm
---

T1 describes the solutions of $x^2 - dy^2 = m$ by classes: finitely many solutions, each multiplied by the powers of one unit (T1, @prop:pell-general-classes). The left side is the norm of $x + y\sqrt d$. We can now prove this for the norm of every number field.

Let $E_1 = \{ u \in \mathcal{O}_K^{\times} : \operatorname{N}(u) = 1 \}$. This is a subgroup of $\mathcal{O}_K^{\times}$ of index $1$ or $2$, because units have the norm $1$ or $-1$ (@prop:nrmd-units). If $\operatorname{N}(\alpha) = m$ and $u \in E_1$, then $\operatorname{N}(\alpha u) = m$. So $E_1$ acts on the solutions, and we call the sets $\alpha E_1$ *classes*.

::: proposition prop:unth-norm-equation (Norm equations have finitely many classes) {lean="none: the finite number of classes of solutions of a norm equation needs the unit theorem together with the finiteness of the ideals of a given norm, a long proof that Mathlib does not have"}
Let $m \neq 0$ be an integer. The solutions $\alpha \in \mathcal{O}_K$ of $\operatorname{N}(\alpha) = m$ form finitely many classes $\alpha E_1$. The map $\alpha E_1 \mapsto (\alpha)$ is a bijection from the classes to the ideals of $\mathcal{O}_K$ of norm $\lvert m\rvert$ that have a generator of norm $m$.
:::

::: proof
If $\operatorname{N}(\alpha) = m$, then the ideal $(\alpha)$ has the norm $\lvert m\rvert$ (@prop:idfn-norm-principal), and all elements of $\alpha E_1$ generate it. So the map is defined, and by the choice of the target it is surjective. If $\operatorname{N}(\alpha) = \operatorname{N}(\beta) = m$ and $(\alpha) = (\beta)$, then $u = \beta/\alpha$ is a unit of norm $m/m = 1$. So $\beta \in \alpha E_1$, and the map is injective. Only finitely many ideals have the norm $\lvert m\rvert$ (@prop:idfn-finite).
:::

By @thm:unth-dirichlet the group $E_1$ is known: it is $\mu \times \mathbb{Z}^r$, where $\mu$ is the group of the roots of unity of norm $1$. For $r \geq 1$ a norm equation has no solution or infinitely many. For $r = 0$ it has finitely many.

The proof gives a method. List the ideals of norm $\lvert m\rvert$ from the factorization of the primes that divide $m$. For each ideal decide whether it is principal, and find a generator $\alpha$. If $\operatorname{N}(\alpha) = -m$, multiply $\alpha$ by a unit of norm $-1$. If there is no such unit, the ideal gives no solution.

::: example ex:unth-norm-seven (Two classes for $x^2 - 2y^2 = 7$)
Let $K = \mathbb{Q}(\sqrt2)$. Here $E_1 = \{\pm(3 + 2\sqrt2)^k\}$, because $\varepsilon = 1 + \sqrt2$ has norm $-1$ and $\varepsilon^2 = 3 + 2\sqrt2$. The prime $7$ splits, so there are two ideals of norm $7$. They are $(3 + \sqrt2)$ and $(3 - \sqrt2)$, and both generators have the norm $7$. Hence there are two classes (@fig:unth-norm-equation), and all solutions are
$$ x + y\sqrt2 = \pm(3 + \sqrt2)(3 + 2\sqrt2)^k \quad \text{and} \quad x + y\sqrt2 = \pm(3 - \sqrt2)(3 + 2\sqrt2)^k . $$
T1 found the two classes with a search in a window (T1, @ex:pell-general-7). Its second representative is $5 + 3\sqrt2 = (3 - \sqrt2)(3 + 2\sqrt2)$. For $x^2 - 2y^2 = -7$ we multiply by $\varepsilon$, which has norm $-1$. This gives again two classes, those of $(3 + \sqrt2)\varepsilon = 5 + 4\sqrt2$ and $(3 - \sqrt2)\varepsilon = 1 + 2\sqrt2$.
:::

::: figure fig:unth-norm-equation {fig=t2-unth-norm-equation width=0.78}
The integer solutions of $x^2 - 2y^2 = 7$ with $\lvert x\rvert \leq 14$. Dots belong to the class of $3 + \sqrt2$ and circles to the class of $3 - \sqrt2$. Multiplication by $3 + 2\sqrt2$ moves each solution to the next one of its class. The reflection $y \mapsto -y$ exchanges the classes.
:::

In a cubic field the same method solves equations in three unknowns.

::: example ex:unth-norm-cubic (The equation $x^3 + 2y^3 + 4z^3 - 6xyz = m$)
By @eq:unth-pure-norm the left side is the norm of $x + y\theta + z\theta^2$ for $\theta = \sqrt[3]2$, and $\mathcal{O}_K = \mathbb{Z}[\theta]$. Units of norm $1$ are the powers of $\varepsilon = 1 + \theta + \theta^2$, because $\operatorname{N}(-1) = -1$. For $m = 5$ we factor $x^3 - 2$ modulo $5$. It has the simple root $3$ and no other. So there is one ideal of norm $5$. The element $1 + \theta^2$ has the norm $1 + 4 = 5$ and generates it. So all integer solutions are given by
$$ x + y\theta + z\theta^2 = (1 + \theta^2)\varepsilon^k, \qquad k \in \mathbb{Z} . $$
For $m = 7$ there is no solution. The cubes modulo $7$ are $0, 1, -1$, so $x^3 - 2$ has no root modulo $7$. Then $7$ is inert, and there is no ideal of norm $7$.
:::

If we fix one of the three unknowns, for example $z = 0$, the question changes. Then we ask which powers have the coefficient $0$ at $\theta^2$. This is the difficulty of @ex:unth-ranks, part 4.

What about rings such as $\mathbb{Z}[\sqrt5]$, which are smaller than $\mathcal{O}_K$? Let $R$ be an [[order-in-number-field|order]] of $K$ and $f = [\mathcal{O}_K : R]$. Then $f\mathcal{O}_K \subseteq R$. If a unit $u$ is $1$ modulo $f\mathcal{O}_K$, then $u$ and $u^{-1}$ are in $R$. These units are the kernel of a homomorphism from $\mathcal{O}_K^{\times}$ to the finite group $(\mathcal{O}_K/f\mathcal{O}_K)^{\times}$. So $R^{\times}$ has finite index in $\mathcal{O}_K^{\times}$, and it has the same rank $r$. Each class $\alpha E_1$ is a union of finitely many sets $\beta(E_1 \cap R)$, and each of these sets lies in $R$ or has no element in $R$. So in $R$ too the solutions form finitely many classes, now for the units of $R$ with norm $1$. This contains the finiteness of the classes for $x^2 - dy^2 = m$ in T1, for every positive $d$ that is not a square.

::: check chk:unth-norm-equations
1. Describe all $\alpha \in \mathbb{Z}[i]$ with $\operatorname{N}(\alpha) = 5$ by classes. What is $E_1$?
2. Has $x^2 - 3y^2 = -1$ a solution in integers? What does this say about the classes of $x^2 - 3y^2 = 1$ and $x^2 - 3y^2 = -1$?
3. Find the smallest $k \geq 1$ with $\varphi^k \in \mathbb{Z}[\sqrt5]$ for $\varphi = (1 + \sqrt5)/2$.
:::
