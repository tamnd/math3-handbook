---
title: Beyond finite dimension
---

The submodules of a Verma module of $\mathfrak{sl}_2$ are again Verma modules. For larger algebras the maps between Verma modules are known too. This section proves the first facts and states the two main theorems.

## Maps between Verma modules

::: proposition prop:hwm-verma-injective (Maps are injective)
Let $\lambda, \mu \in H^*$. Every nonzero homomorphism $M(\mu) \to M(\lambda)$ is injective. If one exists, then $\mu \leq \lambda$.
:::

::: proof
Let $\varphi$ be such a homomorphism. By @prop:hwm-verma-free, $\varphi(v_\mu) = uv_\lambda$ with $u \in U(\mathfrak{n}^-)$. Since $v_\mu$ generates $M(\mu)$, $u \neq 0$. Every element of $M(\mu)$ is $u'v_\mu$ with $u' \in U(\mathfrak{n}^-)$, and its image is $u'uv_\lambda$. If $u' \neq 0$, then $u'u \neq 0$ by @cor:pbw-domain, and the image is not $0$. The second statement holds because $\mu$ is a weight of $M(\lambda)$.
:::

By @lem:hwm-simple-step such maps exist when $\lambda(h_\alpha)$ is an integer $\geq 0$ for a simple root $\alpha$: we get $M(\lambda - (m + 1)\alpha) \subseteq M(\lambda)$ with $m = \lambda(h_\alpha)$. To see the pattern, let
$$ \rho = \tfrac12\sum_{\beta \in \Phi^+} \beta . $$ {#eq:hwm-rho}
For $\mathfrak{sl}_2$ this is $\rho = \tfrac12\alpha$, so $\rho(h) = 1$. For $\mathfrak{sl}_3$ it is $\rho = \alpha_1 + \alpha_2$, and $\rho(h_{\alpha_1}) = \rho(h_{\alpha_2}) = 2 - 1 = 1$.

In general $\rho(h_\alpha) = 1$ for every simple root $\alpha$. To see this, let $s_\alpha(\mu) = \mu - \mu(h_\alpha)\alpha$ be the reflection of $\alpha$. It maps roots to roots (@thm:rtsp-euclidean). A positive root $\beta \neq \alpha$ has a positive coefficient at a simple root other than $\alpha$, and $s_\alpha(\beta)$ has the same coefficient there. So $s_\alpha(\beta)$ is positive, and it is not $\alpha$. So $s_\alpha$ permutes the positive roots other than $\alpha$, and it sends $\alpha$ to $-\alpha$. This gives $s_\alpha(\rho) = \rho - \alpha$, and $\rho(h_\alpha) = 1$. So the submodule above has the highest weight
$$ \lambda - (\lambda + \rho)(h_\alpha)\,\alpha = s_\alpha(\lambda + \rho) - \rho . $$ {#eq:hwm-dot}
The right side makes sense for every positive root $\alpha$. For $\mathfrak{sl}_2$ it is the reflection $\lambda \mapsto -\lambda - 2$.

## Two theorems

For $\lambda, \mu \in H^*$ and $\alpha \in \Phi^+$ we say that $\mu$ is one step below $\lambda$ if $(\lambda + \rho)(h_\alpha)$ is an integer $\geq 1$ and $\mu = s_\alpha(\lambda + \rho) - \rho$. We write $\mu \preceq \lambda$ if there is a chain of such steps from $\lambda$ to $\mu$, for various $\alpha$. The chain may be empty.

We state two theorems without proof.

Verma's theorem [@verma1968] says that if $\mu \preceq \lambda$, then there is a nonzero homomorphism $M(\mu) \to M(\lambda)$, and it is unique up to a factor. By @prop:hwm-verma-injective it is injective. So $M(\lambda)$ contains exactly one submodule isomorphic to $M(\mu)$.

A theorem of Bernstein, Gelfand and Gelfand [@bernstein1971] gives the converse. If there is a nonzero homomorphism $M(\mu) \to M(\lambda)$, then $\mu \preceq \lambda$. They prove more. Every Verma module has a finite chain of submodules with irreducible quotients. Each quotient is an $L(\mu)$, and $L(\mu)$ occurs for $M(\lambda)$ exactly when $\mu \preceq \lambda$.

Both theorems hold for every semisimple $\mathfrak{g}$ over $\mathbb{C}$ and all $\lambda, \mu \in H^*$. Proofs are in [@etingof2024, Theorems 15.11 and 20.13]. @exr:hwm-verma-maps proves the existence part of Verma's theorem for $\mathfrak{sl}_3$.

::: example ex:hwm-six (Six Verma modules in $M(0)$ for $\mathfrak{sl}_3$)
Let $\mathfrak{g} = \mathfrak{sl}_3$ and $\lambda = 0$, so $\lambda + \rho = \rho = \alpha_1 + \alpha_2$. The steps with the three reflections, repeated as long as possible, reach the weights
$$ 0, \quad -\alpha_1, \quad -\alpha_2, \quad -2\alpha_1 - \alpha_2, \quad -\alpha_1 - 2\alpha_2, \quad -2\alpha_1 - 2\alpha_2 . $$
After the shift by $\rho$ they are the six roots, so these are six different weights. By the two theorems $M(0)$ contains exactly the six Verma modules with these highest weights. At $-2\alpha_1 - 2\alpha_2$ no $(\mu + \rho)(h_\alpha)$ is positive, so $M(-2\alpha_1 - 2\alpha_2)$ is irreducible.

The dimensions of the six modules give a check. Take the signs $+, -, -, +, +, -$ in the order above. The alternating sum of the six partition functions is
$$ p(\gamma) - p(\gamma - \alpha_1) - p(\gamma - \alpha_2) + p(\gamma - 2\alpha_1 - \alpha_2) + p(\gamma - \alpha_1 - 2\alpha_2) - p(\gamma - 2\alpha_1 - 2\alpha_2) . $$
By @eq:hwm-partition-a2 this is $1$ for $\gamma = 0$. A program finds $0$ for all other $\gamma = a\alpha_1 + b\alpha_2$ with $a, b \leq 12$. These are the multiplicities of the trivial module $L(0)$. Chapter 12 proves a formula of this kind for every $L(\lambda)$ of finite dimension.
:::

## The category of these modules

Verma modules and their quotients live in a category of modules that Bernstein, Gelfand and Gelfand introduced. It is called the category $\mathcal{O}$. Its objects are the $\mathfrak{g}$-modules $V$ with three properties [@etingof2024, Definition 15.1].

- $V$ is generated by finitely many vectors.
- $V$ is the direct sum of its weight spaces.
- There are finitely many $\lambda_1, \dots, \lambda_r \in H^*$ such that every weight $\mu$ of $V$ satisfies $\mu \leq \lambda_i$ for some $i$.

By @thm:hwm-structure every highest weight module is an object, with $r = 1$. The homomorphisms are those of $\mathfrak{g}$-modules. Humphreys wrote a book about this category [@humphreys2008].

Every irreducible object $V$ is one of the $L(\lambda)$. To see this, start with a weight $\mu$ of $V$. Only finitely many $\nu \in H^*$ satisfy $\mu \leq \nu \leq \lambda_i$ for some $i$. So $V$ has a weight $\nu \geq \mu$ that no other weight of $V$ exceeds. A nonzero vector $v \in V_\nu$ is a highest weight vector, because $L_\beta v \subseteq V_{\nu + \beta} = 0$ for $\beta \in \Phi^+$. It generates $V$, and @thm:hwm-classification applies.

## Algebras of infinite dimension

The construction needs a decomposition like @eq:hwm-triangular, a PBW theorem and an order on the weights. It does not need $\dim \mathfrak{g}$ to be finite, and @thm:pbw-theorem holds for every dimension. Kac-Moody algebras have such a decomposition and may have infinitely many positive roots. They have Verma modules and irreducible quotients $L(\lambda)$ of the same kind [@kac1990, Chapter 9]. Their weight spaces also have finite dimension. The volume A20 treats these algebras.

::: check chk:hwm-limits
1. Let $\mathfrak{g} = \mathfrak{sl}_2$. For which $\lambda$ is there a $\mu \neq \lambda$ with $\mu \preceq \lambda$? Compare with @prop:hwm-sl2-verma.
2. For $\mathfrak{sl}_3$ let $\lambda(h_{\alpha_1}) = \lambda(h_{\alpha_2}) = -\tfrac12$. For which positive root can you make a step below $\lambda$, and which weight do you reach?
3. Is $U(\mathfrak{g})$, with $\mathfrak{g}$ acting by left multiplication, an object of the category $\mathcal{O}$?
:::
