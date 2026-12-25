---
title: "Điều kiện bậc hai"
source: content/C4-optimization/03-optimality-kkt/05-kkt-second-order.md
source_hash: "13278130"
translator: agent
reviewed_by: ""
---

Một điểm KKT không nhất thiết là một điểm cực tiểu, cũng như một điểm tới hạn không nhất thiết là cực tiểu. Khi không có ràng buộc, ma trận Hesse quyết định. Khi có ràng buộc, cần hai thay đổi. Ma trận Hesse của $f$ được thay bằng ma trận Hesse của hàm Lagrange, ma trận này mang độ cong của các ràng buộc. Và chỉ những hướng mà bậc một không nói gì mới được kiểm tra. Trong mục này, $f$, $g_i$ và $h_j$ thuộc lớp $C^2$.

## Nón tới hạn

Cho $x^*$ là một điểm KKT với các nhân tử $(\lambda^*, \nu^*)$. Với $d$ trong nón tuyến tính hóa $\mathcal{F}(x^*)$, dòng đầu của @eq:kkt-conditions cho
$$ \langle \nabla f(x^*), d \rangle = - \sum_{i \in \mathcal{A}(x^*)} \lambda^*_i \langle \nabla g_i(x^*), d \rangle - \sum_j \nu^*_j \langle \nabla h_j(x^*), d \rangle \ge 0 , $$
vì mỗi $\lambda^*_i \ge 0$, mỗi $\langle \nabla g_i(x^*), d \rangle \le 0$ và tổng cuối bằng không. Nếu bất đẳng thức là ngặt, $f$ tăng ở bậc một dọc theo $d$. Các hướng có dấu bằng là những hướng mà bậc hai phải quyết định.

::: definition def:kkt-critical-cone (Nón tới hạn)
**Nón tới hạn** của một điểm KKT $x^*$ với các nhân tử $(\lambda^*, \nu^*)$ là
$$ \mathcal{C}(x^*, \lambda^*) = \{ d \in \mathcal{F}(x^*) : \langle \nabla g_i(x^*), d \rangle = 0 \text{ với mọi } i \in \mathcal{A}(x^*) \text{ mà } \lambda^*_i > 0 \} . $$
:::

::: lean def:kkt-critical-cone
:::

Theo phép tính ở trên, $\mathcal{C}(x^*, \lambda^*)$ là tập các $d \in \mathcal{F}(x^*)$ với $\langle \nabla f(x^*), d \rangle = 0$. Một ràng buộc tích cực với $\lambda^*_i > 0$ phải vẫn tích cực dọc theo một hướng tới hạn. Một ràng buộc tích cực với $\lambda^*_i = 0$ chỉ cần vẫn được thỏa mãn.

::: theorem thm:kkt-second-order (Điều kiện bậc hai) {lean="none: Mathlib không có điều kiện cấp hai cho bài toán có ràng buộc"}
Cho $x^*$ là một điểm KKT với các nhân tử $(\lambda^*, \nu^*)$, và cho $H = \nabla^2_{xx} \mathcal{L}(x^*, \lambda^*, \nu^*)$ là ma trận Hesse theo $x$ của hàm Lagrange.

1. Nếu $x^*$ là một điểm cực tiểu địa phương và LICQ đúng tại $x^*$, thì $d^{\mathsf T} H d \ge 0$ với mọi $d \in \mathcal{C}(x^*, \lambda^*)$.
2. Nếu $d^{\mathsf T} H d > 0$ với mọi $d \ne 0$ trong $\mathcal{C}(x^*, \lambda^*)$, thì $x^*$ là một điểm cực tiểu địa phương ngặt.
:::

::: proof
Phần 1 là @exr:kkt-second-order-proof. Với phần 2, giả sử $x^*$ không là một điểm cực tiểu địa phương ngặt. Khi đó có các $x_k \in S$ với $x_k \ne x^*$, $x_k \to x^*$ và $f(x_k) \le f(x^*)$. Viết $x_k = x^* + t_k d_k$ với $t_k = \lVert x_k - x^* \rVert$ và $\lVert d_k \rVert = 1$. Chuyển sang một dãy con với $d_k \to d$, khi đó $\lVert d \rVert = 1$ và $d \in T_S(x^*) \subseteq \mathcal{F}(x^*)$ theo @prop:kkt-tangent-linearized.

Từ $f(x_k) \le f(x^*)$ và công thức Taylor, $\langle \nabla f(x^*), d \rangle \le 0$. Phép tính trước @def:kkt-critical-cone cho bất đẳng thức ngược lại, nên $\langle \nabla f(x^*), d \rangle = 0$ và $d \in \mathcal{C}(x^*, \lambda^*)$.

