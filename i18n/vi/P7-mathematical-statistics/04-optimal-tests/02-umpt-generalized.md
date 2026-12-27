---
title: "Bổ đề với nhiều điều kiện"
source: content/P7-mathematical-statistics/04-optimal-tests/02-umpt-generalized.md
source_hash: "70a6dc85"
translator: agent
reviewed_by: ""
---

Chứng minh của bổ đề Neyman và Pearson so sánh hai kiểm định tại từng điểm. Cách so sánh này vẫn dùng được khi kiểm định phải thỏa mãn nhiều phương trình. Ta phát biểu bổ đề cho các hàm khả tích, vì về sau một điều kiện có thể là đạo hàm của một hàm lực.

## Bổ đề suy rộng

Cho $\mu$ là một độ đo trên không gian mẫu $\mathcal{X}$. Theo **bổ đề Neyman-Pearson suy rộng**, một kiểm định là tốt nhất dưới nhiều điều kiện nếu nó bác bỏ tại những nơi một hàm lớn hơn một tổ hợp của các hàm khác.

::: theorem thm:umpt-generalized (Bổ đề Neyman-Pearson suy rộng) {lean="none: Mathlib có phân phối của tỉ số hợp lý, nhưng không có kiểm định tối ưu"}
Cho $f_0, f_1, \ldots, f_m$ là các hàm thực khả tích đối với $\mu$, cho $c_1, \ldots, c_m$ là các số thực, và gọi $\mathcal{C}$ là tập mọi kiểm định $\phi$ thỏa mãn
$$ \int \phi f_i \, d\mu = c_i , \qquad i = 1, \ldots, m . $$ {#eq:umpt-constraints}
Giả sử một kiểm định $\phi^* \in \mathcal{C}$ và các số thực $k_1, \ldots, k_m$ thỏa mãn, với hầu hết mọi $x$,
$$ \begin{aligned} \phi^*(x) &= 1 \ \text{ nếu } f_0(x) > \sum_{i = 1}^m k_i f_i(x) , \\ \phi^*(x) &= 0 \ \text{ nếu } f_0(x) < \sum_{i = 1}^m k_i f_i(x) . \end{aligned} $$ {#eq:umpt-form}

1. Khi đó $\int \phi^* f_0 \, d\mu \ge \int \phi f_0 \, d\mu$ với mỗi $\phi \in \mathcal{C}$.
2. Nếu $k_i \ge 0$ với mọi $i$ thì bất đẳng thức này cũng đúng với mỗi kiểm định $\phi$ có $\int \phi f_i \, d\mu \le c_i$ với mọi $i$.
:::

::: proof
Đặt $g = f_0 - \sum_i k_i f_i$, và cho $\phi$ là một kiểm định bất kỳ. Tại những nơi $g > 0$, ta có $\phi^* = 1 \ge \phi$. Tại những nơi $g < 0$, ta có $\phi^* = 0 \le \phi$. Vậy $(\phi^* - \phi) \, g \ge 0$ hầu khắp nơi. Các kiểm định bị chặn và các hàm $f_i$ khả tích, nên ta có thể lấy tích phân rồi tách:
$$ 0 \le \int (\phi^* - \phi) \, g \, d\mu = \int (\phi^* - \phi) f_0 \, d\mu - \sum_{i = 1}^m k_i \Big( c_i - \int \phi f_i \, d\mu \Big) . $$ {#eq:umpt-gnp-identity}
Nếu $\phi \in \mathcal{C}$ thì mọi số hạng của tổng bằng $0$. Đó là phần 1. Nếu $k_i \ge 0$ và $\int \phi f_i \, d\mu \le c_i$ thì mọi số hạng của tổng ít nhất bằng $0$, và ta được phần 2.
:::

Với $m = 1$ và hai mật độ, đây là phần 2 của @thm:hyt-neyman-pearson.

::: pitfall pit:umpt-existence (Các hằng số được cho trước)
Định lý không nói rằng các số $k_i$ và một kiểm định $\phi^*$ tồn tại. Lấy $m = 1$, các mật độ $f_1$ và $f_0$ của $N(0, 1)$ và $N(1, 1)$, và $c_1 = 0$. Khi đó $\mathcal{C}$ chỉ gồm các kiểm định bằng $0$ hầu khắp nơi. Nhưng $f_0(x)/f_1(x) = e^{x - 1/2}$ không bị chặn, nên không có $k_1$ nào cho dạng @eq:umpt-form. Trong chương này, @lem:umpt-constants tìm các hằng số.
:::

::: example ex:umpt-chord (Một đường thẳng và một đường cong lồi)
Cho $X$ có phân phối $N(\theta, 1)$, và gọi $\varphi_0$ là mật độ của $N(0, 1)$. Ta tìm kiểm định có lực lớn nhất tại $\theta = 1$ trong mọi kiểm định thỏa mãn
$$ \int \phi(x) \, \varphi_0(x) \, dx = 0.05 , \qquad \int \phi(x) \, x \, \varphi_0(x) \, dx = 0 . $$ {#eq:umpt-two-conditions}
Ở đây $f_1 = \varphi_0$ và $f_2 = x \varphi_0$, còn $f_0(x) = \varphi_0(x - 1) = e^{x - 1/2} \varphi_0(x)$. Sau khi chia cho $\varphi_0$, ta thấy kiểm định phải bác bỏ tại những nơi đường cong lồi $e^{x - 1/2}$ nằm phía trên đường thẳng $k_1 + k_2 x$. Một đường thẳng đi qua hai điểm của một đường cong lồi ngặt nằm phía trên đường cong ở giữa hai điểm và nằm phía dưới đường cong ở bên ngoài. Vậy kiểm định tốt nhất bác bỏ ở bên ngoài một khoảng (@fig:umpt-generalized, hình (a)). Khoảng đối xứng có hai đầu $\pm z$ với $z = 1.960$ thỏa mãn cả hai điều kiện. Đường thẳng đi qua hai điểm của đường cong ứng với $\pm z$ có
$$ k_1 = e^{-1/2} \cosh z = 2.196 , \qquad k_2 = e^{-1/2} \, \frac{\sinh z}{z} = 1.077 . $$
Vậy kiểm định hai phía thông thường là kiểm định tốt nhất dưới các điều kiện @eq:umpt-two-conditions. Với mỗi trung bình $\theta \ne 0$, cùng lập luận đó cho cùng một kiểm định.
:::

::: figure fig:umpt-generalized {fig=p7-umpt-generalized width=1.0 panels=2}
(a) Tỉ số $f_0/\varphi_0 = e^{x - 1/2}$ (đường cong) và đường thẳng $k_1 + k_2 x$ của @ex:umpt-chord. Kiểm định bác bỏ ở bên ngoài hai điểm $\pm z$ với $z = 1.960$, nơi đường cong nằm phía trên đường thẳng. (b) Tỉ số $f_0/(f_1 + f_2)$ ở gần $0$ (đường cong) và đường thẳng ở độ cao $k = 0.820$, với các mật độ $f_0$ của $N(0, 1)$, $f_1$ của $N(-1, 1)$ và $f_2$ của $N(1, 1)$. Đường cong nằm phía trên đường thẳng khi $\lvert x \rvert < 0.1033$ (dải tô nhạt).
:::

Dấu của các hằng số có vai trò quan trọng. Hình (b) cho thấy kiểm định có xác suất bác bỏ $0.05$ dưới $N(-1, 1)$ và dưới $N(1, 1)$, và có lực lớn nhất tại trung bình $0$. Kiểm định này bác bỏ khi $\lvert x \rvert < 0.1033$, với $k_1 = k_2 = 0.820$. Cả hai hằng số đều dương, nên theo phần 2, kiểm định này là tốt nhất trong mọi kiểm định có xác suất bác bỏ *không vượt quá* $0.05$ dưới hai phân phối đó. Trong @ex:umpt-chord, điều kiện thứ hai phải là một đẳng thức, nên ở đó ta dùng phần 1.

## Một hỗn hợp bất lợi nhất

Nếu giả thuyết có nhiều phân phối, ta có thể trộn chúng thành một phân phối và dùng bổ đề Neyman và Pearson. Nếu chọn hỗn hợp một cách thích hợp, kiểm định tốt nhất của nó là một kiểm định cho toàn bộ giả thuyết. Tiên nghiệm bất lợi nhất trong @thm:dcsn-minimax là cùng một ý tưởng.

Cho $p_\theta$, $\theta \in \Theta_0$, và $q$ là các mật độ đối với một độ đo σ-hữu hạn $\mu$. Cho $\Theta_0$ là một tập Borel trong một không gian Euclid, và cho hàm $(\theta, x) \mapsto p_\theta(x)$ đo được. Với một độ đo xác suất $\Pi$ trên $\Theta_0$, đặt $p_\Pi(x) = \int_{\Theta_0} p_\theta(x) \, \Pi(d\theta)$. Theo định lý Tonelli (@thm:fub-tonelli), hàm $p_\Pi$ là một mật độ xác suất.

::: theorem thm:umpt-least-favorable (Hỗn hợp bất lợi nhất) {lean="none: Mathlib không có giả thuyết hợp"}
Cho $0 < \alpha < 1$, cho $\Pi$ là một độ đo xác suất trên $\Theta_0$, và cho $\phi^*$ là một kiểm định sao cho, với một $k \ge 0$ nào đó, $\phi^* = 1$ tại những nơi $q > k p_\Pi$ và $\phi^* = 0$ tại những nơi $q < k p_\Pi$. Giả sử $\int \phi^* p_\Pi \, d\mu = \alpha$ và $E_\theta \phi^* \le \alpha$ với mỗi $\theta \in \Theta_0$.

1. Khi đó $\phi^*$ có lực lớn nhất tại $q$ trong mọi kiểm định có mức $\alpha$ cho giả thuyết $\Theta_0$.
2. Với mỗi độ đo xác suất $\Pi'$ khác trên $\Theta_0$, kiểm định tốt nhất có kích thước $\alpha$ của phân phối $p_{\Pi'}$ đối với $q$ có lực ít nhất bằng lực của $\phi^*$.
:::

::: proof
Cho $\phi$ là một kiểm định có $E_\theta \phi \le \alpha$ với mọi $\theta \in \Theta_0$. Định lý Tonelli cho $\int \phi \, p_\Pi \, d\mu = \int E_\theta \phi \, \Pi(d\theta) \le \alpha$. Vậy $\phi$ là một kiểm định có mức $\alpha$ cho một phân phối đơn lẻ $p_\Pi$. Theo phần 2 của @thm:umpt-generalized với $f_0 = q$, $f_1 = p_\Pi$ và $c_1 = \alpha$, lực của $\phi$ tại $q$ không vượt quá lực của $\phi^*$.

Cũng theo phép tính này, kiểm định $\phi^*$ thỏa mãn $\int \phi^* p_{\Pi'} \, d\mu \le \alpha$. Vậy kiểm định tốt nhất của $p_{\Pi'}$ ít nhất cũng tốt bằng $\phi^*$.
:::

Phần 2 giải thích tên gọi: hỗn hợp $\Pi$ làm cho bài toán của nhà thống kê khó nhất. Với giả thuyết $\theta \le \theta_0$ trong một họ có tỉ số hợp lý đơn điệu, toàn bộ khối lượng của hỗn hợp này đặt tại $\theta_0$.

## Kiểm định trên số đếm cần rút thăm

Nếu dữ liệu là các số đếm, một kiểm định không rút thăm chỉ có thể có một số ít kích thước. Khi biết tổng $32$, số lần hỏng $X$ của máy thứ nhất có phân phối nhị thức. Các phân phối này có tỉ số hợp lý đơn điệu theo $X$, nên kiểm định UMP của $p \ge \frac12$ đối với $p < \frac12$ bác bỏ khi $X$ nhỏ, có rút thăm tại ngưỡng.

::: example ex:umpt-draw (Hai máy với kích thước 0.05)
Ta có $P(X \le 10) = 0.0251$ và $P(X = 11) = 0.0300$ khi $p = \frac12$. Một kiểm định có kích thước $0.05$ bác bỏ khi $X \le 10$, và khi $X = 11$ thì bác bỏ với xác suất
$$ \gamma = \frac{0.05 - P(X \le 10)}{P(X = 11)} = 0.830 . $$
Với $10$ lần hỏng, kiểm định bác bỏ mà không cần rút thăm. Nếu máy thứ hai hỏng thường xuyên gấp đôi máy thứ nhất thì $p = \frac13$, và kiểm định có lực $0.605$. Không rút thăm thì kích thước là $0.0251$ và lực là $0.484$.
:::

Trong thực tế, ít người để một số ngẫu nhiên quyết định. Nhưng các định lý đúng cho kiểm định ngẫu nhiên hóa, và kiểm định này cho thấy kiểm định thông thường bỏ phí bao nhiêu lực.

::: check chk:umpt-generalized
1. Trong @thm:umpt-generalized, cho $k_2 < 0$ và $k_1 \ge 0$, với $m = 2$. Bất đẳng thức nào cho $\int \phi f_2 \, d\mu$ có thể thay cho đẳng thức?
2. Kiểm định $\phi$ nào làm cho $\int \phi f \, d\mu$ lớn nhất có thể, nếu không có điều kiện nào và $f$ khả tích?
3. Kiểm tra các điều kiện của @thm:umpt-least-favorable cho một giá trị từ $N(\theta, 1)$, giả thuyết $\theta \le 0$, giả thuyết đối $\theta = 1$, và hỗn hợp $\Pi$ có toàn bộ khối lượng tại $0$.
:::
