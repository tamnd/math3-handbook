---
title: "Phép đẳng cự"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/04-ffm-isometries.md
source_hash: "981a3e09"
translator: agent
reviewed_by: ""
---

Một tờ giấy có thể được cuộn thành một mặt trụ mà không bị kéo giãn hay rách. Độ dài của các đường cong vẽ trên tờ giấy không đổi, nhưng tờ giấy bị uốn cong trong không gian. Các ánh xạ loại này giữ nguyên dạng cơ bản thứ nhất, và hai mặt liên hệ với nhau bởi một ánh xạ như vậy không thể phân biệt được bằng các phép đo thực hiện trên mặt.

## Phép đẳng cự và phép đẳng cự địa phương

::: definition def:ffm-isometry (Phép đẳng cự)
Cho $S$ và $\bar S$ là các mặt chính quy. Một vi phôi $\boldsymbol{\varphi} \colon S \to \bar S$ là một **phép đẳng cự giữa các mặt** nếu
$$ \langle d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_1), \, d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_2) \rangle = \langle \mathbf{w}_1, \mathbf{w}_2 \rangle $$ {#eq:ffm-isometry}
với mọi $\mathbf{p} \in S$ và $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$. Khi đó $S$ và $\bar S$ là [đẳng cự]{.idx}.
:::

::: lean def:ffm-isometry
:::

Theo đồng nhất thức phân cực của @sec:ffm-definition, @eq:ffm-isometry đúng khi và chỉ khi $\lVert d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) \rVert = \lVert \mathbf{w} \rVert$ với mọi $\mathbf{w}$. Thu hẹp của một phép dời hình của $\mathbb{R}^3$ lên $S$ là một phép đẳng cự lên ảnh của nó, vì vi phân của nó là thu hẹp của một [[orthogonal-matrix|ma trận trực giao]]. Mặt trụ cho thấy còn có những phép đẳng cự khác, và ta cần một phiên bản địa phương.

::: definition def:ffm-local-isometry (Phép đẳng cự địa phương)
Một ánh xạ trơn $\boldsymbol{\varphi} \colon V \to \bar S$ từ một tập mở $V \subseteq S$ là một **phép đẳng cự địa phương** nếu @eq:ffm-isometry đúng với mọi $\mathbf{p} \in V$. Mặt $S$ là **đẳng cự địa phương** với $\bar S$ nếu mỗi điểm của $S$ có một lân cận mở $V$ cùng với một phép đẳng cự địa phương $\boldsymbol{\varphi} \colon V \to \bar S$.
:::

::: lean def:ffm-local-isometry
:::

Một ánh xạ tuyến tính giữ nguyên độ dài thì là đơn ánh. Vậy vi phân của một phép đẳng cự địa phương là một đẳng cấu tại mọi điểm, và theo @thm:rsf-inverse-function mỗi điểm có một lân cận mở mà ánh xạ đưa vi phôi lên một tập mở của $\bar S$. Trên lân cận này, nó là một phép đẳng cự. Một phép đẳng cự địa phương giữ nguyên độ dài của mọi đường cong, vì $\lVert (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})' \rVert = \lVert d\boldsymbol{\varphi}(\boldsymbol{\alpha}') \rVert = \lVert \boldsymbol{\alpha}' \rVert$ trong @def:ffm-length. Nó cũng giữ nguyên góc giữa các đường cong, theo @eq:ffm-angle.

## Tiêu chuẩn trong bản đồ

::: theorem thm:ffm-isometry-criterion (Phép đẳng cự địa phương trong bản đồ)
Cho $\mathbf{x} \colon U \to S$ và $\bar{\mathbf{x}} \colon U \to \bar S$ là các tham số hóa có cùng miền xác định $U$.

1. Nếu $E = \bar E$, $F = \bar F$ và $G = \bar G$ trên $U$ thì $\boldsymbol{\varphi} = \bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ là một phép đẳng cự từ $\mathbf{x}(U)$ lên $\bar{\mathbf{x}}(U)$.
2. Ngược lại, nếu $\boldsymbol{\varphi} \colon \mathbf{x}(U) \to \bar S$ là một phép đẳng cự địa phương và $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, thì $E = \bar E$, $F = \bar F$ và $G = \bar G$ trên $U$.
:::

