---
title: "Tính lồi mạnh và tính L-trơn"
source: content/C4-optimization/02-convex-functions/04-cvxf-strong-smooth.md
source_hash: "69314523"
translator: agent
reviewed_by: ""
---

Tính lồi nói rằng một hàm cong lên trên, nhưng không nói cong bao nhiêu. Tốc độ của các phương pháp ở các Chương 6 đến 8 phụ thuộc vào hai số chặn độ cong của $f$ từ dưới và từ trên.

## Hai cận bậc hai

Trong mục này $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi.

::: definition def:cvxf-strongly-convex (Hàm lồi mạnh)
Cho $\mu > 0$. Hàm $f$ là **lồi mạnh** với môđun $\mu$ khi $f(x) - \frac{\mu}{2} \lVert x \rVert^2$ lồi.
:::

::: lean def:cvxf-strongly-convex
:::

::: definition def:cvxf-l-smooth (Hàm L-trơn)
Cho $L > 0$. Hàm $f$ là **L-trơn** khi gradient của nó là một [[lipschitz-map|ánh xạ Lipschitz]] với hằng số $L$: $\lVert \nabla f(x) - \nabla f(y) \rVert \le L \lVert x - y \rVert$ với mọi $x, y$.
:::

::: lean def:cvxf-l-smooth
:::

Một hàm lồi mạnh thì lồi ngặt. Bản thân hàm $\frac{\mu}{2} \lVert x \rVert^2$ lồi mạnh với môđun $\mu$, và nó $\mu$-trơn, vì gradient của nó là $\mu x$. Hàm $e^x$ trên $\mathbb{R}$ lồi ngặt nhưng không lồi mạnh, vì $e^x - \frac{\mu}{2} x^2$ có đạo hàm cấp hai $e^x - \mu < 0$ với $x < \log \mu$. Nó cũng không L-trơn, vì $e^x$ tăng nhanh hơn mọi hàm tuyến tính.

