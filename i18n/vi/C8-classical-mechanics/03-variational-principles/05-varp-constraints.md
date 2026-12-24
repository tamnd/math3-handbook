---
title: "Ràng buộc và nhân tử"
source: content/C8-classical-mechanics/03-variational-principles/05-varp-constraints.md
source_hash: "4b36fe2d"
translator: agent
reviewed_by: ""
---

Một sợi dây thừng có độ dài cho trước nằm phía trên một bức tường. Hình dạng nào bao quanh diện tích lớn nhất cùng với bức tường? Ở đây một phiếm hàm phải lớn nhất trong khi một phiếm hàm khác giữ nguyên giá trị. Với các hàm trên $\mathbb{R}^n$, phương pháp là một nhân tử Lagrange (N2, @thm:lagrange-one-constraint). Nó cũng dùng được cho các phiếm hàm [@gelfandfomin1963, Chapter 2].

## Quy tắc nhân tử

Cho $S$ và $G$ là các phiếm hàm của hai Lagrangian $C^2$ $L$ và $K$ trên cùng một tập $W$. Với một đường cong $C^2$ chấp nhận được $q$, xét các biến phân $q_s$ với hai đầu cố định và có $G(q_s) = G(q)$ với mọi $s$. Ta gọi $q$ là dừng đối với $S$ dưới ràng buộc nếu $S(q_s)$ có đạo hàm $0$ tại $s = 0$ với mỗi biến phân này.

::: proposition prop:varp-isoperimetric (Quy tắc nhân tử)
Cho $q$ là một đường cong $C^2$ chấp nhận được, không dừng đối với $G$. Khi đó $q$ là dừng đối với $S$ dưới ràng buộc khi và chỉ khi có một số $\lambda$ sao cho $q$ là nghiệm của phương trình Euler-Lagrange của $L - \lambda K$. Số $\lambda$ là duy nhất.
:::

::: proof
Nếu $q$ là nghiệm của phương trình, thì $\delta S(q)[h] = \lambda \, \delta G(q)[h]$ với mọi $h$ triệt tiêu tại hai đầu. Với một biến phân có $G(q_s)$ không đổi, $\delta G(q)[h] = 0$. Vậy $\delta S(q)[h] = 0$.

Ngược lại, $q$ không dừng đối với $G$. Vậy có một trường $C^1$ $h_1$ triệt tiêu tại hai đầu với $\delta G(q)[h_1] = 1$. Cho $h$ là một trường $C^1$ khác triệt tiêu tại hai đầu, và đặt
$$ \Phi(s, u) = G(q + sh + uh_1) - G(q) $$ {#eq:varp-two-parameters}
gần $(0, 0)$. Theo @lem:li-differentiate-under, $\Phi$ là $C^1$. Nó có $\Phi(0, 0) = 0$ và $\partial_u\Phi(0, 0) = \delta G(q)[h_1] = 1$. Theo @thm:implicit-function-two-variables có một hàm $C^1$ $u(s)$ với $u(0) = 0$, $\Phi(s, u(s)) = 0$ và $u'(0) = -\delta G(q)[h]$. Họ $q_s = q + sh + u(s)h_1$ là một biến phân với hai đầu cố định và có $G(q_s) = G(q)$. Trường của nó là $h - \delta G(q)[h]\,h_1$. Theo giả thiết
$$ 0 = \delta S(q)[h] - \delta G(q)[h] \, \delta S(q)[h_1] . $$
Với $\lambda = \delta S(q)[h_1]$ điều này nói rằng $q$ là dừng đối với $S - \lambda G$, phiếm hàm của $L - \lambda K$. Giờ dùng @thm:varp-euler-lagrange. Nếu $\lambda'$ cũng thỏa mãn, thì $(\lambda' - \lambda) \, \delta G(q)[h_1] = 0$, nên $\lambda' = \lambda$.
:::

::: lean prop:varp-isoperimetric
:::

::: pitfall pit:varp-abnormal (Một ràng buộc mà chính nó là dừng)
Cho $G$ là độ dài, và cho giá trị của nó là khoảng cách giữa hai đầu. Chỉ đoạn thẳng thỏa mãn ràng buộc, sai khác tham số của nó. Vậy đoạn thẳng là dừng dưới ràng buộc với mọi $S$ không phụ thuộc vào tham số. Nhưng nó không nhất thiết là nghiệm của một phương trình cho $L - \lambda K$. Đoạn thẳng là dừng đối với $G$, và mệnh đề không áp dụng được.
:::

