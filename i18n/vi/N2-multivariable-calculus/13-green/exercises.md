---
title: Bài tập
source: content/N2-multivariable-calculus/13-green/exercises.md
source_hash: "0ea7674b"
translator: agent
reviewed_by: ""
---

::: exercise exr:green-verify-rectangle {level=1}
Cho $R = [0, 1] \times [0, 2]$ và $\mathbf{F} = (x^2 y, \ x y^2)$. Tính $\int_{\partial R} \mathbf{F} \cdot d\mathbf{r}$ theo từng cạnh, tính $\iint_R \operatorname{curl} \mathbf{F} \, dA$, và kiểm tra rằng hai kết quả bằng nhau.
:::

::: exercise exr:green-compute {level=1}
Dùng định lý Green để tính các tích phân đường sau. Mỗi đường cong được chạy ngược chiều kim đồng hồ.

1. $\int_C (x + y) \, dx + (2x - y) \, dy$, trong đó $C$ là biên của tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$.
2. $\int_C (3y - e^{\sin x}) \, dx + (7x + \sqrt{y^4 + 1}) \, dy$, trong đó $C$ là đường tròn $x^2 + y^2 = 4$.
3. $\int_C xy \, dx + (x^2 + y^2) \, dy$, trong đó $C$ là biên của hình vuông $[0, 2]^2$.
:::

::: exercise exr:green-curl-div {level=1}
Tính $\operatorname{curl} \mathbf{F}$ và $\operatorname{div} \mathbf{F}$.

1. $\mathbf{F} = (x - y, \ x + y)$.
2. $\mathbf{F} = (e^x \cos y, \ -e^x \sin y)$.
3. $\mathbf{F} = \nabla f$ với $f(x, y) = x^2 y - y^3/3$.
:::

::: exercise exr:green-orientation {level=1}
Với mỗi miền dưới đây, hãy mô tả biên định hướng dương của nó: gồm những đường cong nào, và mỗi đường cong có chiều nào.

1. Hình vuông $[-3, 3]^2$ bỏ đi hình tròn mở bán kính 1 tâm tại gốc tọa độ.
2. Hình tròn bán kính 4 tâm tại gốc tọa độ bỏ đi các hình tròn mở bán kính 1 tâm tại $(2, 0)$ và $(-2, 0)$.
3. Nửa hình tròn $\{ (x, y) : x^2 + y^2 \le 1, \ y \ge 0 \}$.
:::

::: exercise exr:green-cycloid-area {level=2}
1. Dùng @prop:area-line-integral để tìm diện tích bên trong elip $(3\cos t, 2\sin t)$ theo hai cách: với $\int x \, dy$ và với $-\int y \, dx$.
2. Một vòm của đường cycloid là $(t - \sin t, \ 1 - \cos t)$ với $0 \le t \le 2\pi$. Tìm diện tích của miền nằm giữa vòm này và trục $x$. Hãy chú ý đến chiều của biên.
:::

::: exercise exr:green-astroid {level=2}
Đường astroid là đường cong $(\cos^3 t, \ \sin^3 t)$ với $0 \le t \le 2\pi$. Chứng minh rằng diện tích bên trong nó bằng $3\pi/8$.
:::

::: exercise exr:green-shoelace-practice {level=2}
1. Tính diện tích của tứ giác có các đỉnh $(1, 0)$, $(5, 1)$, $(4, 4)$ và $(0, 3)$, theo thứ tự này, bằng công thức dây giày.
2. Kiểm tra kết quả: cắt tứ giác thành hai tam giác bằng một đường chéo và tính diện tích của chúng bằng định thức.
3. Công thức cho kết quả gì khi bạn lấy các đỉnh theo thứ tự $(1, 0)$, $(4, 4)$, $(5, 1)$, $(0, 3)$? Hãy vẽ đa giác này.
:::

