---
title: Định lý tổng quát
source: content/N2-multivariable-calculus/13-green/04-green-general.md
source_hash: "75d0ea63"
translator: agent
reviewed_by: ""
---

Trong nhiều bài toán, một đường cong đóng có trước, và ta hỏi về miền mà nó bao quanh. Muốn vậy, đường cong không được tự cắt.

::: definition def:simple-closed-curve (Đường cong đóng đơn)
Một **đường cong đóng đơn** là một đường cong $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ với $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ và là đơn ánh trên $[a, b)$.
:::

::: lean def:simple-closed-curve
:::

Một đường tròn, biên của một hình chữ nhật và biên của một đa giác lồi là các đường cong đóng đơn. Một hình số tám là một đường cong đóng nhưng không phải là đường cong đóng đơn, vì nó đi qua tâm của nó hai lần.

Có vẻ hiển nhiên rằng một đường cong đóng đơn cắt mặt phẳng thành một phần trong và một phần ngoài. Với một đường cong liên tục tổng quát, đây là một định lý khó.

::: theorem thm:jordan-curve (Định lý đường cong Jordan) {lean="none: Mathlib không có định lý đường cong Jordan"}
Cho $C$ là vết của một đường cong đóng đơn trong $\mathbb{R}^2$. Khi đó $\mathbb{R}^2 \setminus C$ là hợp của hai tập mở rời nhau và liên thông đường: [phần trong]{.idx} của $C$, là tập bị chặn, và [phần ngoài]{.idx} của $C$, là tập không bị chặn. Đường cong $C$ là biên của mỗi tập đó.
:::

Ta không chứng minh **định lý đường cong Jordan**.

Trong dạng tổng quát của định lý Green, miền $D$ là phần trong của một đường cong cùng với đường cong đó, và $\partial D$ là đường cong chạy sao cho $D$ ở bên trái. Một cách tương đương, số vòng quấn của $\partial D$ quanh mỗi điểm ở phần trong là $+1$ (@def:winding-number). Một miền cũng có thể có lỗ, mỗi lỗ là phần trong của một đường cong đóng đơn khác.

::: theorem thm:green-general (Định lý Green) {lean="none: chứng minh cần định lý đường cong Jordan và định lý Green cho miền sơ cấp, mà thư viện này chưa phát biểu"}
Cho $C_0, C_1, \dots, C_k$ là các đường cong đóng đơn $C^1$ từng khúc không cắt nhau, sao cho $C_1, \dots, C_k$ nằm trong $C_0$ và mỗi $C_i$ với $i \ge 1$ nằm ngoài các đường cong khác $C_j$ với $j \ge 1$. Cho $D$ là tập các điểm nằm trên $C_0$ hoặc ở trong nó, và không nằm trong bất kỳ $C_i$ nào với $i \ge 1$. Cho $\mathbf{F} = (P, Q)$ thuộc lớp $C^1$ trên một tập mở chứa $D$. Khi đó
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA , $$
trong đó $\partial D$ gồm $C_0$ chạy ngược chiều kim đồng hồ và $C_1, \dots, C_k$ chạy theo chiều kim đồng hồ.
:::

Khi $D$ có thể được cắt thành hữu hạn miền sơ cấp, định lý chính là @prop:green-pieces. Chứng minh tổng quát xấp xỉ $D$ bằng hợp của các hình vuông nhỏ của một lưới, như trong @fig:green-circulation-cells, và kiểm soát sai số gần đường cong biên. Ta không trình bày nó.

## Trường góc

