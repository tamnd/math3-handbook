---
title: "Kiểm định bác bỏ ở bên trong một khoảng"
source: content/P7-mathematical-statistics/04-optimal-tests/03-umpt-one-sided.md
source_hash: "1361630a"
translator: agent
reviewed_by: ""
---

Một loại viên thuốc mới phải có tác dụng như loại cũ. Tác dụng $\theta$ của loại mới được đo dưới dạng một hiệu so với loại cũ, và cơ quan quản lý chấp nhận một hiệu giữa $-0.2$ và $0.2$. Trách nhiệm chứng minh thuộc về nhà sản xuất. Vì vậy giả thuyết là $\lvert \theta \rvert \ge 0.2$, và một lần bác bỏ nói rằng hai loại viên thuốc có tác dụng gần như nhau. Với bài toán kiểm định *tính tương đương* này, có một kiểm định UMP.

## Một tham số thực

Trong mục này và mục tiếp theo, mô hình là một họ mũ một tham số,
$$ p_\theta(x) = e^{\theta T(x) - A(\theta)} \, h(x) , \qquad \theta \in \Theta , $$ {#eq:umpt-one-parameter}
với các mật độ đối với một độ đo σ-hữu hạn $\mu$. Tập $\Theta$ là một khoảng và là tập con của không gian tham số tự nhiên, và $T$ không là hằng hầu chắc chắn. Mọi $P_\theta$ có cùng các tập không đáng kể.

Với hai hàm khả tích $a(T)$ và $b(T)$ có tích khả tích, và với một bản sao độc lập $T'$ của $T$, ta có
$$ \operatorname{Cov}\big( a(T), b(T) \big) = \tfrac12 \, E \big[ \big( a(T) - a(T') \big) \big( b(T) - b(T') \big) \big] . $$ {#eq:umpt-two-copies}
Để thấy điều này, hãy khai triển tích ở vế phải. Nếu $a$ và $b$ không giảm thì tích ở vế phải không âm tại mọi điểm, nên hiệp phương sai ít nhất bằng $0$. Nếu $a$ tăng ngặt và $b(T)$ không là hằng hầu chắc chắn thì hiệp phương sai dương.

::: lemma lem:umpt-monotone (Hàm đơn điệu có kỳ vọng đơn điệu) {lean="none: Mathlib không có họ mũ thuộc loại này"}
Cho $\psi$ là một hàm bị chặn và không giảm, và giả sử $\psi(T)$ không là hằng hầu chắc chắn. Khi đó hàm $\theta \mapsto E_\theta \psi(T)$ tăng ngặt trên $\Theta$.
:::

::: proof
Với $\theta < \theta'$, đặt $g(t) = e^{(\theta' - \theta) t - A(\theta') + A(\theta)}$. Khi đó $E_{\theta'} \psi(T) = E_\theta \, g(T) \psi(T)$ và $E_\theta \, g(T) = 1$. Vậy hiệu $E_{\theta'} \psi(T) - E_\theta \psi(T)$ là hiệp phương sai của $g(T)$ và $\psi(T)$ dưới $P_\theta$. Vì $g$ tăng ngặt nên hiệp phương sai dương theo @eq:umpt-two-copies.
:::

## Hai ngưỡng

Một kiểm định bác bỏ ở bên trong một khoảng có hai ngưỡng và có thể có hai xác suất bác bỏ tại các ngưỡng. Bổ đề tiếp theo tìm các ngưỡng cho hai phương trình và cho mọi phân phối của $T$, có hay không có nguyên tử. Cách làm là dời một cửa sổ có độ rộng cố định trên thang xác suất.

Cho $T$ có hàm phân phối $F$, đặt $F(t-) = P(T < t)$, và gọi $Q(v) = \inf \{t : F(t) \ge v\}$ là hàm phân vị của $T$. Nếu $V$ có phân phối đều trên $(0, 1)$ thì $Q(V)$ có cùng phân phối với $T$. Với $0 < w < 1$ và $0 \le a \le 1 - w$, gọi $\psi_a(t)$ là tỉ lệ độ dài của phần khoảng $(F(t-), F(t))$ thuộc cửa sổ $(a, a + w)$. Nếu $F(t-) = F(t)$, đặt $\psi_a(t) = 1$ khi $F(t) \in (a, a + w)$ và $\psi_a(t) = 0$ trong trường hợp còn lại.

::: lemma lem:umpt-constants (Hai ngưỡng cho hai điều kiện) {lean="none: Mathlib có hàm phân vị, nhưng không có kiểm định với hai điều kiện"}
Cho $0 < w < 1$.

1. Với mỗi $a \in [0, 1 - w]$ có các ngưỡng $-\infty \le C_1 \le C_2 \le \infty$ sao cho $\psi_a = 1$ trên $(C_1, C_2)$ và $\psi_a = 0$ ở ngoài $[C_1, C_2]$. Hơn nữa, $E \, \psi_a(T) = w$.
2. Cho $g$ là một hàm không giảm có $E \lvert g(T) \rvert < \infty$. Khi đó hàm $a \mapsto E \, g(T) \psi_a(T)$ liên tục và không giảm trên $[0, 1 - w]$, và với một $a$ nào đó hàm này bằng $w \, E \, g(T)$.
:::

::: proof
*Phần 1.* Đặt $C_1 = \inf \{t : F(t) > a\}$ và $C_2 = \sup \{t : F(t-) < a + w\}$. Với $t < C_1$ ta có $F(t) \le a$, và với $t > C_2$ ta có $F(t-) \ge a + w$. Trong cả hai trường hợp, $\psi_a(t) = 0$. Cho $C_1 < t < C_2$. Có một $s < t$ với $F(s) > a$, nên $F(t-) > a$. Có một $s > t$ với $F(s-) < a + w$, nên $F(t) < a + w$. Do đó cả đoạn $[F(t-), F(t)]$ là tập con của cửa sổ, và $\psi_a(t) = 1$.

Bây giờ cho $V$ có phân phối đều. Khi biết $Q(V) = t$ với một nguyên tử $t$, biến $V$ có phân phối đều trên $(F(t-), F(t))$. Nếu $Q(V)$ không là nguyên tử thì $V = F(Q(V))$. Vậy $\psi_a(Q(V))$ là xác suất có điều kiện của $a < V < a + w$ khi biết $Q(V)$. Với mỗi $g$ có $E \lvert g(T) \rvert < \infty$, ta suy ra
$$ E \, g(T) \psi_a(T) = E \big[ g(Q(V)) \, ; \, a < V < a + w \big] = \int_a^{a + w} g(Q(v)) \, dv . $$ {#eq:umpt-window}
Với $g = 1$, giá trị này là $w$. Nói riêng, $C_1 \le C_2$, vì $\psi_a$ không đồng nhất bằng $0$.

*Phần 2.* Tích phân trong @eq:umpt-window liên tục theo $a$. Hàm $g \circ Q$ không giảm, nên tích phân trên một cửa sổ không giảm khi cửa sổ dời sang phải. Trung bình của hàm đó trên cửa sổ đầu tiên $(0, w)$ không vượt quá trung bình trên $(0, 1)$, còn trung bình trên cửa sổ cuối cùng ít nhất bằng trung bình trên $(0, 1)$. Vậy tích phân không vượt quá $w \, E \, g(T)$ khi $a = 0$ và ít nhất bằng số này khi $a = 1 - w$. Định lý giá trị trung gian (@thm:intermediate-value) cho giá trị $a$ cần tìm.
:::

## Kiểm định tốt nhất cho tính tương đương

::: theorem thm:umpt-equivalence (Kiểm định tốt nhất cho tính tương đương) {lean="none: Mathlib không có kiểm định tối ưu"}
Trong mô hình @eq:umpt-one-parameter, cho $\theta_1 < \theta_2$ thuộc $\Theta$, cho $0 < \alpha < 1$, và kiểm định
$$ H_0 : \theta \le \theta_1 \text{ hoặc } \theta \ge \theta_2 \qquad \text{đối với} \qquad H_1 : \theta_1 < \theta < \theta_2 . $$

1. Có một kiểm định $\phi^* = \psi(T)$ với $\psi = 1$ trên một khoảng mở $(C_1, C_2)$ và $\psi = 0$ ở ngoài $[C_1, C_2]$ sao cho $E_{\theta_1} \phi^* = E_{\theta_2} \phi^* = \alpha$. Các ngưỡng là hữu hạn.
2. Mỗi kiểm định như vậy là UMP với mức $\alpha$.
3. Tại mỗi $\theta < \theta_1$ và mỗi $\theta > \theta_2$, kiểm định đó có xác suất bác bỏ nhỏ nhất trong mọi kiểm định $\phi$ có $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$.
:::

::: proof
*Phần 1.* Dùng @lem:umpt-constants cho phân phối của $T$ dưới $\theta_1$, với $w = \alpha$ và $g(t) = e^{(\theta_2 - \theta_1) t - A(\theta_2) + A(\theta_1)}$. Khi đó $E_{\theta_1} g(T) = 1$, và điều kiện $E_{\theta_1} g(T) \psi_a(T) = \alpha$ nói rằng $E_{\theta_2} \psi_a(T) = \alpha$. Cho $\psi$ là một hàm bất kỳ như trong phần 1. Nếu $C_1 = -\infty$ thì $\psi$ không tăng. Biến $\psi(T)$ không là hằng hầu chắc chắn, vì kỳ vọng của nó là $\alpha \in (0, 1)$, $T$ không là hằng, và $\psi$ bằng $0$ hoặc $1$ trừ tại một điểm. Áp dụng @lem:umpt-monotone cho $-\psi$, ta được $E_{\theta_2} \psi(T) < E_{\theta_1} \psi(T)$, mâu thuẫn. Tương tự, $C_2 < \infty$.

*Phần 2.* Cho $\theta_1 < \theta < \theta_2$, và đặt $s_1 = \theta - \theta_1$ và $s_2 = \theta_2 - \theta$. Hàm $r(t) = k_1 e^{-s_1 t} + k_2 e^{s_2 t}$ với $k_1, k_2 > 0$ là lồi ngặt. Nếu $C_1 < C_2$ thì các phương trình $r(C_1) = r(C_2) = 1$ có nghiệm
$$ k_1 = \frac{e^{s_2 C_2} - e^{s_2 C_1}}{D} , \qquad k_2 = \frac{e^{-s_1 C_1} - e^{-s_1 C_2}}{D} , \qquad D = e^{s_2 C_2 - s_1 C_1} - e^{s_2 C_1 - s_1 C_2} , $$
trong đó mọi hiệu đều dương. Nếu $C_1 = C_2 = C$, lấy $k_1 = \frac{s_2}{s_1 + s_2} e^{s_1 C}$ và $k_2 = \frac{s_1}{s_1 + s_2} e^{-s_2 C}$, để có $r(C) = 1$ và $r'(C) = 0$. Trong cả hai trường hợp, $r < 1$ trên $(C_1, C_2)$ và $r > 1$ ở ngoài $[C_1, C_2]$. Nhân với $e^{\theta t}$, ta thấy $\phi^*$ bác bỏ tại những nơi $e^{\theta T} > k_1 e^{\theta_1 T} + k_2 e^{\theta_2 T}$ và không bác bỏ tại những nơi bất đẳng thức ngặt ngược lại đúng. Khi đưa các thừa số $e^{-A(\cdot)}$ vào các hằng số, đây là dạng @eq:umpt-form với $f_0 = p_\theta$, $f_1 = p_{\theta_1}$, $f_2 = p_{\theta_2}$ và các hằng số dương. Theo phần 2 của @thm:umpt-generalized, $\phi^*$ có lực lớn nhất tại $\theta$ trong mọi kiểm định có $E_{\theta_1} \phi \le \alpha$ và $E_{\theta_2} \phi \le \alpha$, do đó trong mọi kiểm định có mức $\alpha$. Bản thân $\phi^*$ có mức $\alpha$ theo phần 3, khi ta so sánh với kiểm định hằng $\phi = \alpha$.

*Phần 3.* Cho $\theta < \theta_1$, và đặt $s = \theta_1 - \theta$ và $d = \theta_2 - \theta_1$. Hàm
$$ r(t) = e^{-s t} + l \, e^{d t} - k , \qquad l > 0 , $$
là lồi ngặt. Nếu $C_1 < C_2$, lấy $l = \frac{e^{-s C_1} - e^{-s C_2}}{e^{d C_2} - e^{d C_1}}$, để $e^{-st} + l e^{dt}$ có cùng một giá trị tại hai ngưỡng, và gọi $k$ là giá trị này. Nếu $C_1 = C_2 = C$, lấy $l = \frac{s}{d} e^{-(s + d) C}$ và $k$ sao cho $r(C) = r'(C) = 0$. Khi đó $r < 0$ trên $(C_1, C_2)$ và $r > 0$ ở ngoài $[C_1, C_2]$. Sau khi nhân với $e^{\theta_1 t}$, điều này nói rằng $\phi^*$ bác bỏ tại những nơi $-e^{\theta T} > -k e^{\theta_1 T} + l e^{\theta_2 T}$ và không bác bỏ tại những nơi bất đẳng thức ngược lại đúng. Theo phần 1 của @thm:umpt-generalized với $f_0 = -p_\theta$, kiểm định $\phi^*$ có giá trị $-E_\theta \phi$ lớn nhất trong các kiểm định có $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$. Trường hợp $\theta > \theta_2$ cũng như vậy, với $T$ và $\theta$ được thay bằng $-T$ và $-\theta$.
:::

::: example ex:umpt-bioequivalence (Hai loại viên thuốc có tác dụng gần như nhau)
Gọi $\bar X$ là trung bình của $n$ giá trị độc lập có phân phối $N(\theta, 1)$, và cho $H_0$ là $\lvert \theta \rvert \ge 0.2$. Do tính đối xứng, kiểm định có mức $0.05$ bác bỏ khi $\lvert \bar X \rvert < c$, trong đó $c$ là nghiệm của
$$ \Phi \big( \sqrt n \, (c - 0.2) \big) - \Phi \big( \sqrt n \, (-c - 0.2) \big) = 0.05 . $$
Với $n = 100$, ta được $c = 0.0425$. Lực tại $\theta = 0$ là $0.329$. Vậy với hai loại viên thuốc có tác dụng như nhau, thí nghiệm này chỉ thành công một lần trong ba lần. Với $n = 200$, lực là $0.764$, và với $n = 400$, lực là $0.981$ (@fig:umpt-bioequivalence).
:::

::: figure fig:umpt-bioequivalence {fig=p7-umpt-bioequivalence width=0.8}
Lực của kiểm định tốt nhất cho giả thuyết $\lvert \theta \rvert \ge 0.2$ với $n = 100$ (đường chấm), $n = 200$ (đường nét đứt) và $n = 400$ (đường nét liền) giá trị chuẩn có phương sai $1$. Dải tô nhạt là giả thuyết đối. Cả ba đường cong đi qua các điểm $(\pm 0.2, 0.05)$ và nằm dưới $0.05$ ở ngoài dải.
:::

Cho $0 < \alpha < 1$. Bài toán ngược lại có giả thuyết $\theta_1 \le \theta \le \theta_2$ (kể cả khi $\theta_1 = \theta_2$) đối với phần còn lại của $\Theta$. Khi đó không có kiểm định UMP nào nếu $\Theta$ có các điểm ở cả hai phía của $[\theta_1, \theta_2]$. Lý do giống như của @prop:hyt-no-two-sided-ump. Tại một điểm $\theta' > \theta_2$, một kiểm định UMP phải tốt bằng kiểm định bác bỏ khi $T$ lớn và có kích thước $\alpha$ tại $\theta_2$. Khi đó dấu bằng trong @eq:umpt-gnp-identity buộc kiểm định UMP bác bỏ ở trên ngưỡng $C$ và không bác bỏ ở dưới ngưỡng. Trên $T = C$, chỉ xác suất bác bỏ trung bình của kiểm định này được xác định, nên lực của nó bằng lực của kiểm định một phía với mỗi $\theta$. Theo @lem:umpt-monotone, lực của nó tại một điểm $\theta'' < \theta_1$ nhỏ hơn $\alpha$, và kiểm định hằng $\alpha$ tốt hơn tại điểm đó.

::: check chk:umpt-one-sided
1. Cho $T$ nhận các giá trị $0, 1, 2$ với các xác suất $0.2, 0.5, 0.3$, và cho $w = 0.4$. Viết ra $\psi_a$ khi $a = 0$ và khi $a = 0.3$.
2. Trong @ex:umpt-bioequivalence, vì sao điều kiện tại $-0.2$ được thỏa mãn nếu điều kiện tại $0.2$ được thỏa mãn?
3. Một nghiên cứu với $n = 100$ không bác bỏ $\lvert \theta \rvert \ge 0.2$. Nghiên cứu này có chỉ ra rằng hai loại viên thuốc khác nhau không?
:::
