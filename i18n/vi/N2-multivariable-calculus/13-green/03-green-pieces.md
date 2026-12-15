---
title: Miền được cắt thành nhiều mảnh
source: content/N2-multivariable-calculus/13-green/03-green-pieces.md
source_hash: "ce9eb42b"
translator: agent
reviewed_by: ""
---

Nhiều miền không phải là miền sơ cấp, nhưng ta có thể cắt chúng thành hữu hạn mảnh sơ cấp. Một miền hình chữ L là hợp của hai hình chữ nhật, và một hình vành khăn là hợp của bốn phần tư. Định lý Green đúng cho mỗi mảnh, và ta cộng các kết quả lại.

::: proposition prop:green-pieces (Định lý Green cho một miền được cắt thành nhiều mảnh)
Cho $D$ là một tập đóng và bị chặn có biên là hợp của hữu hạn đường cong đóng $C^1$ từng khúc không cắt nhau. Giả sử $D = D_1 \cup \dots \cup D_k$, trong đó mỗi $D_i$ là một miền sơ cấp và hai mảnh gặp nhau nhiều nhất theo hữu hạn đường cong $C^1$ từng khúc nằm trên biên của chúng. Cho $\mathbf{F} = (P, Q)$ thuộc lớp $C^1$ trên một tập mở chứa $D$. Khi đó
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
:::

::: proof
Theo @thm:green-elementary cho mỗi mảnh và bằng cách cộng lại,
$$ \sum_{i=1}^k \int_{\partial D_i} P \, dx + Q \, dy = \sum_{i=1}^k \iint_{D_i} \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
Hai mảnh gặp nhau trên một tập có thể tích không, nên vế phải là tích phân kép trên $D$ theo @prop:volume-additive.

Bây giờ xét vế trái. Biên của mỗi mảnh $D_i$ gồm các cung thuộc hai loại. Một cung ngoài nằm trên biên của $D$, và một cung trong là cung chung với một mảnh khác $D_j$. Gần một điểm của một cung trong, $D_i$ nằm ở một phía và $D_j$ nằm ở phía kia. Mỗi mảnh nằm bên trái của biên của chính nó, nên $\partial D_i$ và $\partial D_j$ chạy dọc theo cung theo hai chiều ngược nhau, như trong @fig:green-cancellation. Theo @thm:line-integral-reparametrization, hai tích phân đường trên cung triệt tiêu nhau. Chỉ còn lại các cung ngoài, mỗi cung có $D$ ở bên trái. Gộp lại, chúng tạo thành $\partial D$ với định hướng dương của nó, nên vế trái là $\int_{\partial D} P \, dx + Q \, dy$.
:::

::: figure fig:green-cancellation {fig=n2-green-cancellation width=0.85}
Một miền hình chữ L $D$ được cắt thành hai hình chữ nhật $D_1$ và $D_2$ bởi một đoạn thẳng nét đứt. Biên của $D_1$ chạy lên dọc theo đoạn nét đứt, và biên của $D_2$ chạy xuống dọc theo nó. Hai tích phân đường trên đoạn thẳng triệt tiêu nhau, và các mũi tên bên ngoài tạo thành biên của $D$.
:::

## Hình vành khăn

Cho $A = \{ \mathbf{x} \in \mathbb{R}^2 : 1 \le \lVert \mathbf{x} \rVert \le 2 \}$. Hai trục tọa độ cắt $A$ thành bốn phần tư, và mỗi phần tư là một miền sơ cấp. Chẳng hạn, phần tư trong góc phần tư thứ nhất là miền nằm giữa đồ thị của $\varphi_1$ và $\varphi_2(x) = \sqrt{4 - x^2}$ với $0 \le x \le 2$, trong đó $\varphi_1(x) = \sqrt{1 - x^2}$ khi $x \le 1$ và $\varphi_1(x) = 0$ khi $x \ge 1$.