## Diện tích lớn nhất phía trên một đường thẳng

Một đường cong đi từ $(0, 0)$ đến một điểm của trục $x$, và nó có độ dài $\ell$. Diện tích giữa đường cong và trục là $\int y \, dx$, tính có dấu. Đường cong nên kết thúc ở đâu, và nó nên có hình dạng nào?

::: proposition prop:varp-semicircle (Nửa đường tròn) {lean="none: chứng minh cần độ dài cung của một đường cong chính quy làm tham số mới, mà Mathlib không có"}
Cho $(x, y) \colon [0, \pi] \to \mathbb{R}^2$ là một đường cong $C^1$ chính quy có độ dài $\ell$ với $y(0) = y(\pi) = 0$. Khi đó
$$ \int_0^\pi y\,x' \, dt \le \frac{\ell^2}{2\pi} . $$ {#eq:varp-semicircle}
Đẳng thức xảy ra khi và chỉ khi đường cong là một nửa đường tròn có hai đầu trên trục, chạy theo chiều kim đồng hồ.
:::

::: proof
Cả hai vế đều không phụ thuộc vào tham số. Theo @thm:arc-length-parametrization ta có thể lấy tốc độ không đổi $c = \ell/\pi$. Khi đó $x'^2 = c^2 - y'^2$, và $2yx' \le y^2 + x'^2$. Vậy
$$ 2\int_0^\pi y\,x' \, dt \le \int_0^\pi (y^2 - y'^2) \, dt + \pi c^2 \le \pi c^2 = \frac{\ell^2}{\pi} , $$ {#eq:varp-semicircle-steps}
trong đó bước thứ hai là phần 2 của @prop:varp-short-minimum với $h = y$. Đẳng thức cần $y = R\sin t$ và $x' = y$. Khi đó $x = x(0) + R - R\cos t$, và $\lvert R \rvert = c$. Nếu $R > 0$, đây là nửa đường tròn phía trên trục đi từ trái sang phải. Nếu $R < 0$, nó là nửa đường tròn phía dưới trục đi từ phải sang trái. Cả hai chạy theo chiều kim đồng hồ. Với cả hai, @eq:varp-semicircle-steps có các dấu bằng.
:::

::: example ex:varp-semicircle-multiplier (Nhân tử của nửa đường tròn)
Cho hai đầu $(0, 0)$ và $(d, 0)$ cố định, với $0 < d < \ell$. Với $L = y\,v_x$ và $K = \lvert v \rvert$, Lagrangian $L - \lambda K$ cho các phương trình
$$ \frac{d}{dt}\Big( y - \lambda\frac{x'}{\lvert v \rvert} \Big) = 0 , \qquad -\lambda\frac{d}{dt}\frac{y'}{\lvert v \rvert} = x' . $$ {#eq:varp-dido}
Vậy $y - \lambda x'/\lvert v \rvert = y_0$ và $x + \lambda y'/\lvert v \rvert = x_0$ không đổi, và $(x - x_0)^2 + (y - y_0)^2 = \lambda^2$. Mọi đường cong dừng là một cung của một đường tròn, và $\lvert\lambda\rvert$ là bán kính của nó. Nếu đầu cuối cũng có thể di chuyển dọc theo trục, $d = 2\ell/\pi$ cho nửa đường tròn, là cung tốt nhất theo @prop:varp-semicircle.
:::

Với $\ell = \pi$ nửa đường tròn có diện tích $\pi/2 = 1.570796$. Một hình chữ nhật có chiều cao $\pi/4$ và đáy $\pi/2$ có cùng độ dài dây thừng và có diện tích $\pi^2/8 = 1.233701$. @exr:varp-isoperimetric-circle chuyển từ bức tường sang đường cong kín, nơi đường tròn thắng.

::: check chk:varp-constraints
1. Tìm các đường cong dừng của $\int_0^1 y'^2 \, dx$ với $y(0) = y(1) = 0$ và $\int_0^1 y \, dx = 1$.
2. Trong @ex:varp-semicircle-multiplier cho $\lambda$ là nhân tử của diện tích lớn nhất $A(\ell)$, với hai đầu tự do trên trục. So sánh $\lambda$ với $A'(\ell)$.
3. Vì sao @prop:varp-isoperimetric cần $\delta G(q) \ne 0$? Hãy chỉ ra bước của chứng minh.
:::
