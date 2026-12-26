---
title: Mặt phẳng tiếp xúc và vi phân
source: content/G3-curves-and-surfaces/03-regular-surfaces/04-rsf-tangent-plane.md
source_hash: "3059423e"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm, một mặt chính quy có một mặt phẳng gồm các vectơ tiếp xúc. Đó là tập các vận tốc của các đường cong trên mặt đi qua điểm đó. Trong một bản đồ, nó được sinh bởi $\mathbf{x}_u$ và $\mathbf{x}_v$, và với một tập mức, nó là mặt phẳng trực giao với gradient. Một ánh xạ trơn giữa các mặt có một vi phân, là một ánh xạ tuyến tính giữa các mặt phẳng tiếp xúc, và định lý hàm ngược đúng cho nó.

## Vectơ tiếp xúc

Một [đường cong trên mặt]{.idx} $S$ là một ánh xạ trơn $\boldsymbol{\alpha} \colon (-\varepsilon, \varepsilon) \to \mathbb{R}^3$ với mọi giá trị nằm trong $S$.

::: definition def:rsf-tangent-plane (Mặt phẳng tiếp xúc)
Cho $S$ là một mặt chính quy và $\mathbf{p} \in S$. Một vectơ $\mathbf{w} \in \mathbb{R}^3$ là một [vectơ tiếp xúc]{.idx} của $S$ tại $\mathbf{p}$ khi $\mathbf{w} = \boldsymbol{\alpha}'(0)$ với một đường cong $\boldsymbol{\alpha}$ trên $S$ có $\boldsymbol{\alpha}(0) = \mathbf{p}$. Tập các vectơ tiếp xúc tại $\mathbf{p}$ là **mặt phẳng tiếp xúc** $T_{\mathbf{p}}S$.
:::

::: lean def:rsf-tangent-plane
:::

Đây là [[tangent-space-level-set|không gian tiếp xúc]] của N2 (@def:tangent-space-level-set), với các đường cong trơn thay cho các đường cong lớp $C^1$. Định lý tiếp theo cho thấy tên gọi "mặt phẳng" là đúng.

::: theorem thm:rsf-tangent-plane (Mặt phẳng tiếp xúc trong một bản đồ) {lean="none: thư viện này chỉ có bao hàm thức từ ảnh của vi phân vào mặt phẳng tiếp xúc, chưa có đẳng thức"}
Cho $\mathbf{x} \colon U \to S$ là một tham số hóa với $\mathbf{x}(\mathbf{q}) = \mathbf{p}$. Khi đó $T_{\mathbf{p}}S = d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2)$, mặt phẳng qua $\mathbf{0}$ sinh bởi $\mathbf{x}_u(\mathbf{q})$ và $\mathbf{x}_v(\mathbf{q})$. Nó không phụ thuộc vào bản đồ.
:::

::: proof
Cho $(a, b) \in \mathbb{R}^2$. Đường cong $\boldsymbol{\alpha}(t) = \mathbf{x}(\mathbf{q} + t(a, b))$ được xác định với $t$ nhỏ, nằm trên $S$ và có $\boldsymbol{\alpha}'(0) = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ theo quy tắc dây chuyền. Vậy $d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2) \subseteq T_{\mathbf{p}}S$.

Ngược lại, cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ với $\boldsymbol{\alpha}(0) = \mathbf{p}$. Lấy $W$ và $\mathbf{G}$ của @lem:rsf-smooth-inverse. Với $t$ nhỏ, điểm $\boldsymbol{\alpha}(t)$ nằm trong $W \cap S$, nên $\boldsymbol{\beta}(t) = \mathbf{G}(\boldsymbol{\alpha}(t))$ là một đường cong trơn trong $U$ với $\mathbf{x}(\boldsymbol{\beta}(t)) = \boldsymbol{\alpha}(t)$. Nếu $\boldsymbol{\beta}(t) = (u(t), v(t))$, quy tắc dây chuyền cho
$$ \boldsymbol{\alpha}'(0) = u'(0)\,\mathbf{x}_u(\mathbf{q}) + v'(0)\,\mathbf{x}_v(\mathbf{q}) \in d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2) . $$ {#eq:rsf-velocity}
Định nghĩa của $T_{\mathbf{p}}S$ không nhắc đến bản đồ nào, nên mặt phẳng này như nhau với mọi bản đồ.
:::

@fig:rsf-tangent-plane cho thấy một đường cong trên một mặt và vận tốc của nó trong mặt phẳng tiếp xúc. Đường cong $\boldsymbol{\beta} = (u(t), v(t))$ trong chứng minh là đường cong $\boldsymbol{\alpha}$ viết trong tọa độ, và @eq:rsf-velocity nói rằng vận tốc của nó có tọa độ $(u'(0), v'(0))$ trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$ của $T_{\mathbf{p}}S$. Mặt phẳng afin $\mathbf{p} + T_{\mathbf{p}}S$ là mặt phẳng chạm vào $S$ tại $\mathbf{p}$. Nó là [[tangent-plane|mặt phẳng tiếp xúc]] của một đồ thị trong N2, và là mặt phẳng của @def:surf-tangent-plane với một mảnh mặt.

