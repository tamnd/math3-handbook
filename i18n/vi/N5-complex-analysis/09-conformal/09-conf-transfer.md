---
title: Chuyển bài toán
source: content/N5-complex-analysis/09-conformal/09-conf-transfer.md
source_hash: "e7e4811b"
translator: agent
reviewed_by: ""
---

Một ánh xạ bảo giác chuyển một miền thành một miền khác. Mục này cho thấy nó cũng chuyển các hàm điều hòa, và do đó chuyển các bài toán giá trị biên cho phương trình Laplace tới những miền mà ở đó lời giải đã biết.

## Hàm điều hòa và ánh xạ chỉnh hình

::: proposition prop:conf-harmonic-composition (Hàm điều hòa qua ánh xạ chỉnh hình)
Cho $f \colon U \to V$ chỉnh hình, và cho $u \colon V \to \mathbb{R}$ thuộc lớp $C^2$. Khi đó
$$ \Delta (u \circ f) = |f'|^2 \, (\Delta u) \circ f . $$ {#eq:conf-laplacian-chain}
Nói riêng, nếu $u$ là một [[harmonic-function|hàm điều hòa]] trên $V$, thì $u \circ f$ điều hòa trên $U$.
:::

::: proof
Ta dùng các đạo hàm Wirtinger của @def:hol-wirtinger, với $\Delta = 4 \frac{\partial^2}{\partial z \, \partial \bar z}$. Quy tắc dây chuyền cho chúng có dạng $\frac{\partial}{\partial z} (u \circ f) = \big( \frac{\partial u}{\partial w} \circ f \big) \frac{\partial f}{\partial z} + \big( \frac{\partial u}{\partial \bar w} \circ f \big) \frac{\partial \bar f}{\partial z}$. Vì $f$ chỉnh hình, $\frac{\partial f}{\partial z} = f'$ và $\frac{\partial \bar f}{\partial z} = \overline{\partial f / \partial \bar z} = 0$, nên
$$ \frac{\partial}{\partial z} (u \circ f) = \Big( \frac{\partial u}{\partial w} \circ f \Big) f' . $$
Bây giờ áp dụng $\frac{\partial}{\partial \bar z}$. Thừa số $f'$ chỉnh hình, nên $\frac{\partial f'}{\partial \bar z} = 0$, và quy tắc dây chuyền cho $\frac{\partial}{\partial \bar z} \big( \frac{\partial u}{\partial w} \circ f \big) = \big( \frac{\partial^2 u}{\partial w \, \partial \bar w} \circ f \big) \overline{f'}$. Nhân với $4$.
:::

::: lean prop:conf-harmonic-composition
:::

[[laplacian|Toán tử Laplace]] nhận thêm thừa số $|f'|^2$, đó là [[determinant|định thức]] của ma trận Jacobi của $f$. Các hàm điều hòa không cần đến thừa số này: toán tử Laplace của chúng bằng $0$ cả trước và sau.

## Bài toán Dirichlet

Bài toán Dirichlet trên một miền $V$ tìm một hàm $u$ điều hòa trên $V$, liên tục trên $\overline V$, và bằng một hàm $\varphi$ cho trước trên biên $\partial V$. Trên một miền bị chặn, bài toán có nhiều nhất một lời giải, theo nguyên lý cực đại cho hàm điều hòa, mà N2 suy ra từ @prop:hder-no-interior-max. Chapter 8 giải nó trên đĩa bằng tích phân Poisson.

::: corollary cor:conf-dirichlet-transfer (Chuyển bài toán Dirichlet)
Cho $f$ là một ánh xạ bảo giác từ $U$ lên $V$ thác triển được thành một phép đồng phôi từ $\overline U$ lên $\overline V$. Nếu $u$ giải bài toán Dirichlet trên $V$ với các giá trị biên $\varphi$, thì $u \circ f$ giải nó trên $U$ với các giá trị biên $\varphi \circ f$.
:::

::: proof
Hàm $u \circ f$ điều hòa trên $U$ theo @prop:conf-harmonic-composition, liên tục trên $\overline U$, và bằng $\varphi \circ f$ trên $\partial U$, vì $f$ ánh xạ $\partial U$ lên $\partial V$.
:::

::: lean cor:conf-dirichlet-transfer
:::

Điều tương tự đúng cho các miền không bị chặn và cho các giá trị biên có bước nhảy, khi ta yêu cầu $u$ bị chặn và liên tục tới tận biên trừ tại các bước nhảy. Ba lời giải đơn giản trên $\mathbb{H}$ mở đầu các ví dụ. Hàm $\operatorname{Im} w$ điều hòa, và $\arg w = \operatorname{Im} \operatorname{Log} w$ trên $\mathbb{H}$ cũng vậy, với giá trị trong $(0, \pi)$. Hàm $\frac{1}{\pi} \arg w$ bằng $0$ trên nửa trục thực dương và bằng $1$ trên nửa trục thực âm.

::: example ex:conf-dirichlet-regions (Dải, hình quạt và nửa đĩa)
1. Trên dải $\{ 0 < \operatorname{Im} z < \pi \}$, với giá trị $0$ trên $\mathbb{R}$ và $1$ trên $\mathbb{R} + i\pi$, lời giải là $u(z) = \frac{1}{\pi} \arg e^z = \frac{\operatorname{Im} z}{\pi}$.
2. Trên hình quạt $\{ 0 < \arg z < \theta \}$, với giá trị $0$ và $1$ trên hai cạnh, ánh xạ $z^{\pi/\theta}$ cho $u(z) = \frac{1}{\pi} \arg z^{\pi/\theta} = \frac{\arg z}{\theta}$.
3. Trên nửa đĩa trên, với giá trị $0$ trên $(-1, 1)$ và $1$ trên cung tròn, @ex:conf-half-disc cho
$$ u(z) = \frac{1}{\pi} \arg \Big( \frac{1 + z}{1 - z} \Big)^2 = \frac{2}{\pi} \arg \frac{1 + z}{1 - z} . $$ {#eq:conf-half-disc-solution}
Tại $z = \frac{i}{2}$ điều này cho $\frac{2}{\pi} \arg \frac{(1 + i/2)^2}{5/4} = \frac{4}{\pi} \arctan \frac12 \approx 0.590$.
:::

## Dòng chảy qua một cánh

Trong dòng chảy phẳng của một chất lưu lý tưởng không có xoáy, trường vận tốc là $\overline{F'(z)}$ với một hàm chỉnh hình $F$, thế phức. Các đường dòng là các đường mức của $\operatorname{Im} F$, và một thành rắn phải là một đường dòng. Thế $F(z) = z + \frac1z$ có $\operatorname{Im} F = 0$ trên đường tròn đơn vị và $F'(z) \to 1$ tại $\infty$, nên nó mô tả một dòng chảy đều bao quanh đĩa đơn vị. Nếu $g$ ánh xạ bảo giác phần ngoài của một mặt cắt cánh lên phần ngoài của đĩa, thì $F \circ g$ là dòng chảy qua cánh. Kutta và Joukowski thêm một số hạng xoáy vào $F$ để vận tốc tại mép nhọn là hữu hạn, và từ đó suy ra lực nâng của cánh.

::: check chk:conf-transfer
1. Tìm hàm điều hòa bị chặn trên góc phần tư $\{ \operatorname{Re} z > 0, \operatorname{Im} z > 0 \}$ có giá trị $0$ trên nửa trục thực dương và $1$ trên nửa trục ảo dương.
2. Kiểm tra @eq:conf-laplacian-chain với $u(w) = |w|^2$ và $f(z) = z^2$.
3. Chứng tỏ rằng các phần $|x| \ge 1$ của trục thực là các đường dòng của $F(z) = z + \frac1z$, và tìm tốc độ $|F'(z)|$ của dòng chảy tại $\pm i$.
:::