::: proof
Trong cả hai phần, $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, nên quy tắc dây chuyền cho
$$ \bar{\mathbf{x}}_u = d\boldsymbol{\varphi}(\mathbf{x}_u) , \qquad \bar{\mathbf{x}}_v = d\boldsymbol{\varphi}(\mathbf{x}_v) . $$ {#eq:ffm-push}

1. Ánh xạ $\boldsymbol{\varphi}$ là một song ánh từ $\mathbf{x}(U)$ lên $\bar{\mathbf{x}}(U)$, và nó trơn với nghịch đảo trơn $\mathbf{x} \circ \bar{\mathbf{x}}^{-1}$, vì biểu diễn địa phương của nó trong hai bản đồ là ánh xạ đồng nhất. Cho $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$. Theo @eq:ffm-push, $d\boldsymbol{\varphi}(\mathbf{w}) = a\,\bar{\mathbf{x}}_u + b\,\bar{\mathbf{x}}_v$, và theo @eq:ffm-efg
$$ \lVert d\boldsymbol{\varphi}(\mathbf{w}) \rVert^2 = \bar E a^2 + 2\bar F ab + \bar G b^2 = E a^2 + 2F ab + G b^2 = \lVert \mathbf{w} \rVert^2 . $$
2. Theo @eq:ffm-push và @eq:ffm-isometry, $\bar E = \langle d\boldsymbol{\varphi}(\mathbf{x}_u), d\boldsymbol{\varphi}(\mathbf{x}_u) \rangle = \langle \mathbf{x}_u, \mathbf{x}_u \rangle = E$, và với $F$ và $G$ cũng vậy.
:::

Vậy hai mặt là đẳng cự địa phương khi, gần mỗi cặp điểm tương ứng, chúng có các bản đồ với cùng các hệ số. Một phép đẳng cự cũng giữ nguyên diện tích, vì hàm dưới dấu tích phân của @eq:ffm-area là như nhau trong hai bản đồ.

## Mặt phẳng và mặt trụ

Bản đồ $(u, v, 0)$ của mặt phẳng và bản đồ $(\cos u, \sin u, v)$ của mặt trụ có $E = G = 1$ và $F = 0$ (@ex:ffm-plane). Vậy ánh xạ
$$ \boldsymbol{\varphi}(u, v, 0) = (\cos u, \ \sin u, \ v) $$
là một phép đẳng cự địa phương từ mặt phẳng lên mặt trụ. Nó là một phép đẳng cự từ mỗi dải $a < u < a + 2\pi$ lên mặt trụ bỏ đi một đường thẳng. Nó không phải là một phép đẳng cự của toàn bộ mặt phẳng, vì nó không phải là đơn ánh. @fig:ffm-cylinder-unroll cho thấy một tam giác và một đường thẳng trên mặt phẳng cùng ảnh của chúng. Đường thẳng trở thành một đường đinh ốc, và tam giác giữ nguyên độ dài các cạnh, đo dọc theo mặt, và các góc của nó.

::: figure fig:ffm-cylinder-unroll {fig=g3-ffm-cylinder-unroll width=1.0}
Bên trái: một dải của mặt phẳng với một tam giác và một đường thẳng. Bên phải: dải đó được cuộn lên một mặt trụ bởi $(u, v) \mapsto (\cos u, \sin u, v)$. Đường thẳng trở thành một đường đinh ốc, và các cạnh và các góc của tam giác giữ nguyên độ dài và độ lớn.
:::

Một mặt nón bỏ đi đỉnh là đẳng cự địa phương với mặt phẳng theo cùng cách đó (@exr:ffm-cone). Mặt cầu không đẳng cự địa phương với mặt phẳng. Chương 7 chứng minh điều này bằng độ cong Gauss, đại lượng chỉ phụ thuộc vào $E$, $F$, $G$ và các đạo hàm của chúng.

## Từ mặt dây xích đến mặt đinh ốc

Mặt dây xích và mặt đinh ốc của @ex:ffm-catenoid có cùng các hệ số $E = G = \cosh^2 v$ và $F = 0$. Chúng thuộc về một họ các mặt có các hệ số này. Cho $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ là mặt dây xích và $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$. Ánh xạ $\mathbf{h}$ là mặt đinh ốc $\mathbf{y}$ của @ex:ffm-catenoid được quay một phần tư vòng quanh trục $z$ và tịnh tiến dọc theo trục đó, vì $\mathbf{h}(u, v) = \mathbf{y}(u - \pi/2, v) + (0, 0, \pi/2)$.

::: proposition prop:ffm-helicoid-catenoid (Mặt đinh ốc và mặt dây xích)
Với mỗi $t \in [0, \pi/2]$, ánh xạ
$$ \mathbf{x}_t(u, v) = \cos t \, \mathbf{c}(u, v) + \sin t \, \mathbf{h}(u, v) $$ {#eq:ffm-family}
có $E = G = \cosh^2 v$ và $F = 0$. Vậy nó chính quy, và trên mỗi tập mở mà trên đó nó là một tham số hóa, nó đẳng cự địa phương với mặt dây xích $\mathbf{x}_0$ theo @thm:ffm-isometry-criterion. Mặt $\mathbf{x}_{\pi/2}$ là mặt đinh ốc.
:::

::: proof
Các đạo hàm thỏa mãn
$$ \mathbf{h}_u = (\sinh v\cos u, \ \sinh v\sin u, \ 1) = \mathbf{c}_v , \qquad \mathbf{h}_v = (\cosh v\sin u, \ -\cosh v\cos u, \ 0) = -\mathbf{c}_u . $$
Đặt $a = \cos t$ và $b = \sin t$. Khi đó $\mathbf{x}_u = a\,\mathbf{c}_u + b\,\mathbf{c}_v$ và $\mathbf{x}_v = a\,\mathbf{c}_v - b\,\mathbf{c}_u$. Mặt dây xích có $\lVert \mathbf{c}_u \rVert^2 = \lVert \mathbf{c}_v \rVert^2 = \cosh^2 v$ và $\langle \mathbf{c}_u, \mathbf{c}_v \rangle = 0$. Vậy
$$ E = (a^2 + b^2)\cosh^2 v , \qquad F = (ab - ab) \cosh^2 v = 0 , \qquad G = (a^2 + b^2)\cosh^2 v , $$
và $a^2 + b^2 = 1$. Khi đó $EG - F^2 = \cosh^4 v > 0$, nên $\mathbf{x}_t$ chính quy theo @eq:ffm-gram.
:::

::: lean prop:ffm-helicoid-catenoid
:::

@fig:ffm-helicoid-catenoid cho thấy năm mặt của họ này. Điểm $\mathbf{x}_t(u, v)$ di chuyển trên một đường elip từ $\mathbf{c}(u, v)$ đến $\mathbf{h}(u, v)$ khi $t$ chạy từ $0$ đến $\pi/2$. Các tham số $0 < u < 2\pi$ cho mặt dây xích bỏ đi một kinh tuyến và một vòng của mặt đinh ốc. Ở giữa, các vĩ tuyến khép kín của mặt dây xích mở ra, và các kinh tuyến xoắn lại thành các đường thẳng của mặt đinh ốc. Chương 11 chứng minh rằng mọi mặt của họ này đều là mặt cực tiểu.

::: figure fig:ffm-helicoid-catenoid {fig=g3-ffm-helicoid-catenoid width=1.0}
Các mặt $\mathbf{x}_t$ của @eq:ffm-family trên $0 \le u \le 2\pi$, $\lvert v \rvert \le 1.2$ với $t = 0$, $\pi/8$, $\pi/4$, $3\pi/8$ và $\pi/2$ trong các hình (a) đến (e), từ mặt dây xích đến mặt đinh ốc. Tất cả chúng có cùng dạng cơ bản thứ nhất.
:::

::: check chk:ffm-isometries
1. Ánh xạ $(x, y, z) \mapsto (x, y, -z)$ từ mặt cầu đơn vị lên chính nó có phải là một phép đẳng cự không?
2. Tìm một đoạn thẳng trong mặt phẳng có ảnh trên mặt trụ qua $\boldsymbol{\varphi}$ là một đường cong đóng. Độ dài của nó là bao nhiêu?
:::
