---
title: "Một bậc tự do"
source: content/C8-classical-mechanics/01-newton-two-body/03-nwtn-one-degree.md
source_hash: "be147ab2"
translator: agent
reviewed_by: ""
---

Một điểm trên một đường thẳng với một lực chỉ phụ thuộc vào vị trí của nó là hệ bảo toàn đơn giản nhất. N4, Chương 11, đã vẽ chân dung pha của nó. Ở đây ta thêm khối lượng và tính chu kỳ của con lắc [@arnold1989, §4]. Một trường xuyên tâm rút gọn về bài toán này trong @sec:nwtn-central.

## Chu kỳ

Cho $U$ thuộc lớp $C^2$ trên một khoảng mở, và cho một điểm khối lượng $m > 0$ chuyển động theo
$$ m x'' = -U'(x) . $$ {#eq:nwtn-one-degree}
Đây là [[conservative-system|hệ bảo toàn]] của @def:phpl-conservative với thế năng $V = U/m$. Vậy năng lượng $E = \frac12 m x'^2 + U(x)$ không đổi, và chuyển động ở lại nơi $U(x) \le E$.

::: proposition prop:nwtn-period (Chu kỳ của một quỹ đạo đóng)
Cho $a < b$ với $U(a) = U(b) = E$, $U(x) < E$ khi $a < x < b$ và $U'(a) < 0 < U'(b)$. Khi đó chuyển động của @eq:nwtn-one-degree với năng lượng $E$ giữa $a$ và $b$ là tuần hoàn, với chu kỳ
$$ T = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$ {#eq:nwtn-period}
:::

::: proof
Với $V = U/m$ và $e = E/m$, các giả thiết của @prop:phpl-period đúng. Vậy chuyển động tuần hoàn với chu kỳ
$$ T = 2 \int_a^b \frac{dx}{\sqrt{2(e - V(x))}} = 2 \int_a^b \frac{\sqrt{m} \, dx}{\sqrt{2(E - U(x))}} = \sqrt{2m} \int_a^b \frac{dx}{\sqrt{E - U(x)}} . $$
:::

::: lean prop:nwtn-period
:::

## Con lắc

Một con lắc dài $\ell$ trong trọng trường $g$ có góc $q$ tính từ vị trí thấp nhất và $q'' = -(g/\ell) \sin q$. Một phép đổi đơn vị thời gian làm cho $g/\ell = 1$:
$$ q'' = -\sin q , \qquad H(q, p) = \frac12 p^2 - \cos q , \qquad p = q' . $$ {#eq:nwtn-pendulum}
@fig:nwtn-pendulum-phase cho thấy các đường mức của $H$. Mức $H = -\cos A$ với $0 < A < \pi$ là dao động với biên độ $A$. Mức $H = 1$ là đường phân lưu qua các vị trí thẳng đứng lên trên $\pm\pi$. Trên mức đó, con lắc quay qua đỉnh hết vòng này đến vòng khác.

::: figure fig:nwtn-pendulum-phase {fig=c8-nwtn-pendulum-phase width=1.0}
Chân dung pha của con lắc. Các dao động với biên độ $0.8$, $1.6$ và $2.4$ đi vòng quanh gốc tọa độ. Đường phân lưu $H = 1$ (màu nhấn) nối các điểm yên ngựa tại $\pm\pi$, và các chuyển động quay với $H = 1.5$ và $2.4$ chạy ở phía trên và phía dưới nó. Dọc theo một lần chạy Runge-Kutta của mỗi quỹ đạo, $H$ không đổi với sai số $10^{-8}$.
:::

Phương trình tuyến tính $q'' = -q$ có chu kỳ $2\pi = 6.283185$ với mọi biên độ. Con lắc chậm hơn. Đặt
$$ K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} , \qquad 0 \le k < 1 , $$ {#eq:nwtn-k}
là tích phân eliptic đầy đủ loại một.

::: proposition prop:nwtn-pendulum-period (Chu kỳ của con lắc)
Dao động của @eq:nwtn-pendulum với biên độ $0 < A < \pi$ có chu kỳ $T(A) = 4 K(\sin(A/2))$. Đặc biệt $T(0.1) = 6.287115$, $T(1) = 6.699976$ và $T(\pi/2) = 7.416299$.
:::

::: proof
Dao động có $E = -\cos A$, quay lại tại $\pm A$, và $U'(\pm A) = \pm\sin A \ne 0$. Theo @prop:nwtn-period với $m = 1$ và tính đối xứng của $U$,
$$ T(A) = 2\sqrt{2} \int_0^A \frac{dq}{\sqrt{\cos q - \cos A}} . $$
Đặt $k = \sin(A/2)$. Khi đó $\cos q - \cos A = 2(k^2 - \sin^2(q/2))$. Đổi biến $\sin(q/2) = k \sin\varphi$ với $0 \le \varphi \le \pi/2$. Khi đó $\cos q - \cos A = 2k^2 \cos^2\varphi$ và $\frac12 \cos(q/2) \, dq = k \cos\varphi \, d\varphi$, với $\cos(q/2) = \sqrt{1 - k^2 \sin^2 \varphi}$. Vậy biểu thức dưới dấu tích phân trở thành $\sqrt2 \, d\varphi / \sqrt{1 - k^2\sin^2\varphi}$, và $T(A) = 4K(k)$. Các con số đến từ đoạn văn tiếp theo.
:::

::: lean prop:nwtn-pendulum-period
:::

Đây là @eq:phpl-pendulum-period của N4. Các con số đến từ công thức hình thang cho @eq:nwtn-k với $400$ bước bằng nhau, và $200$ bước cho cùng các chữ số được in. Một phương pháp nhanh hơn dùng trung bình cộng-nhân $M$: $K(\sin(A/2)) = \pi / (2 M(1, \cos(A/2)))$. Đây là một định lý của Gauss, và một phép kiểm thử của gói Go so sánh hai phương pháp. Với mỗi biên độ đến $3$, năm bước lấy trung bình cho đủ độ chính xác kép. Hàm Go `PendulumPeriod` tính $T$ theo cách này.

::: example ex:nwtn-pendulum-periods (Ba biên độ)
Với $A = 0.1$, $K = 1.571779$ và $T = 6.287115$, chỉ lớn hơn $0.06$ phần trăm so với $2\pi$. Với $A = 1$, $K = 1.674994$ và $T = 6.699976$, lớn hơn $6.6$ phần trăm. Với $A = \pi/2$, $k = 1/\sqrt2$, $K = 1.854075$ và $T = 7.416299$, lớn hơn $18$ phần trăm. @fig:nwtn-period cho thấy $T(A)$. Tại $A = 3$ nó là $16.155539$, và $T \to \infty$ khi $A \to \pi$.
:::

::: figure fig:nwtn-period {fig=c8-nwtn-period width=0.85}
Chu kỳ $T(A) = 4K(\sin(A/2))$ của con lắc theo biên độ. Nó bắt đầu tại $2\pi$ (đứt nét) và tăng không bị chặn khi $A \to \pi$. Các chấm đánh dấu $A = 0.1$, $1$ và $\pi/2$. Chương trình kiểm tra $T$ bằng một phép cầu phương và bằng phương pháp Runge-Kutta.
:::

::: pitfall pit:nwtn-small-angle (Quy luật góc nhỏ có giới hạn)
Quy luật $T = 2\pi$ thuộc về $q'' = -q$, không thuộc về con lắc. Với $A$ nhỏ, $T(A) \approx 2\pi(1 + A^2/16)$, cho $6.287112$ tại $A = 0.1$. Một đồng hồ quả lắc có biên độ tăng từ $0.1$ lên $0.2$ chạy chậm đi khoảng $0.19$ phần trăm, tức $2.7$ phút mỗi ngày.
:::

::: check chk:nwtn-one-degree
1. Một điểm khối lượng 2 chuyển động trong $U(x) = x^2$. Hãy tính chu kỳ của nó theo @eq:nwtn-period.
2. Một khối lượng đơn vị chuyển động trong $U(x) = x^4/4$ với $E = 1/4$. Nó quay lại ở đâu? Hãy viết chu kỳ của nó dưới dạng một tích phân trên $[0, 1]$.
3. Điều gì xảy ra với $K(k)$ khi $k \to 1$? Điều này nói gì về chuyển động trên đường phân lưu?
:::
