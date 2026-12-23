---
title: Tiêu chuẩn đạo hàm cấp hai
source: content/N2-multivariable-calculus/07-extrema/03-ext-second-test.md
source_hash: "24b55783"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn của N1 nói rằng $f'(c) = 0$ và $f''(c) > 0$ cho một cực tiểu địa phương ngặt (@thm:second-derivative-test). Với nhiều biến, ma trận Hesse thay cho $f''(c)$, và loại của nó theo @sec:ext-quadratic thay cho dấu.

::: theorem thm:second-derivative-test-rn (Tiêu chuẩn đạo hàm cấp hai trong $\mathbb{R}^n$) {lean="none: chứng minh cần công thức Taylor cấp hai trong R^n, mà thư viện này chưa phát biểu"}
Cho $U \subseteq \mathbb{R}^n$ là tập mở, cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^2$, và cho $\mathbf{a} \in U$ là một điểm tới hạn của $f$. Đặt $H = H_f(\mathbf{a})$.

1. Nếu $H$ xác định dương, thì $f$ có cực tiểu địa phương ngặt tại $\mathbf{a}$.
2. Nếu $H$ xác định âm, thì $f$ có cực đại địa phương ngặt tại $\mathbf{a}$.
3. Nếu $H$ không xác định dấu, thì $f$ không có cực trị địa phương tại $\mathbf{a}$. Có các hướng $\mathbf{u}$ và $\mathbf{v}$ sao cho $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ và $f(\mathbf{a} + t\mathbf{v}) < f(\mathbf{a})$ với mọi $t \ne 0$ đủ nhỏ.
:::

::: proof
1. Theo công thức Taylor với phần dư dạng Peano (@eq:hder-taylor-peano) và $\nabla f(\mathbf{a}) = \mathbf{0}$,
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) = \tfrac12 \, \mathbf{h}^{\mathsf T} H \mathbf{h} + r(\mathbf{h}), \qquad \frac{r(\mathbf{h})}{\lVert \mathbf{h} \rVert^2} \to 0 \text{ khi } \mathbf{h} \to \mathbf{0} . $$
Lấy $m > 0$ từ @lem:ext-definite-bound, sao cho $\mathbf{h}^{\mathsf T} H \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2$. Chọn $\delta > 0$ sao cho $B(\mathbf{a}, \delta) \subseteq U$ và $|r(\mathbf{h})| \le \tfrac{m}{4} \lVert \mathbf{h} \rVert^2$ với $\lVert \mathbf{h} \rVert < \delta$. Khi đó với $0 < \lVert \mathbf{h} \rVert < \delta$,
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) \ge \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 - \tfrac{m}{4} \lVert \mathbf{h} \rVert^2 = \tfrac{m}{4} \lVert \mathbf{h} \rVert^2 > 0 . $$
Vậy $f$ có cực tiểu địa phương ngặt tại $\mathbf{a}$.
2. Áp dụng phần 1 cho $-f$, hàm có ma trận Hesse $-H$ xác định dương.
3. Vì $H$ không xác định dấu, có các vectơ $\mathbf{u}$ và $\mathbf{v}$ sao cho $\mathbf{u}^{\mathsf T} H \mathbf{u} > 0$ và $\mathbf{v}^{\mathsf T} H \mathbf{v} < 0$. Đặt $\varphi(t) = f(\mathbf{a} + t\mathbf{u})$ với $|t|$ nhỏ. Theo quy tắc dây chuyền, $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = 0$, và theo @eq:hder-second-along-segment, $\varphi''(0) = \mathbf{u}^{\mathsf T} H \mathbf{u} > 0$. Tiêu chuẩn của N1 (@thm:second-derivative-test) cho $\varphi$ một cực tiểu địa phương ngặt tại 0, nên $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ với $t \ne 0$ nhỏ. Tương tự, $f(\mathbf{a} + t\mathbf{v}) < f(\mathbf{a})$ với $t \ne 0$ nhỏ. Vậy mỗi quả cầu quanh $\mathbf{a}$ chứa những giá trị lớn hơn và những giá trị nhỏ hơn $f(\mathbf{a})$.
:::

@exr:ext-second-test-full cho một chứng minh thứ hai, với phần dư dạng Lagrange.

Định lý không nói gì khi $H$ nửa xác định nhưng không xác định dương hay âm. Khi đó có một trị riêng bằng 0, và các số hạng cấp ba và cao hơn quyết định. @sec:ext-saddle cho thấy những gì có thể xảy ra.

## Hai biến

Với hai biến, @prop:ext-two-by-two-forms biến định lý thành một tiêu chuẩn dùng một số duy nhất, định thức của ma trận Hesse.

::: proposition prop:two-by-two-test (Tiêu chuẩn đạo hàm cấp hai cho hai biến) {lean="none: chứng minh cần công thức Taylor cấp hai trong R^n, mà thư viện này chưa phát biểu"}
Cho $U \subseteq \mathbb{R}^2$ là tập mở, cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^2$, và cho $\mathbf{a} \in U$ là một điểm tới hạn của $f$. Đặt
$$ D = f_{xx}(\mathbf{a}) \, f_{yy}(\mathbf{a}) - f_{xy}(\mathbf{a})^2 . $$

