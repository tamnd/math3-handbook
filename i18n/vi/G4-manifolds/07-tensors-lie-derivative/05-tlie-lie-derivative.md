---
title: Đạo hàm Lie
source: content/G4-manifolds/07-tensors-lie-derivative/05-tlie-lie-derivative.md
source_hash: "82bbee19"
translator: agent
reviewed_by: ""
---

Một trường vectơ $X$ di chuyển các điểm của $M$ dọc theo dòng $\theta$ của nó, và cùng với các điểm, nó di chuyển mọi đối tượng trên $M$: hàm, trường vectơ và trường tensor. Đạo hàm Lie là tốc độ thay đổi của đối tượng dưới chuyển động này. Để so sánh đối tượng tại $\theta_t(p)$ với đối tượng tại $p$, ta dùng dòng để mang nó trở về $p$.

## Kéo lùi theo một dòng

Cho $X$ là một trường vectơ trơn trên $M$ với dòng $\theta \colon \mathcal{D} \to M$ (@def:vff-flow). Miền của dòng $\mathcal{D}$ là tập mở và chứa $\{0\} \times M$, nên với mỗi $p$ có một tập mở $V \ni p$ và một $\varepsilon > 0$ sao cho $(-\varepsilon, \varepsilon) \times V \subseteq \mathcal{D}$. Với $\lvert t \rvert < \varepsilon$, $\theta_t$ là một vi phôi từ một tập mở chứa $V$ lên ảnh của nó, theo @thm:vff-fundamental-flows. Vậy các kéo lùi sau đây được xác định tại các điểm của $V$.

- Với một hàm $f$: $(\theta_t^* f)(p) = f(\theta_t(p))$.
- Với một trường vectơ $Y$: $(\theta_t^* Y)_p = d(\theta_{-t})_{\theta_t(p)}\big( Y_{\theta_t(p)} \big)$, tức là vectơ tại $\theta_t(p)$ được mang trở về $p$.
- Với một trường $k$-tensor hiệp biến $A$: $(\theta_t^* A)_p(v_1, \dots, v_k) = A_{\theta_t(p)}\big( d(\theta_t)_p v_1, \dots, d(\theta_t)_p v_k \big)$, như trong @eq:tlie-pullback-tensor.

Trong mỗi trường hợp, $(\theta_t^* \cdot)_p$ nằm trong cùng một không gian vectơ với mọi $t$: $\mathbb{R}$, $T_pM$ hoặc $T^k(T_p^*M)$. Vậy ta có thể lấy đạo hàm của nó theo $t$.

