---
title: "Bài tập"
source: content/N24-integral-equations/09-wiener-hopf/exercises.md
source_hash: "6602c218"
translator: agent
reviewed_by: ""
---

::: exercise exr:whop-one-sided {level=1}
Cho $c \in \mathbb{C}$, và cho $k(x) = c \, e^{-x}$ với $x > 0$ và $k(x) = 0$ với $x < 0$.

1. Tìm ký hiệu khi $c = 1$. Ký hiệu này có không điểm trên đường thẳng thực không?
2. Với những $c$ nào thì ký hiệu không có không điểm thực? Tìm số vòng quấn với các $c$ này.
:::

::: exercise exr:whop-check-solution {level=1}
Cho $u(x) = 4 - 2e^{-x/2}$ và $x \ge 0$.

1. Tính $\int_0^x e^{-(x-y)} u(y) \, dy$ và $\int_x^\infty e^{x - y} u(y) \, dy$.
2. Suy ra rằng $u$ thỏa mãn @eq:whop-opening với $\lambda = \frac38$ tại mỗi $x \ge 0$.
:::

::: exercise exr:whop-winding {level=1}
Cho $t(\omega) = \frac{\omega - i}{\omega + i}$.

1. Viết $t(\omega) = a + ib$ với $a$ và $b$ thực. Theo dõi điểm $t(\omega)$ với $\omega = -\infty, -1, 0, 1, \infty$, và từ đó tìm số vòng quấn của $t$.
2. Tìm số vòng quấn của $\frac{\omega - 2i}{\omega + 3i}$, $\frac{(\omega - i)(\omega - 2i)}{(\omega + i)^2}$ và $\frac{(\omega + i)(\omega - 3i)}{(\omega - i)(\omega - 2i)}$.
:::

::: exercise exr:whop-read-factors {level=1}
Cho $\sigma(\omega) = \frac{\omega^2 + 4}{\omega^2 + 1}$.

1. Tìm $\sigma_+$ và $\sigma_-$ và các hàm $\gamma_+$ và $\gamma_-$ trong @eq:whop-gamma.
2. Nhân $k$ nào có ký hiệu này?
3. Tìm nghiệm của $W_\sigma u = 1$. So sánh $u(0)$ và $u(\infty)$ với @prop:whop-constant.
:::

::: exercise exr:whop-exponential-source {level=2}
Cho $\kappa = 0$, và cho $g(x) = e^{-ax}$ với $a > 0$.

1. Chỉ ra rằng $W_{1/\sigma_-} g = \frac{g}{\sigma_-(-ia)}$. Suy ra rằng nghiệm của $W_\sigma u = g$ có biến đổi
$$ \hat u(\omega) = \frac{1}{\sigma_-(-ia)} \cdot \frac{i}{(\omega + ia) \, \sigma_+(\omega)} . $$
2. Cho $k(x) = \frac38 e^{-|x|}$ và $a = 1$. Tìm $u$, và kiểm tra nghiệm này bằng @eq:whop-boundary-problem.
3. Cho $k(x) = \frac38 e^{-|x|}$ và $a = \frac12$. Tìm $u$.
:::

::: exercise exr:whop-product {level=2}
Cho $\sigma = \alpha + \hat f$ và $\tau = \beta + \hat g$ thuộc $\mathcal{W}$.

1. Cho $f = 0$ trên $(0, \infty)$. Viết $W_\sigma W_\tau u$ bằng một tích phân kép, và chứng minh $W_\sigma W_\tau = W_{\sigma\tau}$ mà không dùng các toán tử $E$, $R$ và $Q$ của @lem:whop-product.
2. Cho $S = W_t$ và $S' = W_{1/t}$. Tính $S S' u$ với $u \in L^p(0, \infty)$, và chỉ ra rằng $I - SS'$ là một phép chiếu lên không gian các bội của $e^{-x}$.
:::

::: exercise exr:whop-one-sided-kernel {level=2}
Cho $k = 0$ trên $(-\infty, 0)$, và giả sử $\sigma = 1 - \hat k$ không có không điểm trên $\mathbb{R}$.

1. Chỉ ra rằng $W_\sigma u = g$ là một phương trình Volterra. Suy ra rằng $\kappa \ge 0$.
2. Chỉ ra rằng $\kappa = 0$ khi và chỉ khi $\sigma$ không có không điểm trong nửa mặt phẳng trên. So sánh với @thm:volt-paley-wiener.
3. Cho $\kappa > 0$. Với $g \in L^p(0, \infty)$, phương trình Volterra có một nghiệm khả tích trên các khoảng bị chặn. Khi nào thì nghiệm này thuộc $L^p(0, \infty)$?
:::

