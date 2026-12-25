---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC.

::: exercise exr:east-second-value {level=1}
Let $2^{\aleph_0} = \aleph_4$. Which of the cardinals $\aleph_3$, $\aleph_4$, $\aleph_5$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega_1}$ and $\aleph_{\omega_2}$ do the two laws allow for $2^{\aleph_1}$? Describe all allowed values.
:::

::: exercise exr:east-omega-one {level=1}
Show that $2^{\aleph_0} = \aleph_{\omega_1}$ breaks neither of the two laws. Is there a smaller singular cardinal that $2^{\aleph_0}$ can be? What is the least value that the two laws allow for $2^{\aleph_1}$?
:::

::: exercise exr:east-cube {level=1}
Let $2^{\aleph_0} = \aleph_2$. Compute $\aleph_2^{\aleph_0}$ and $\aleph_3^{\aleph_0}$ in ZFC. What is $\aleph_n^{\aleph_0}$ for all $n \ge 2$?
:::

::: exercise exr:east-bad-tables {level=1}
Three of these four plans are not Easton functions. Find them, and say for which cardinal the law of cofinality fails.

1. $E(\aleph_0) = \aleph_2$ and $E(\aleph_1) = \aleph_{\omega_1}$.
2. $E(\aleph_n) = \aleph_{\omega_n}$ for all $n \in \omega$.
3. $E(\aleph_n) = \aleph_{\omega_{n + 1}}$ for all $n \in \omega$.
4. $E(\aleph_{\omega + 1}) = \aleph_{\omega_5 + \omega}$.
:::

::: exercise exr:east-upper-values {level=2}
Let $M$, $\kappa$, $\lambda$ and $G$ be as in @thm:east-one.

1. Let $\kappa = \aleph_2$ and $\lambda = \aleph_{\omega_4}$. Find $2^\mu$ in $M[G]$ for all infinite cardinals $\mu$.
2. Show that in $M[G]$ the cardinals $\mu$ with $2^\mu \ne \mu^+$ are exactly the $\mu$ with $\kappa \le \mu < \lambda$ and $\mu^+ \ne \lambda$.
:::

::: exercise exr:east-equal-powers {level=2}
Let GCH be true in $M$. Find a poset such that $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$ is true in the extension. Is there in this model a bijection from $\mathcal{P}(\omega)$ to $\mathcal{P}(\omega_1)$?
:::

::: exercise exr:east-strict {level=2}
We look for a model with $2^{\aleph_0} < 2^{\aleph_1}$ in which CH is false.

1. Find one with an Easton function whose domain has two elements.
2. Find one with $\operatorname{Fn}(\lambda \times \omega, 2)$ over a model of GCH, for a suitable $\lambda$. Which $\lambda$ can you use?
:::

::: exercise exr:east-size {level=2}
Let GCH be true, and let $E$ be an Easton function.

1. Let $\lambda \in \operatorname{dom}(E)$. Show that $|\mathbb{P}_E^{\le \lambda}| = E(\lambda)$.
2. Let $E(\aleph_n) = \aleph_{n + 2}$ for all $n \in \omega$. Show that $|\mathbb{P}_E| = \aleph_{\omega + 1}$.
:::

::: exercise exr:east-constant {level=2}
1. Let GCH be true in $M$. Find an extension with the same cardinals in which $2^{\aleph_n} = \aleph_{\omega + 1}$ for all $n \in \omega$. Find $2^{\aleph_{\omega + 1}}$ in it.
2. Show in ZFC: if $2^{\aleph_n} = \aleph_{\omega + 1}$ for all $n \in \omega$, then $2^{\aleph_\omega} = \aleph_{\omega + 1}$.
:::

::: exercise exr:east-strong-limit {level=2}
Let $\kappa$ be a strong limit cardinal of cofinality $\omega_1$, and let $2^\mu = \mu^+$ for all infinite $\mu < \kappa$. Show that $\kappa^{\aleph_1} = 2^\kappa = \kappa^+$ and $\kappa^{\aleph_0} = \kappa$.
:::

::: exercise exr:east-konig-check {level=2}
By @thm:cof-power-cof we have $\kappa^{\operatorname{cf}(\kappa)} > \kappa$. Show directly from the steps of @alg:east-calculator that its answer satisfies this for each table that passes step 1. For $\kappa = \aleph_\alpha$ let $\aleph_\beta = \operatorname{cf}(\aleph_\alpha)$, and show that the answer is greater than $\alpha$.
:::

::: exercise exr:east-gimel {level=2}
The *gimel function* sends an infinite cardinal $\kappa$ to $\kappa^{\operatorname{cf}(\kappa)}$. Show in ZFC that it determines the continuum function:

