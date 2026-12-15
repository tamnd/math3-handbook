---
title: Mặt và tích phân mặt
source: content/N2-multivariable-calculus/14-surfaces/index.md
source_hash: "0005ca5f"
translator: agent
reviewed_by: ""
---

Một đường cong trong không gian là ảnh của một khoảng qua một ánh xạ $\boldsymbol{\gamma}(t)$. Một mặt là ảnh của một miền trong mặt phẳng qua một ánh xạ $\mathbf{r}(u, v)$ có hai tham số. Mặt cầu bán kính $a$ là ảnh của hình chữ nhật $[0, \pi] \times [0, 2\pi]$ qua tọa độ cầu, và một mặt trụ là ảnh của một hình chữ nhật qua tọa độ trụ. Đồ thị của một hàm $f(x, y)$ là ảnh của miền xác định của nó qua $(x, y) \mapsto (x, y, f(x, y))$.

Trong Chương 3, ta đã tính độ dài của một đường cong là $\int \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$: vận tốc kéo giãn một mẩu nhỏ $dt$ của khoảng thành một mẩu có độ dài $\lVert \boldsymbol{\gamma}' \rVert \, dt$ của đường cong. Với một mặt, hai đạo hàm riêng $\mathbf{r}_u$ và $\mathbf{r}_v$ đóng vai trò của vận tốc. Một hình chữ nhật nhỏ $du \, dv$ của miền tham số trở thành một mảnh cong của mặt, gần với hình bình hành dựng trên $\mathbf{r}_u \, du$ và $\mathbf{r}_v \, dv$, như @fig:surf-area-element cho thấy. Theo A1, diện tích của hình bình hành đó là độ dài của tích có hướng $\mathbf{r}_u \times \mathbf{r}_v$. Vậy diện tích của mặt là
$$ \iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, du \, dv . $$

::: figure fig:surf-area-element {fig=n2-surface-area-element width=0.95}
Phần tử diện tích. Ở bên trái là một hình chữ nhật nhỏ có các cạnh $\Delta u$ và $\Delta v$ trong miền tham số. Ở bên phải là ảnh của nó trên mặt, một mảnh cong có góc $\mathbf{r}(u_0, v_0)$, và hình bình hành dựng trên $\Delta u \, \mathbf{r}_u$ và $\Delta v \, \mathbf{r}_v$ trong mặt phẳng tiếp xúc. Diện tích của hình bình hành là $\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, \Delta u \, \Delta v$.
:::

Tích có hướng $\mathbf{r}_u \times \mathbf{r}_v$ cũng trực giao với mặt, và hướng của nó cho mặt một phía. Với nó, ta định nghĩa thông lượng của một trường vectơ qua một mặt: lượng chất lỏng đi qua mặt trong một đơn vị thời gian. Thông lượng cần chọn một phía, và ta sẽ thấy rằng một số mặt, chẳng hạn dải Möbius, không cho phép chọn một cách liên tục. Cuối chương, ta chứng minh rằng diện tích và thông lượng không phụ thuộc vào phép tham số hóa, mà chỉ phụ thuộc vào mặt và phía của nó.

Chương này chuẩn bị cho Chương 15. Định lý Stokes biến thông lượng của một rot qua một mặt thành một tích phân đường quanh mép của nó. Định lý Gauss biến thông lượng qua một mặt kín thành một tích phân bội ba trên khối bên trong nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tham số hóa đồ thị, mặt cầu, mặt trụ, mặt nón, mặt xuyến và mặt tròn xoay, và xác định một phép tham số hóa có chính quy hay không;
- tính vectơ pháp tuyến $\mathbf{r}_u \times \mathbf{r}_v$ và mặt phẳng tiếp xúc của một mặt tham số hóa;
- tính diện tích của một mặt, và giải thích vì sao các khối đa diện nội tiếp không định nghĩa được nó;
- tính tích phân mặt của các hàm, chẳng hạn khối lượng và khối tâm của một vỏ mỏng;
- định hướng một mặt, tính thông lượng của một trường vectơ qua nó, và giải thích vì sao dải Möbius không có định hướng;
- chứng minh rằng diện tích và thông lượng không phụ thuộc vào phép tham số hóa.

## Kiến thức cần có

Từ A1, bạn cần tích có hướng, độ dài của nó là diện tích của một hình bình hành, và tích hỗn tạp (@def:cross-product, @prop:cross-rules, @prop:cross-orthogonal, @prop:triple-product). Từ Chương 3, bạn cần đường cong tham số hóa và độ dài của nó (@def:parametrized-curve, @thm:arc-length-integral). Từ Chương 4 và 5, bạn cần đạo hàm riêng, hàm thuộc lớp $C^1$, mặt phẳng tiếp xúc của một đồ thị, quy tắc dây chuyền và tọa độ cầu (@def:partial-derivative, @def:class-c1-rn, @def:tangent-plane, @thm:chain-rule-rn, @def:spherical-map).

Từ Chương 10, bạn cần tích phân trên một miền (@def:integral-over-region, @thm:fubini-region). Từ Chương 11, bạn cần định lý đổi biến và tọa độ cực (@def:diffeomorphism, @thm:change-of-variables, @thm:polar-integral). Từ Chương 12, bạn cần trường vectơ (@def:vector-field).
