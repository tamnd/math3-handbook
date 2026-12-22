---
title: Miền đơn
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/02-lgb-simple-regions.md
source_hash: "234a485f"
translator: agent
reviewed_by: ""
---

Định lý Gauss-Bonnet địa phương nói về một miền của một mặt được bao bởi một đường cong đóng có góc. Mục này cố định loại miền và các góc tại các góc nhọn, và nó mang định lý quay tiếp tuyến có góc (@thm:gpc-hopf-piecewise) từ mặt phẳng sang một bản đồ.

## Đa giác cong

::: definition def:lgb-curvilinear-polygon (Đa giác cong)
Cho $S$ là một mặt định hướng. Một **đa giác cong** trên $S$ là một đường cong đóng liên tục $\boldsymbol{\alpha} \colon [0, \ell] \to S$ với $\boldsymbol{\alpha}(s) \ne \boldsymbol{\alpha}(s')$ khi $0 \le s < s' < \ell$, cùng với một phân hoạch $0 = s_0 < s_1 < \dots < s_k = \ell$. Thu hẹp $\boldsymbol{\alpha}_i$ của $\boldsymbol{\alpha}$ lên $[s_{i-1}, s_i]$ phải thuộc lớp $C^2$ với $\lVert \boldsymbol{\alpha}_i' \rVert = 1$, với mọi $i$. Các điểm $\boldsymbol{\alpha}(s_i)$ là các [đỉnh]{.idx} của nó và các đường cong $\boldsymbol{\alpha}_i$ là các [cạnh]{.idx} của nó.
:::

::: lean def:lgb-curvilinear-polygon
:::

Vậy tham số là độ dài cung trên mỗi cạnh. Tại đỉnh $\boldsymbol{\alpha}(s_i)$ đường cong đi tới với tiếp tuyến đơn vị $\mathbf{T}_i^- = \boldsymbol{\alpha}_i'(s_i)$ và rời đi với $\mathbf{T}_i^+ = \boldsymbol{\alpha}_{i+1}'(s_i)$, trong đó cạnh sau cạnh cuối cùng là cạnh đầu tiên và $s_k$ thay cho $s_0$. Đỉnh là một điểm lùi khi $\mathbf{T}_i^+ = -\mathbf{T}_i^-$.

::: definition def:lgb-exterior-angle (Góc ngoài)
Cho $\boldsymbol{\alpha}(s_i)$ là một đỉnh của một đa giác cong và không phải là điểm lùi. **Góc ngoài của đa giác cong** tại đỉnh này là số $\theta_i \in (-\pi, \pi)$ với
$$ \mathbf{T}_i^+ = \cos\theta_i \, \mathbf{T}_i^- + \sin\theta_i \, (\mathbf{N} \times \mathbf{T}_i^-) . $$ {#eq:lgb-exterior-angle}
:::

::: lean def:lgb-exterior-angle
:::

Số $\lvert \theta_i \rvert$ là góc giữa $\mathbf{T}_i^-$ và $\mathbf{T}_i^+$, và $\theta_i > 0$ khi đường cong rẽ trái tại đỉnh, về phía $\mathbf{N} \times \mathbf{T}_i^-$. Trong mặt phẳng, với $\mathbf{N} = (0, 0, 1)$, vectơ $\mathbf{N} \times \mathbf{T}$ là $\mathbf{T}$ quay một góc $\pi/2$ ngược chiều kim đồng hồ, và $\theta_i$ là góc ngoài $\varepsilon_i$ của @sec:gpc-turning-tangents. Một đỉnh mà tại đó đường cong không rẽ có $\theta_i = 0$, nên ta có thể thêm đỉnh vào một đa giác mà không làm thay đổi các tổng bên dưới. Số $\pi - \theta_i \in (0, 2\pi)$ là [góc trong]{.idx} tại đỉnh.

## Miền đơn trong một bản đồ

::: definition def:lgb-simple-region (Miền đơn)
Cho $\mathbf{x} \colon U \to S$ là một bản đồ dương. Cho $\boldsymbol{\beta}$ là một đường cong đóng trong $U$ sao cho $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ là một đa giác cong không có điểm lùi. Cho $D$ là hợp của $\boldsymbol{\beta}$ và phần trong của nó (@thm:jordan-curve), và giả sử $D \subseteq U$. Khi đó $R = \mathbf{x}(D)$ là một **miền đơn** của $S$. Nếu $\boldsymbol{\beta}$ chạy ngược chiều kim đồng hồ, tức là với $D$ ở bên trái nó, thì $\boldsymbol{\alpha}$ là [biên định hướng dương]{.idx} của $R$.
:::

Điều kiện $D \subseteq U$ là quan trọng. Một vĩ tuyến của mặt cầu là một đường cong đóng trong bản đồ của @ex:lgb-latitude, nhưng chỏm cầu ở phía bắc nó chứa cực bắc, điểm mà bản đồ này bỏ sót. Dù vậy chỏm cầu vẫn là một miền đơn, trong một bản đồ khác. Bản đồ chiếu nổi của @prop:rsf-stereographic từ cực nam chứa toàn bộ chỏm cầu, và phần trong của vĩ tuyến trong bản đồ này là một đĩa.

Vì $\mathbf{x}$ dương, vi phân của nó biến một cơ sở dương của $\mathbb{R}^2$ thành một cơ sở $\mathbf{w}_1, \mathbf{w}_2$ của mặt phẳng tiếp xúc với $(\mathbf{w}_1 \times \mathbf{w}_2) \cdot \mathbf{N} > 0$. Vậy nếu $\boldsymbol{\alpha}$ là biên định hướng dương của $R$, vectơ $\mathbf{N} \times \boldsymbol{\alpha}'$ chỉ vào trong $R$: nhìn từ phía mà $\mathbf{N}$ chỉ tới, miền nằm bên trái biên của nó. @fig:lgb-polygon cho thấy một miền đơn với bốn đỉnh.

::: figure fig:lgb-polygon {fig=g3-lgb-polygon width=1.0}
(a) Một đường cong đóng $\boldsymbol{\beta}$ với bốn góc trong miền xác định $U$ của một bản đồ, chạy ngược chiều kim đồng hồ. (b) Ảnh $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ của nó trên mặt $z = \frac14(u^2 - v^2)$, một đa giác cong bao một miền đơn. Tại mỗi đỉnh các mũi tên cho $\mathbf{T}_i^-$ và $\mathbf{T}_i^+$, và cung tròn đánh dấu góc ngoài $\theta_i$.
:::

## Quay tiếp tuyến trong một bản đồ

Cho $\boldsymbol{\alpha}$ là biên định hướng dương của một miền đơn, với hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ của bản đồ. Trên mỗi cạnh $\boldsymbol{\alpha}_i$ cho $\varphi_i$ là một góc của $\boldsymbol{\alpha}_i'$ so với $\mathbf{e}_1$, như trong @sec:lgb-angles. Khi đó $\varphi_i(s_i) - \varphi_i(s_{i-1})$ là góc mà tiếp tuyến quay được so với hệ khung dọc theo cạnh.

::: theorem thm:lgb-turning-tangents-patch (Quay tiếp tuyến trong một bản đồ)
Cho $\boldsymbol{\alpha}$ là biên định hướng dương của một miền đơn trong một bản đồ dương, với các góc ngoài $\theta_1, \dots, \theta_k$ và các góc $\varphi_i$ của các cạnh của nó so với $\mathbf{e}_1$. Khi đó
$$ \sum_{i=1}^{k} \big( \varphi_i(s_i) - \varphi_i(s_{i-1}) \big) + \sum_{i=1}^{k} \theta_i = 2\pi . $$ {#eq:lgb-turning}
:::

::: proof
Ý tưởng là biến dạng dạng cơ bản thứ nhất của bản đồ thành tích vô hướng của mặt phẳng, nơi @thm:gpc-hopf-piecewise áp dụng được, và theo dõi vế trái của @eq:lgb-turning trên đường đi.

Với $0 \le \tau \le 1$ và $(u, v) \in U$ cho $g_\tau$ là tích trong trên $\mathbb{R}^2$ với ma trận
$$ (1 - \tau) \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} + \tau \begin{pmatrix} E & F \\ F & G \end{pmatrix} . $$
Nó xác định dương, vì cả hai ma trận đều xác định dương. Cho $\mathbf{f}_1$ là bội của $(1, 0)$ có độ dài $1$ theo $g_\tau$. Cho $\mathbf{f}_2$ là vectơ có độ dài $1$ theo $g_\tau$, trực giao với $\mathbf{f}_1$ theo $g_\tau$ và làm cho $\mathbf{f}_1$, $\mathbf{f}_2$ là một cơ sở dương của $\mathbb{R}^2$. Các vectơ này phụ thuộc liên tục vào $\tau$ và $(u, v)$. Đo vận tốc của $\boldsymbol{\beta}$ trong hệ khung này: trên cạnh $i$ đặt
$$ \mathbf{c}_i(\tau, s) = \frac{\big( g_\tau(\boldsymbol{\beta}', \mathbf{f}_1), \ g_\tau(\boldsymbol{\beta}', \mathbf{f}_2) \big)}{\sqrt{g_\tau(\boldsymbol{\beta}', \boldsymbol{\beta}')}} \in S^1 , $$
với $\mathbf{f}_1$, $\mathbf{f}_2$ và $g_\tau$ lấy tại $\boldsymbol{\beta}(s)$ và $\boldsymbol{\beta}' = \boldsymbol{\beta}_i'(s)$. Hàm này liên tục trên hình chữ nhật $[0, 1] \times [s_{i-1}, s_i]$, một tập compact và lồi. Theo @thm:gpc-lifting nó có một hàm góc liên tục $\varphi_i(\tau, s)$. Tại một đỉnh cho $\theta_i(\tau) \in (-\pi, \pi)$ là góc từ $\mathbf{c}_i(\tau, s_i)$ đến $\mathbf{c}_{i+1}(\tau, s_i)$. Góc này được xác định tốt, vì hai vectơ không bao giờ ngược hướng. Thật vậy, chúng ngược hướng đúng khi $\boldsymbol{\beta}_{i+1}'(s_i)$ là một bội âm của $\boldsymbol{\beta}_i'(s_i)$. Điều kiện này không liên quan đến $\tau$, và tại $\tau = 1$ nó sẽ làm đỉnh thành một điểm lùi. Góc của hai vectơ đơn vị không ngược hướng phụ thuộc liên tục vào chúng, nên $\theta_i$ liên tục. Đặt
$$ I(\tau) = \sum_{i=1}^{k} \big( \varphi_i(\tau, s_i) - \varphi_i(\tau, s_{i-1}) \big) + \sum_{i=1}^{k} \theta_i(\tau) . $$
Đây là một hàm liên tục của $\tau$. Nó là một bội của $2\pi$ với mọi $\tau$. Thật vậy, số $\varphi_i(\tau, s_i) + \theta_i(\tau)$ là một góc của $\mathbf{c}_{i+1}(\tau, s_i)$, nên nó sai khác $\varphi_{i+1}(\tau, s_i)$ một bội của $2\pi$. Tổng rút gọn từ một góc của $\mathbf{c}_1(\tau, 0)$ đến một góc khác của cùng vectơ đó. Một hàm liên tục trên một khoảng với giá trị trong $2\pi\mathbb{Z}$ là hằng, nên $I(0) = I(1)$.

Tại $\tau = 0$ hệ khung là cơ sở chuẩn, $\mathbf{c}_i$ là tiếp tuyến đơn vị của $\boldsymbol{\beta}$ trong mặt phẳng, và $\theta_i(0)$ là góc ngoài của nó. Vậy $I(0)$ là vế trái của @eq:gpc-hopf-piecewise cho $\boldsymbol{\beta}$. Nó bằng $2\pi$, vì $\boldsymbol{\beta}$ chạy ngược chiều kim đồng hồ.

Tại $\tau = 1$ tích trong $g_1$ là dạng cơ bản thứ nhất, nên $d\mathbf{x}$ biến $(\mathbb{R}^2, g_1)$ lên mặt phẳng tiếp xúc với tích vô hướng của nó, và giữ nguyên độ dài và góc. Nó biến $(1, 0)$ thành $\mathbf{x}_u$, nên nó biến $\mathbf{f}_1$ thành $\mathbf{e}_1$. Nó biến $\mathbf{f}_2$ thành một vectơ đơn vị vuông góc với $\mathbf{e}_1$, và, vì bản đồ dương, thành vectơ với $\mathbf{e}_1 \times d\mathbf{x}(\mathbf{f}_2) = \mathbf{N}$, tức là $\mathbf{e}_2$. Vậy $\mathbf{c}_i(1, s) = (\boldsymbol{\alpha}' \cdot \mathbf{e}_1, \ \boldsymbol{\alpha}' \cdot \mathbf{e}_2)$, và các hàm góc của nó là các góc $\varphi_i$ của định lý. Trong hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ ánh xạ $\mathbf{T} \mapsto \mathbf{N} \times \mathbf{T}$ là phép quay một góc $\pi/2$, nên $\theta_i(1)$ là góc ngoài của @def:lgb-exterior-angle. Vậy $I(1)$ là vế trái của @eq:lgb-turning, và nó bằng $I(0) = 2\pi$.
:::

Chứng minh chỉ dùng dạng cơ bản thứ nhất, qua các tích trong $g_\tau$. Vậy định lý là một phát biểu về các góc của mặt: góc quay của tiếp tuyến so với một hệ khung và các góc ngoài cộng lại bằng $2\pi$, dù mặt bị uốn thế nào.

::: check chk:lgb-simple-regions
1. Một hình vuông của mặt phẳng được chạy theo chiều kim đồng hồ. Các góc ngoài của nó là gì, và vế trái của @eq:lgb-turning là gì?
2. Vì sao xích đạo của mặt cầu, với bản đồ của @ex:lgb-latitude, không phải là biên của một miền đơn trong bản đồ đó?
3. Một đa giác cong có ba đỉnh với các góc trong $\frac{\pi}{2}$, $\frac{\pi}{2}$ và $\frac{\pi}{3}$. Tìm các góc ngoài của nó.
:::
