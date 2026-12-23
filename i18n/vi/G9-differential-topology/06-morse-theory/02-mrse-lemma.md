---
title: "Dạng chuẩn"
source: content/G9-differential-topology/06-morse-theory/02-mrse-lemma.md
source_hash: "6ea6f806"
translator: agent
reviewed_by: ""
---

Các đạo hàm cấp hai của một hàm trên một đa tạp phụ thuộc vào bản đồ. Tại một điểm tới hạn, chúng cho một dạng toàn phương không phụ thuộc vào bản đồ. Nếu dạng này không suy biến thì nó mô tả hàm ở gần điểm đó, sai khác một phép đổi tọa độ.

## Dạng Hesse tại một điểm tới hạn

Cho $f \colon M \to \mathbb{R}$ là một hàm trơn, $\dim M = n$, và cho $p$ là một [[critical-point|điểm tới hạn]], tức là $df_p = 0$. Với $v, w \in T_pM$, chọn các trường vectơ trơn $V$ và $W$ ở gần $p$ với $V_p = v$ và $W_p = w$, và đặt
$$ \operatorname{Hess}_p f(v, w) = V(Wf)(p) . $$ {#eq:mrse-hessian}
Ta có $V(Wf)(p) - W(Vf)(p) = df_p([V, W]_p) = 0$, nên giá trị này đối xứng theo $v$ và $w$. Giá trị này là $v(Wf)$, nên nó chỉ phụ thuộc vào $V$ thông qua $v$. Do tính đối xứng, nó chỉ phụ thuộc vào $W$ thông qua $w$. Vậy $\operatorname{Hess}_p f$ là một dạng song tuyến tính đối xứng trên $T_pM$, và ta không dùng bản đồ nào. Trong các tọa độ $x_1, \dots, x_n$, ma trận của nó là [[hessian-matrix|ma trận Hesse]] $\bigl( \partial_i \partial_j f(p) \bigr)$. Với một đường cong $\gamma$ trong $M$ có $\gamma(0) = p$ và $\gamma'(0) = v$, ta có
$$ (f \circ \gamma)''(0) = \operatorname{Hess}_p f(v, v) , $$ {#eq:mrse-second-derivative}
vì số hạng chứa $\gamma''(0)$ được nhân với $df_p = 0$.

::: pitfall pit:mrse-hessian (Đạo hàm cấp hai tại các điểm không tới hạn)
Tại một điểm có $df_p \neq 0$, ma trận $(\partial_i\partial_j f)$ không có ý nghĩa nếu không có bản đồ. Hàm $x$ trên $\mathbb{R}$ có đạo hàm cấp hai bằng $0$ tại $0$. Trong tọa độ $y$ với $x = y + y^2$, đạo hàm cấp hai này bằng $2$. Vì vậy đừng hỏi chỉ số của một điểm không tới hạn.
:::

::: definition def:mrse-index (Điểm tới hạn không suy biến, chỉ số, hàm Morse) {lean="none: Mathlib có dạng Hesse của các ánh xạ giữa các không gian vectơ dưới dạng đạo hàm cấp hai, nhưng không có dạng Hesse của một hàm trên một đa tạp"}
Cho $f \colon M \to \mathbb{R}$ là một hàm trơn.

- Một điểm tới hạn $p$ là một **điểm tới hạn không suy biến** nếu $\operatorname{Hess}_p f$ là một dạng không suy biến.
- **Chỉ số của điểm tới hạn** $p$ là số chiều lớn nhất của một không gian con của $T_pM$ mà trên đó $\operatorname{Hess}_p f$ xác định âm. Ta ký hiệu chỉ số này là $\lambda$.
- Hàm $f$ là một **hàm Morse** nếu mọi điểm tới hạn của nó đều không suy biến. Nếu đa tạp có biên, ta còn đòi hỏi rằng không có điểm tới hạn nào nằm trên biên.
:::

Theo luật quán tính (@thm:form-sylvester), chỉ số là số giá trị riêng âm của ma trận $(\partial_i\partial_j f(p))$ trong một bản đồ bất kỳ. Trong số chiều $0$, mỗi điểm là một điểm tới hạn không suy biến chỉ số $0$. Một điểm cực tiểu địa phương không suy biến có chỉ số $0$, còn một điểm cực đại địa phương không suy biến có chỉ số $n$. Trong chương này, các điểm tới hạn trên biên không được phép. Một bản đồ tại đó chỉ là một nửa của một bản đồ, và dạng chuẩn dưới đây không mô tả hàm.

::: example ex:mrse-torus (Bốn vị trí của một chiếc vòng)
Hãy nghiêng chiếc vòng của @eq:mrse-torus. Khi góc giữa trục của nó và phương thẳng đứng là $\alpha \in [0, \pi/2]$, độ cao là
$$ h_\alpha(u, v) = r \sin u \cos\alpha + (R + r\cos u)\cos v \sin\alpha . $$

*Nằm,* $\alpha = 0$. Khi đó $h_0 = r \sin u$. Mọi điểm với $u = \pi/2$ hoặc $u = 3\pi/2$ đều là điểm tới hạn, tức là trọn vẹn hai đường tròn. Dạng Hesse bằng $0$ dọc theo các đường tròn này, nên $h_0$ không phải là một hàm Morse.

*Nghiêng,* $\alpha > 0$. Từ $\partial_v h_\alpha = 0$ ta được $\cos v = \pm 1$, vì $R + r \cos u > 0$. Khi đó $h_\alpha = \pm R\sin\alpha + r\sin(u \pm \alpha)$, và $\partial_u h_\alpha = 0$ cho $\sin(u \pm \alpha) = \pm 1$, trong đó dấu ở vế phải được chọn tự do. Vậy có bốn điểm tới hạn. Tại các điểm này $\partial_u\partial_v h_\alpha = 0$, và $\partial_v^2 h_\alpha$ có dấu của $-\cos v$. Từ đó ta được bảng sau.

| Giá trị | $R\sin\alpha + r$ | $R\sin\alpha - r$ | $-R\sin\alpha + r$ | $-R\sin\alpha - r$ |
| --- | --- | --- | --- | --- |
| Chỉ số | $2$ | $1$ | $1$ | $0$ |

Khi $\sin\alpha < r/R$, điểm thứ hai thấp hơn điểm thứ ba. Khi $\sin\alpha = r/R$, cả hai điểm có độ cao $0$: một mặt phẳng nằm ngang tiếp xúc với chiếc vòng tại hai điểm. Khi $\sin\alpha > r/R$, nói riêng là với chiếc vòng đứng có $\alpha = \pi/2$, điểm thứ ba thấp hơn. Vậy một hàm Morse có thể có hai điểm tới hạn trên cùng một mức, và @fig:mrse-tilt cho thấy tác dụng của một độ nghiêng nhỏ.
:::

## Bổ đề Morse

Công thức Taylor với phần dư tích phân viết một hàm có điểm tới hạn tại $\mathbf{0}$ dưới dạng một dạng toàn phương với các hệ số phụ thuộc vào điểm.

::: lemma lem:mrse-hadamard (Bổ đề Hadamard cấp hai) {lean="none: Mathlib có công thức Taylor với phần dư tích phân, nhưng không có dạng với một ma trận đối xứng gồm các hệ số trơn"}
Cho $U \subseteq \mathbb{R}^n$ là một tập mở và lồi với $\mathbf{0} \in U$, và cho $f \colon U \to \mathbb{R}$ là một hàm trơn với $f(\mathbf{0}) = 0$ và $df_{\mathbf{0}} = 0$. Khi đó có các hàm trơn $h_{ij} = h_{ji}$ trên $U$ sao cho
$$ f(\mathbf{x}) = \sum_{i, j} h_{ij}(\mathbf{x}) \, x_i x_j , \qquad h_{ij}(\mathbf{0}) = \tfrac12 \partial_i\partial_j f(\mathbf{0}) . $$
:::

::: proof
Cố định $\mathbf{x}$ và đặt $g(t) = f(t\mathbf{x})$ với $t \in [0, 1]$. Khi đó $g(0) = g'(0) = 0$. Tích phân từng phần cho $g(1) = \int_0^1 g'(t) \, dt = \int_0^1 (1 - t) g''(t) \, dt$. Ở đây $g''(t) = \sum_{i,j} \partial_i\partial_j f(t\mathbf{x}) \, x_i x_j$. Vậy các hàm $h_{ij}(\mathbf{x}) = \int_0^1 (1 - t) \, \partial_i\partial_j f(t\mathbf{x}) \, dt$ có các tính chất cần tìm. Các hàm này trơn, vì ta được phép lấy đạo hàm dưới dấu tích phân.
:::

::: theorem thm:mrse-morse-lemma (Bổ đề Morse) {lean="none: Mathlib không có hàm Morse"}
Cho $p$ là một điểm tới hạn không suy biến chỉ số $\lambda$ của một hàm trơn $f$ trên một đa tạp $M$ có số chiều $n$. Khi đó có một bản đồ $(x_1, \dots, x_n)$ của $M$ tại $p$, với $p$ ở gốc tọa độ, mà trong đó
$$ f = f(p) - x_1^2 - \dots - x_\lambda^2 + x_{\lambda+1}^2 + \dots + x_n^2 . $$ {#eq:mrse-normal-form}
:::

::: proof
Với $n = 0$ không có gì để chứng minh. Lấy một bản đồ có $p$ ở $\mathbf{0}$ và có ảnh là một quả cầu quanh $\mathbf{0}$, và trừ đi hằng số $f(p)$. Theo @lem:mrse-hadamard, ta có $f(\mathbf{x}) = \mathbf{x}^T H(\mathbf{x}) \mathbf{x}$ với một ma trận đối xứng trơn $H(\mathbf{x})$, và $H_0 = H(\mathbf{0})$ khả nghịch. Ta tìm một ma trận $Q(\mathbf{x})$ với $Q^T H_0 Q = H$, tức là một căn bậc hai.

Đặt $B(\mathbf{x}) = H_0^{-1} H(\mathbf{x})$. Khi $\mathbf{x}$ nhỏ, ma trận này ở gần ma trận đơn vị $I$. Vì $H$ và $H_0$ đối xứng,
$$ B^T H_0 = H H_0^{-1} H_0 = H = H_0 B . $$
Bằng quy nạp ta được $(B^T)^k H_0 = H_0 B^k$ với mọi $k$, nên $q(B)^T H_0 = H_0 q(B)$ với mỗi đa thức $q$, và với mỗi chuỗi lũy thừa hội tụ tại $B$. Gọi $Q = \sum_k \binom{1/2}{k} (B - I)^k$ là chuỗi nhị thức của $B^{1/2}$. Chuỗi này hội tụ khi $\lVert B - I \rVert < 1$, cùng với các đạo hàm của nó, nên $Q(\mathbf{x})$ trơn ở gần $\mathbf{0}$. Ma trận này thỏa mãn $Q^2 = B$ và $Q(\mathbf{0}) = I$. Do đó
$$ Q^T H_0 Q = H_0 Q^2 = H_0 B = H . $$
Đặt $\mathbf{y} = Q(\mathbf{x})\mathbf{x}$. Đạo hàm của ánh xạ này tại $\mathbf{0}$ là $Q(\mathbf{0}) = I$, nên $\mathbf{y}$ cho các tọa độ ở gần $p$. Trong các tọa độ này, $f = \mathbf{x}^T Q^T H_0 Q \mathbf{x} = \mathbf{y}^T H_0 \mathbf{y}$ là một dạng toàn phương cố định. Một phép đổi biến tuyến tính của $\mathbf{y}$ đưa dạng này về một tổng các bình phương với các dấu $\pm 1$, và số dấu trừ là $\lambda$ theo @thm:form-sylvester.
:::

Đây là **bổ đề Morse**. Ta gọi một bản đồ như thế là một *bản đồ Morse* tại $p$. @fig:mrse-lemma cho thấy một bản đồ như thế trong một trường hợp có công thức.

::: figure fig:mrse-lemma {fig=g9-mrse-lemma width=0.95}
Các đường mức của $f(x, y) = x^2 + x^3 - y^2$ ở gần điểm yên ngựa của nó. (a) Trong các tọa độ $x$ và $y$. (b) Trong các tọa độ $X = x\sqrt{1 + x}$ và $Y = y$, khi đó $f = X^2 - Y^2$. Lưới của (b) cũng được vẽ trong (a).
:::

::: example ex:mrse-coordinates (Một bản đồ có công thức)
Với $f(x, y) = x^2 + x^3 - y^2$, ma trận của @lem:mrse-hadamard có thể là $H = \operatorname{diag}(1 + x, -1)$. Chứng minh trên cho $X = x\sqrt{1 + x}$ và $Y = y$. Đạo hàm của $X$ là $(1 + \frac32 x)/\sqrt{1 + x}$, nên $X$ chỉ là một tọa độ khi $x > -\frac23$. Tại $x = -\frac23$ là điểm tới hạn còn lại của $f$. Ở điểm này $f$ có ma trận Hesse $\operatorname{diag}(-2, -2)$ và chỉ số $2$. Một bản đồ mà trong đó $f = X^2 - Y^2$ không thể chứa điểm này.
:::

::: corollary cor:mrse-isolated (Các điểm tới hạn không suy biến đều cô lập) {lean="none: Mathlib không có hàm Morse"}
Một điểm tới hạn không suy biến có một lân cận không chứa điểm tới hạn nào khác. Một hàm Morse trên một đa tạp compact chỉ có hữu hạn điểm tới hạn.
:::

::: proof
Trong một bản đồ Morse, $df = 2(-x_1, \dots, -x_\lambda, x_{\lambda+1}, \dots, x_n)$ chỉ bằng $0$ tại gốc tọa độ. Tập tất cả các điểm tới hạn là một tập đóng, nên trong một đa tạp compact nó compact. Một tập compact mà mọi điểm đều cô lập là một tập hữu hạn.
:::

::: example ex:mrse-degenerate (Các điểm tới hạn suy biến)
Hàm $x^3$ trên $\mathbb{R}$ có một điểm tới hạn suy biến tại $0$. Với $\varepsilon > 0$, hàm $x^3 + \varepsilon x$ không có điểm tới hạn, còn hàm $x^3 - \varepsilon x$ có hai điểm tới hạn, một điểm cực đại và một điểm cực tiểu. Vậy một điểm suy biến không có dạng chuẩn cố định nào còn giữ nguyên sau một thay đổi nhỏ.

Yên ngựa khỉ (monkey saddle) $f(x, y) = x^3 - 3xy^2$ có dạng Hesse bằng $0$ tại gốc tọa độ. Từ điểm này có ba thung lũng đi xuống, hai cho hai chân và một cho cái đuôi. Hàm này là phần thực của $z^3$. Hãy cộng thêm một hàm tuyến tính, là phần thực của $cz$ với $c \neq 0$. Các điểm tới hạn của $\operatorname{Re}(z^3 + cz)$ là các không điểm của $3z^2 + c$, tức là hai điểm khác nhau. Ma trận Hesse tại đó có định thức $-|6z|^2 < 0$, nên cả hai đều là điểm yên ngựa chỉ số $1$. Một phép đẩy nhẹ theo hướng bất kỳ tách yên ngựa khỉ thành hai điểm yên ngựa thông thường.
:::

::: check chk:mrse-lemma
1. Hãy tìm các điểm tới hạn của $f(x, y) = x^3 - 3x + y^2$ và các chỉ số của chúng. Chỉ số của các điểm này đối với $-f$ là bao nhiêu?
2. Giả sử $f$ không đổi trên một đường cong đi qua một điểm tới hạn $p$. Điểm $p$ có thể không suy biến không? Và nếu mỗi điểm của đường cong đều là điểm tới hạn của $f$ thì sao?
3. Trong chứng minh của @thm:mrse-morse-lemma, tại sao tìm một $Q$ trơn với $Q^2 = B$ vẫn chưa đủ?
:::
