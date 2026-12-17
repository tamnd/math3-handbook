---
title: Mặt phẳng tiếp xúc của mặt chính quy
source: content/G4-manifolds/02-tangent-spaces/08-tgt-link-g3.md
source_hash: "0463b92f"
translator: agent
reviewed_by: ""
---

G3 đã định nghĩa mặt phẳng tiếp xúc và vi phân cho các mặt trong $\mathbb{R}^3$ bằng đường cong. Mục này cho thấy chúng trùng với không gian tiếp xúc và vi phân của chương này, qua ánh xạ bao hàm của mặt vào $\mathbb{R}^3$.

## Mặt phẳng tiếp xúc và vi phân của G3 {#sec:tgt-link-g3-planes link=G3}

Cho $S$ là một [[regular-surface|mặt chính quy]]. Theo @prop:smf-regular-surface, nó là một đa tạp trơn $2$ chiều có các bản đồ là ánh xạ ngược của các tham số hóa của nó. G3 gọi một vectơ $\mathbf{w} \in \mathbb{R}^3$ là tiếp xúc với $S$ tại $\mathbf{p}$ khi nó là vận tốc của một đường cong trên $S$ qua $\mathbf{p}$, và tập các vectơ này là [[tangent-plane-surface|mặt phẳng tiếp xúc]] $T_{\mathbf{p}}S$ của G3 (@def:rsf-tangent-plane). Theo @thm:rsf-tangent-plane, nó là ảnh $d\mathbf{x}_{\mathbf{q}}(\mathbb{R}^2)$ với một tham số hóa $\mathbf{x}$ có $\mathbf{x}(\mathbf{q}) = \mathbf{p}$.

Các bản đồ của $S$ thỏa mãn các điều kiện của @prop:tgt-level-set. Một tham số hóa $\mathbf{x}$ trơn khi xem là ánh xạ vào $\mathbb{R}^3$, và ánh xạ ngược của nó, gần mỗi điểm, là thu hẹp của một ánh xạ trơn trên một tập mở của $\mathbb{R}^3$, theo @lem:rsf-smooth-inverse của G3. Sau khi thu nhỏ các bản đồ, @prop:tgt-level-set áp dụng được, và $d\iota_{\mathbf{p}}$ là một đẳng cấu từ không gian tiếp xúc $T_{\mathbf{p}}S$ của @def:tgt-tangent-space lên mặt phẳng tiếp xúc của G3. Các vectơ tiếp xúc tọa độ của bản đồ $\mathbf{x}^{-1}$ được biến thành các vectơ $\mathbf{x}_u(\mathbf{q})$ và $\mathbf{x}_v(\mathbf{q})$, theo @eq:tgt-coordinate-vector:
$$ d\iota_{\mathbf{p}}\Big( \frac{\partial}{\partial u}\Big|_{\mathbf{p}} \Big) = \mathbf{x}_u(\mathbf{q}) , \qquad d\iota_{\mathbf{p}}\Big( \frac{\partial}{\partial v}\Big|_{\mathbf{p}} \Big) = \mathbf{x}_v(\mathbf{q}) . $$

Bây giờ cho $\boldsymbol{\varphi} \colon S_1 \to S_2$ là một [[smooth-map-of-surfaces|ánh xạ trơn giữa các mặt]] (@def:rsf-smooth-map). Trong các bản đồ $\mathbf{x}^{-1}$ và $\mathbf{y}^{-1}$, biểu diễn địa phương của nó là $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$, nên nó là một ánh xạ trơn giữa các đa tạp theo nghĩa của @def:tgt-smooth-map, và ngược lại. G3 định nghĩa [[differential-of-map|vi phân]] của nó bởi $d\boldsymbol{\varphi}_{\mathbf{p}}(\boldsymbol{\alpha}'(0)) = (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})'(0)$ (@def:rsf-differential). Theo @prop:tgt-velocity-derivation, vi phân của @def:tgt-differential tuân theo cùng quy tắc đó. Vậy qua phép đồng nhất bởi $d\iota$, hai vi phân là cùng một ánh xạ tuyến tính.

Định lý hàm ngược cho mặt, @thm:rsf-inverse-function, là trường hợp $\dim = 2$ của @thm:tgt-inverse-function. G3 đã chứng minh nó theo cùng cách, bằng cách chuyển sang bản đồ và dùng định lý của N2.

Cách nhìn mới cho thêm gì đối với các mặt? Mặt phẳng tiếp xúc của G3 là một mặt phẳng trong $\mathbb{R}^3$, và hai mặt phẳng tiếp xúc tại hai điểm khác nhau có thể cắt nhau. Các không gian tiếp xúc của chương này thuộc về chính mặt đó, và theo cách dựng chúng rời nhau, như các thớ của $TS$. Một vectơ tiếp xúc của G3 là một vectơ của $\mathbb{R}^3$, còn một vectơ tiếp xúc của chương này là một đạo hàm tại một điểm; @prop:tgt-level-set ghép hai khái niệm này với nhau. Cách nhìn bằng đạo hàm tại một điểm dùng được trên $\mathbb{R}P^2$, vốn không phải là một mặt chính quy, như Chương 1 đã nhận xét. G3 cũng dùng vectơ pháp tuyến $\mathbf{N}$ của một mặt, thứ cần đến không gian bao quanh. Một đa tạp không có vectơ pháp tuyến, và Chương 9 thay việc chọn một pháp tuyến đơn vị bằng một định hướng.

::: check chk:tgt-link-g3
1. Cho $\mathbf{x}(u, v) = (\cos u \cos v, \sin u \cos v, \sin v)$ là tham số hóa của $S^2$ bằng kinh độ và vĩ độ. Tìm $d\iota(\partial/\partial u)$ và $d\iota(\partial/\partial v)$ tại điểm $(1, 0, 0)$.
2. Cho $\boldsymbol{\varphi}$ là phép quay $S^2$ một góc $\pi/2$ quanh trục $z$. $d\boldsymbol{\varphi}_{\mathbf{p}}$ tại $\mathbf{p} = (1, 0, 0)$ là gì, khi xem như một ánh xạ giữa các mặt phẳng trong $\mathbb{R}^3$?
:::
