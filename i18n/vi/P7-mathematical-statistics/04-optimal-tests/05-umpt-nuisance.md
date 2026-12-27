---
title: "Kiểm định khi có các tham số khác"
source: content/P7-mathematical-statistics/04-optimal-tests/05-umpt-nuisance.md
source_hash: "2dafc1ac"
translator: agent
reviewed_by: ""
---

Hai máy có hai trung bình chưa biết, và ta hỏi về tỉ số của chúng. Mục này loại bỏ tham số còn lại bằng một thống kê đủ, và chứng minh rằng ta không mất gì cả.

## Kiểm định đồng dạng

Cho $\omega$ là một tập tham số. Trong các ứng dụng, đó là biên chung của giả thuyết và giả thuyết đối.

::: definition def:umpt-similar (Kiểm định đồng dạng và cấu trúc Neyman)
Một kiểm định $\phi$ là một **kiểm định đồng dạng** (similar test) trên $\omega$ có kích thước $\alpha$ nếu $E_\theta \phi = \alpha$ với mọi $\theta \in \omega$. Cho $T$ là một thống kê đủ cho $\{P_\theta : \theta \in \omega\}$. Kiểm định này có **cấu trúc Neyman** đối với $T$ nếu $E(\phi \mid T) = \alpha$ hầu chắc chắn dưới mỗi $P_\theta$, $\theta \in \omega$.
:::

Vì $T$ là thống kê đủ, $E(\phi \mid T)$ là cùng một hàm của $T$ với mọi $\theta \in \omega$. Một kiểm định có cấu trúc Neyman là đồng dạng: chỉ cần lấy kỳ vọng theo $T$. Chiều ngược lại cần tính đầy đủ (@def:smod-complete).

::: theorem thm:umpt-neyman-structure (Cấu trúc Neyman và tính đầy đủ) {lean="none: Mathlib không có thống kê đủ hay thống kê đầy đủ"}
Cho $T$ là một thống kê đủ cho $\{P_\theta : \theta \in \omega\}$, và cho $0 < \alpha < 1$. Mọi kiểm định đồng dạng trên $\omega$ có kích thước $\alpha$ đều có cấu trúc Neyman đối với $T$ khi và chỉ khi $T$ đầy đủ bị chặn đối với họ này.
:::

::: proof
Giả sử $T$ đầy đủ bị chặn, cho $\phi$ là một kiểm định đồng dạng có kích thước $\alpha$, và đặt $\psi(T) = E(\phi \mid T)$ với $0 \le \psi \le 1$. Hàm $\psi - \alpha$ bị chặn, và $E_\theta (\psi(T) - \alpha) = 0$ với mọi $\theta \in \omega$. Vậy $\psi(T) = \alpha$ hầu chắc chắn với mọi $\theta$ này.

Giả sử $T$ không đầy đủ bị chặn. Khi đó có một hàm $f$ với $\lvert f \rvert \le 1$ và $E_\theta f(T) = 0$ với mọi $\theta \in \omega$, sao cho biến cố $f(T) \ne 0$ có xác suất dương với một $\theta \in \omega$ nào đó. Kiểm định $\phi = \alpha + \min(\alpha, 1 - \alpha) f(T)$ nhận giá trị trong $[0, 1]$ và là đồng dạng với kích thước $\alpha$. Nhưng $E(\phi \mid T) = \phi$ khác $\alpha$.
:::

## Mô hình