::: exercise exr:whop-null-functions {level=2}
Cho $\sigma(\omega) = \frac{\omega + i}{\omega - i}$.

1. Viết ra $W_\sigma$. Tìm hạt nhân của toán tử này trong $L^p(0, \infty)$ bằng một phương trình vi phân.
2. Tìm mọi nghiệm của $W_\sigma u = e^{-2x}$.
3. Tìm hạt nhân ứng với ký hiệu $\frac{\omega + 2i}{\omega - i}$.
:::

::: exercise exr:whop-line-zero {level=2}
Cho $k(x) = \frac12 e^{-|x|}$, nên $\sigma(\omega) = \frac{\omega^2}{\omega^2 + 1}$ chỉ bằng 0 tại một điểm là $\omega = 0$. Ta xét phương trình $u - k * u = g$ trên cả đường thẳng.

1. Chỉ ra rằng $C_\sigma$ là đơn ánh trên $L^2(\mathbb{R})$ và không là đơn ánh trên $L^\infty(\mathbb{R})$.
2. Cho $g \in L^1 \cap L^2$. Chỉ ra rằng nếu có một nghiệm $u \in L^2(\mathbb{R})$, thì $\int g \, dx = 0$.
3. Cho $g$ liên tục, có giá compact và $\int g \, dx = 0$. Chỉ ra rằng $u(x) = g(x) - \frac12 \int_{-\infty}^\infty |x - y| \, g(y) \, dy$ là một nghiệm bị chặn. Khi nào thì nghiệm này thuộc $L^2(\mathbb{R})$?
:::

::: exercise exr:whop-oscillation {level=2}
Cho $\lambda = 1$ trong @eq:whop-opening.

1. Chỉ ra rằng $\sin x + \cos x$ là một nghiệm của phương trình không có số hạng 1.
2. Tìm mọi nghiệm bị chặn của @eq:whop-opening.
3. Chỉ ra rằng phương trình không có số hạng 1 không có nghiệm $u \ne 0$ nào trong $L^p(0, \infty)$ với $p < \infty$.
4. Với $\lambda > \frac12$, viết sóng @eq:whop-opening-wave dưới dạng $c \sin(\beta(x + x_0))$ với $0 < \beta x_0 < \frac\pi2$. Sóng này sẽ bằng 0 tại điểm $-x_0$ ở ngoài nửa đường thẳng. Tìm $x_0$ và giới hạn của $x_0$ khi $\lambda \to \frac12$.
:::

::: exercise exr:whop-milne-loss {level=2}
Cho $E_1(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s}$ và $0 < c < 1$. Cho $k(x) = \frac c2 E_1(|x|)$.

1. Suy ra $\sigma(\omega) = 1 - c \, \frac{\arctan \omega}{\omega}$ từ @eq:whop-two-transforms. Định lý nào cho phép đổi thứ tự?
2. Chỉ ra rằng $\kappa = 0$. Tìm $u(0)$ và $u(\infty)$ của nghiệm của $W_\sigma u = 1$, và các giá trị của chúng khi $c = 0.9$.
3. Chỉ ra rằng $\sigma$ có đúng một không điểm $\omega = -i\eta$ với $0 < \eta < 1$. Tính $\eta$ khi $c = 0.9$.
:::

::: exercise exr:whop-milne-edge {level=3}
Cho $k(x) = \frac12 E_1(|x|)$, và cho $J$ là nghiệm @eq:whop-milne-solution của phương trình Milne. Ta tìm lại $J(0)$, lần này không dùng các nhân tử.

1. Chỉ ra rằng $J'(x) = J(0) \, k(x) + \int_0^\infty k(x - y) \, J'(y) \, dy$ với hầu khắp $x > 0$.
2. Với $X > 0$, đặt
$$ D(X) = \int_0^X \int_X^\infty k(x - y) \, \big( J'(y) \, J(x) - J'(x) \, J(y) \big) \, dx \, dy . $$
Nhân phần 1 với $J(x)$ rồi lấy tích phân, để chỉ ra rằng $D(X) = J(0) \int_0^X k(x) \, J(x) \, dx$.
3. Khi $x$ lớn, ta có $J(x) \approx x + q$ và $J'(x) \approx 1$. Thay chúng vào $D(X)$, và tìm giới hạn của $D(X)$. Suy ra rằng $J(0)^2 = \int_0^\infty s^2 \, k(s) \, ds = \frac13$.
4. Giải thích chặt chẽ vì sao giới hạn trong phần 3 đúng. *Gợi ý: Xét trung bình của $D(X)$ trên $Y < X < Y + 1$.*
:::