::: figure fig:rsf-tangent-plane {fig=g3-rsf-tangent-plane width=0.75}
Mặt yên ngựa $z = (x^2 - y^2)/2$ gần một điểm $\mathbf{p}$, một đường cong $\boldsymbol{\alpha}$ trên nó đi qua $\mathbf{p}$, vận tốc $\boldsymbol{\alpha}'(0)$, và mặt phẳng tiếp xúc $\mathbf{p} + T_{\mathbf{p}}S$ với các vectơ $\mathbf{x}_u$ và $\mathbf{x}_v$.
:::

::: corollary cor:rsf-level-tangent (Mặt phẳng tiếp xúc của một tập mức)
Cho $S = F^{-1}(c)$ như trong @thm:rsf-level-set. Khi đó $T_{\mathbf{p}}S = \nabla F(\mathbf{p})^{\perp}$ với mọi $\mathbf{p} \in S$.
:::

::: proof
Với một đường cong $\boldsymbol{\alpha}$ trên $S$ đi qua $\mathbf{p}$, ta có $F(\boldsymbol{\alpha}(t)) = c$ với mọi $t$, nên $\nabla F(\mathbf{p}) \cdot \boldsymbol{\alpha}'(0) = 0$. Vậy $T_{\mathbf{p}}S \subseteq \nabla F(\mathbf{p})^\perp$. Cả hai đều là mặt phẳng, vì $\nabla F(\mathbf{p}) \ne \mathbf{0}$, nên chúng bằng nhau. Đây cũng là @prop:tangent-space-kernel.
:::

::: lean cor:rsf-level-tangent
:::