Định lý cần một trường thuộc lớp $C^1$ trên toàn bộ $D$, không kể các lỗ. Trường góc của Chương 12 cho thấy điều gì xảy ra khi điều kiện này không thỏa. Nó là
$$ \mathbf{A}(x, y) = \Big( \frac{-y}{x^2 + y^2}, \ \frac{x}{x^2 + y^2} \Big) \quad \text{trên } \mathbb{R}^2 \setminus \{ \mathbf{0} \} . $$ {#eq:green-angle-field}
Một phép tính ngắn cho
$$ \frac{\partial}{\partial x} \frac{x}{x^2 + y^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2} = \frac{\partial}{\partial y} \frac{-y}{x^2 + y^2} , $$
nên $\operatorname{curl} \mathbf{A} = 0$. Trên đường tròn $C_r$ bán kính $r$, chạy ngược chiều kim đồng hồ dưới dạng $(r\cos t, r\sin t)$, ta có $\mathbf{A} \cdot d\mathbf{r} = (\sin^2 t + \cos^2 t) \, dt$, nên $\int_{C_r} \mathbf{A} \cdot d\mathbf{r} = 2\pi$. Điều này không mâu thuẫn với định lý Green cho hình tròn, vì $\mathbf{A}$ không xác định tại tâm. Đó là lý do vì sao $\mathbf{A}$ không phải là một trường gradient (@prop:angle-form-not-exact).

::: proposition prop:green-angle-field (Tích phân đường của trường góc) {lean="none: chứng minh cần định lý Green tổng quát và định lý đường cong Jordan, mà thư viện này chưa phát biểu"}
Cho $C$ là một đường cong đóng đơn $C^1$ từng khúc không đi qua gốc tọa độ, chạy ngược chiều kim đồng hồ. Khi đó $\int_C \mathbf{A} \cdot d\mathbf{r} = 0$ nếu gốc tọa độ nằm ngoài $C$, và $\int_C \mathbf{A} \cdot d\mathbf{r} = 2\pi$ nếu gốc tọa độ nằm trong $C$.
:::

::: proof
Nếu gốc tọa độ nằm ngoài $C$, thì $\mathbf{A}$ thuộc lớp $C^1$ trên một tập mở chứa $C$ và phần trong của nó. Theo @thm:green-general, tích phân đường là tích phân kép của $\operatorname{curl} \mathbf{A} = 0$, nên nó bằng 0.

Nếu gốc tọa độ nằm trong $C$, phần trong là một tập mở, nên nó chứa một hình tròn đóng bán kính $r > 0$ nào đó quanh gốc tọa độ. Cho $D$ là tập các điểm nằm trên $C$ hoặc ở trong nó mà không nằm trong $C_{r/2}$. Đây là miền có một lỗ của @fig:green-hole, và $\mathbf{A}$ thuộc lớp $C^1$ trên một tập mở chứa nó. Theo @thm:green-general, với đường tròn trong chạy theo chiều kim đồng hồ,
$$ \int_C \mathbf{A} \cdot d\mathbf{r} - \int_{C_{r/2}} \mathbf{A} \cdot d\mathbf{r} = \iint_D 0 \, dA = 0 . $$
Vậy $\int_C \mathbf{A} \cdot d\mathbf{r} = \int_{C_{r/2}} \mathbf{A} \cdot d\mathbf{r} = 2\pi$.
:::

::: figure fig:green-hole {fig=n2-green-hole width=0.6}
Một đường cong đóng đơn $C$ quanh gốc tọa độ, chạy ngược chiều kim đồng hồ, và một đường tròn nhỏ quanh gốc tọa độ, chạy theo chiều kim đồng hồ. Miền tô bóng giữa chúng không chứa điểm nào mà tại đó trường góc không xác định, và rot vô hướng của nó bằng 0 ở đó. Vậy các tích phân đường của trường góc trên hai đường cong, cả hai đều chạy ngược chiều kim đồng hồ, bằng nhau.
:::

::: remark rem:green-simply-connected (Rot bằng không và trường bảo toàn)
Cho $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở $U$ với $\operatorname{curl} \mathbf{F} = 0$. Nếu $U$ chứa phần trong của mỗi đường cong đóng đơn trong $U$, thì định lý Green cho $\int_C \mathbf{F} \cdot d\mathbf{r} = 0$ với mỗi đường cong đóng đơn $C^1$ từng khúc $C$ trong $U$. Từ đó ta có thể chứng minh rằng $\mathbf{F}$ là một trường gradient. Mặt phẳng bỏ đi gốc tọa độ không thỏa điều kiện này, và trường góc cho thấy kết luận cũng không đúng ở đó. Trong tôpô, các tập mở không có lỗ này là các tập mà trong đó mỗi đường cong đóng có thể co lại thành một điểm.
:::

::: check chk:green-general
1. Cho $C$ là biên của hình vuông $[1, 3] \times [-1, 1]$, chạy ngược chiều kim đồng hồ. $\int_C \mathbf{A} \cdot d\mathbf{r}$ bằng bao nhiêu? Nó bằng bao nhiêu với biên của hình vuông $[-1, 1]^2$?
2. Cho $C$ là elip $x^2/9 + y^2 = 1$, chạy theo chiều kim đồng hồ. $\int_C \mathbf{A} \cdot d\mathbf{r}$ bằng bao nhiêu?
:::