::: exercise exr:green-flux-practice {level=2}
Cho $\mathbf{F} = (x^3, y^3)$ và cho $C$ là đường tròn đơn vị, chạy ngược chiều kim đồng hồ.

1. Tính trực tiếp thông lượng $\int_C \mathbf{F} \cdot \mathbf{n} \, ds$, với vectơ pháp tuyến hướng ra ngoài $\mathbf{n} = (\cos t, \sin t)$.
2. Tính lại thông lượng đó bằng @prop:green-flux-form.
:::

::: exercise exr:green-annulus-zero {level=2}
Cho $\mathbf{F} = \big( \ln(x^2 + y^2), \ 0 \big)$ trên $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, và cho $A$ là hình vành khăn $1 \le \lVert \mathbf{x} \rVert \le 2$.

1. Tính $\operatorname{curl} \mathbf{F}$ và $\iint_A \operatorname{curl} \mathbf{F} \, dA$.
2. Tính các tích phân đường của $\mathbf{F}$ trên hai đường tròn bán kính 1 và 2, chạy ngược chiều kim đồng hồ, và kiểm tra @eq:green-annulus.
:::

::: exercise exr:green-shoelace-compute {level=2 compute=true}
Viết một chương trình cho @alg:shoelace, hoặc dùng hàm `Area` của các ví dụ.

1. Tính diện tích của đa giác nội tiếp elip $(2\cos t, \sin t)$ có các đỉnh tại $t_k = 2\pi k/m$ với $m = 8, 16, 32, 64$, và sai số của nó so với $2\pi$.
2. Chứng minh rằng diện tích này bằng $m \sin(2\pi/m)$, và giải thích vì sao sai số giảm khoảng 4 lần khi $m$ tăng gấp đôi.
:::

::: exercise exr:green-angle-field {level=3}
Cho $\mathbf{A}$ là trường góc của @eq:green-angle-field.

1. Tính trực tiếp $\int_C \mathbf{A} \cdot d\mathbf{r}$, trong đó $C$ là biên của hình vuông $[-1, 1]^2$, chạy ngược chiều kim đồng hồ. Hãy dùng tính đối xứng của hình vuông.
2. Giải thích vì sao định lý Green cho hình vuông không cho kết quả 0, mặc dù $\operatorname{curl} \mathbf{A} = 0$ tại mỗi điểm mà $\mathbf{A}$ xác định.
3. Cho $C'$ là biên của hình vuông $[1, 2] \times [-1, 1]$. Tìm $\int_{C'} \mathbf{A} \cdot d\mathbf{r}$ mà không cần tính toán.
:::

::: exercise exr:green-curl-limit {level=3}
Cho $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở $U$, cho $\mathbf{p} \in U$, và cho $R_h$ là hình vuông cạnh $h$ có tâm $\mathbf{p}$. Chứng minh @eq:green-curl-limit: chứng minh rằng
$$ \Big| \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot d\mathbf{r} - \operatorname{curl} \mathbf{F}(\mathbf{p}) \Big| \le \max_{\mathbf{q} \in R_h} \big| \operatorname{curl} \mathbf{F}(\mathbf{q}) - \operatorname{curl} \mathbf{F}(\mathbf{p}) \big| $$
và vế phải dần tới 0 khi $h \to 0$.
:::

::: exercise exr:green-identities {level=3}
Cho $D$ là một miền mà định lý Green đúng với nó, với vectơ pháp tuyến đơn vị hướng ra ngoài $\mathbf{n}$ trên $\partial D$. Cho $u$ và $v$ thuộc lớp $C^2$ trên một tập mở chứa $D$, đặt $\Delta v = v_{xx} + v_{yy}$, và đặt $\partial v / \partial n = \nabla v \cdot \mathbf{n}$.