Một vectơ đơn vị trực giao với $T_{\mathbf{p}}S$ là một [pháp tuyến đơn vị]{.idx} của $S$ tại $\mathbf{p}$. Có hai pháp tuyến như vậy, và trong một bản đồ chúng là
$$ \pm \frac{\mathbf{x}_u \times \mathbf{x}_v}{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert} . $$ {#eq:rsf-unit-normal}
Với một tập mức, chúng là $\pm \nabla F/\lVert \nabla F \rVert$. Trên mặt cầu $S^2$, các pháp tuyến đơn vị tại $\mathbf{p}$ là $\pm\mathbf{p}$, vì $\nabla(x^2 + y^2 + z^2) = 2\mathbf{p}$, và $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$.

## Vi phân của một ánh xạ trơn

::: definition def:rsf-differential (Vi phân)
Cho $\boldsymbol{\varphi} \colon A \to S_2$ là một ánh xạ trơn trên một tập mở $A$ của một mặt chính quy $S_1$, và cho $\mathbf{p} \in A$. **Vi phân của ánh xạ** tại $\mathbf{p}$ là ánh xạ $d\boldsymbol{\varphi}_{\mathbf{p}} \colon T_{\mathbf{p}}S_1 \to T_{\boldsymbol{\varphi}(\mathbf{p})}S_2$ với
$$ d\boldsymbol{\varphi}_{\mathbf{p}}(\boldsymbol{\alpha}'(0)) = (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) $$
với mọi đường cong $\boldsymbol{\alpha}$ trên $S_1$ có $\boldsymbol{\alpha}(0) = \mathbf{p}$.
:::

::: lean def:rsf-differential
:::

::: proposition prop:rsf-differential (Vi phân là tuyến tính)
Vi phân được xác định tốt và tuyến tính. Cho $\mathbf{x}$ là một bản đồ tại $\mathbf{p}$ và $\mathbf{y}$ là một bản đồ tại $\boldsymbol{\varphi}(\mathbf{p})$, và đặt $\boldsymbol{\psi} = \mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$. Khi đó, trong các cơ sở $\mathbf{x}_u, \mathbf{x}_v$ và $\mathbf{y}_u, \mathbf{y}_v$, ma trận của $d\boldsymbol{\varphi}_{\mathbf{p}}$ là ma trận Jacobi $D\boldsymbol{\psi}$ tại $\mathbf{x}^{-1}(\mathbf{p})$.
:::

::: proof
Viết $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ gần $t = 0$, với $\boldsymbol{\beta}$ như trong chứng minh của @thm:rsf-tangent-plane. Khi đó $\boldsymbol{\varphi} \circ \boldsymbol{\alpha} = \mathbf{y} \circ \boldsymbol{\psi} \circ \boldsymbol{\beta}$, và quy tắc dây chuyền cho
$$ (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) = d\mathbf{y}\big( D\boldsymbol{\psi}\,\boldsymbol{\beta}'(0) \big) . $$
Vectơ $\boldsymbol{\beta}'(0)$ là vectơ tọa độ của $\boldsymbol{\alpha}'(0)$ trong cơ sở $\mathbf{x}_u, \mathbf{x}_v$, theo @eq:rsf-velocity. Vậy vế phải chỉ phụ thuộc vào $\boldsymbol{\alpha}'(0)$, và nó là ánh xạ tuyến tính với ma trận $D\boldsymbol{\psi}$ áp dụng cho vectơ đó.
:::

Nếu $\boldsymbol{\varphi}$ là thu hẹp của một ánh xạ trơn $\boldsymbol{\Phi}$ trên một tập mở của $\mathbb{R}^3$ thì $(\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0) = D\boldsymbol{\Phi}(\mathbf{p})\,\boldsymbol{\alpha}'(0)$. Vậy $d\boldsymbol{\varphi}_{\mathbf{p}}$ là thu hẹp của ma trận $D\boldsymbol{\Phi}(\mathbf{p})$ lên $T_{\mathbf{p}}S_1$. Với một phép quay $R$ của mặt cầu, $dR_{\mathbf{p}}$ chính là $R$ trên $\mathbf{p}^\perp$, và nó ánh xạ $\mathbf{p}^\perp$ lên $(R\mathbf{p})^\perp$. Một hàm trơn $f$ trên $S$ là một ánh xạ trơn vào đường thẳng thực, và $df_{\mathbf{p}} \colon T_{\mathbf{p}}S \to \mathbb{R}$ là một dạng tuyến tính. Một quy tắc dây chuyền đúng: $d(\boldsymbol{\psi} \circ \boldsymbol{\varphi})_{\mathbf{p}} = d\boldsymbol{\psi}_{\boldsymbol{\varphi}(\mathbf{p})} \circ d\boldsymbol{\varphi}_{\mathbf{p}}$, vì cả hai vế đều gửi $\boldsymbol{\alpha}'(0)$ tới $(\boldsymbol{\psi} \circ \boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0)$.

::: example ex:rsf-height (Hàm độ cao trên mặt cầu)
Cho $h(x, y, z) = z$ trên $S^2$. Khi đó $dh_{\mathbf{p}}(\mathbf{w}) = w_3$, tọa độ thứ ba của $\mathbf{w} \in \mathbf{p}^\perp$. Nó là ánh xạ không đúng khi $\mathbf{p}^\perp$ là mặt phẳng $z = 0$, tức là tại hai cực $\pm\mathbf{n}$. Đây là các điểm tại đó $h$ đạt giá trị lớn nhất và nhỏ nhất. Cùng lập luận đó cho thấy một hàm trơn trên một mặt có $df_{\mathbf{p}} = 0$ tại một điểm nơi nó đạt cực trị địa phương.
:::

## Định lý hàm ngược trên mặt

Một ánh xạ trơn $\boldsymbol{\varphi}$ là một vi phôi địa phương tại $\mathbf{p}$ khi nó ánh xạ một tập mở $A_1 \ni \mathbf{p}$ của $S_1$ một cách vi phôi lên một tập mở của $S_2$. Điều này đưa các [[local-diffeomorphism|vi phôi địa phương]] của N2 từ các tập mở của $\mathbb{R}^n$ sang các mặt.

::: theorem thm:rsf-inverse-function (Định lý hàm ngược trên mặt)
Cho $\boldsymbol{\varphi} \colon A \to S_2$ trơn trên một tập mở $A$ của $S_1$, và giả sử $d\boldsymbol{\varphi}_{\mathbf{p}}$ là một đẳng cấu. Khi đó $\boldsymbol{\varphi}$ là một vi phôi địa phương tại $\mathbf{p}$.
:::

::: proof
Trong các bản đồ $\mathbf{x}$ tại $\mathbf{p}$ và $\mathbf{y}$ tại $\boldsymbol{\varphi}(\mathbf{p})$, biểu diễn địa phương $\boldsymbol{\psi}$ có ma trận Jacobi khả nghịch tại $\mathbf{q} = \mathbf{x}^{-1}(\mathbf{p})$, theo @prop:rsf-differential. Theo định lý hàm ngược của N2, nó ánh xạ một tập mở $U_1 \ni \mathbf{q}$ một cách vi phôi lên một tập mở $V_1$. Khi đó $\boldsymbol{\varphi} = \mathbf{y} \circ \boldsymbol{\psi} \circ \mathbf{x}^{-1}$ ánh xạ tập mở $\mathbf{x}(U_1)$ của $S_1$ lên tập mở $\mathbf{y}(V_1)$ của $S_2$, và nghịch đảo $\mathbf{x} \circ \boldsymbol{\psi}^{-1} \circ \mathbf{y}^{-1}$ của nó trơn, vì biểu diễn địa phương của nó là $\boldsymbol{\psi}^{-1}$.
:::

::: check chk:rsf-tangent-plane
1. Tìm $T_{\mathbf{p}}S$ cho hyperboloid $x^2 + y^2 - z^2 = 1$ tại $\mathbf{p} = (1, 1, 1)$.
2. Cho $\boldsymbol{\varphi}(\mathbf{p}) = -\mathbf{p}$ trên $S^2$. $d\boldsymbol{\varphi}_{\mathbf{p}}$ là gì, và $\boldsymbol{\varphi}$ có phải là một vi phôi địa phương tại mọi điểm không?
3. Với đồ thị của $f$, chứng tỏ rằng $T_{\mathbf{p}}S$ được sinh bởi $(1, 0, f_x)$ và $(0, 1, f_y)$.
:::
