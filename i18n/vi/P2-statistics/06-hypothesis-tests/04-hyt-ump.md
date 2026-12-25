---
title: Kiểm định mạnh nhất đều
source: content/P2-statistics/06-hypothesis-tests/04-hyt-ump.md
source_hash: "1b99d774"
translator: agent
reviewed_by: ""
---

Bổ đề Neyman-Pearson so sánh hai phân phối đơn lẻ. Các giả thuyết đối thực tế là hợp: thuốc thứ hai thêm một ít giấc ngủ, nhưng thêm bao nhiêu thì chưa biết. Trong @ex:hyt-np-normal, kiểm định tốt nhất đối với $\mu = \mu_1$ không phụ thuộc vào $\mu_1$, nên một kiểm định là tốt nhất đối với mọi $\mu_1 > 0$ cùng lúc. Mục này đặt tên cho tính chất đó và tìm khi nào nó đúng.

::: definition def:hyt-ump (Kiểm định mạnh nhất đều)
Cho $\phi$ là một kiểm định ở mức $\alpha$ cho $H_0 : \theta \in \Theta_0$. Kiểm định $\phi$ là một **kiểm định mạnh nhất đều** ở mức $\alpha$ khi $E_\theta \phi(X) \ge E_\theta \psi(X)$ với mọi $\theta \in \Theta_1$ và mọi kiểm định $\psi$ ở mức $\alpha$.
:::

::: lean def:hyt-ump
:::

Ta viết tắt là kiểm định UMP. Một kiểm định UMP có lực lớn nhất trong các kiểm định ở mức $\alpha$ tại mỗi điểm của giả thuyết đối. Một kiểm định như vậy không nhất thiết tồn tại; khi nó tồn tại, việc chọn kiểm định đã được giải quyết.

## Tỉ số hợp lý đơn điệu