1. If $\kappa$ is regular, then $2^\kappa = \kappa^{\operatorname{cf}(\kappa)}$.
2. Let $\kappa$ be singular and $\rho = 2^{<\kappa}$. If $2^\mu = \rho$ for some $\mu < \kappa$, then $2^\kappa = \rho$. If not, then $2^\kappa = \rho^{\operatorname{cf}(\rho)}$.
:::

::: exercise exr:east-count-lists {level=2 compute=true}
Count the lists of four indices from 1 to 6 that satisfy the two laws at $\aleph_0, \aleph_1, \aleph_2, \aleph_3$.

1. Write a program that tests all $6^4$ lists.
2. Find the number by hand. Let $a_n(v)$ be the number of good lists for $\aleph_0, \dots, \aleph_n$ whose last index is $v$. How do you get $a_{n + 1}(v)$ from the numbers $a_n(u)$?
:::

::: exercise exr:east-inaccessible {level=3}
Let GCH be true in $M$, and let $\theta$ be the first inaccessible cardinal of $M$.

1. Find an extension with the same cardinals in which $\theta$ is the first inaccessible cardinal and the least infinite cardinal at which GCH fails.
2. Let $E(\kappa) = \kappa^{++}$ for all regular $\kappa < \theta$, and let $G$ be generic on $\mathbb{P}_E^M$ over $M$. Is $\theta$ still inaccessible in $M[G]$? Find $2^\theta$.
:::

::: exercise exr:east-class-countable {level=3}
Let $\mathbb{P}$ be the class of all finite functions $p$ in $M$ with $\operatorname{dom}(p) \subseteq \mathrm{Ord}^M \times \omega$ and $p(\alpha, n) < \alpha$ for all $(\alpha, n) \in \operatorname{dom}(p)$. The order is $\supseteq$. Let $G$ be a filter on $\mathbb{P}$ that meets each dense subclass of $\mathbb{P}$ that is definable in $M$ with parameters, and let $M[G]$ be the set of the values of all names.

1. Show that each ordinal of $M[G]$ is countable in $M[G]$.
2. For an ordinal $\beta$ of $M$ let $G_\beta$ be the set of all $p \in G$ with $\operatorname{dom}(p) \subseteq \beta \times \omega$. Show that $M[G_\beta]$ is a model of ZFC, and that $M[G]$ is the union of these models.
3. Show that $\mathcal{P}(\omega)$ does not exist in $M[G]$. So the power set axiom fails.
:::

::: exercise exr:east-silver-two {level=3}
Let $2^{\aleph_\alpha} = \aleph_{\alpha + 2}$ for all $\alpha < \omega_1$. Show that $2^{\aleph_{\omega_1}} \le \aleph_{\omega_1 + 2}$. First prove a lemma like @lem:east-next-values for sets $A_\alpha$ of size at most $\kappa_\alpha^{++}$.
:::

::: exercise exr:east-increasing {level=4 source=shelah1994}
Let $\Pi$ be the set of all functions $f$ on $\omega$ with $f(n) < \omega_n$ for all $n$. For $f, g \in \Pi$ write $f <^* g$ if $f(n) < g(n)$ for all but finitely many $n$.

1. Let $B \subseteq \Pi$ with $|B| \le \aleph_\omega$. Find a $g \in \Pi$ with $f <^* g$ for all $f \in B$.
2. Build a sequence $(f_\xi)_{\xi < \omega_{\omega + 1}}$ in $\Pi$ with $f_\eta <^* f_\xi$ for all $\eta < \xi$.
3. Suppose $2^{\aleph_\omega} = \aleph_{\omega + 1}$. Show that we can choose the sequence such that each $h \in \Pi$ satisfies $h <^* f_\xi$ for some $\xi$.
4. Our proof of part 3 uses the hypothesis on $2^{\aleph_\omega}$. Shelah proved in ZFC that there is an infinite set $A \subseteq \omega$ such that the product of the $\omega_n$ with $n \in A$ has a sequence of length $\omega_{\omega + 1}$ with both properties. Read about it in the source. Let $C$ be a set of functions in this product such that each function of the product is $<^*$ some member of $C$. Use the theorem of Shelah to show $|C| \ge \aleph_{\omega + 1}$.
:::

::: exercise exr:east-lean {level=2 lean=true}
Prove the two laws of @prop:east-laws in Lean with the help of Mathlib. Then prove $2^{\aleph_0} \ne \aleph_\omega$ from the second one.
:::

## Talk about it

- Explain to a friend why $2^{\aleph_0}$ can be $\aleph_{\omega + 1}$ and cannot be $\aleph_\omega$.
- Two builders work on the same house, and one of them destroys the work of the other. What does Easton's lemma say about two posets?
- *Teach it.* Show with the table of @ex:east-table how one value at $\aleph_1$ changes the values at larger cardinals.
- Is GCH a natural rule? Which of the models in this chapter looks natural to you, and why?
- Project: write a longer table for the program, with a singular value and a jump, and predict its answers for ten powers before you run it.