::: proposition prop:cvxf-strong-quadratic-bound (Cận dưới bậc hai)
Cho $f$ lồi mạnh với môđun $\mu$. Khi đó với mọi $x, y$
$$ f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle + \frac{\mu}{2} \lVert y - x \rVert^2 . $$ {#eq:cvxf-strong-lower}
:::

::: proof
Hàm $g(x) = f(x) - \frac{\mu}{2} \lVert x \rVert^2$ lồi, với $\nabla g(x) = \nabla f(x) - \mu x$. Theo @eq:cvxf-first-order cho $g$,
$$ f(y) - \frac{\mu}{2} \lVert y \rVert^2 \ge f(x) - \frac{\mu}{2} \lVert x \rVert^2 + \langle \nabla f(x) - \mu x, y - x \rangle . $$
Vì $\lVert y \rVert^2 - \lVert x \rVert^2 - 2 \langle x, y - x \rangle = \lVert y - x \rVert^2$, đây là @eq:cvxf-strong-lower.
:::

::: lean prop:cvxf-strong-quadratic-bound
:::

::: theorem thm:cvxf-descent-lemma (Bổ đề giảm)
Cho $f$ L-trơn. Khi đó với mọi $x, y$
$$ f(y) \le f(x) + \langle \nabla f(x), y - x \rangle + \frac{L}{2} \lVert y - x \rVert^2 . $$ {#eq:cvxf-descent}
:::

::: proof
Đặt $\varphi(t) = f(x + t(y - x))$, khi đó $\varphi'(t) = \langle \nabla f(x + t(y - x)), y - x \rangle$. Theo định lý cơ bản của giải tích,
$$ f(y) - f(x) - \langle \nabla f(x), y - x \rangle = \int_0^1 \langle \nabla f(x + t(y - x)) - \nabla f(x), y - x \rangle \, dt . $$
Theo bất đẳng thức Cauchy-Schwarz và điều kiện Lipschitz, hàm dưới dấu tích phân không vượt quá $L t \lVert y - x \rVert^2$, và $\int_0^1 L t \, dt = \frac{L}{2}$.
:::

::: lean thm:cvxf-descent-lemma
:::

**Bổ đề giảm** không cần tính lồi. @fig:cvxf-strong-smooth vẽ hai cận cùng nhau. Tại mỗi điểm $x$, đồ thị của một hàm $\mu$-lồi mạnh và L-trơn nằm giữa hai parabol tiếp xúc với nó tại $x$, với các độ cong $\mu$ và $L$.

::: figure fig:cvxf-strong-smooth {fig=c4-cvxf-strong-smooth width=0.8}
Hàm $f(x) = \log(1 + e^x) + \frac{1}{10} x^2$ lồi mạnh với $\mu = 0.2$ và L-trơn với $L = 0.45$. Tại $x = 1$, đồ thị của nó nằm giữa parabol dưới của @eq:cvxf-strong-lower và parabol trên của @eq:cvxf-descent. Cả hai chạm đồ thị tại $x = 1$, và cả hai có tiếp tuyến tại đó, vẽ nét mảnh, làm tiếp tuyến chung.
:::

Tên gọi đến từ cách Chương 6 dùng @eq:cvxf-descent. Lấy $y = x - \frac1L \nabla f(x)$, một bước của phương pháp hạ gradient. Khi đó
$$ f(y) \le f(x) - \frac1L \lVert \nabla f(x) \rVert^2 + \frac{1}{2L} \lVert \nabla f(x) \rVert^2 = f(x) - \frac{1}{2L} \lVert \nabla f(x) \rVert^2 . $$ {#eq:cvxf-sufficient-decrease}
Vậy mỗi bước làm giảm $f$ ít nhất $\frac{1}{2L} \lVert \nabla f(x) \rVert^2$. Cận dưới cho mệnh đề tương ứng về khoảng cách đến cực tiểu. Cực tiểu hóa vế phải của @eq:cvxf-strong-lower theo $y$: cực tiểu nằm tại $y = x - \frac{1}{\mu} \nabla f(x)$, với giá trị $f(x) - \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2$. Vậy một hàm lồi mạnh $f$ thỏa mãn
$$ f(x) - \inf f \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 \qquad \text{với mọi } x . $$ {#eq:cvxf-pl}
Một gradient nhỏ bảo đảm một giá trị gần cực tiểu. Cùng nhau, @eq:cvxf-sufficient-decrease và @eq:cvxf-pl cho tốc độ tuyến tính của phương pháp hạ gradient ở Chương 6: mỗi bước loại bỏ ít nhất phần $\mu / L$ của hiệu $f(x) - \inf f$.

Một hàm lồi mạnh có đúng một điểm cực tiểu. Theo @eq:cvxf-strong-lower, nó tăng ít nhất như $\frac{\mu}{2} \lVert y \rVert^2$ với $y$ lớn, nên nó bức và có cực tiểu theo @prop:ext-coercive-min, và cực tiểu là duy nhất theo @prop:cvxf-minimizers.

## Các cận bằng ma trận Hesse

Với bất đẳng thức ma trận, $A \preceq B$ nghĩa là $B - A$ nửa xác định dương.

::: proposition prop:cvxf-hessian-bounds (Tính lồi mạnh và tính trơn qua ma trận Hesse) {lean="none: Mathlib không có phép thử ma trận Hesse cho tính lồi với nhiều biến"}
Cho $f$ thuộc lớp $C^2$, và cho $0 < \mu \le L$.

1. Hàm $f$ lồi mạnh với môđun $\mu$ khi và chỉ khi $\mu I \preceq \nabla^2 f(x)$ với mọi $x$.
2. Nếu $f$ lồi thì nó L-trơn khi và chỉ khi $\nabla^2 f(x) \preceq L I$ với mọi $x$.
:::

::: proof
1. Ma trận Hesse của $f(x) - \frac{\mu}{2} \lVert x \rVert^2$ là $\nabla^2 f(x) - \mu I$. Áp dụng @prop:cvxf-hessian-test.
2. Cho $\nabla^2 f(x) \preceq LI$. Vì $f$ lồi nên cũng có $0 \preceq \nabla^2 f(x)$, do đó các trị riêng của $\nabla^2 f(x)$ nằm trong $[0, L]$ và chuẩn toán tử của nó không vượt quá $L$. Theo bất đẳng thức giá trị trung bình của N2 (@thm:mean-value-inequality) cho ánh xạ $\nabla f$, có đạo hàm là $\nabla^2 f$, ta có $\lVert \nabla f(x) - \nabla f(y) \rVert \le L \lVert x - y \rVert$. Ngược lại, nếu $\nabla f$ là L-Lipschitz thì $\lVert \nabla^2 f(x) v \rVert = \lim_{t \to 0} \lVert \nabla f(x + tv) - \nabla f(x) \rVert / t \le L \lVert v \rVert$, nên $v^{\mathsf T} \nabla^2 f(x) v \le L \lVert v \rVert^2$.
:::

Với dạng toàn phương $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ và $A$ đối xứng xác định dương, ma trận Hesse bằng $A$ tại mọi điểm. Theo định lý Rayleigh trong A1 (@thm:rayleigh), các hằng số tốt nhất là $\mu = \lambda_{\min}(A)$ và $L = \lambda_{\max}(A)$. Tỉ số $\kappa = L / \mu$ của chúng là [[condition-number|số điều kiện]] của $A$. Chương trình `Smoothness` trong `examples/C4/convfn/` tìm chúng bằng phương pháp lũy thừa và phép lặp nghịch đảo của `examples/C1/eigen`. @fig:cvxf-level-sets vẽ các tập mức của $\frac12 (x^2 + \kappa y^2)$, là các elip có tỉ số giữa các trục bằng $\sqrt{\kappa}$. Chương 6 chứng minh rằng phương pháp hạ gradient cần khoảng $\kappa$ bước để giảm sai số đi một hệ số cố định. Chương 7 cho thấy cách giảm con số này xuống khoảng $\sqrt{\kappa}$.

::: figure fig:cvxf-level-sets {fig=c4-cvxf-level-sets width=0.95}
Các tập mức $\frac12 (x^2 + \kappa y^2) = c$ với $\kappa = 1$, $10$ và $100$. Ở đây $\mu = 1$ và $L = \kappa$. Các đường tròn của $\kappa = 1$ trở thành các elip dài và hẹp với tỉ số giữa các trục là $\sqrt{10} \approx 3.2$ và $10$. Gradient tại một điểm của một elip hẹp hướng gần như ngang qua thung lũng, không dọc theo nó.
:::

Bình phương tối thiểu là ví dụ xuyên suốt của các chương sau. Với $f(x) = \frac12 \lVert Ax - b \rVert^2$, ma trận Hesse là $A^{\mathsf T} A$, có các trị riêng là bình phương các giá trị kỳ dị của $A$ (@thm:svd). Vậy $L = \sigma_{\max}(A)^2$, và $f$ lồi mạnh với $\mu = \sigma_{\min}(A)^2$ khi $A$ có hạng cột đầy đủ. Hàm phạt ridge cộng thêm $\frac{\lambda}{2} \lVert x \rVert^2$. Nó tăng cả hai hằng số thêm $\lambda$, nên hàm trở thành lồi mạnh với mọi $A$, với $\kappa = (\sigma_{\max}^2 + \lambda) / (\sigma_{\min}^2 + \lambda)$, trong đó $\sigma_{\min}$ là giá trị kỳ dị thứ $n$, bằng $0$ khi hạng nhỏ hơn $n$. Cuốn C3 về đại số tuyến tính số xử lý cùng bài toán này bằng các phân tích ma trận.

## Tính đồng bức

Với một hàm lồi và L-trơn, gradient có một tính chất mạnh hơn tính đơn điệu. Chương 6 dùng nó để chứng minh tốc độ của phương pháp hạ gradient mà không cần tính lồi mạnh.

::: proposition prop:cvxf-cocoercive (Tính đồng bức của gradient) {lean="none: chứng minh cần một chuỗi cận cho các hàm lồi trơn mà Mathlib không có"}
Cho $f$ lồi và L-trơn. Khi đó với mọi $x, y$
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac1L \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$ {#eq:cvxf-cocoercive}
:::

::: proof
@exr:cvxf-cocoercive-proof. Ý tưởng: hàm $g(z) = f(z) - \langle \nabla f(x), z \rangle$ lồi và L-trơn với cực tiểu tại $z = x$. Áp dụng @eq:cvxf-sufficient-decrease cho $g$ tại điểm $y$.
:::

::: check chk:cvxf-strong-smooth
Cho $f(x, y) = 2x^2 + 2xy + 2y^2$. Hãy tìm các hằng số tốt nhất $\mu$ và $L$, và số điều kiện. Bổ đề giảm nói gì với các điểm $p = (1, 0)$ và $q = (0, 0)$?
:::