::: definition def:hyt-mlr (Tỉ số hợp lý đơn điệu)
Cho $\Theta \subseteq \mathbb R$. Họ $\{f_\theta : \theta \in \Theta\}$ có **tỉ số hợp lý đơn điệu** theo thống kê $T$ khi, với mọi $\theta < \theta'$, có một hàm không giảm $g$ nhận giá trị trong $[0, \infty]$ sao cho
$$ \frac{f_{\theta'}(x)}{f_\theta(x)} = g\bigl(T(x)\bigr) $$
với mọi $x$ mà tại đó $f_\theta(x)$ và $f_{\theta'}(x)$ không đồng thời bằng 0.
:::

::: lean def:hyt-mlr
:::

Tỉ số này cho biết $\theta'$ giải thích dữ liệu tốt hơn $\theta$ đến mức nào. Trong một họ có tỉ số hợp lý đơn điệu, một $T$ lớn hơn luôn ủng hộ tham số lớn hơn.

Mọi họ mũ một tham số của Chương 3 đều có tính chất này. Cho $f_\theta(x) = h(x) \exp\bigl(\eta(\theta) T(x) - A(\theta)\bigr)$ với $\eta$ tăng (@def:pest-exponential-family). Khi đó
$$ \frac{f_{\theta'}(x)}{f_\theta(x)} = \exp\Bigl(\bigl(\eta(\theta') - \eta(\theta)\bigr) T(x) - A(\theta') + A(\theta)\Bigr) , $$
tăng theo $T(x)$, vì $\eta(\theta') > \eta(\theta)$. Với $n$ lần rút độc lập, thống kê là $\sum_i T(x_i)$, thống kê đủ của họ. Vậy tham số $p$ của phân phối nhị thức, $\lambda$ của phân phối Poisson và trung bình của phân phối chuẩn đều có tỉ số hợp lý đơn điệu theo tổng của dữ liệu (@fig:hyt-mlr). Với cường độ của phân phối mũ, $\eta(\lambda) = -\lambda$ giảm, và thống kê là $-\sum_i x_i$.

::: figure fig:hyt-mlr {fig=p2-hyt-mlr width=1}
Các tỉ số hợp lý $\frac{f_\theta(x)}{f_{1/2}(x)}$ của phân phối nhị thức với $n = 10$, trên thang lôgarit, với $\theta = 0.6$, 0.7 và 0.8. Mỗi tỉ số tăng theo $x$; một $\theta$ lớn hơn cho một đường dốc hơn, đạt tới 110 tại $x = 10$ với $\theta = 0.8$.
:::

Một họ không nhất thiết phải là họ mũ. Với một mẫu từ phân phối đều trên $(0, \theta)$, $f_\theta(x) = \theta^{-n} \mathbf 1\{\max_i x_i \le \theta\}$ với các $x_i$ dương. Với $\theta < \theta'$, tỉ số là $(\frac{\theta}{\theta'})^n$ khi $\max_i x_i \le \theta$ và là $\infty$ khi $\theta < \max_i x_i \le \theta'$. Nó không giảm theo $T = \max_i x_i$.

::: theorem thm:hyt-karlin-rubin (Karlin-Rubin)
Cho họ có tỉ số hợp lý đơn điệu theo $T$, và kiểm định $H_0 : \theta \le \theta_0$ đối với $H_1 : \theta > \theta_0$ ở mức $\alpha \in (0, 1)$. Đặt
$$ \phi^*(x) = \begin{cases} 1 & \text{nếu } T(x) > c , \\ \gamma & \text{nếu } T(x) = c , \\ 0 & \text{nếu } T(x) < c , \end{cases} $$
với $c$ và $\gamma$ được chọn sao cho $E_{\theta_0} \phi^*(X) = \alpha$. Giả sử các hàm $g$ của @def:hyt-mlr hữu hạn tại $c$. Khi đó hàm lực của $\phi^*$ không giảm, và $\phi^*$ là một kiểm định UMP ở mức $\alpha$.
:::

::: proof
Các giá trị $c$ và $\gamma$ tồn tại theo lập luận của phần 1 của @thm:hyt-neyman-pearson, áp dụng cho phân phối của $T$ dưới $\theta_0$.

Cố định $\theta' < \theta''$, và cho $g$ là hàm không giảm với $\frac{f_{\theta''}}{f_{\theta'}} = g(T)$. Mở rộng $g$ thành một hàm không giảm trên toàn $\mathbb R$, và đặt $k = g(c)$. Nếu $g(T(x)) > k$ thì $T(x) > c$, vì $T(x) \le c$ sẽ cho $g(T(x)) \le g(c)$; nên $\phi^*(x) = 1$. Tương tự, $g(T(x)) < k$ cho $T(x) < c$ và $\phi^*(x) = 0$. Vậy $\phi^*$ có dạng của phần 2 của @thm:hyt-neyman-pearson cho cặp $\theta'$, $\theta''$, với kích thước $\alpha' = E_{\theta'} \phi^*$.

Trước hết, hàm lực. Kiểm định hằng $\phi \equiv \alpha'$ có kích thước $\alpha'$ dưới $\theta'$, và lực $\alpha'$ dưới $\theta''$. Phần 2 của bổ đề cho $E_{\theta''} \phi^* \ge \alpha' = E_{\theta'} \phi^*$. Vậy hàm lực $\beta$ không giảm, và kích thước của $\phi^*$ cho $H_0$ là $\sup_{\theta \le \theta_0} \beta(\theta) = \beta(\theta_0) = \alpha$.

Tiếp theo, tính chất UMP. Cho $\psi$ là một kiểm định ở mức $\alpha$ cho $H_0$, và cho $\theta_1 > \theta_0$. Khi đó $E_{\theta_0} \psi \le \alpha$, và phần 2 của bổ đề cho cặp $\theta_0$, $\theta_1$ cho $E_{\theta_1} \phi^* \ge E_{\theta_1} \psi$.
:::

::: lean thm:hyt-karlin-rubin
:::

Samuel Karlin và Herman Rubin nghiên cứu các họ có tỉ số hợp lý đơn điệu năm 1956, và định lý mang tên họ [@karlin1956]. Giả thiết $g$ hữu hạn tại $c$ chỉ loại bỏ các trường hợp biên, như họ phân phối đều, mà @exr:hyt-uniform-ump xử lý trực tiếp.

Trong một họ mũ, định lý cho kiểm định UMP của một giả thuyết một phía: bác bỏ khi thống kê đủ lớn. Với trung bình của phân phối chuẩn khi $\sigma$ đã biết, đó là kiểm định z của @prop:hyt-power-normal, giờ đây được biết là tốt nhất.

::: example ex:hyt-kenji-ump (Những chiếc xe của Kenji)
Kenji đếm được 12 xe trong mười khoảng một phút (@ex:cint-poisson-likelihood). Thành phố nói rằng cường độ nhiều nhất là 0.8 xe mỗi phút; Kenji nghĩ nó cao hơn. Trong mô hình Poisson, tổng $T$ có phân phối $\text{Poisson}(10\lambda)$, và họ này có tỉ số hợp lý đơn điệu theo $T$. Vậy kiểm định UMP của $H_0 : \lambda \le 0.8$ bác bỏ khi $T$ lớn, và giá trị p là
$$ P_{0.8}(T \ge 12) = \sum_{t \ge 12} e^{-8} \frac{8^t}{t!} = 0.112 . $$
Dữ liệu không bác bỏ khẳng định của thành phố ở mức 5 phần trăm. Kiểm định không ngẫu nhiên hóa ở mức 0.05 bác bỏ khi $T \ge 14$, với kích thước $P_{0.8}(T \ge 14) = 0.034$, vì $P_{0.8}(T \ge 13) = 0.064$ quá lớn. Lực của nó tại $\lambda = 1.2$ chỉ là $P_{1.2}(T \ge 14) = 0.318$: mười phút đếm xe không thể giải quyết câu hỏi này.
:::

## Giả thuyết đối hai phía

Với $H_0 : \mu = 0$ đối với $H_1 : \mu \ne 0$, không có kiểm định đơn lẻ nào là tốt nhất.

::: proposition prop:hyt-no-two-sided-ump (Không có kiểm định UMP đối với một giả thuyết đối hai phía)
Cho $X_1, \ldots, X_n$ độc lập với phân phối $\mathcal N(\mu, 1)$, và cho $0 < \alpha < 1$. Không có kiểm định UMP nào ở mức $\alpha$ của $H_0 : \mu = 0$ đối với $H_1 : \mu \ne 0$.
:::

::: proof
Cho $\phi^+$ bác bỏ khi $\sqrt n \bar X_n > z_\alpha$. Theo @ex:hyt-np-normal, nó là một kiểm định tốt nhất của $\mu = 0$ đối với $\mu = 1$, có kích thước $\alpha$. Giả sử $\phi$ là một kiểm định UMP. Khi đó $E_1 \phi \ge E_1 \phi^+$, và $\phi$ cũng là một kiểm định tốt nhất.

Ta chứng minh rằng $\phi = \phi^+$ hầu khắp nơi. Với $f_0$, $f_1$ là các mật độ ứng với $\mu = 0$ và $\mu = 1$, và $k$ như trong bổ đề, hàm $D = (\phi^+ - \phi)(f_1 - k f_0)$ không âm. Tích phân của nó là
$$ E_1 \phi^+ - E_1 \phi - k\,(\alpha - E_0 \phi) \le 0 , $$
vì $E_1 \phi \ge E_1 \phi^+$ và $E_0 \phi \le \alpha$. Vậy $D = 0$ hầu khắp nơi. Tập $\{f_1 = k f_0\}$ là một siêu phẳng $\{\bar x = c\}$, có độ đo 0, nên $\phi = \phi^+$ hầu khắp nơi.

Bây giờ so sánh tại $\mu = -1$. Lực của $\phi^+$ ở đó là $\Phi(-\sqrt n - z_\alpha) < \alpha$. Kiểm định $\phi^-$ bác bỏ khi $\sqrt n \bar X_n < -z_\alpha$ có kích thước $\alpha$ và lực $\Phi(\sqrt n - z_\alpha) > \alpha$ tại $\mu = -1$. Vậy $\phi = \phi^+$ không phải là tốt nhất tại $\mu = -1$, và $\phi$ không phải là một kiểm định UMP.
:::

::: lean prop:hyt-no-two-sided-ump
:::

Kiểm định z hai phía thông thường bác bỏ khi $\sqrt n |\bar X_n| > z_{\alpha/2}$. @fig:hyt-two-sided so sánh nó với hai kiểm định một phía. Tại $\delta = \sqrt n \mu = 2.5$, kiểm định phía trên có lực $\Phi(2.5 - 1.645) = 0.804$, và kiểm định hai phía có lực $\Phi(2.5 - 1.960) + \Phi(-2.5 - 1.960) = 0.705$. Kiểm định hai phía trả giá tại mỗi giả thuyết đối cho sự bảo vệ ở phía bên kia.

::: figure fig:hyt-two-sided {fig=p2-hyt-two-sided width=1}
Lực của ba kiểm định z có kích thước 0.05 của $\mu = 0$, theo $\delta = \sqrt n \mu$: kiểm định phía trên, kiểm định phía dưới và kiểm định hai phía. Ở mỗi phía, một kiểm định một phía thắng kiểm định hai phía, và kiểm định một phía còn lại có lực nhỏ hơn 0.05. Kiểm định hai phía không bao giờ tốt nhất, và cũng không bao giờ kém.
:::

Kiểm định hai phía là không chệch: lực của nó ít nhất bằng $\alpha$ tại mọi giả thuyết đối. P7 chứng minh rằng nó là tốt nhất trong các kiểm định không chệch.

::: check chk:hyt-ump
1. Chứng minh rằng họ các phân phối mũ với cường độ $\lambda$ có tỉ số hợp lý đơn điệu theo $T = -\sum_i x_i$. Kiểm định UMP của $H_0 : \lambda \le 1$ đối với $H_1 : \lambda > 1$ là gì?
2. Họ các phân phối Cauchy với vị trí $\theta$, $f_\theta(x) = \frac{1}{\pi(1 + (x - \theta)^2)}$, có tỉ số hợp lý đơn điệu theo $x$ không? Tính tỉ số với $\theta = 0$ và $\theta' = 1$ tại $x = 1$ và khi $x \to \infty$.
3. Trong @ex:hyt-kenji-ump, giá trị p là bao nhiêu nếu Kenji đếm được 15 xe?
:::
