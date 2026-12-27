---
title: Which data give back the group
---

Let $G$ be the group $\mathbb{Z}/2$ with the generator $g$, and let $K$ be a field of characteristic different from 2. How much of $G$ can we see from its representations?

A representation $V$ is a space with a map $g$ with $g^2 = 1$. So $V$ is the sum of the subspace $V_+$, where $g$ is $1$, and the subspace $V_-$, where $g$ is $-1$. Let $K$ be the trivial representation of dimension 1, and $L$ the one with $g = -1$. A linear map $V \to W$ commutes with $g$ exactly if it sends $V_+$ to $W_+$ and $V_-$ to $W_-$.

Now forget $g$, and keep the spaces and the maps. We look for families of linear maps $\theta_V \colon V \to V$, one for each representation, such that
$$ \theta_W \circ f = f \circ \theta_V \qquad \text{for each map of representations } f \colon V \to W . $$ {#eq:tnfg-natural}
On $K$ and $L$ the maps are numbers, $\theta_K = a$ and $\theta_L = b$. A vector $v \in V_+$ is the image of $1$ under a map of representations $K \to V$, so $\theta_V v = a v$. In the same way $\theta_V v = b v$ for $v \in V_-$. So a family is a pair $(a, b)$, and each pair gives a family. The pair $(1, 1)$ is the neutral element, $(1, -1)$ is $g$, and $(5, 7)$ is no element of the group.

*The tensor product.* An element of a group acts on $V \otimes W$ by $g \otimes g$, and it acts on the trivial representation by $1$. We ask the same of our families:
$$ \theta_{V \otimes W} = \theta_V \otimes \theta_W , \qquad \theta_K = 1 . $$ {#eq:tnfg-tensor}
The second equation says $a = 1$. The map $L \otimes L \to K$ with $1 \otimes 1 \mapsto 1$ is a map of representations, since $(-1)(-1) = 1$. By @eq:tnfg-natural the family acts on $L \otimes L$ by $a = 1$, and by @eq:tnfg-tensor it acts there by $b^2$. So $b^2 = 1$, and only $(1, 1)$ and $(1, -1)$ are left. These are the two elements of $G$.

::: example ex:tnfg-not-monoidal (A family with a factor 2)
Let $G \neq 1$ be a finite group and $K = \mathbb{C}$. Each $V$ is the sum of the space $V^G$ of invariant vectors and of the irreducible subrepresentations that are not trivial. Let $\theta_V$ be $1$ on $V^G$ and $2$ on the other part. Then $\theta_K = 1$, and @eq:tnfg-natural holds by Schur's lemma.

Let $V$ be irreducible and not trivial. Then $\theta_V \otimes \theta_{V^*} = 2 \cdot 2 = 4$. But $V \otimes V^* \cong \operatorname{End}(V)$ contains the identity map, which is invariant, and there $\theta_{V \otimes V^*}$ is $1$. So @eq:tnfg-tensor fails, and $\theta$ is no element of $G$. It is an element of the group algebra: $e_0 = \frac{1}{\lvert G \rvert} \sum_{g \in G} g$ acts as the projection to $V^G$, hence $\theta$ is the action of $2 - e_0$.
:::

In general the first condition gives the group algebra, and the second one cuts the group out of it.

::: check chk:tnfg-opening
1. Which family for $\mathbb{Z}/2$ is the action of the element $3 + 5g$ of $K[G]$?
2. In @ex:tnfg-not-monoidal replace the factor 2 by $-1$. For which finite groups does this family satisfy @eq:tnfg-tensor?
:::
