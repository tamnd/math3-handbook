---
title: Thời hạn hữu hạn
source: content/C24-control-theory/06-linear-quadratic-regulator/02-lqrg-finite.md
source_hash: "14dc2d14"
translator: agent
reviewed_by: ""
---

Bắt đầu với một biến trạng thái. Cho $x' = u$ trên $[0, T]$ với chi phí $\int_0^T (x^2 + u^2) \, dt$. Giả sử chi phí tốt nhất từ trạng thái $\xi$ tại thời điểm $t$ có dạng $p(t) \xi^2$. Dọc theo một điều khiển bất kỳ, $\tfrac{d}{dt} (p x^2) = p' x^2 + 2 p x u$, và
$$ \frac{d}{dt} \bigl( p x^2 \bigr) + x^2 + u^2 = (u + p x)^2 + (p' + 1 - p^2) x^2 . $$
Nếu $p' = p^2 - 1$ và $p(T) = 0$ thì số hạng cuối bằng $0$. Khi đó chi phí của mỗi điều khiển bằng $p(0) x(0)^2$ cộng với tích phân của $(u + px)^2$, và điều khiển tốt nhất là $u = -p x$. Phương trình có nghiệm $p(t) = \tanh(T - t)$. Chi phí tốt nhất từ $x^0$ là $(x^0)^2 \tanh T$, và nó tiến tới $(x^0)^2$ khi $T \to \infty$. Mục này thực hiện cùng các bước đó cho ma trận.

## Phương trình Riccati

Cho $T > 0$. Cho $A, Q \colon [0, T] \to \mathbb{R}^{n \times n}$, $B \colon [0, T] \to \mathbb{R}^{n \times m}$ và $R \colon [0, T] \to \mathbb{R}^{m \times m}$ là các hàm liên tục, với $Q(t)$ đối xứng và $R(t) \succ 0$ với mỗi $t$, và cho $S \in \mathbb{R}^{n \times n}$ là ma trận đối xứng. Trạng thái tuân theo
$$ x' = A(t) x + B(t) u , \qquad x(0) = x^0 , $$ {#eq:lqrg-system}
trên $[0, T]$. Các điều khiển là mọi $u \in L^2([0, T], \mathbb{R}^m)$. Lớp này lớn hơn lớp các điều khiển chấp nhận được của @def:fbck-admissible, vốn là các hàm bị chặn. Với mỗi $u$ như vậy, hàm $B u$ khả tích trên $[0, T]$, nên @prop:fbck-linear cho đúng một nghiệm liên tục tuyệt đối $x$. Chi phí của nó là
$$ J_T(x^0, u) = \int_0^T \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt + x(T)^{\mathsf T} S x(T) . $$ {#eq:lqrg-finite-cost}

::: definition def:lqrg-riccati (Phương trình Riccati ma trận) {lean="none: Mathlib chưa có các phương trình vi phân ma trận loại này"}
**Phương trình Riccati ma trận** của dữ liệu $A, B, Q, R, S$ trên $[0, T]$ là
$$ -P'(t) = A(t)^{\mathsf T} P(t) + P(t) A(t) - P(t) B(t) R(t)^{-1} B(t)^{\mathsf T} P(t) + Q(t) , \qquad P(T) = S . $$ {#eq:lqrg-riccati}
Một nghiệm trên một khoảng $I \subseteq [0, T]$ chứa $T$ là một hàm $P \colon I \to \mathbb{R}^{n \times n}$ thuộc lớp $C^1$ thỏa @eq:lqrg-riccati tại mỗi điểm của $I$.
:::

Phương trình này là phương trình bậc hai theo $P$, giống như phương trình Riccati vô hướng mà N4 xét. Một phương trình bậc hai có thể bùng nổ trong thời gian hữu hạn. Định lý tiếp theo nói rằng với $Q \succeq 0$ và $S \succeq 0$ thì điều đó không xảy ra.

::: theorem thm:lqrg-finite (Thời hạn hữu hạn) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho dữ liệu như trên, và giả sử thêm $Q(t) \succeq 0$ với mọi $t$ và $S \succeq 0$.

1. Phương trình @eq:lqrg-riccati có đúng một nghiệm $P$ trên $[0, T]$. Mỗi $P(t)$ đối xứng, và $P(t) \succeq 0$.
2. Với mỗi $x^0 \in \mathbb{R}^n$ và mỗi $u \in L^2([0, T], \mathbb{R}^m)$ ta có $J_T(x^0, u) \ge (x^0)^{\mathsf T} P(0) x^0$.
3. Đẳng thức xảy ra khi và chỉ khi $u(t) = -R(t)^{-1} B(t)^{\mathsf T} P(t) x(t)$ với hầu hết mọi $t$. Sai khác một tập có độ đo bằng $0$, có đúng một điều khiển có tính chất này: điều khiển cho bởi luật điều khiển phản hồi $u = -R^{-1} B^{\mathsf T} P x$. Vậy chi phí nhỏ nhất là $(x^0)^{\mathsf T} P(0) x^0$, và điều khiển tối ưu là duy nhất.
:::

::: proof
Bước 1: một nghiệm địa phương. Thác triển $A, B, Q, R$ thành các hàm liên tục trên $\mathbb{R}$, là hằng trên $(-\infty, 0]$ và trên $[T, \infty)$. Khi đó $R(t) \succ 0$ với mọi $t$, và $t \mapsto R(t)^{-1}$ liên tục. Vế phải $f(t, P) = -(A^{\mathsf T} P + P A - P B R^{-1} B^{\mathsf T} P + Q)$ liên tục trên $\mathbb{R} \times \mathbb{R}^{n \times n}$, và đạo hàm của nó theo $P$ liên tục theo $(t, P)$, nên theo @prop:exu-c1-lipschitz, $f$ Lipschitz địa phương theo $P$. Theo @thm:exu-maximal, có đúng một nghiệm cực đại với $P(T) = S$, trên một khoảng mở $(\omega_-, \omega_+)$ chứa $T$. Ma trận chuyển vị $P^{\mathsf T}$ là nghiệm của cùng phương trình đó với cùng giá trị tại $T$, vì $S$, $Q$ và $B R^{-1} B^{\mathsf T}$ đối xứng. Vậy $P^{\mathsf T} = P$.

Bước 2: bình phương. Cho $s \in [0, T]$ với $s > \omega_-$, cho $\xi \in \mathbb{R}^n$, cho $u \in L^2([s, T], \mathbb{R}^m)$, và cho $x$ là nghiệm của @eq:lqrg-system trên $[s, T]$ với $x(s) = \xi$. Hàm $x^{\mathsf T} P x$ liên tục tuyệt đối, vì $x$ liên tục tuyệt đối và $P$ thuộc lớp $C^1$ trên khoảng compact $[s, T]$. Với hầu hết mọi $t$
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) = x^{\mathsf T} P' x + 2 x^{\mathsf T} P (A x + B u) = -x^{\mathsf T} Q x + x^{\mathsf T} P B R^{-1} B^{\mathsf T} P x + 2 u^{\mathsf T} B^{\mathsf T} P x , $$
trong đó ta đã dùng @eq:lqrg-riccati. Với $R^{1/2}$ là căn bậc hai dương của $R$ (@thm:spec-square-root), $|R^{1/2} (u + R^{-1} B^{\mathsf T} P x)|^2 = u^{\mathsf T} R u + 2 u^{\mathsf T} B^{\mathsf T} P x + x^{\mathsf T} P B R^{-1} B^{\mathsf T} P x$. Vậy
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) + x^{\mathsf T} Q x + u^{\mathsf T} R u = \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 . $$ {#eq:lqrg-square}
Mọi số hạng đều khả tích, vì $x$ liên tục và $u$ bình phương khả tích. Ta lấy tích phân từ $s$ tới $T$ và dùng $P(T) = S$:
$$ \int_s^T \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt + x(T)^{\mathsf T} S x(T) = \xi^{\mathsf T} P(s) \xi + \int_s^T \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 \, dt . $$ {#eq:lqrg-cost-identity}

Bước 3: các cận. Luật điều khiển $u = -R^{-1} B^{\mathsf T} P x$ cho một phương trình tuyến tính với hệ số liên tục trên $[s, T]$, và nghiệm của nó cho một điều khiển liên tục. Với điều khiển này, tích phân cuối trong @eq:lqrg-cost-identity bằng $0$, nên $\xi^{\mathsf T} P(s) \xi$ bằng một chi phí, và chi phí đó lớn hơn hoặc bằng $0$ vì $Q \succeq 0$, $R \succ 0$ và $S \succeq 0$. Với $u = 0$, nghiệm là $x(t) = \Phi(t, s) \xi$ với ma trận nghiệm chính $\Phi$ của $x' = A(t) x$, và @eq:lqrg-cost-identity cho
$$ \xi^{\mathsf T} P(s) \xi \le \int_s^T \xi^{\mathsf T} \Phi(t, s)^{\mathsf T} Q(t) \Phi(t, s) \xi \, dt + \xi^{\mathsf T} \Phi(T, s)^{\mathsf T} S \, \Phi(T, s) \xi \le c \, |\xi|^2 , $$
trong đó $c$ không phụ thuộc vào $s$, vì $\Phi$, $Q$ và $S$ bị chặn trên $[0, T]^2$. Vậy $0 \preceq P(s) \preceq c I$ và $\|P(s)\| \le c$ với mọi $s \in [0, T]$ thỏa $s > \omega_-$.

Bước 4: không có bùng nổ. Giả sử $\omega_- \ge 0$. Tập $\mathcal{K} = [0, T] \times \{ P : \|P\| \le c \}$ là tập compact. Theo @thm:exu-blowup, $(t, P(t)) \notin \mathcal{K}$ với mọi $t > \omega_-$ gần $\omega_-$. Nhưng các $t$ như vậy nằm trong $[0, T]$, và $\|P(t)\| \le c$ theo bước 3. Đây là một mâu thuẫn, nên $\omega_- < 0$ và $P$ xác định trên $[0, T]$. Mỗi nghiệm trên $[0, T]$ là một thu hẹp của nghiệm cực đại, nên nó là duy nhất. Điều này chứng minh phần 1.

Bước 5: điều khiển tối ưu. Lấy $s = 0$ và $\xi = x^0$ trong @eq:lqrg-cost-identity. Tích phân cuối lớn hơn hoặc bằng $0$, điều này cho phần 2, và nó bằng $0$ khi và chỉ khi $u = -R^{-1} B^{\mathsf T} P x$ hầu khắp nơi, điều này cho khẳng định thứ nhất của phần 3. Cho $u$ là một điều khiển như vậy và $x$ là nghiệm của nó. Khi đó $x$ liên tục tuyệt đối và $x' = (A - B R^{-1} B^{\mathsf T} P) x$ hầu khắp nơi, với $x(0) = x^0$. Theo tính duy nhất trong @prop:fbck-linear, $x$ là nghiệm của phương trình tuyến tính này, nên $u$ bằng điều khiển của luật điều khiển phản hồi hầu khắp nơi.
:::

Chứng minh không bao giờ giải bài toán để tìm điều khiển. Nó chỉ ra rằng chi phí của mọi điều khiển bằng $(x^0)^{\mathsf T} P(0) x^0$ cộng với một bình phương, và bình phương đó chỉ bằng $0$ với một điều khiển duy nhất. Đây là lý do điều khiển tốt nhất là một luật điều khiển phản hồi, và lý do nó tuyến tính: chi phí còn lại là một dạng toàn phương.

::: example ex:lqrg-scalar-horizon (Một biến trạng thái, thời hạn hữu hạn)
Cho $x' = ax + bu$ với các hằng số $a$, $b \ne 0$, $q \ge 0$, $r > 0$ và $S = 0$. Khi đó @eq:lqrg-riccati có dạng $-p' = 2ap - (b^2 / r) p^2 + q$. Với $a = 0$ và $b = q = r = 1$, nó là $p' = p^2 - 1$, và $p(t) = \tanh(T - t)$, như ở phần mở đầu của mục này. Luật điều khiển tối ưu là $u = -\tanh(T - t) \, x$. Gần thời điểm cuối, độ lợi tiến về $0$: một cú đẩy vào giây phút cuối không còn thời gian để mang lại lợi ích.
:::

Với bộ tích phân kép, $\rho = 1$ và một thời hạn dài, @fig:lqrg-riccati cho thấy các phần tử của $P(t)$. Ở xa thời điểm cuối, chúng gần như không đổi. Các giá trị không đổi đó là các giá trị của @ex:lqrg-two-laws: $\sqrt2$, $1$ và $\sqrt2$. @sec:lqrg-infinite chứng minh giới hạn này.

::: figure fig:lqrg-riccati {fig=c24-lqrg-riccati width=0.8}
Các phần tử $p_{11}$, $p_{12}$ và $p_{22}$ của nghiệm $P(t)$ của @eq:lqrg-riccati cho bộ tích phân kép với $Q = \operatorname{diag}(1, 0)$, $R = 1$, $S = 0$ và $T = 10$. Đi ngược từ $t = 10$, các phần tử tăng từ $0$ và gần như không đổi ở $\sqrt2$, $1$ và $\sqrt2$ sau khoảng năm đơn vị thời gian.
:::

## Khi chi phí thưởng cho khoảng cách

Không có $Q \succeq 0$ thì định lý không còn đúng. Cho $x' = u$ với chi phí $\int_0^T (u^2 - x^2) \, dt$ và $S = 0$, nên $Q = -1$. Phương trình có dạng $p' = p^2 + 1$ với $p(T) = 0$, và nghiệm của nó là $p(t) = -\tan(T - t)$. Nghiệm này bùng nổ khi $T - t$ tiến tới $\pi/2$. Với $T > \pi/2$ thì không có chi phí nhỏ nhất. Đặt $\omega = \pi / (2T) < 1$ và $x(t) = c \sin (\omega t)$, hàm này xuất phát tại $x(0) = 0$. Vì $\omega T = \pi/2$,
$$ \int_0^T \bigl( x'^2 - x^2 \bigr) \, dt = c^2 \omega^2 \frac{T}{2} - c^2 \frac{T}{2} = c^2 \, \frac{T}{2} \, (\omega^2 - 1) , $$
và đại lượng này tiến tới $-\infty$ khi $c \to \infty$. Sự bùng nổ của $P$ là dấu hiệu cho thấy chi phí không có giá trị nhỏ nhất.

::: check chk:lqrg-finite
1. Kiểm tra rằng $p(t) = \tanh(T - t)$ là nghiệm của $p' = p^2 - 1$ với $p(T) = 0$.
2. Với dữ liệu hằng, vì sao $P(t)$ đối xứng ngay cả khi ta không giả thiết điều đó?
3. Trong ví dụ với $Q = -1$ và $T < \pi/2$, chi phí của mỗi điều khiển từ $x(0) = 0$ có lớn hơn hoặc bằng $0$ không?
:::