Trong phần còn lại của mục này, $\{P_{\theta, \zeta} : (\theta, \zeta) \in \Omega\}$ là một họ mũ như trong @thm:smod-conditional-family, với các mật độ
$$ \exp \big( \theta \, U(x) + \langle \zeta, T(x) \rangle - A(\theta, \zeta) \big) \, h(x) , \qquad U \in \mathbb{R}, \ T \in \mathbb{R}^k , $$ {#eq:umpt-nuisance-model}
và ta giả thiết rằng $\Omega \subseteq \mathbb{R} \times \mathbb{R}^k$ là *mở*. Ta chỉ hỏi về $\theta$. Gọi $I$ là tập mở gồm mọi $\theta$ xuất hiện trong $\Omega$. Theo @thm:smod-conditional-family, có các phân phối $\kappa_\theta(t, \cdot)$, $\theta \in I$, sao cho $\kappa_\theta(t, \cdot)$ là phân phối có điều kiện của $U$ khi biết $T = t$ dưới $P_{\theta, \zeta}$, với mỗi $\zeta$. Ở ngoài một tập không đáng kể các $t$, các phân phối này tạo thành một họ mũ với thống kê $u$ và tham số $\theta$.

Ta gọi $\phi(U, T)$ là một **kiểm định có điều kiện** nếu với mỗi $t$, hàm $u \mapsto \phi(u, t)$ được chọn làm một kiểm định cho họ $\kappa_\theta(t, \cdot)$, với cùng một mức $\alpha$ cho mỗi $t$. Cho $\theta_0$, hoặc $\theta_1 < \theta_2$, thuộc $I$. Bốn bài toán của các mục trước có các kiểm định có điều kiện sau:

| Giả thuyết | Bác bỏ khi | Điều kiện với hầu hết mọi $t$ |
| --- | --- | --- |
| (a) $\theta \le \theta_0$ | $u > c(t)$ | $E_{\theta_0}(\phi \mid t) = \alpha$ |
| (b) $\theta \le \theta_1$ hoặc $\theta \ge \theta_2$ | $c_1(t) < u < c_2(t)$ | $E_{\theta_1}(\phi \mid t) = E_{\theta_2}(\phi \mid t) = \alpha$ |
| (c) $\theta_1 \le \theta \le \theta_2$ | $u < c_1(t)$ hoặc $u > c_2(t)$ | $E_{\theta_1}(\phi \mid t) = E_{\theta_2}(\phi \mid t) = \alpha$ |
| (d) $\theta = \theta_0$ | $u < c_1(t)$ hoặc $u > c_2(t)$ | $E_{\theta_0}(\phi \mid t) = \alpha$, $E_{\theta_0}(U \phi \mid t) = \alpha E_{\theta_0}(U \mid t)$ |

Ở đây $E_\theta(\cdot \mid t)$ là kỳ vọng dưới $\kappa_\theta(t, \cdot)$. Tại một ngưỡng, kiểm định có thể bác bỏ với một xác suất phụ thuộc vào $t$. Trong mỗi trường hợp, giả thuyết đối là phần còn lại của $\Omega$. Với giả thuyết $\theta \ge \theta_0$, hãy thay $U$ và $\theta$ bằng $-U$ và $-\theta$. Khi đó kiểm định bác bỏ khi $u$ nhỏ.

::: theorem thm:umpt-umpu-nuisance (Các kiểm định không chệch tốt nhất khi có các tham số khác) {lean="none: Mathlib không có họ mũ nhiều tham số"}
Cho $\Omega$ là tập mở và $0 < \alpha < 1$. Với mỗi giả thuyết trong bốn giả thuyết, có một kiểm định có điều kiện $\phi^*(U, T)$ có dạng trong bảng, đo được theo $(u, t)$ và thỏa mãn các điều kiện. Mỗi kiểm định như vậy là UMPU với mức $\alpha$.
:::

Chứng minh có bốn bước.

1. Một kiểm định không chệch có xác suất bác bỏ $\alpha$ trên biên, và trong bài toán (d) còn có độ dốc $0$ tại đó.
2. Thống kê $T$ là đầy đủ trên biên. Vì vậy các phương trình này cũng đúng khi biết $T = t$.
3. Khi biết $T = t$, chỉ còn một tham số, và các định lý của hai mục trước cho kiểm định tốt nhất.
4. Lực là một trung bình theo $t$, nên kiểm định tốt nhất với mỗi $t$ là kiểm định tốt nhất.

::: proof
*Bước 1.* Chứng minh của @lem:umpt-power-slope cũng dùng được trong $\Omega$: theo @thm:smod-cumulants, hàm lực $\beta(\theta, \zeta)$ của mỗi kiểm định khả vi liên tục trong tập mở $\Omega$, với
$$ \partial_\theta \beta(\theta, \zeta) = E_{\theta, \zeta} \, U \phi - E_{\theta, \zeta} U \cdot E_{\theta, \zeta} \phi . $$
Cho $\theta_i$ là một trong các điểm $\theta_0, \theta_1, \theta_2$, và cho $(\theta_i, \zeta) \in \Omega$. Vì $\Omega$ mở, có các điểm $(\theta, \zeta) \in \Omega$ của giả thuyết và của giả thuyết đối mà $\theta$ gần $\theta_i$ tùy ý, hoặc chính $\theta_i$ thuộc giả thuyết. Vậy một kiểm định không chệch $\phi$ có $\beta(\theta_i, \zeta) = \alpha$. Trong bài toán (d), hàm $\beta(\cdot, \zeta)$ đạt cực tiểu tại $\theta_0$, nên độ dốc của nó tại đó là $0$.

*Bước 2.* Tập các $\zeta$ có $(\theta_i, \zeta) \in \Omega$ là mở và khác rỗng. Theo phần 2 của @thm:smod-conditional-family, các phân phối của $T$ với $\theta_i$ cố định là một họ mũ với tham số $\zeta$. Vậy $T$ là đầy đủ đối với chúng theo @thm:smod-full-rank-complete. Do đó Bước 1 cho $E_{\theta_i}(\phi \mid T) = \alpha$ hầu chắc chắn. Đó là cấu trúc Neyman. Trong bài toán (d), đặt $f(t) = E_{\theta_0}(U \phi \mid t) - \alpha \, E_{\theta_0}(U \mid t)$. Hàm này không nhất thiết bị chặn. Nhưng $U$ khả tích đối với mỗi $P_{\theta_0, \zeta}$ theo @thm:smod-cumulants, nên $f(T)$ khả tích, và $E_{\theta_0, \zeta} f(T) = E_{\theta_0, \zeta} U \phi - \alpha E_{\theta_0, \zeta} U = 0$ với mọi $\zeta$. Tính đầy đủ cho $f(T) = 0$ hầu chắc chắn. Ở đây chỉ có tính đầy đủ bị chặn thì không đủ. Mọi phân phối của $T$ trong mô hình có cùng các tập không đáng kể, nên cả hai phương trình đúng ở ngoài một tập không đáng kể.

*Bước 3.* Cặp $(U, T)$ là thống kê đủ. Vậy $E(\phi \mid U, T)$ là một kiểm định có cùng hàm lực với $\phi$, và ta có thể giả thiết rằng $\phi$ là một hàm của $(U, T)$. Cố định $t$ ở ngoài tập không đáng kể. Các phân phối $\kappa_\theta(t, \cdot)$ tạo thành một họ @eq:umpt-one-parameter trên $\mathbb{R}$ với thống kê $u$. Tập tham số tự nhiên của họ này chứa khoảng nhỏ nhất chứa $I$, và $\theta_0, \theta_1, \theta_2$ là các điểm trong của tập đó. Nếu $U$ không là hằng khi biết $T = t$ thì $\phi^*(\cdot, t)$ là một kiểm định tốt nhất trong mọi kiểm định thỏa mãn các phương trình của bảng. Trong (a), đây là @thm:umpt-generalized cho $\kappa_{\theta_0}(t, \cdot)$ đối với $\kappa_\theta(t, \cdot)$, trong (b) là @thm:umpt-equivalence, còn trong (c) và (d) là chứng minh của @thm:umpt-two-sided. Do đó với mỗi $\theta \in I$ thuộc giả thuyết đối,
$$ E_\theta(\phi \mid t) \le E_\theta(\phi^* \mid t) . $$ {#eq:umpt-slice}
Nếu $U$ là hằng khi biết $T = t$ thì cả hai vế bằng $\alpha$.

*Bước 4.* Cho $(\theta, \zeta) \in \Omega$ thuộc giả thuyết đối. Điểm $(\theta_0, \zeta)$ không nhất thiết thuộc $\Omega$, và ta không dùng nó. Lấy kỳ vọng của @eq:umpt-slice theo phân phối của $T$ ứng với $(\theta, \zeta)$, ta được $E_{\theta, \zeta} \phi \le E_{\theta, \zeta} \phi^*$. Với $\phi = \alpha$, điều này cho thấy lực của $\phi^*$ ít nhất bằng $\alpha$. Với $\theta$ thuộc giả thuyết, @lem:umpt-monotone trong (a), và chính các định lý nêu trên trong các trường hợp khác, cho $E_\theta(\phi^* \mid t) \le \alpha$, nên $\phi^*$ có mức $\alpha$. Do đó $\phi^*$ là không chệch, và là UMPU.

*Sự tồn tại.* Với mỗi $t$, dùng cửa sổ của @lem:umpt-constants cho phân phối $\kappa_{\theta_i}(t, \cdot)$, với $i = 1$ trong (b) và (c). Trong (b) và (c), hàm $g$ của bổ đề phụ thuộc vào $t$ qua một thừa số đo được theo $t$. Trong (c) và (d), cửa sổ có độ rộng $1 - \alpha$, và $\phi^* = 1 - \psi_a$. Trong (a), đó là cửa sổ cuối cùng có độ rộng $\alpha$. Trong các bài toán khác, gọi $a(t)$ là số $a$ nhỏ nhất sao cho phương trình thứ hai đúng. Ta chứng minh rằng $a(t)$ đo được. Hàm phân phối $F(u, t)$ của phân phối này đo được theo $t$ và liên tục phải theo $u$, nên đo được theo $(u, t)$. Hàm $F(u-, t)$ cũng vậy, do đó $\psi_a(u, t)$ đo được theo $(a, u, t)$. Theo bổ đề, số $G(a, t) = E \, g(U) \psi_a(U, t)$, với kỳ vọng ứng với $\kappa_{\theta_i}(t, \cdot)$, liên tục và không giảm theo $a$. Vậy $a(t) \le s$ khi và chỉ khi $G(s, t)$ ít nhất bằng giá trị mà ta cần. Đây là một tập đo được các $t$.
:::

::: example ex:umpt-machines (Câu trả lời cho hai máy)
Với hai số đếm Poisson độc lập, ta có $\theta = \ln (\lambda_1/\lambda_2)$, $\zeta = \ln \lambda_2$, $U = X$, $T = X + Y$ và $\Omega = \mathbb{R}^2$ (@ex:smod-two-poisson). Phân phối có điều kiện là phân phối nhị thức với xác suất $\frac{e^\theta}{1 + e^\theta}$. Vậy kiểm định của @ex:umpt-draw, được lập cho mỗi tổng $t$, là UMPU cho $\lambda_1 \ge \lambda_2$ đối với $\lambda_1 < \lambda_2$. Không có kiểm định không chệch nào, chẳng hạn một kiểm định dùng $X - Y$, có lực lớn hơn tại bất kỳ cặp $(\lambda_1, \lambda_2)$ nào thuộc giả thuyết đối (@fig:umpt-slices). Kiểm định hai phía bác bỏ khi $X \le 9$ và khi $X \ge 23$, còn tại $10$ và $22$ thì bác bỏ với xác suất $0.997$.
:::

::: figure fig:umpt-slices {fig=p7-umpt-slices width=0.8}
Mặt phẳng của $(U, T)$ cho hai máy, trong đó $U$ là số lần hỏng của máy thứ nhất và $T$ là tổng. Trên mỗi đường $T = t$, kiểm định một phía tốt nhất có kích thước $0.05$ bác bỏ tại các chấm đặc, và bác bỏ có rút thăm tại chấm rỗng. Ngưỡng phụ thuộc vào $t$. Hình vuông rỗng là quan sát $(10, 32)$. Không điểm nào có thể nằm dưới đường chấm $U = T$.
:::

::: check chk:umpt-nuisance
1. Với những $t$ nào, kiểm định một phía tốt nhất cho hai máy không bao giờ bác bỏ mà không rút thăm? Dùng $2^{-t}$.
2. Chứng minh dùng giả thiết $\Omega$ mở ở đâu? Nêu hai chỗ.
3. Cho $X$ có phân phối $N(m, \sigma^2)$ với cả hai tham số chưa biết. Kiểm định bác bỏ khi $X > 1.645$ có đồng dạng trên $\{(0, \sigma) : \sigma > 0\}$ không?
:::
