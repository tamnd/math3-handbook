---
title: The Drinfeld center
---

A monoidal category may have no braiding, for example graded spaces over a group that is not abelian. The center of a group $G$ consists of the elements that commute with all others. Can we do the same with a monoidal category? For an object $Z$ the statement $Z \otimes X \cong X \otimes Z$ is not enough. We have to say which isomorphism we mean, and one object can have several good choices.

::: definition def:brcr-center (Half braiding, Drinfeld center)
Let $\mathcal{C}$ be a monoidal category. A *half braiding* on an object $Z$ is a natural isomorphism $\gamma_X \colon Z \otimes X \to X \otimes Z$, for all objects $X$ of $\mathcal{C}$, with
$$ \gamma_{X \otimes Y} = (1_X \otimes \gamma_Y) \circ (\gamma_X \otimes 1_Y) $$ {#eq:brcr-half}
for all $X$ and $Y$. The **Drinfeld center** $\mathcal{Z}(\mathcal{C})$ has the pairs $(Z, \gamma)$ of an object and a half braiding as objects. A morphism $(Z, \gamma) \to (Z', \gamma')$ is a morphism $f \colon Z \to Z'$ of $\mathcal{C}$ with
$$ (1_X \otimes f) \circ \gamma_X = \gamma'_X \circ (f \otimes 1_X) \qquad \text{for all } X . $$ {#eq:brcr-center-morphism}
:::

@fig:brcr-half-braiding shows rule @eq:brcr-half.

::: figure fig:brcr-half-braiding {fig=f14-brcr-half-braiding width=0.9}
The rule for a half braiding. The thick strand is $Z$. Left: $Z$ crosses over $X \otimes Y$ in one step. Right: it crosses over $X$ and then over $Y$. There is no crossing of $X$ and $Y$, because $\mathcal{C}$ need not have a braiding.
:::

The rule is the first hexagon for one fixed object. The second hexagon returns as the definition of the tensor product. As in @prop:brcr-unit, rule @eq:brcr-half for $X = Y = I$ gives $\gamma_I = 1_Z$, with units left out.

::: theorem thm:brcr-center (The center is braided)
Let $\mathcal{C}$ be a monoidal category. The center $\mathcal{Z}(\mathcal{C})$ is a braided monoidal category with
$$ (Z, \gamma) \otimes (Z', \gamma') = (Z \otimes Z', \delta) , \qquad \delta_X = (\gamma_X \otimes 1_{Z'}) \circ (1_Z \otimes \gamma'_X) , $$ {#eq:brcr-center-tensor}
the unit object $I$ with $\gamma_X = 1_X$ after the unit maps, and the braiding $\sigma_{(Z, \gamma), (Z', \gamma')} = \gamma_{Z'} \colon Z \otimes Z' \to Z' \otimes Z$.
:::

::: proof
*The tensor product of objects.* The maps $\delta_X$ are natural in $X$ and invertible. For @eq:brcr-half we compute
$$ \begin{aligned} \delta_{X \otimes Y} &= (1_X \otimes \gamma_Y \otimes 1_{Z'}) (\gamma_X \otimes 1_Y \otimes 1_{Z'}) (1_Z \otimes 1_X \otimes \gamma'_Y) (1_Z \otimes \gamma'_X \otimes 1_Y) \\ &= (1_X \otimes \gamma_Y \otimes 1_{Z'}) (1_X \otimes 1_Z \otimes \gamma'_Y) (\gamma_X \otimes 1_{Z'} \otimes 1_Y) (1_Z \otimes \gamma'_X \otimes 1_Y) = (1_X \otimes \delta_Y) (\delta_X \otimes 1_Y) . \end{aligned} $$
The two factors in the middle act on different strands, and the interchange law exchanges them.

*The tensor product of morphisms.* Let $f$ and $f'$ satisfy @eq:brcr-center-morphism. In $(1_X \otimes f \otimes f') \circ \delta_X$ we move $f$ through $\gamma_X$ and $f'$ through $\gamma'_X$. So $f \otimes f'$ is a morphism of the center. For three objects both ways to put brackets give the half braiding $(\gamma_X \otimes 1 \otimes 1)(1 \otimes \gamma'_X \otimes 1)(1 \otimes 1 \otimes \gamma''_X)$. So $\alpha$ is a morphism of the center, and so are $\lambda$ and $\rho$. The pentagon and the triangle hold because they hold in $\mathcal{C}$.

*The braiding is a morphism of the center.* The source $(Z, \gamma) \otimes (Z', \gamma')$ has the half braiding $\delta_X = (\gamma_X \otimes 1_{Z'})(1_Z \otimes \gamma'_X)$ and the target has $(\gamma'_X \otimes 1_Z)(1_{Z'} \otimes \gamma_X)$. We must show
$$ (1_X \otimes \gamma_{Z'}) (\gamma_X \otimes 1_{Z'}) (1_Z \otimes \gamma'_X) = (\gamma'_X \otimes 1_Z) (1_{Z'} \otimes \gamma_X) (\gamma_{Z'} \otimes 1_X) . $$
By @eq:brcr-half the left-hand side is $\gamma_{X \otimes Z'} \circ (1_Z \otimes \gamma'_X)$ and the right-hand side is $(\gamma'_X \otimes 1_Z) \circ \gamma_{Z' \otimes X}$. These are equal by the naturality of $\gamma$ for the morphism $\gamma'_X \colon Z' \otimes X \to X \otimes Z'$.

*It is invertible.* By definition $\gamma_{Z'}$ has an inverse in $\mathcal{C}$. If $f$ is an isomorphism with @eq:brcr-center-morphism, then $f^{-1}$ satisfies it too. So the inverse is a morphism of the center.

*It is natural.* For morphisms in the second argument this is the naturality of $\gamma$. For a morphism $f \colon (Z, \gamma) \to (W, \kappa)$ in the first argument it is @eq:brcr-center-morphism for $X = Z'$.

*The hexagons.* The first one for $(Z, \gamma)$, $(Z', \gamma')$, $(Z'', \gamma'')$ is $\gamma_{Z' \otimes Z''} = (1 \otimes \gamma_{Z''})(\gamma_{Z'} \otimes 1)$, the rule @eq:brcr-half. The second one is $\delta_{Z''} = (\gamma_{Z''} \otimes 1)(1 \otimes \gamma'_{Z''})$, the definition of $\delta$.
:::

## The center of graded spaces

Let $G$ be a group. In $\mathsf{Vect}_K(G)$ a space in degree $g$ cannot commute with $K_h$ if $gh \neq hg$. But a sum of several degrees can.

::: proposition prop:brcr-center-graded (Graded spaces with an action)
1. The center of $\mathsf{Vect}_K(G)$ is isomorphic to the following category. An object is a $G$-graded space $V$ with a linear left action of $G$ such that
$$ h \cdot V_g \subseteq V_{h g h^{-1}} \qquad (g, h \in G) . $$ {#eq:brcr-crossed}
A morphism is a linear map that keeps degrees and commutes with $G$. The half braiding is $\gamma_X(v \otimes x) = x \otimes h^{-1} v$ for $x \in X_h$.
2. The tensor product of the center has the action $h \cdot (v \otimes w) = hv \otimes hw$, and the braiding is $\sigma(v \otimes w) = w \otimes g^{-1} v$ for $w$ of degree $g$.
3. Let $G$ be finite and $K = \mathbb{C}$. The simple objects of finite dimension correspond, up to isomorphism, to the pairs $(C, M)$. Here $C$ is a conjugacy class of $G$ and $M$ is an irreducible representation of the centralizer $C_G(g)$ of one chosen element $g \in C$. The dimension of the object is $\lvert C \rvert \cdot \dim M$.
:::

::: proof
1. Let $\gamma$ be a half braiding on $V$. For $h \in G$ the map $\gamma_{K_h} \colon V \otimes K_h \to K_h \otimes V$ has the form $v \otimes 1 \mapsto 1 \otimes \tau_h(v)$ with a bijective linear map $\tau_h \colon V \to V$. For $x \in X_h$ the map $K_h \to X$, $1 \mapsto x$, is a morphism, so naturality gives
$$ \gamma_X(v \otimes x) = x \otimes \tau_h(v) \qquad (x \in X_h) . $$ {#eq:brcr-tau}
For $v \in V_g$ the left-hand side has the degree $gh$. So $\tau_h(v)$ has the degree $h^{-1} g h$. Rule @eq:brcr-half for $x \in X_h$ and $y \in Y_k$ says that $\tau_{hk} = \tau_k \circ \tau_h$, since $x \otimes y$ has the degree $hk$. Put $h \cdot v = \tau_h^{-1}(v)$. Then $(hk) \cdot v = \tau_h^{-1}(\tau_k^{-1}(v)) = h \cdot (k \cdot v)$. In particular $\tau_1 \circ \tau_1 = \tau_1$, and $\tau_1$ is bijective, so $\tau_1 = 1$. This is an action with @eq:brcr-crossed. Conversely, each such action gives by @eq:brcr-tau with $\tau_h(v) = h^{-1} v$ a natural isomorphism that satisfies @eq:brcr-half, by the same computation. Condition @eq:brcr-center-morphism for $X = K_h$ says $f \circ \tau_h = \tau'_h \circ f$, and by @eq:brcr-tau this is enough for all $X$.

2. By @eq:brcr-center-tensor $\delta_X(v \otimes w \otimes x) = x \otimes h^{-1} v \otimes h^{-1} w$ for $x \in X_h$. The braiding is $\gamma_W$.

3. Let $V \neq 0$ be an object. For a class $C$ the sum $V_C = \bigoplus_{g \in C} V_g$ is a subobject by @eq:brcr-crossed, and $V$ is the direct sum of the $V_C$. So if $V$ is simple, then $V = V_C$ for one class. Fix $g \in C$. The centralizer $C_G(g)$ acts on $V_g$. For $g' = t g t^{-1}$ we have $V_{g'} = t \cdot V_g$. So a subobject $U$ of $V_C$ is determined by $U_g$. Conversely, let $N \subseteq V_g$ be a subrepresentation of $C_G(g)$. Then the sum of the spaces $t \cdot N$ is a subobject whose part of degree $g$ is $N$, since $t \cdot V_g = V_g$ only for $t \in C_G(g)$. Hence $V_C$ is simple exactly if $V_g$ is irreducible. Its dimension is $\lvert C \rvert \cdot \dim V_g$.

An isomorphism of objects gives an isomorphism of the representations $V_g$. Conversely, let $\varphi \colon V_g \to V'_g$ be an isomorphism of representations of $C_G(g)$. Then $t \cdot v \mapsto t \cdot \varphi(v)$ is well defined, since $t$ is determined by the degree up to a factor in $C_G(g)$ on the right. It is an isomorphism $V_C \to V'_C$. Each irreducible $M$ occurs: choose elements $t_i$ with $C = \{ t_i g t_i^{-1} \}$, one for each element of $C$. Let $V$ be the direct sum of copies $t_i M$ of $M$, with $t_i M$ in degree $t_i g t_i^{-1}$. For $h \in G$ there is exactly one $k$ with $h t_i = t_k z$ and $z \in C_G(g)$, and we put $h \cdot t_i m = t_k (z m)$. Since $t_k g t_k^{-1} = h t_i g t_i^{-1} h^{-1}$, @eq:brcr-crossed holds. If $h' t_k = t_l z'$, then $h' h t_i = t_l z' z$, so this is an action.
:::

::: example ex:brcr-center-s3 (The center for $S_3$)
The group $S_3$ has three classes.

- The class of $1$ has the centralizer $S_3$, with irreducible representations of the dimensions 1, 1, 2. This gives three simple objects with these dimensions.
- The class of $(1\ 2)$ has 3 elements, and the centralizer has order 2. This gives two simple objects of dimension 3.
- The class of $(1\ 2\ 3)$ has 2 elements, and the centralizer has order 3. This gives three simple objects of dimension 2.

So there are 8 simple objects with the dimensions $1, 1, 2, 3, 3, 2, 2, 2$. The sum of the squares is $1 + 1 + 4 + 9 + 9 + 4 + 4 + 4 = 36 = \lvert S_3 \rvert^2$.
:::

The number of irreducible representations of a finite group over $\mathbb{C}$ is the number of its classes (@cor:chor-sum-squares). So a program can count the simple objects from the multiplication table `g`:

```go file=examples/F14/braids/center.go region=center
for _, class := range g.classes(all) {
    a := class[0]
    var z []int // the centralizer of a
    for x := range g {
        if g[a][x] == g[x][a] {
            z = append(z, x)
        }
    }
    out = append(out, Pair{len(class), len(z), len(g.classes(z))})
}
```

::: check chk:brcr-center
1. Where does the proof of @thm:brcr-center use that $\gamma$ is natural, apart from the naturality of the braiding?
2. Let $V$ be an object of the center of $\mathsf{Vect}_K(G)$ with all vectors in degree 1. What is it?
3. Compute $\sigma \circ \sigma$ on $v \otimes w$ for $v$ of degree $g$ and $w$ of degree $h$ in the center, if $G$ is abelian.
:::