1. Áp dụng @prop:green-flux-form cho trường $u \nabla v$ để chứng minh công thức Green thứ nhất
$$ \iint_D \big( u \, \Delta v + \nabla u \cdot \nabla v \big) \, dA = \int_{\partial D} u \, \frac{\partial v}{\partial n} \, ds . $$
2. Suy ra công thức Green thứ hai $\iint_D (u \, \Delta v - v \, \Delta u) \, dA = \int_{\partial D} \big( u \, \partial v / \partial n - v \, \partial u / \partial n \big) \, ds$.
3. Giả sử $\Delta u = 0$ trên $D$ và $u = 0$ trên $\partial D$. Chứng minh rằng $u = 0$ trên $D$.
:::

::: exercise exr:green-zero-curl {level=3}
Cho $\mathbf{F} = (P, Q)$ thuộc lớp $C^1$ trên $\mathbb{R}^2$ với $\operatorname{curl} \mathbf{F} = 0$. Định nghĩa $f(x, y)$ là tích phân đường của $\mathbf{F}$ dọc theo đường đi từ $(0, 0)$ đến $(x, 0)$ rồi đến $(x, y)$, gồm hai đoạn thẳng song song với các trục.

1. Dùng định lý Green cho hình chữ nhật để chứng minh rằng $f(x, y)$ cũng là tích phân đường dọc theo đường đi từ $(0, 0)$ đến $(0, y)$ rồi đến $(x, y)$.
2. Chứng minh rằng $\nabla f = \mathbf{F}$.
3. Với trường góc trên $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, lập luận này hỏng ở đâu?
:::

::: exercise exr:green-planimeter {level=3 compute=true}
Mô phỏng một máy đo diện tích tuyến tính, như trong @sec:green-area, hoặc dùng hàm `Planimeter` của các ví dụ.

1. Cho đầu dò chạy một vòng quanh hình vuông $[1, 2] \times [-1, 0]$ với tay đòn dài $L = 3$. Kiểm tra rằng $L$ nhân với quãng lăn gần bằng 1.
2. Dời chính hình vuông đó đến $[1, 2] \times [1, 2]$ và làm lại. Kết quả có phụ thuộc vào vị trí của hình vuông không?
3. Cho đầu dò chạy quanh hình vuông hai lần, rồi một lần theo chiều kim đồng hồ. Dụng cụ chỉ giá trị gì, và vì sao?
:::

::: exercise exr:green-rectangle-lean {level=3 lean=true}
Mathlib chứng minh dạng thông lượng của định lý Green trên một hình chữ nhật dưới tên `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt` [@mathlib2026]. Trong phát biểu này, `ℝ × ℝ` là mặt phẳng và `f g : ℝ × ℝ → E` là cặp hàm cho trường. Tích phân kép được viết thành tích phân lặp `∫ x in a₁..b₁, ∫ y in a₂..b₂, _` còn số hạng biên là tổng của bốn tích phân trên các cạnh. Hãy áp dụng nó cho $f = Q$ và $g = -P$ để phát biểu và chứng minh @thm:green-rectangle trong Lean, cho các hàm thực $P$ và $Q$ khả vi tại mỗi điểm của $\mathbb{R}^2$ và có đạo hàm liên tục.
:::

::: lean exr:green-rectangle-lean
:::

::: exercise exr:green-pick {level=4 source=pick1899}
Một đa giác lưới là một đa giác có các đỉnh với tọa độ nguyên. Cho $P$ là một đa giác lưới có biên là một đường cong đóng đơn, với $I$ điểm lưới nằm bên trong và $B$ điểm lưới nằm trên biên. Chứng minh định lý Pick:
$$ \operatorname{area}(P) = I + \frac{B}{2} - 1 . $$
Trước hết hãy chứng minh định lý cho một tam giác lưới không có điểm lưới nào ngoài các đỉnh của nó, và chứng minh rằng một tam giác như vậy có diện tích $1/2$. Sau đó cắt một đa giác lưới tổng quát thành các tam giác như vậy, rồi đếm. Pick công bố định lý này năm 1899 [@pick1899].
:::
