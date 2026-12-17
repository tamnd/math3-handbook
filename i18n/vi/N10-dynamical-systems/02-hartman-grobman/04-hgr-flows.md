---
title: Dòng gần một điểm cân bằng hyperbolic
source: content/N10-dynamical-systems/02-hartman-grobman/04-hgr-flows.md
source_hash: "81cfd333"
translator: agent
reviewed_by: ""
---

Định lý Hartman-Grobman cho dòng đã được phát biểu không chứng minh thành @thm:lzn-hartman-grobman. Định lý cho ánh xạ chứng minh nó, qua ánh xạ thời gian một. Ý tưởng là một phép liên hợp cho ánh xạ thời gian một là duy nhất, và một dòng mang một phép liên hợp tới một phép liên hợp khác, nên dòng phải giữ nguyên nó.

::: theorem thm:hgr-flows (Định lý Hartman-Grobman cho dòng)
Cho $\mathbf{p}$ là một điểm cân bằng hyperbolic của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ với $\mathbf{f}$ thuộc lớp $C^1$, cho $B = D\mathbf{f}(\mathbf{p})$, và cho $\varphi_t$ là dòng. Có các lân cận mở $U$ của $\mathbf{p}$ và $V$ của $\mathbf{0}$ và một phép đồng phôi $h \colon U \to V$ với $h(\mathbf{p}) = \mathbf{0}$ và $h(\varphi_t(\mathbf{x})) = e^{tB} h(\mathbf{x})$ mỗi khi $\varphi_s(\mathbf{x}) \in U$ với mọi $s$ giữa $0$ và $t$.
:::

::: proof
Dời $\mathbf{p}$ về $\mathbf{0}$ và viết $\mathbf{f}(\mathbf{x}) = B\mathbf{x} + F(\mathbf{x})$. Cho $\tilde F$ là phép cắt của @prop:hgr-cutoff với một hằng số Lipschitz $\delta$ mà ta cố định ở dưới, và bây giờ cho $\varphi_t$ là dòng của $\mathbf{x}' = B\mathbf{x} + \tilde F(\mathbf{x})$. Nó xác định với mọi $t$, vì vế phải tăng trưởng tuyến tính.