Miền nằm bên trái của biên của nó. Trên đường tròn ngoài, điều này nghĩa là ngược chiều kim đồng hồ. Trên đường tròn trong, miền nằm bên ngoài đường tròn, nên đường tròn trong chạy theo chiều kim đồng hồ. @fig:green-annulus cho thấy điều này. Ký hiệu $C_r$ là đường tròn bán kính $r$ quanh gốc tọa độ, chạy ngược chiều kim đồng hồ. Khi đó với một trường $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở chứa $A$,
$$ \int_{C_2} \mathbf{F} \cdot d\mathbf{r} - \int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \iint_A \operatorname{curl} \mathbf{F} \, dA . $$ {#eq:green-annulus}

::: figure fig:green-annulus {fig=n2-green-annulus width=0.6}
Hình vành khăn $1 \le \lVert \mathbf{x} \rVert \le 2$ được cắt thành bốn phần tư bởi các đoạn thẳng nét đứt trên các trục. Đường tròn ngoài chạy ngược chiều kim đồng hồ và đường tròn trong chạy theo chiều kim đồng hồ, nên hình vành khăn nằm bên trái của cả hai. Trên mỗi đoạn nét đứt, biên của hai phần tư chạy theo hai chiều ngược nhau.
:::

::: example ex:green-annulus-field (Một trường trên hình vành khăn)
Cho $\mathbf{F} = (-y^3, x^3)$, sao cho $\operatorname{curl} \mathbf{F} = 3x^2 + 3y^2$. Trong tọa độ cực, vế phải của @eq:green-annulus là
$$ \int_0^{2\pi} \int_1^2 3r^2 \cdot r \, dr \, d\theta = 2\pi \cdot \frac{3}{4} (2^4 - 1) = \frac{45\pi}{2} . $$
Trên $C_r$, được tham số hóa bởi $(r\cos t, r\sin t)$, tích phân đường là
$$ \int_0^{2\pi} \big( r^4 \sin^4 t + r^4 \cos^4 t \big) \, dt = r^4 \cdot \frac{3\pi}{2} , $$
vì $\int_0^{2\pi} \cos^4 t \, dt = \int_0^{2\pi} \sin^4 t \, dt = 3\pi/4$. Vậy vế trái bằng $16 \cdot 3\pi/2 - 3\pi/2 = 45\pi/2$.
:::

Công thức @eq:green-annulus có một hệ quả hữu ích. Nếu $\operatorname{curl} \mathbf{F} = 0$ trên hình vành khăn, các tích phân đường trên hai đường tròn bằng nhau. Trường không cần được xác định bên trong đường tròn trong. Ta dùng điều này trong mục tiếp theo cho trường góc, trường này không xác định tại gốc tọa độ.

::: pitfall pit:green-hole-orientation (Biên trong chạy theo chiều kim đồng hồ)
Với một miền có lỗ, một lỗi thường gặp là cho mọi đường cong biên chạy ngược chiều kim đồng hồ. Khi đó công thức cho hình vành khăn sẽ thành $\int_{C_2} + \int_{C_1}$, và nó sai ngay với $\mathbf{F} = (-y, x)$: tích phân kép bằng $2 \operatorname{area}(A) = 6\pi$, trong khi $\int_{C_2} + \int_{C_1} = 8\pi + 2\pi = 10\pi$. Với đường tròn trong chạy theo chiều kim đồng hồ, ta được $8\pi - 2\pi = 6\pi$.
:::

::: check chk:green-pieces
1. Cắt hình vuông $[-2, 2]^2$ bỏ đi hình vuông mở $(-1, 1)^2$ thành bốn hình chữ nhật, và cho biết chiều của hai hình vuông biên của nó.
2. Cho $\mathbf{F}$ thuộc lớp $C^1$ trên $\mathbb{R}^2$ bỏ đi gốc tọa độ, với $\operatorname{curl} \mathbf{F} = 0$. Vì sao $\int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \int_{C_5} \mathbf{F} \cdot d\mathbf{r}$?
:::
