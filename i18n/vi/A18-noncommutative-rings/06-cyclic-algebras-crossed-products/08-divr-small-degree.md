---
title: "Các bậc nhỏ"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/08-divr-small-degree.md
source_hash: "8dd9b750"
translator: agent
reviewed_by: ""
---

Trong bậc $2$, mọi đại số chia là một đại số quaternion, và do đó là một đại số cyclic. Trong bậc $3$, mọi đại số chia cũng là đại số cyclic, theo một định lý của Wedderburn.

## Bậc hai

::: proposition prop:divr-degree-two (Đại số chia bậc hai) {lean="none: Mathlib has quaternion algebras but no cyclic algebras"}
Cho $F$ là một trường có đặc số $\neq 2$.

1. Cho $a \in F$ khác không và không phải là một bình phương trong $F$, cho $K = F(\alpha)$ với $\alpha^2 = a$, và cho $\sigma(x + y\alpha) = x - y\alpha$. Khi đó $(K/F, \sigma, b) \cong (a, b)_F$ với mỗi $b \in F^\times$.
2. Mọi đại số chia tâm $D$ bậc $2$ trên $F$ đều đẳng cấu với một đại số quaternion $(a, b)_F$.
:::

::: proof
*Phần 1.* Đa thức $X^2 - a$ không có nghiệm trong $F$, nên $K = F \oplus F\alpha$ là một trường. Ánh xạ $\sigma$ là một tự đẳng cấu cấp $2$ của $K$. Trường cố định của $\sigma$ là $F$, vì $x - y\alpha = x + y\alpha$ cho $2y = 0$ và $y = 0$. Trong $A = (K/F, \sigma, b)$, ta có
$$ \alpha^2 = a , \qquad u^2 = b , \qquad u \alpha = \sigma(\alpha) u = -\alpha u . $$
Theo A6, @lem:csa-quaternion-maps, có một đồng cấu $\varphi : (a, b)_F \to A$ với $\varphi(i) = \alpha$ và $\varphi(j) = u$, trong đó $(a, b)_F$ là đại số quaternion của @def:csa-quaternion-algebra. Hạt nhân của $\varphi$ là một iđêan hai phía không chứa $1$, và $(a, b)_F$ là đại số đơn (A6, @prop:csa-quaternion-simple). Vậy $\varphi$ là đơn ánh. Cả hai đại số đều có số chiều $4$, nên $\varphi$ là một đẳng cấu.

*Phần 2.* Cho $x \in D$ với $x \notin F$. Vành $F[x]$ giao hoán, hữu hạn chiều trên $F$ và không có ước của không, nên nó là một trường. Theo A6, @prop:csa-maximal-subfield, $[F[x] : F] \leq 2$, và do đó $[F[x] : F] = 2$. Cho $X^2 + \beta X + \gamma$ là đa thức tối tiểu của $x$. Khi đó $\alpha = x + \beta/2$ thỏa $\alpha^2 = \beta^2/4 - \gamma = a \in F$, và $\alpha \notin F$. Nếu $a = c^2$ với $c \in F$, thì $(\alpha - c)(\alpha + c) = 0$ trong trường $F[x]$, và $\alpha = \pm c \in F$, điều này sai. Vậy $a$ không phải là một bình phương trong $F$, $K = F[x] = F(\alpha)$, và $G = \{1, \sigma\}$, với ánh xạ $\sigma$ của phần 1, là một nhóm gồm $2$ tự đẳng cấu của $K$ có trường cố định $F$. Theo @prop:divr-crossed-converse, $D \cong (K, G, c)$ với một hệ nhân tử $c$. Theo @lem:divr-cyclic-crossed, $D \cong (K/F, \sigma, b)$ với một $b \in F^\times$ nào đó, và theo phần 1, $D \cong (a, b)_F$.
:::

A6 chứng minh phần 2 cho mọi đại số đơn tâm có số chiều $4$ trong @exr:csa-degree-two; lời giải của bài tập đó áp dụng trực tiếp định lý Skolem-Noether cho $\alpha \mapsto -\alpha$. Phần 1 và @thm:divr-norm-criterion cho lại phép thử của A6: $(a, b)_F$ là một đại số chia khi và chỉ khi $b$ không có dạng $x^2 - a y^2$ với $x, y \in F$. Chẳng hạn, $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 3) \cong (-1, 3)_{\mathbb{Q}}$ là đại số chia của @ex:divr-gaussian.

## Bậc ba

::: theorem thm:divr-wedderburn-cubic (Định lý Wedderburn về bậc ba) {lean="none: stated without proof"}
Cho $D$ là một đại số chia tâm bậc $3$ trên một trường $F$. Khi đó $D \cong (K/F, \sigma, b)$ với một trường con $K$ bậc $3$ của $D$, một tự đẳng cấu $\sigma$ cấp $3$ của $K$ có trường cố định $F$, và một $b \in F^\times$ nào đó.
:::

Định lý này có từ bài báo năm 1921 của Wedderburn [@wedderburn1921]. Ta không chứng minh nó. Theo @prop:divr-crossed-converse và @lem:divr-cyclic-crossed, chỉ cần tìm một trường con $K$ bậc $3$ của $D$ có một tự đẳng cấu cấp $3$. Phần khó của chứng minh là tìm một trường con như vậy. Với đại số của @sec:divr-degree-three, trường con $\mathbb{Q}(\theta)$ tốt ngay từ cách dựng.

::: check chk:divr-small-degree

1. Viết $\mathbb{H} = (\mathbb{C}/\mathbb{R}, \sigma, -1)$ dưới dạng $(a, b)_{\mathbb{R}}$.
2. Trong phần 2 của chứng minh, vì sao $F[x]$ không có ước của không?
3. $(\mathbb{Q}(\sqrt 2)/\mathbb{Q}, \sigma, 3)$ có phải là một đại số chia không? Hãy dùng $x^2 - 2y^2 = 3$.
:::
