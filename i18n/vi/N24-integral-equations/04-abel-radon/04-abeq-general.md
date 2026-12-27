---
title: "Một nhân tổng quát"
source: content/N24-integral-equations/04-abel-radon/04-abeq-general.md
source_hash: "8789cbfb"
translator: agent
reviewed_by: ""
---

Nhiều bài toán dẫn đến một nhân chỉ giống nhân của Abel ở gần đường chéo. Trong @sec:abeq-support, ta sẽ gặp một nhân là tích của $(t - s)^{-1/2}$ và một đa thức của một căn. Phương pháp của @sec:abeq-inversion vẫn dùng được, nếu ta không chờ đợi một công thức ở cuối.

::: definition def:abeq-general (Nhân tổng quát) {lean="none: Mathlib không có phương trình Abel"}
Cho $0 < \alpha < 1$, và cho $k$ và $\partial_1 k$ liên tục trên $\Delta = \{ 0 \le s \le t \le T \}$, và $k(t, t) \ne 0$ với mọi $t \in [0, T]$. **Phương trình Abel với nhân tổng quát** là
$$ \int_0^t \frac{k(t, s)}{(t - s)^\alpha} \, u(s) \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-general}
:::

Cụm từ “$\partial_1 k$ liên tục trên $\Delta$” có cùng nghĩa như trong @sec:volt-first-kind. Với $s < x$, đặt
$$ L(x, s) = \int_s^x \frac{k(t, s)}{(x - t)^{1 - \alpha} (t - s)^\alpha} \, dt = \int_0^1 k \big( s + (x - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{-\alpha} \, d\tau . $$ {#eq:abeq-second-kernel}
Hai dạng này bằng nhau nhờ phép thế $t = s + (x - s)\tau$. Với $k = 1$, đây là hằng số $\frac{\pi}{\sin \pi\alpha}$ của @eq:abeq-reflection. Nói chung $L$ là một hàm của $x$ và $s$, nhưng không còn kỳ dị nữa. @fig:abeq-triangle cho thấy hai lần lấy tích phân.

::: figure fig:abeq-triangle {fig=n24-abeq-triangle width=0.62}
Lần lấy tích phân thứ hai. Vế trái của @eq:abeq-general tại $t$ là một tích phân trên một đoạn thẳng đứng. Ta nhân với $(x - t)^{\alpha - 1}$ và lấy tích phân theo $t$ từ 0 đến $x$. Khi đó, với $s$ cố định, điểm $t$ chạy từ $s$ đến $x$, dọc theo đoạn nằm ngang.
:::

::: theorem thm:abeq-general (Phương trình Abel với nhân tổng quát) {lean="none: Mathlib không có phương trình Abel"}
Cho $k$ và $\alpha$ như trong @def:abeq-general, cho $f \in L^1(0, T)$ và đặt $g(x) = \int_0^x f(t) \, (x - t)^{\alpha - 1} \, dt$.

1. Hàm $L$ thác triển được thành một hàm liên tục trên $\Delta$ với $L(s, s) = \frac{\pi}{\sin \pi\alpha} \, k(s, s)$, và $\partial_1 L$ liên tục trên $\Delta$. Một hàm $u \in L^1(0, T)$ thỏa mãn @eq:abeq-general hầu khắp nơi khi và chỉ khi
$$ \int_0^x L(x, s) \, u(s) \, ds = g(x) \qquad \text{với hầu khắp } x . $$ {#eq:abeq-general-smooth}
2. Có nhiều nhất một nghiệm trong $L^1(0, T)$. Nghiệm tồn tại khi và chỉ khi $g$ hầu khắp nơi bằng một hàm $G$ liên tục tuyệt đối trên $[0, T]$ với $G(0) = 0$. Điều kiện này được thỏa mãn với mỗi $f$ liên tục tuyệt đối.
3. Nếu $f \in C^1[0, T]$ và $f(0) = 0$, thì nghiệm liên tục trên $[0, T]$.
:::

::: proof
*Phần 1.* Gọi $B$ là toán tử với nhân $k(t, s) (t - s)^{-\alpha}$, nên @eq:abeq-general là $Bu = f$. Theo @lem:volt-weak-composition với $m_1 = 1$, $m_2 = k$ và các số mũ $\alpha$ và $1 - \alpha$, toán tử $\Gamma(\alpha) J^\alpha B$ trên $L^1(0, T)$ có nhân $L$. Theo @eq:volt-weak-factor, $L$ liên tục trên $\Delta$. Với $x = s$, thừa số $k(s, s)$ được đưa ra ngoài tích phân @eq:abeq-second-kernel, và còn lại $B(\alpha, 1 - \alpha)$.

Nếu $Bu = f$, thì $\Gamma(\alpha) J^\alpha B u = \Gamma(\alpha) J^\alpha f$, và đây là @eq:abeq-general-smooth. Ngược lại, @eq:abeq-general-smooth nói rằng $J^\alpha (Bu - f) = 0$ hầu khắp nơi. Áp dụng $J^{1 - \alpha}$: khi đó $J^1(Bu - f) = 0$, và vì vậy $Bu = f$ hầu khắp nơi.

Bây giờ ta lấy đạo hàm của $L$ theo $x$. Hiệu $k(s + (x + h - s)\tau, s) - k(s + (x - s)\tau, s)$ là tích phân của $\partial_1 k(\cdot, s)$ trên một đoạn có độ dài $|h| \tau$. Chia hiệu này cho $h$. Thương tiến tới $\tau \, \partial_1 k(s + (x - s)\tau, s)$, và có độ lớn không vượt quá $\max |\partial_1 k|$. Vậy theo định lý hội tụ bị trội (@thm:mct-dominated),
$$ \partial_1 L(x, s) = \int_0^1 \partial_1 k \big( s + (x - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{1 - \alpha} \, d\tau . $$ {#eq:abeq-second-derivative}
Tại $x = s$ và $x = T$, công thức này đúng cho các đạo hàm một phía. Hàm $\partial_1 k$ liên tục đều và trọng số khả tích, nên $\partial_1 L$ liên tục trên $\Delta$.

*Phần 2.* Theo phần 1, @eq:abeq-general-smooth là một phương trình loại một với $L$ và $\partial_1 L$ liên tục và $L(s, s) \ne 0$. Với mỗi $u \in L^1(0, T)$, vế trái của phương trình là một hàm liên tục tuyệt đối có giá trị 0 tại 0 (phần 3 của @thm:volt-first-kind). Vậy điều kiện đối với $g$ là cần thiết. Nếu điều kiện này được thỏa mãn, thì có đúng một nghiệm (phần 2 của @thm:volt-first-kind). Nếu $f$ liên tục tuyệt đối, thì chứng minh của @cor:abeq-smooth-data chỉ ra rằng $g$ liên tục tuyệt đối với $g(0) = 0$.

*Phần 3.* Cũng chứng minh ấy cho $g' = \Gamma(\alpha) J^\alpha f'$, và hàm này liên tục. Vậy $g \in C^1[0, T]$ với $g(0) = 0$, và phần 1 của @thm:volt-first-kind cho một nghiệm liên tục.
:::

Chứng minh này cũng là một phương pháp giải. Theo @eq:volt-first-to-second, nghiệm thỏa mãn
$$ u(x) + \int_0^x \frac{\partial_1 L(x, s)}{L(x, x)} \, u(s) \, ds = \frac{G'(x)}{L(x, x)} , $$ {#eq:abeq-general-second-kind}
và phương trình loại hai này có một nhân giải.

::: example ex:abeq-general (Một nhân tăng)
Giải $\int_0^t \frac{1 + t - s}{\sqrt{t - s}} \, u(s) \, ds = \sqrt t$. Ở đây $k(t, s) = 1 + t - s$ và $\alpha = \frac12$, nên
$$ L(x, s) = \int_0^1 \frac{1 + (x - s)\tau}{\sqrt{\tau (1 - \tau)}} \, d\tau = \pi + \frac\pi2 (x - s) , \qquad g(x) = \int_0^x \frac{\sqrt t}{\sqrt{x - t}} \, dt = \frac\pi2 x . $$
Ta đã dùng $B(\frac12, \frac12) = \pi$ và $B(\frac12, \frac32) = \frac\pi2$. Phương trình @eq:abeq-general-second-kind là $u(x) + \frac12 \int_0^x u(s) \, ds = \frac12$. Vậy $u(0) = \frac12$ và $u' = -\frac12 u$, và do đó $u(t) = \frac12 e^{-t/2}$.

Chương trình của @alg:abeq-invert lấy các giá trị của $k$ tại điểm giữa của mỗi bước. Trên $[0, 1]$, sai số lớn nhất là $0.0115$ với 10 bước, $0.0060$ với 20 bước, $0.0031$ với 40 bước và $0.0015$ với 80 bước. Sai số lớn nhất nằm ở bước đầu tiên. Tại đó chương trình cho $\frac{1}{2 + h}$, còn giá trị chính xác tại điểm giữa của bước là $\frac12 e^{-h/4}$. Hiệu vào khoảng $\frac h8$, nên khi bước giảm một nửa thì sai số cũng giảm một nửa.
:::

::: pitfall pit:abeq-corner (Một nhân không trơn tại 0)
Phương trình $\int_0^t \frac{u(s)}{\sqrt{t^2 - s^2}} \, ds = f(t)$ có $\alpha = \frac12$ và $k(t, s) = \frac{1}{\sqrt{t + s}}$. Hàm này không bị chặn ở gần đỉnh $(0, 0)$ của $\Delta$, nên @thm:abeq-general không áp dụng được trên $[0, T]$. Phép thế $x = t^2$, $y = s^2$ có ích ở đây. Phép thế này cho phương trình Abel đối với hàm $\frac{u(\sqrt y)}{2 \sqrt y}$.
:::

::: check chk:abeq-general
1. Cho $\partial_1 k(s, s) = c$ với một $s$ nào đó. Tính $\partial_1 L(s, s)$.
2. Tìm số $c$ sao cho $u = 1$ thỏa mãn $\int_0^t \frac{t - cs}{\sqrt{t - s}} \, u(s) \, ds = 0$. Giả thiết nào của @def:abeq-general không được thỏa mãn?
3. Cho $k(t, s) = e^{\lambda(t - s)}$. Giải @eq:abeq-general nhờ hàm $e^{-\lambda t} f(t)$, không dùng @thm:abeq-general.
:::
