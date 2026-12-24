---
title: "Quán tính"
source: content/C8-classical-mechanics/06-rigid-bodies/03-rigb-inertia.md
source_hash: "178a42c5"
translator: agent
reviewed_by: ""
---

Một điểm có khối lượng $m$ có động năng $\frac12m\lvert\mathbf{v}\rvert^2$. Với một vật quay, vận tốc góc thay cho $\mathbf{v}$, và một ma trận đối xứng thay cho $m$.

## Tensor quán tính

Theo @prop:rigb-velocities điểm $\mathbf{b}_i$ có tốc độ $\lvert\boldsymbol{\Omega} \times \mathbf{b}_i\rvert$, và $\lvert\boldsymbol{\Omega} \times \mathbf{b}\rvert^2 = \lvert\boldsymbol{\Omega}\rvert^2\lvert\mathbf{b}\rvert^2 - (\boldsymbol{\Omega} \cdot \mathbf{b})^2$ theo @prop:cross-orthogonal. Đây là một dạng toàn phương theo $\boldsymbol{\Omega}$.

::: definition def:rigb-inertia-tensor (Tensor quán tính)
Với vật này, **tensor quán tính** đối với $\mathbf{0}$ là ma trận đối xứng
$$ \mathbb{I} = \sum_i m_i\bigl(\lvert\mathbf{b}_i\rvert^2\,I - \mathbf{b}_i\mathbf{b}_i^{\mathsf T}\bigr) . $$ {#eq:rigb-inertia}
:::

::: lean def:rigb-inertia-tensor
:::

Vậy động năng là
$$ T = \tfrac12\sum_i m_i\lvert\boldsymbol{\Omega} \times \mathbf{b}_i\rvert^2 = \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} . $$ {#eq:rigb-kinetic}
Với một vectơ đơn vị $\mathbf{n}$, số $\mathbb{I}\mathbf{n} \cdot \mathbf{n} = \sum_i m_i\lvert\mathbf{n} \times \mathbf{b}_i\rvert^2$ là tổng của các khối lượng nhân với bình phương khoảng cách từ chúng đến đường thẳng của $\mathbf{n}$. Đây là mômen quán tính đối với trục này (@def:moment-of-inertia). Ma trận $\mathbb{I}$ không đổi, vì các $\mathbf{b}_i$ không đổi. Trong hệ quy chiếu không gian ma trận sẽ là $R\,\mathbb{I}R^{\mathsf T}$, thay đổi cùng với vật.

Mômen động lượng có cùng ma trận đó. Trong không gian, $\mathbf{M}_s = \sum_i m_i\,\mathbf{x}_i \times \mathbf{x}_i'$ (@def:nwtn-angular-momentum). Theo @prop:rigb-velocities và @eq:rigb-cross-rotation nó là $R\sum_i m_i\,\mathbf{b}_i \times (\boldsymbol{\Omega} \times \mathbf{b}_i)$. Đồng nhất thức $\mathbf{b} \times (\boldsymbol{\Omega} \times \mathbf{b}) = \lvert\mathbf{b}\rvert^2\boldsymbol{\Omega} - (\mathbf{b} \cdot \boldsymbol{\Omega})\mathbf{b}$ cho
$$ \mathbf{M}_s = R\,\mathbf{M} , \qquad \mathbf{M} = \mathbb{I}\,\boldsymbol{\Omega} . $$ {#eq:rigb-momentum}
Vectơ $\mathbf{M}$ là mômen động lượng trong hệ quy chiếu gắn với vật. Nói chung nó không song song với $\boldsymbol{\Omega}$, và phần còn lại của chương nói về điều này.

::: definition def:rigb-principal-moments (Mômen quán tính chính)
Các trị riêng $I_1, I_2, I_3$ của $\mathbb{I}$ là các **mômen quán tính chính** của vật đối với $\mathbf{0}$. Các đường thẳng của một cơ sở trực chuẩn gồm các vectơ riêng là các trục chính của nó.
:::

::: lean def:rigb-principal-moments
:::

Theo @cor:principal-axes một cơ sở như vậy tồn tại. Ta quay các tọa độ của vật để các trục này là các trục tọa độ. Khi đó $\mathbb{I} = \operatorname{diag}(I_1, I_2, I_3)$ và $2T = I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2$.

Theo @eq:rigb-kinetic, $\mathbb{I}\mathbf{w} \cdot \mathbf{w} \ge 0$, và nó chỉ bằng $0$ nếu mọi $\mathbf{b}_i$ song song với $\mathbf{w}$. Vậy với một vật rắn theo nghĩa của @def:rigb-rigid-body ma trận $\mathbb{I}$ là xác định dương, và $I_1, I_2, I_3 > 0$. Nếu khối lượng nằm trên một đường thẳng qua $\mathbf{0}$, thì ít nhất một mômen bằng $0$ và $\mathbb{I}$ không có nghịch đảo. Các công thức của mục này đúng cho một vật như vậy, nhưng các phương trình Euler dưới đây cần $I_i > 0$.

## Tính các mômen

::: example ex:rigb-rod-box-cube (Một thanh, một hình hộp và một hình lập phương)
Cả ba có mật độ không đổi và khối lượng $m$, và $\mathbf{0}$ là tâm.

1. Một thanh mỏng có độ dài $l$ dọc theo $\mathbf{e}_3$: $\int b_3^2 = \frac ml\int_{-l/2}^{l/2}z^2\,dz = \frac{1}{12}ml^2$. Vậy $I_1 = I_2 = \frac{1}{12}ml^2$ và $I_3 = 0$.
2. Một hình hộp có các cạnh $a_1, a_2, a_3$ dọc theo các trục: tích phân của $\rho\,b_j^2$ là $\frac{1}{12}ma_j^2$, như với thanh, và các tích $b_jb_k$ có tích phân $0$ do tính đối xứng. Vậy
$$ I_1 = \tfrac{1}{12}m(a_2^2 + a_3^2) , \qquad I_2 = \tfrac{1}{12}m(a_3^2 + a_1^2) , \qquad I_3 = \tfrac{1}{12}m(a_1^2 + a_2^2) . $$ {#eq:rigb-box}
3. Một hình lập phương cạnh $a$ có $\mathbb{I} = \frac16ma^2I$. Vậy mọi trục qua tâm là một trục chính, và mômen đối với một đường chéo của hình lập phương cũng là $\frac16ma^2$.
:::

Cạnh dài nhất có mômen nhỏ nhất. Một tờ giấy A4 có các cạnh với tỉ số $\sqrt2$. Với $a_1 = \sqrt2\,a_2$ và $a_3 = 0$ công thức @eq:rigb-box cho các mômen $1 : 2 : 3$. Đây là vật chuẩn của ta: $I = (1, 2, 3)$ trong một đơn vị thích hợp.

::: proposition prop:rigb-parallel-axis (Các trục song song)
Cho $m$ là khối lượng của vật, $\mathbb{I}_c$ là tensor quán tính đối với khối tâm, và $\mathbf{a}$ là vectơ từ một điểm khác $P$ đến khối tâm. Tensor quán tính đối với $P$, với các trục song song, là
$$ \mathbb{I}_P = \mathbb{I}_c + m\bigl(\lvert\mathbf{a}\rvert^2\,I - \mathbf{a}\mathbf{a}^{\mathsf T}\bigr) . $$ {#eq:rigb-parallel-axis}
:::

::: proof
Nhìn từ $P$ các điểm là $\mathbf{a} + \mathbf{b}_i$ với $\sum_i m_i\mathbf{b}_i = \mathbf{0}$. Với một vectơ $\mathbf{w}$,
$$ \mathbb{I}_P\mathbf{w} \cdot \mathbf{w} = \sum_i m_i\lvert\mathbf{w} \times \mathbf{a} + \mathbf{w} \times \mathbf{b}_i\rvert^2 = m\lvert\mathbf{w} \times \mathbf{a}\rvert^2 + \mathbb{I}_c\mathbf{w} \cdot \mathbf{w} . $$
Số hạng hỗn hợp là $2(\mathbf{w} \times \mathbf{a}) \cdot (\mathbf{w} \times \sum_i m_i\mathbf{b}_i) = 0$. Hai ma trận đối xứng có cùng dạng toàn phương thì bằng nhau.
:::

::: lean prop:rigb-parallel-axis
:::

Vậy với mỗi hướng, mômen đối với trục qua khối tâm là nhỏ nhất, và một trục ở khoảng cách $d$ thêm vào $md^2$.

::: proposition prop:rigb-triangle (Những mômen nào có thể có)
Các mômen quán tính chính thỏa mãn $I_1 + I_2 \ge I_3$, $I_2 + I_3 \ge I_1$ và $I_3 + I_1 \ge I_2$. Đẳng thức $I_1 + I_2 = I_3$ đúng khi và chỉ khi toàn bộ khối lượng nằm trong mặt phẳng $b_3 = 0$.
:::

::: lean prop:rigb-triangle
:::

Chứng minh là @exr:rigb-triangle. Vậy không vật nào có các mômen $1, 1, 3$. Các mômen $1, 2, 3$ là trường hợp biên của một vật phẳng.

@fig:rigb-ellipsoid cho thấy tập $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$ của một hình hộp, là ellipsoid quán tính của nó. Theo hướng của vectơ đơn vị $\mathbf{n}$ các điểm của nó có khoảng cách $1/\sqrt{\mathbb{I}\mathbf{n} \cdot \mathbf{n}}$ đến $\mathbf{0}$. Nó dài ở nơi mômen nhỏ, nên nó có hình dạng gần giống của vật.

::: figure fig:rigb-ellipsoid {fig=c8-rigb-ellipsoid width=0.7}
Một hình hộp có các cạnh $1.6$, $1$, $0.5$ và ellipsoid quán tính $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$ của nó, được vẽ theo một tỉ lệ thích hợp. Cả hai có cùng các trục chính, và trục dài nhất của ellipsoid nằm dọc theo cạnh dài nhất.
:::

::: check chk:rigb-inertia
1. Bốn khối lượng bằng nhau ở các đỉnh của một hình vuông có tâm $\mathbf{0}$ trong mặt phẳng $b_3 = 0$. Chứng tỏ rằng $I_1 = I_2$ và $I_3 = 2I_1$.
2. Với những vật nào thì $\mathbb{I}$ không xác định dương?
3. Mômen của một vật đối với một trục nào đó là $5$, khối lượng của nó là $2$, và trục cách khối tâm một khoảng $1$. Hãy tìm mômen của nó đối với trục song song cách khối tâm một khoảng $2$.
:::