::: definition def:tlie-lie-derivative (Đạo hàm Lie) {lean="none: Mathlib có móc Lie của các trường vectơ, nhưng không có đạo hàm Lie của các trường tensor"}
Cho $X$ là một trường vectơ trơn trên $M$ với dòng $\theta$. **Đạo hàm Lie** dọc theo $X$ của một hàm trơn $f$, một trường vectơ trơn $Y$ hoặc một trường tensor hiệp biến trơn $A$ là
$$ (\mathcal{L}_X f)(p) = \frac{d}{dt}\Big|_{t = 0} f(\theta_t(p)) , \qquad (\mathcal{L}_X Y)_p = \frac{d}{dt}\Big|_{t = 0} (\theta_t^* Y)_p , \qquad (\mathcal{L}_X A)_p = \frac{d}{dt}\Big|_{t = 0} (\theta_t^* A)_p . $$ {#eq:tlie-lie-derivative}
:::

Các đạo hàm này tồn tại, và các kết quả là trơn. Trong một bản đồ quanh $p$, các thành phần của $(\theta_t^* A)_{\mathbf{x}}$ là
$$ (\theta_t^* A)_{i_1 \dots i_k}(\mathbf{x}) = \sum_{j_1, \dots, j_k} A_{j_1 \dots j_k}(\theta_t(\mathbf{x})) \, \frac{\partial \theta_t^{j_1}}{\partial x^{i_1}}(\mathbf{x}) \cdots \frac{\partial \theta_t^{j_k}}{\partial x^{i_k}}(\mathbf{x}) , $$
theo @prop:tlie-change-of-components áp dụng cho $\theta_t$. Dòng trơn theo $(t, \mathbf{x})$, nên các thành phần này trơn theo $(t, \mathbf{x})$. Đạo hàm của chúng theo $t$ tại $t = 0$ trơn theo $\mathbf{x}$. Điều tương tự đúng cho các thành phần $D\theta_{-t}(\theta_t(\mathbf{x})) \, Y(\theta_t(\mathbf{x}))$ của $\theta_t^* Y$. Vậy $\mathcal{L}_X A$ là một trường tensor trơn cùng cấp với $A$, và $\mathcal{L}_X Y$ là một trường vectơ trơn.

Với một hàm, $t \mapsto \theta_t(p)$ là đường cong tích phân qua $p$, có vận tốc tại $0$ là $X_p$. Vậy $(\mathcal{L}_X f)(p) = X_p f$, và
$$ \mathcal{L}_X f = Xf . $$ {#eq:tlie-lie-function}

## Trường vectơ

Trên một trường vectơ, đạo hàm Lie là móc Lie của Chương 5. @prop:vff-lie-derivative đã chứng minh điều này trong tọa độ. Sau đây là một chứng minh không dùng tọa độ, bằng cách kiểm tra hai vế trên các hàm.

::: theorem thm:tlie-lie-bracket (Đạo hàm Lie của một trường vectơ) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Với các trường vectơ trơn $X$ và $Y$ trên $M$, $\mathcal{L}_X Y = [X, Y]$.
:::

::: proof
Cố định $p$ và một hàm trơn $f$ trên $M$. Cả hai vế tại $p$ là các vectơ trong $T_pM$, nên chỉ cần chứng minh rằng chúng cho cùng một giá trị trên $f$. Vectơ $(\theta_t^* Y)_p$ tác động lên $f$ theo
$$ (\theta_t^* Y)_p f = d(\theta_{-t})\big( Y_{\theta_t(p)} \big) f = Y_{\theta_t(p)}(f \circ \theta_{-t}) . $$
Việc áp dụng một vectơ lên $f$ là một ánh xạ tuyến tính $T_pM \to \mathbb{R}$, nên nó giao hoán với đạo hàm theo $t$, và $(\mathcal{L}_X Y)_p f$ là đạo hàm tại $t = 0$ của hàm này theo $t$. Đặt
$$ H(t, s) = Y_{\theta_t(p)}(f \circ \theta_{-s}) = \big( Y (f \circ \theta_{-s}) \big)(\theta_t(p)) $$
với $(t, s)$ gần $(0, 0)$. Ánh xạ $(s, q) \mapsto f(\theta_{-s}(q))$ là trơn, nên trong một bản đồ $Y(f \circ \theta_{-s})(q) = \sum_i Y^i(q) \, \partial_i (f \circ \theta_{-s})(q)$ trơn theo $(s, q)$, và $H$ trơn. Theo quy tắc dây chuyền, đạo hàm của $t \mapsto H(t, t)$ tại $0$ là $\partial_t H(0, 0) + \partial_s H(0, 0)$. Ta có $H(t, 0) = (Yf)(\theta_t(p))$, nên $\partial_t H(0, 0) = X_p(Yf)$ theo @eq:tlie-lie-function. Với số hạng còn lại, các đạo hàm riêng theo $s$ và theo các tọa độ của bản đồ giao hoán với nhau, và
$$ \partial_s H(0, s) \big|_{s = 0} = Y_p\Big( \frac{\partial}{\partial s}\Big|_{s = 0} f \circ \theta_{-s} \Big) = Y_p(-Xf) . $$
Vậy $(\mathcal{L}_X Y)_p f = X_p(Yf) - Y_p(Xf) = [X, Y]_p f$.
:::

Vậy $\mathcal{L}_X Y = -\mathcal{L}_Y X$, một điều không thấy rõ từ định nghĩa. Với $X = \partial/\partial x$ trên $\mathbb{R}^n$, dòng là phép tịnh tiến, $\theta_t^* Y$ là trường $Y$ dịch đi một đoạn $t$, và $\mathcal{L}_X Y = \partial Y/\partial x$, như @exr:tlie-bracket-translation chỉ ra. @fig:tlie-lie-derivative cho thấy một trường hợp mà dòng làm quay các vectơ.

::: figure fig:tlie-lie-derivative {fig=g4-tlie-lie-derivative width=1.0}
Đạo hàm Lie của trường hằng $Y = \partial_x$ dọc theo trường quay $X = -y \, \partial_x + x \, \partial_y$ của mặt phẳng, tại $p = (1, 0)$. (a) Đường dòng của $X$ qua $p$, các vectơ $Y$ tại các điểm $\theta_t(p)$ với $t = 0$, $0.5$ và $1$, và cũng các vectơ đó được mang trở về $p$ bởi $d\theta_{-t}$, tức là phép quay một góc $-t$. (b) Tại $p$, các đầu mút $(\cos t, -\sin t)$ của các vectơ được mang về di chuyển trên đường tròn đơn vị. Vận tốc của chúng tại $t = 0$ là $(\mathcal{L}_X Y)_p = (0, -1) = [X, Y]_p$.
:::

## Trường tensor trong tọa độ

Với một trường $2$-tensor $A$ trên một tập mở của $\mathbb{R}^n$, đạo hàm Lie có một công thức theo các thành phần của $A$ và $X$. Ta cũng viết $A$ cho ma trận $(A_{ij})$. Dòng thỏa $\theta_t(\mathbf{x}) = \mathbf{x} + tX(\mathbf{x}) + O(t^2)$. Đạo hàm của nó thỏa $\partial_t D\theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$, nên $D\theta_t(\mathbf{x}) = I + t \, DX(\mathbf{x}) + O(t^2)$. Ma trận của $\theta_t^* A$ tại $\mathbf{x}$ là $D\theta_t(\mathbf{x})^{\mathsf T} \, A(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$, và đạo hàm của nó tại $t = 0$ là $DX^{\mathsf T} A + \sum_k X^k \, \partial_k A + A \, DX$. Viết theo các thành phần,
$$ (\mathcal{L}_X A)_{ij} = \sum_k \Big( X^k \, \frac{\partial A_{ij}}{\partial x^k} + A_{kj} \, \frac{\partial X^k}{\partial x^i} + A_{ik} \, \frac{\partial X^k}{\partial x^j} \Big) . $$ {#eq:tlie-lie-2-tensor}
Số hạng đầu là sự thay đổi của các thành phần dọc theo $X$. Hai số hạng còn lại ghi lại cách dòng kéo giãn và làm quay các vectơ tọa độ. Trong một bản đồ của một đa tạp, công thức này vẫn đúng, vì dòng của biểu diễn địa phương của $X$ là biểu diễn địa phương của dòng.

::: example ex:tlie-round-rotation (Mêtric tròn dọc theo một phép quay)
Cho $Z = (-y, x, 0)$ là trường quay của $S^2$ quanh trục $z$ (@ex:vff-sphere-rotation). Dòng $\theta_t$ của nó là phép quay một góc $t$, một phép đẳng cự của mêtric tròn $g$ theo @ex:tlie-sphere-isometries. Vậy $\theta_t^* g = g$ với mọi $t$, và $\mathcal{L}_Z g = 0$.

Công thức cho cùng kết quả. Trong bản đồ chiếu nổi, $Z$ là trường $-v \, \partial_u + u \, \partial_v$ (@eq:vff-stereographic-rotation), và $g = \lambda \, (du^2 + dv^2)$ với $\lambda = 4/(1 + u^2 + v^2)^2$. Hàm $\lambda$ chỉ phụ thuộc vào $u^2 + v^2$, nên $Z\lambda = -v\lambda_u + u\lambda_v = 0$. Ma trận $DZ$ có các hàng $(0, -1)$ và $(1, 0)$, nên $DZ^{\mathsf T} + DZ = 0$. Theo @eq:tlie-lie-2-tensor, $\mathcal{L}_Z g = (Z\lambda) I + \lambda (DZ^{\mathsf T} + DZ) = 0$.
:::

Trường co giãn $S = u \, \partial_u + v \, \partial_v$ trong cùng bản đồ có $DS = I$ và $S\lambda = -16(u^2 + v^2)/D^3$, với $D = 1 + u^2 + v^2$. Vậy $\mathcal{L}_S g = 8(1 - u^2 - v^2) D^{-3} (du^2 + dv^2)$, khác $0$. Dòng của nó đẩy các điểm của $S^2$ ra xa cực nam, và nó làm thay đổi độ dài.

::: check chk:tlie-lie-derivative
1. Cho $X = x \, \partial_x$ trên $\mathbb{R}$, với dòng $\theta_t(x) = e^t x$. Hãy tính $\mathcal{L}_X f$ với $f(x) = x^2$ từ dòng, và so sánh với $Xf$.
2. Cho $X = x \, \partial_y$ trên $\mathbb{R}^2$, với dòng $\theta_t(x, y) = (x, y + tx)$. Hãy tính $\theta_t^* dx$ và $\theta_t^* dy$, rồi tính $\mathcal{L}_X dx$ và $\mathcal{L}_X dy$.
3. Cho $S = x \, \partial_x + y \, \partial_y$ trên $\mathbb{R}^2$. Hãy tìm $\theta_t^* (dx^2 + dy^2)$ và $\mathcal{L}_S (dx^2 + dy^2)$.
:::