Viết $\mathcal{L}(x)$ thay cho $\mathcal{L}(x, \lambda^*, \nu^*)$. Với $x$ chấp nhận được, $\mathcal{L}(x) \le f(x)$, vì $\lambda^*_i g_i(x) \le 0$ và $h_j(x) = 0$. Ngoài ra $\mathcal{L}(x^*) = f(x^*)$ theo điều kiện bù, và $\nabla \mathcal{L}(x^*) = 0$. Công thức Taylor bậc hai cho
$$ \mathcal{L}(x^*) + \tfrac12 t_k^2 \, d_k^{\mathsf T} H d_k + o(t_k^2) = \mathcal{L}(x_k) \le f(x_k) \le f(x^*) = \mathcal{L}(x^*) . $$
Chia cho $t_k^2$ và cho $k \to \infty$: $d^{\mathsf T} H d \le 0$. Điều này mâu thuẫn với giả thiết, vì $d \ne 0$ nằm trong nón tới hạn.
:::

Ma trận Hesse của hàm Lagrange là $H = \nabla^2 f(x^*) + \sum_i \lambda^*_i \nabla^2 g_i(x^*) + \sum_j \nu^*_j \nabla^2 h_j(x^*)$. Với các ràng buộc tuyến tính, nó là ma trận Hesse của $f$. Với các ràng buộc cong, các số hạng thêm vào có ý nghĩa, và ma trận Hesse của $f$ khi thiếu chúng có thể cho câu trả lời sai.

::: example ex:kkt-saddle-minimizer (Một điểm yên ngựa trở thành điểm cực tiểu)
Cực tiểu hóa $f(x, y) = y^2 + 2y - x^2$ với ràng buộc $h(x, y) = x^2 - y = 0$. Ma trận Hesse của $f$ có các trị riêng $-2$ và $2$, và $f$ có một điểm yên ngựa tại $(0, -1)$. Tại $(0, 0)$, $\nabla f = (0, 2)$ và $\nabla h = (0, -1)$, nên $(0, 0)$ là một điểm KKT với $\nu^* = 2$. LICQ đúng, và $\mathcal{C} = \{ d : d_2 = 0 \}$, là trục $x$. Ma trận Hesse của $f$ cho $d^{\mathsf T} \nabla^2 f \, d = -2 d_1^2 < 0$ trên đó. Nhưng
$$ H = \nabla^2 f + 2 \nabla^2 h = \begin{pmatrix} -2 & 0 \\ 0 & 2 \end{pmatrix} + 2 \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} , $$
là dương trên $\mathcal{C} \setminus \{ 0 \}$. Vậy $(0, 0)$ là một điểm cực tiểu địa phương ngặt. Kiểm tra trực tiếp: trên parabol $y = x^2$, $f = x^2 + x^4$. @fig:kkt-second-order cho thấy hình ảnh này.
:::

::: figure fig:kkt-second-order {fig=c4-kkt-second-order width=0.7}
Các đường mức của $f(x, y) = y^2 + 2y - x^2$, là các hypebol quanh điểm yên ngựa $(0, -1)$, và parabol $y = x^2$. Parabol tiếp xúc với đường mức $f = 0$ tại gốc tọa độ và ngoài ra nằm trong miền $f > 0$, nên gốc tọa độ là một điểm cực tiểu ngặt trên parabol.
:::

## Ràng buộc đẳng thức và ma trận Hesse rút gọn

Nếu mọi ràng buộc đều là phương trình, hoặc nếu $\lambda^*_i > 0$ với mọi $i$ tích cực, thì nón tới hạn là không gian con
$$ \mathcal{C} = \{ d : \langle \nabla g_i(x^*), d \rangle = 0 \text{ với } i \in \mathcal{A}(x^*) , \ \langle \nabla h_j(x^*), d \rangle = 0 \text{ với mọi } j \} . $$
Cho các cột của một ma trận $Z$ cỡ $n \times k$ là một cơ sở của $\mathcal{C}$. Mỗi $d \in \mathcal{C}$ là $Z u$ với một $u \in \mathbb{R}^k$ duy nhất, và $d^{\mathsf T} H d = u^{\mathsf T} (Z^{\mathsf T} H Z) u$. Vậy phép thử của @thm:kkt-second-order là một phép thử trên *ma trận Hesse rút gọn* $Z^{\mathsf T} H Z$. Phần 2 đòi hỏi nó xác định dương, và phần 1 đòi hỏi nó nửa xác định dương. Một cơ sở khác cho $Z' = Z B$ với $B$ khả nghịch và ma trận $B^{\mathsf T} (Z^{\mathsf T} H Z) B$. Theo luật quán tính Sylvester (@thm:form-sylvester), ma trận này có cùng số trị riêng dương, âm và bằng không. Vậy phép thử không phụ thuộc vào cơ sở. Nhiều sách kiểm tra cùng điều này bằng dấu của các định thức con của một ma trận Hesse viền.

Nếu nhân tử $\lambda^*_i$ của một ràng buộc tích cực nào đó bằng không, nón tới hạn là một nón đa diện nhưng không là một không gian con. Kiểm tra một dạng toàn phương trên một nón khó hơn: nói chung việc này cần kiểm tra từng mặt, và với $n$ lớn đây là một bài toán khó.

::: check chk:kkt-second-order
Trong @ex:kkt-saddle-minimizer, thay ràng buộc bằng $x^2 - c y = 0$ với $c > 0$. Tìm $\nu^*$ và ma trận Hesse rút gọn tại $(0, 0)$. Với $c$ nào thì gốc tọa độ là một điểm cực tiểu địa phương ngặt?
:::