1. Nếu $D > 0$ và $f_{xx}(\mathbf{a}) > 0$, thì $f$ có cực tiểu địa phương ngặt tại $\mathbf{a}$.
2. Nếu $D > 0$ và $f_{xx}(\mathbf{a}) < 0$, thì $f$ có cực đại địa phương ngặt tại $\mathbf{a}$.
3. Nếu $D < 0$, thì $f$ không có cực trị địa phương tại $\mathbf{a}$.
4. Nếu $D = 0$, tiêu chuẩn không cho thông tin gì.
:::

::: proof
Ma trận Hesse đối xứng (@prop:hessian-symmetric), với $a = f_{xx}(\mathbf{a})$, $b = f_{xy}(\mathbf{a})$ và $c = f_{yy}(\mathbf{a})$, nên $D$ là định thức của nó. Các phần 1 đến 3 suy ra từ @prop:ext-two-by-two-forms và @thm:second-derivative-test-rn. Với phần 4, các hàm $x^4 + y^4$, $-x^4 - y^4$ và $x^4 - y^4$ đều có $H_f(\mathbf{0}) = 0$, nên $D = 0$. Hàm thứ nhất có cực tiểu tại gốc tọa độ, hàm thứ hai có cực đại, và hàm thứ ba không có cả hai.
:::

Khi $D > 0$, các phần tử $f_{xx}$ và $f_{yy}$ cùng dấu, vì tích của chúng lớn hơn $f_{xy}^2 \ge 0$. Vậy trong phần 1 và phần 2, bạn có thể kiểm tra $f_{yy}$ hoặc vết thay cho $f_{xx}$. @exr:ext-two-by-two-from-general cho một chứng minh dùng trị riêng.

::: example ex:ext-classify-four (Lại bốn điểm tới hạn)
Với $f(x, y) = x^3 - 3x + y^3 - 3y$ của @ex:ext-four-critical, ma trận Hesse là
$$ H_f(x, y) = \begin{bmatrix} 6x & 0 \\ 0 & 6y \end{bmatrix}, \qquad D = 36xy . $$
Tại $(1, 1)$, $D = 36 > 0$ và $f_{xx} = 6 > 0$: một cực tiểu địa phương ngặt. Tại $(-1, -1)$, $D = 36 > 0$ và $f_{xx} = -6 < 0$: một cực đại địa phương ngặt. Tại $(1, -1)$ và $(-1, 1)$, $D = -36 < 0$: không có cực trị. Điều này khớp với việc xét trực tiếp trong @ex:ext-four-critical.
:::

::: example ex:ext-box-test (Kiểm tra chiếc hộp)
Với chiếc hộp của @ex:ext-box, $S_{xx} = 128/x^3$, $S_{yy} = 128/y^3$ và $S_{xy} = 1$. Tại $(4, 4)$ ta được $S_{xx} = S_{yy} = 2$ và $D = 4 - 1 = 3 > 0$. Vậy $S$ có cực tiểu địa phương ngặt tại $(4, 4)$.
:::

## Ba biến

Với nhiều hơn hai biến, hãy dùng các định thức con chính góc hoặc các trị riêng của ma trận Hesse.

::: example ex:ext-three-variables (Một cực tiểu của hàm ba biến)
Cho $f(x, y, z) = x^2 + 2y^2 + 3z^2 + 2xy + 2yz - 2z$. Các điểm tới hạn là nghiệm của
$$ 2x + 2y = 0, \qquad 2x + 4y + 2z = 0, \qquad 2y + 6z - 2 = 0 . $$
Phương trình thứ nhất cho $x = -y$, và khi đó phương trình thứ hai cho $z = -y$. Phương trình thứ ba trở thành $2y - 6y = 2$, nên $y = -\tfrac12$. Điểm tới hạn duy nhất là $\mathbf{a} = (\tfrac12, -\tfrac12, \tfrac12)$, với $f(\mathbf{a}) = -\tfrac12$. Ma trận Hesse là hằng số:
$$ H = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 4 & 2 \\ 0 & 2 & 6 \end{bmatrix} , $$
với các định thức con chính góc $2$, $8 - 4 = 4$ và $2(24 - 4) - 2(12 - 0) = 16$. Tất cả đều dương, nên $H$ xác định dương, và $f$ có cực tiểu địa phương ngặt tại $\mathbf{a}$. Vì $f$ là một đa thức bậc hai, công thức Taylor là chính xác: $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \tfrac12 \mathbf{h}^{\mathsf T} H \mathbf{h}$. Vậy cực tiểu đó là toàn cục.
:::

::: check chk:ext-second-test
1. Phân loại điểm tới hạn $(0, 0)$ của $x^2 + 4xy + y^2$.
2. Chứng tỏ rằng $(0, 0)$ là một điểm tới hạn của $x^4 + y^2$ với $D = 0$. Hàm $f$ có cực trị tại đó không?
:::