*Ánh xạ thời gian một là một nhiễu nhỏ của $e^B$.* Phương pháp biến thiên hằng số viết nghiệm thành
$$ \varphi_t(\mathbf{x}) = e^{tB} \mathbf{x} + \int_0^t e^{(t - \sigma) B} \tilde F(\varphi_\sigma(\mathbf{x})) \, d\sigma . $$ {#eq:hgr-voc}
Vậy $\varphi_1 = e^B + R$, trong đó $R$ là tích phân tại $t = 1$. Cho $\beta = \lVert B \rVert$. Chặn của $\tilde F$ cho $\lVert R \rVert_\infty \le e^{\beta} \lVert \tilde F \rVert_\infty$. Bất đẳng thức Grönwall (@thm:dep-gronwall) chỉ ra rằng $\varphi_\sigma$ có hằng số Lipschitz $e^{\sigma(\beta + \delta)}$, nên $R$ có hằng số Lipschitz $\delta e^{2\beta + \delta}$. Hằng số này nhỏ tùy ý khi $\delta$ nhỏ.

*$e^B$ là hyperbolic.* Theo @prop:hgr-time-one, các trị riêng $e^{\mu}$ của nó có $|e^\mu| = e^{\operatorname{Re} \mu} \ne 1$.

*Phép liên hợp.* Chọn $\delta$ đủ nhỏ để @lem:hgr-unique áp dụng được cho $e^B$ và cặp $(R, 0)$. Bổ đề cho đúng một $h = I + u$ với $u$ bị chặn và liên tục và $h \circ \varphi_1 = e^B \circ h$. Chứng minh của @thm:hgr-hartman-grobman chỉ ra rằng $h$ là một phép đồng phôi với $h(\mathbf{0}) = \mathbf{0}$.

*Dòng giữ nguyên phép liên hợp.* Với một số thực $s$ cố định, cho $h_s = e^{-sB} \circ h \circ \varphi_s$. Các ánh xạ của một dòng giao hoán với nhau, và $e^{-sB}$ giao hoán với $e^B$, nên
$$ h_s \circ \varphi_1 = e^{-sB} \circ h \circ \varphi_1 \circ \varphi_s = e^{-sB} e^{B} \circ h \circ \varphi_s = e^B \circ h_s . $$
Và $h_s - I$ bị chặn và liên tục, vì theo @eq:hgr-voc
$$ h_s(\mathbf{x}) - \mathbf{x} = e^{-sB} \big( \varphi_s(\mathbf{x}) - e^{sB} \mathbf{x} \big) + e^{-sB} u(\varphi_s(\mathbf{x})) $$
là tổng của hai số hạng liên tục bị chặn. Theo tính duy nhất, $h_s = h$, tức là $h \circ \varphi_s = e^{sB} \circ h$ với mọi $s$.

*Trở lại $\mathbf{f}$.* Cho $U$ là quả cầu trên đó $\tilde F = F$, và $V = h(U)$. Một nghiệm của hệ ban đầu ở lại trong $U$ giữa các thời điểm $0$ và $t$ là một nghiệm của hệ đã cắt, nên đẳng thức đúng cho nó.
:::

Mỗi bước của chứng minh dùng một kết quả trước đó. Phương pháp biến thiên hằng số và bất đẳng thức Grönwall chặn ánh xạ thời gian một, @lem:hgr-unique cho phép liên hợp, và tính duy nhất biến một phép liên hợp của một ánh xạ thành một phép liên hợp của cả dòng. Một con đường khác là lấy trung bình: $\int_0^1 e^{-sB} \circ k \circ \varphi_s \, ds$ là một phép liên hợp của dòng với mọi phép liên hợp $k$ của ánh xạ thời gian một. Tính duy nhất làm cho điều này không cần thiết.

## Một ví dụ chi tiết

Với hệ $x' = -x$, $y' = y + x^2$ của @fig:hgr-time-one, phép liên hợp có thể viết ra được. Nghiệm với $\varphi_0 = (x_0, y_0)$ là
$$ x(t) = x_0 e^{-t}, \qquad y(t) = \Big( y_0 + \frac{x_0^2}{3} \Big) e^{t} - \frac{x_0^2}{3} e^{-2t} . $$
Đại lượng $y + x^2/3$ tính dọc theo nghiệm bằng $(y_0 + x_0^2/3) e^t$. Vậy ánh xạ $h(x, y) = (x, y + x^2/3)$ thỏa $h(\varphi_t(x, y)) = e^{tB} h(x, y)$ với $B = \operatorname{diag}(-1, 1)$, trên toàn mặt phẳng. Nó là một vi phôi, trơn hơn điều định lý hứa hẹn. Nó gửi đường cong $y = -x^2/3$, trên đó các nghiệm dần tới gốc tọa độ, tới trục $x$, chính là không gian con ổn định của $B$.

Ánh xạ thời gian một của hệ này là $\varphi_1(x, y) = (x/e, \, e y + \frac{e - e^{-2}}{3} x^2)$. Cùng $h$ đó liên hợp nó với $\operatorname{diag}(1/e, e)$, như chứng minh nói rằng phải thế.

::: check chk:hgr-flows
1. Vì sao $h_s(\mathbf{0}) = \mathbf{0}$ phù hợp với $h(\mathbf{0}) = \mathbf{0}$?
2. Tìm một phép liên hợp $h(x, y) = (x, y + c x^2)$ giữa dòng của $x' = -x$, $y' = 2y + x^2$ và phần tuyến tính của nó.
3. Chứng minh của @thm:hgr-flows có dùng việc $\varphi_1$ là một ánh xạ thời gian một ở chỗ nào khác ngoài bước giao hoán không?
:::