::: exercise exr:whop-small-kernel {level=3}
Cho $\sigma = 1 - \hat k$ với $k \in L^1(\mathbb{R})$.

1. Cho $\lVert k \rVert_1 < 1$. Dùng đường cong của $\sigma$, chỉ ra rằng $\sigma$ không có không điểm và $\kappa = 0$.
2. Chứng minh cùng kết quả ấy mà không dùng đường cong, bằng chuỗi Neumann và @thm:whop-krein.
3. Cho $\lVert k \rVert_1 < 1$. Viết $\log \sigma_+$ theo các hàm $k$, $k * k$, $k * k * k$, ...
4. Chỉ ra rằng số 1 là tốt nhất: với mỗi $\varepsilon > 0$, có một nhân với $\lVert k \rVert_1 = 1 + \varepsilon$ và $\kappa = 1$.
5. Cho $k \ge 0$ và $\int k \, dx = 1$. Chỉ ra rằng $\omega = 0$ là không điểm duy nhất của $\sigma$ trên $\mathbb{R}$.
:::

::: exercise exr:whop-even-index {level=3}
Cho $k \in L^1(\mathbb{R})$ là hàm chẵn, và giả sử $\sigma$ không có không điểm trên $\mathbb{R}$.

1. Cho $k$ là hàm thực. Chỉ ra rằng $\sigma > 0$ trên $\mathbb{R}$ và $\kappa = 0$.
2. Cho $k$ có giá trị phức. Chỉ ra rằng $\kappa = 0$ vẫn đúng.
3. Nêu một nhân thực sao cho $\sigma$ không có không điểm và $\kappa \ne 0$.
4. Cho $k$ là hàm thực, nhưng không chẵn. Chỉ ra rằng đường cong $\sigma(\mathbb{R})$ đối xứng qua trục thực. Suy ra rằng $\kappa$ chẵn nếu $\sigma(0) > 0$ và lẻ nếu $\sigma(0) < 0$.
:::

::: exercise exr:whop-square-root {level=3}
Xét bài toán hỗn hợp cho phương trình Laplace: $\Delta u = 0$ khi $y > 0$, với $u(x, 0) = \frac{1}{1 + x}$ khi $x > 0$ và $\partial_y u(x, 0) = 0$ khi $x < 0$.

1. Đặt $x + iy = \zeta^2$ với $\zeta = \xi + i\eta$ và $U(\xi, \eta) = u(x, y)$. Hàm $U$ giải bài toán nào trong góc phần tư $\xi > 0$, $\eta > 0$?
2. Mở rộng $U$ sang nửa mặt phẳng $\eta > 0$, và tìm $U$ và $u$.
3. Tìm giá trị biên khi $x < 0$ và thông lượng $-\partial_y u(x, 0)$ khi $x > 0$. Thông lượng có dáng điệu như thế nào tại điểm 0, và thông lượng toàn phần bằng bao nhiêu?
4. Chỉ ra rằng $u$ là nghiệm bị chặn duy nhất liên tục khi $y \ge 0$ và có các đạo hàm cấp một liên tục đến tận mép khi $x < 0$. Nêu một nghiệm thứ hai không bị chặn.
:::

::: exercise exr:whop-milne-source {level=3}
Một chùm ánh sáng từ bên ngoài chiếu vuông góc vào mép của một ngôi sao. Lần hấp thụ đầu tiên xảy ra ở độ sâu $x$ với mật độ $e^{-x}$. Vậy ta tìm các nghiệm của
$$ u(x) = e^{-x} + \tfrac12 \int_0^\infty E_1(|x - y|) \, u(y) \, dy , \qquad x > 0 . $$

1. Cho $\tau_+$ và $\gamma$ như trong @lem:whop-milne-symbol, và $A = \frac{2}{\tau_+(i)}$. Chỉ ra rằng $u(x) = A \big( 1 + \int_0^x \gamma(t) \, dt \big)$ là một nghiệm bị chặn. *Gợi ý: Làm lại Bước 4 của chứng minh @thm:whop-milne, và dùng $\frac{\omega}{\omega^2 + 1} = \frac12 \big( \frac{1}{\omega + i} + \frac{1}{\omega - i} \big)$.*
2. Tìm mọi nghiệm với $|u(x)| \le c(1 + x)$.
3. Tìm $u(0)$ và $u(\infty)$ theo hàm $H$ trong @eq:whop-hopf-formula, và tính chúng bằng gói `examples/N24/wienerhopf`.
:::

