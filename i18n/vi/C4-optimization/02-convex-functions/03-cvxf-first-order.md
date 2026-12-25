---
title: "Hàm lồi khả vi"
source: content/C4-optimization/02-convex-functions/03-cvxf-first-order.md
source_hash: "71ccbdc9"
translator: agent
reviewed_by: ""
---

Phần lớn các hàm của các chương sau là khả vi, và với chúng tính lồi có các phép thử bằng gradient và bằng ma trận Hesse. N2 đã chứng minh các phép thử chính. Mục này tập hợp chúng, thêm gradient đơn điệu, và rút ra hệ quả quan trọng nhất cho tối ưu: với một hàm lồi, một điều kiện địa phương cho một cực tiểu toàn cục.

## Mặt phẳng tiếp xúc nằm dưới đồ thị

Trong mục này $C \subseteq \mathbb{R}^n$ là tập mở và lồi, và $f \colon C \to \mathbb{R}$ khả vi.

::: theorem thm:cvxf-first-order (Điều kiện cấp một)
1. Hàm $f$ lồi khi và chỉ khi
$$ f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle \qquad \text{với mọi } x, y \in C . $$ {#eq:cvxf-first-order}
2. Hàm $f$ lồi ngặt khi và chỉ khi bất đẳng thức @eq:cvxf-first-order là ngặt với mọi $x \ne y$.
:::

::: proof
Phần 1 là @prop:ext-convex-tangent của N2. Phần 2 là @exr:cvxf-first-order-proof.
:::

::: lean thm:cvxf-first-order
:::

Vế phải của @eq:cvxf-first-order là hàm afin có đồ thị là mặt phẳng tiếp xúc tại $x$. Vậy một hàm lồi khả vi nằm phía trên mỗi mặt phẳng tiếp xúc của nó, và vì dấu bằng xảy ra tại $x = y$, nó là cận trên đúng của các hàm afin đó:
$$ f(y) = \sup_{x \in C} \big( f(x) + \langle \nabla f(x), y - x \rangle \big) . $$
Bất đẳng thức @eq:cvxf-first-order biến thông tin địa phương tại $x$, tức giá trị và gradient, thành một cận dưới của $f$ trên toàn bộ $C$. Đây là lý do các bài toán lồi có thể giải một cách chắc chắn, và các phương pháp của các Chương 6 đến 8 dùng cận này ở mỗi bước.

## Gradient đơn điệu

Cộng @eq:cvxf-first-order với cùng bất đẳng thức đó khi đổi chỗ $x$ và $y$. Các giá trị của $f$ triệt tiêu, và phần còn lại là một tính chất chỉ của ánh xạ $\nabla f$.

::: proposition prop:cvxf-monotone-gradient (Tính lồi và gradient đơn điệu)
Hàm $f$ lồi khi và chỉ khi
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge 0 \qquad \text{với mọi } x, y \in C . $$ {#eq:cvxf-monotone}
:::

::: proof
Nếu $f$ lồi, cộng $f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle$ với $f(x) \ge f(y) + \langle \nabla f(y), x - y \rangle$ để được @eq:cvxf-monotone. Chiều ngược lại là @exr:cvxf-monotone-convex: hạn chế $f$ lên đoạn thẳng từ $x$ đến $y$, và chứng minh rằng đạo hàm của $\varphi(t) = f(x + t(y - x))$ không giảm.
:::

::: lean prop:cvxf-monotone-gradient
:::

Một ánh xạ $F \colon C \to \mathbb{R}^n$ với $\langle F(x) - F(y), x - y \rangle \ge 0$ được gọi là đơn điệu. Với $n = 1$, điều kiện nói rằng $(f'(x) - f'(y))(x - y) \ge 0$, nên $f'$ không giảm, và đó là phép thử của N1. Trong $\mathbb{R}^n$, nó nói rằng gradient không bao giờ quay ngược lại: độ thay đổi của gradient giữa hai điểm tạo với bước đi giữa chúng một góc không quá $90°$. Với $f(x) = \frac12 x^{\mathsf T} A x$ và $A$ đối xứng, $\nabla f(x) = Ax$, và @eq:cvxf-monotone là $(x - y)^{\mathsf T} A (x - y) \ge 0$. Vậy dạng toàn phương lồi khi và chỉ khi $A$ nửa xác định dương.

## Phép thử cấp hai

::: proposition prop:cvxf-hessian-test (Phép thử bằng ma trận Hesse) {lean="none: Mathlib chỉ có phép thử đạo hàm cấp hai cho tính lồi với các hàm một biến thực"}
Cho $f$ thuộc lớp $C^2$ trên $C$.

1. Hàm $f$ lồi khi và chỉ khi $\nabla^2 f(x)$ nửa xác định dương với mỗi $x \in C$.
2. Nếu $\nabla^2 f(x)$ xác định dương với mỗi $x \in C$ thì $f$ lồi ngặt.
:::

::: proof
Đây là @prop:ext-convex-hessian của N2, nơi $\nabla^2 f(x)$ được viết là $H_f(x)$.
:::

Chiều ngược lại của phần 2 sai: $f(x) = x^4$ lồi ngặt trên $\mathbb{R}$, nhưng $f''(0) = 0$. Với entropy âm, ma trận Hesse là $\operatorname{diag}(1/x_1, \dots, 1/x_n)$; với log-sum-exp, nó là ma trận của @prop:cvxf-log-sum-exp. Với hàm mất mát logistic $\ell(w) = \log(1 + e^{-b \langle a, w \rangle})$ của một mẫu $(a, b)$ với $b = \pm 1$, viết $\sigma(u) = 1 / (1 + e^{-u})$ và $u = b \langle a, w \rangle$. Quy tắc dây chuyền cho
$$ \nabla \ell(w) = -\sigma(-u) \, b a , \qquad \nabla^2 \ell(w) = \sigma(u) \sigma(-u) \, a a^{\mathsf T} , $$
và $a a^{\mathsf T}$ nửa xác định dương, nên $\ell$ lồi. Vì $\sigma(u) \sigma(-u) \le \frac14$, ma trận Hesse không vượt quá $\frac14 \lVert a \rVert^2$ theo mỗi hướng. @exr:cvxf-logistic dùng cận này.

## Cực tiểu của hàm lồi

::: proposition prop:cvxf-minimizers (Cực tiểu địa phương của hàm lồi là toàn cục)
Cho $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ lồi.

1. Mỗi cực tiểu địa phương $x^\star$ của $f$ với $f(x^\star) < \infty$ là một cực tiểu toàn cục.
2. Tập các điểm cực tiểu toàn cục là lồi.
3. Nếu $f$ lồi ngặt trên $\operatorname{dom} f$ thì nó có nhiều nhất một điểm cực tiểu.
4. Nếu $f$ khả vi trên một tập lồi mở $C$ thì $x^\star \in C$ cực tiểu hóa $f$ trên $C$ khi và chỉ khi $\nabla f(x^\star) = 0$.
:::

::: proof
1. Cho $x^\star$ là một cực tiểu địa phương, với $f(x^\star) \le f(z)$ khi $\lVert z - x^\star \rVert < r$, và cho $y$ là một điểm bất kỳ. Với $t > 0$ nhỏ, điểm $z = (1 - t) x^\star + t y$ cách $x^\star$ không quá $r$, nên $f(x^\star) \le f(z) \le (1 - t) f(x^\star) + t f(y)$. Trừ đi $(1 - t) f(x^\star)$ rồi chia cho $t$: $f(x^\star) \le f(y)$.
2. Các điểm cực tiểu tạo thành tập mức dưới tại mức $\min f$, tập này lồi theo @sec:cvxf-definition.
3. Nếu $x \ne y$ cùng cực tiểu hóa $f$ với giá trị $m$ thì $f(\frac12 (x + y)) < \frac12 m + \frac12 m = m$, điều này không thể xảy ra.
4. Nếu $\nabla f(x^\star) = 0$ thì @eq:cvxf-first-order cho $f(y) \ge f(x^\star)$ với mọi $y \in C$. Đây là @thm:convex-critical-global của N2. Ngược lại, một cực tiểu tại một điểm trong có gradient bằng không theo @thm:fermat-rn.
:::

::: lean prop:cvxf-minimizers
:::

Với một hàm lồi, $\nabla f(x) = 0$ là một bằng chứng của tính tối ưu toàn cục mà ta có thể kiểm tra tại một điểm duy nhất. Với hàm giếng đôi $(x^2 - 1)^2$, vốn không lồi, gradient bằng không tại $x = 0$ cho một cực đại địa phương. Chương 3 mở rộng phần 4 cho bài toán có ràng buộc, và @sec:cvxf-subgradients mở rộng nó cho các hàm không có gradient.

Chương trình `CheckConvex` trong `examples/C4/convfn/` kiểm tra bất đẳng thức của tính lồi, và cả @eq:cvxf-monotone khi có gradient, tại các điểm ngẫu nhiên. Với hàm giếng đôi, nó tìm thấy một vi phạm cỡ $0.93$; vi phạm lớn nhất có thể là $1$.

::: check chk:cvxf-first-order
Cho $f(x, y) = x^2 + xy + y^2 - 3x$. Hãy tìm ma trận Hesse của nó và chứng minh rằng $f$ lồi ngặt. Sau đó tìm điểm cực tiểu và giá trị cực tiểu của nó.
:::
