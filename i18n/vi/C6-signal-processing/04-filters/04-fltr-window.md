---
title: "Thiết kế bằng cửa sổ"
source: content/C6-signal-processing/04-filters/04-fltr-window.md
source_hash: "81365179"
translator: agent
reviewed_by: ""
---

Các gợn sóng của một bộ lọc bị cắt sinh ra từ chỗ kết thúc đột ngột của các hệ số. Một cửa sổ giúp được, như trong Chương 3 đối với chỗ kết thúc đột ngột của một bản ghi.

## Cửa sổ làm nhòe đáp ứng

::: proposition prop:fltr-window (Đáp ứng của một bộ lọc nhân với một cửa sổ) {lean="none: the response of a windowed filter as a convolution on the circle needs the identification of l^2 signals with L^2 of the circle and a convolution there, which the Lean files do not develop"}
Cho $h \in \ell^2$, và cho $w$ là một tín hiệu hữu hạn. Bộ lọc $g[n] = w[n]\, h[n]$ có đáp ứng
$$ \hat g(\omega) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu)\, \hat w(\omega - \nu)\, d\nu . $$ {#eq:fltr-window}
:::

Đáp ứng mới là một trung bình vòng của đáp ứng cũ, với biến đổi của cửa sổ làm trọng số. Bạn chứng minh công thức này trong @exr:fltr-window.

Cho $h$ là bộ lọc lý tưởng với tần số cắt $\omega_c$, và cho $w$ đối xứng qua $0$. Khi đó $\hat w$ là hàm thực, và @eq:fltr-window là tích phân của $\frac{1}{2\pi} \hat w$ trên khoảng từ $\omega - \omega_c$ đến $\omega + \omega_c$. Khi $\omega$ đi qua tần số cắt, một đầu của khoảng này đi qua búp chính của $\hat w$. Vậy dải chuyển tiếp rộng cỡ búp chính. Các búp phụ tạo ra gợn sóng trong cả hai dải.

Cửa sổ chữ nhật có các búp phụ cao, và ta được 21 dB như ở @ex:fltr-gibbs. Một cửa sổ có các búp phụ thấp cho gợn sóng nhỏ và dải chuyển tiếp rộng. Nhiều hệ số hơn làm cho búp chính hẹp lại. Vậy ta chọn hình dạng của cửa sổ theo độ suy giảm, rồi chọn số hệ số theo độ rộng. Đây là **phương pháp thiết kế bằng cửa sổ**.

## Quy tắc của Kaiser

Cửa sổ Kaiser có một tham số $\beta$ cho việc lựa chọn này (@def:fftp-window). Với $M + 1$ hệ số, ta dùng dạng đối xứng của nó
$$ w[n] = \frac{I_0\big( \beta \sqrt{1 - (\tfrac{2n}{M} - 1)^2} \big)}{I_0(\beta)} , \qquad 0 \le n \le M , $$ {#eq:fltr-kaiser-window}
tức là cửa sổ độ dài $M$ của Chương 3, thêm giá trị tại $n = M$.

::: algorithm alg:fltr-kaiser (Bộ lọc thông thấp với cửa sổ Kaiser)
**Đầu vào:** các đầu mút $\omega_p < \omega_s$ của hai dải và một độ suy giảm $\alpha \ge 21$ tính bằng đêxiben cho cả hai dải.

1. $\Delta\omega \leftarrow \omega_s - \omega_p$ và $\omega_c \leftarrow \frac12 (\omega_p + \omega_s)$
2. $\beta \leftarrow 0.1102\, (\alpha - 8.7)$ nếu $\alpha > 50$. Với $\alpha \le 50$, $\beta \leftarrow 0.5842\, (\alpha - 21)^{0.4} + 0.07886\, (\alpha - 21)$
3. $M \leftarrow \big\lceil \frac{\alpha - 8}{2.285\, \Delta\omega} \big\rceil$; cộng thêm $1$ nếu bạn cần loại I và $M$ lẻ
4. với $n = 0, \dots, M$: $h[n] \leftarrow w[n]\, \frac{\sin \omega_c (n - M/2)}{\pi (n - M/2)}$ với $w$ từ @eq:fltr-kaiser-window, và với thừa số $\frac{\omega_c}{\pi}$ tại $n = \frac M2$

**Đầu ra:** các hệ số $h[0], \dots, h[M]$.
:::

Hai công thức ở bước 2 và bước 3 không phải là định lý. J. F. Kaiser đã khớp chúng với nhiều thiết kế tính bằng máy [@oppenheimschafer2010, Chapter 7]. Chương trình là `examples/C6/filters/kaiser.go`.

::: example ex:fltr-kaiser (Độ suy giảm 60 dB)
Ta muốn một dải thông đến $0.45\pi$, một dải chắn từ $0.55\pi$, và sai số không quá $\delta = 0.001$ trong cả hai dải. Ta giữ yêu cầu này cho phần còn lại của chương. Ở đây $\alpha = 60$ và $\Delta\omega = 0.1\pi$. Quy tắc cho $\beta = 0.1102 \cdot 51.3 = 5.65326$ và $M = \lceil 52/0.71785 \rceil = \lceil 72.44 \rceil = 73$, vậy cần 74 hệ số.

Bộ lọc này thuộc loại II, và độ suy giảm đo được của nó là $59.26$ dB. Số lẻ tiếp theo là 75. Với cùng $\beta$, độ suy giảm là $59.62$ dB (@fig:fltr-kaiser). Quy tắc này gần đúng chứ không chính xác. Với $\beta = 5.777$, hình dạng dành cho $61.1$ dB, 75 hệ số đạt $60.60$ dB.
:::

::: figure fig:fltr-kaiser {fig=c6-fltr-kaiser width=1}
Thiết kế với 75 hệ số và $\beta = 5.65326$. (a) Cửa sổ. (b) Độ lợi tính bằng đêxiben (đường liền), và độ lợi của bộ lọc lý tưởng bị cắt còn 75 hệ số mà không có cửa sổ (đường chấm chấm). Đường mảnh nằm ở $-59.62$ dB.
:::

::: example ex:fltr-telephone (Tiếng ù và giọng nói)
Bộ lọc thông thấp cho tiếng ù có $\Delta\omega = 0.05\pi$ và tần số cắt $0.05\pi$, tức là 200 Hz. Bộ lọc thông cao đi cặp với nó, $S^{M/2} \delta - h$, giữ lại giọng nói. Với $\alpha = 40$, quy tắc cho $\beta = 3.395$ và $M = 90$, vậy cần 91 hệ số. Độ suy giảm đo được chỉ là $37.5$ dB. Ở đây hai bước nhảy của đáp ứng lý tưởng tại $\pm\omega_c$ nằm gần nhau, và gợn sóng của chúng cộng lại.

Vậy ta đòi hỏi 43 dB. Quy tắc cho $\beta = 3.746$ và 99 hệ số, và các sai số đo được không quá $0.0096$ trong cả hai dải. Đầu ra đến muộn $49$ mẫu, tức là $6.1$ miligiây.
:::

Không có gì trong phương pháp này nói rằng các sai số là nhỏ nhất có thể. Hai mục tiếp theo bắt đầu từ sai số.

::: check chk:fltr-window
1. Cửa sổ $w$ nào ứng với bộ lọc chỉ bị cắt còn $\lvert n \rvert \le K$? @eq:fltr-window nói gì về nó?
2. Bạn tăng gấp đôi số hệ số và giữ nguyên $\beta$. Điều gì xảy ra với dải chuyển tiếp và với độ suy giảm?
3. Tính $\beta$ và số hệ số cho 30 dB và $\Delta\omega = 0.1\pi$.
:::