::: exercise exr:whop-closed-range {level=4}
Cho $k \in L^1(\mathbb{R})$, và giả sử $\sigma = 1 - \hat k$ có một không điểm $\omega_0 \in \mathbb{R}$. Chỉ ra rằng ảnh của $W_\sigma$ trên $L^2(0, \infty)$ không đóng. Một cách làm gồm các bước sau.

1. Gọi $W_{\tilde\sigma}$ là toán tử có nhân $k(-x)$. Cho $u$ thuộc hạt nhân của $W_\sigma$, và $v$ thuộc hạt nhân của $W_{\tilde\sigma}$. Mở rộng cả hai bằng 0, và chỉ ra rằng $\sigma(\omega) \, \hat u(\omega) \, \hat v(-\omega) = 0$ với hầu khắp $\omega$. *Gợi ý: Bạn biết gì về $C_\sigma u$ và $C_{\tilde\sigma} v$ trên hai nửa đường thẳng?*
2. Chỉ ra rằng $u = 0$ hoặc $v = 0$. *Gợi ý: Chỉ ra rằng $\hat u(\omega) \, \overline{\hat v(-\omega)}$ có giá compact. Đây là biến đổi của $u * \bar v$.*
3. Giả sử $W_\sigma$ là đơn ánh. Dùng @lem:whop-almost-null để chỉ ra rằng ảnh của toán tử này không đóng.
4. Giả sử $W_{\tilde\sigma}$ là đơn ánh. Chỉ ra rằng ảnh của $W_\sigma$ trù mật, nhưng $W_\sigma$ không là toàn ánh.
:::

::: exercise exr:whop-gauss {level=2 compute=true}
Cho $k(x) = \frac{1}{2\sqrt{2\pi}} \, e^{-x^2/2}$, bằng một nửa mật độ của phân phối chuẩn.

1. Tìm $\sigma$, và chỉ ra rằng $\kappa = 0$.
2. Tính $\sigma_+$ tại $\omega = 0$, $i$ và 1 bằng @alg:whop-factors với $n = 64$, 256 và 1024 điểm. Kiểm tra $\sigma_+(0)$ và $|\sigma_+(1)|$ bằng các giá trị đúng.
3. Các bước của một bước đi ngẫu nhiên có phân phối chuẩn, và trước mỗi bước, bước đi dừng lại với xác suất $\frac12$. Nó xuất phát từ $x \ge 0$ và kết thúc khi xuống dưới 0. Tìm số trung bình $u(x)$ các điểm mà nó đến, với $x = 0$ và khi $x \to \infty$. Tính $u(1)$ bằng hàm `Cut` của gói với một khoảng dài.
:::

::: exercise exr:whop-lean {level=2 lean=true}
Chứng minh bằng Lean rằng $u(x) = 4 - 2e^{-x/2}$ là nghiệm của phương trình trong @sec:whop-opening. Với $x \ge 0$, hãy chỉ ra các đẳng thức sau:

1. đẳng thức $\int_0^x e^{-(x - y)} \, u(y) \, dy = 4 - 4e^{-x/2}$;
2. đẳng thức $\int_x^\infty e^{-(y - x)} \, u(y) \, dy = 4 - \frac43 e^{-x/2}$;
3. đẳng thức $1 + \frac38 \int_0^\infty e^{-|x - y|} \, u(y) \, dy = u(x)$.
:::

## Cùng trao đổi

1. Trên cả đường thẳng, ta chỉ hỏi $\sigma$ có không điểm hay không. Trên nửa đường thẳng, ta còn hỏi đường cong của $\sigma$ quay quanh 0 bao nhiêu lần. Câu hỏi thứ hai này từ đâu mà có? Hãy giải thích cho một người bạn bằng hạt trong @sec:whop-opening.
2. Một máy tính giải phương trình cắt trên $(0, T)$, không phải phương trình trên $(0, \infty)$. Nó luôn đưa ra một câu trả lời nào đó. Bạn sẽ kiểm tra điều gì trước khi tin câu trả lời này?
3. Trong bài toán hỗn hợp và trong bài toán Milne, ta đã phải chọn một lớp hàm thì câu trả lời mới là duy nhất. Sự lựa chọn này là một điểm yếu của phương pháp, hay nó nói lên điều gì đó về bài toán?
