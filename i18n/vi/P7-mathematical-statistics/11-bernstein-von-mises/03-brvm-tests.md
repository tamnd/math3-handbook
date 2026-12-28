---
title: "Các kiểm định tách tham số"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/03-brvm-tests.md
source_hash: "eb00a1c7"
translator: agent
reviewed_by: ""
---

Tham số $\theta_0$ là *tách biệt* nếu với mỗi $\varepsilon > 0$ có các hàm kiểm định $\psi_n = \psi_n(X_1, \ldots, X_n)$ sao cho
$$ E_{\theta_0} \psi_n \to 0 , \qquad \sup_{\lvert \theta - \theta_0 \rvert \ge \varepsilon} E_\theta (1 - \psi_n) \to 0 . $$ {#eq:brvm-separated}
Ở đây $\theta$ chạy trong $\Theta$, và cận trên đúng trên tập rỗng là $0$. Trong mục này, $r = \lvert \theta - \theta_0 \rvert$, $P_0 = P_{\theta_0}$ và $E_0 = E_{\theta_0}$.

::: lemma lem:brvm-tests (Từ kiểm định yếu đến kiểm định mạnh) {lean="none: cần tính khả vi theo trung bình bình phương"}
Giả sử $\theta_0$ là tách biệt.

1. Với mỗi $\varepsilon > 0$, tồn tại các kiểm định có sai lầm nhỏ theo hàm mũ đối với tập $\{ r \ge \varepsilon \}$.
2. Giả sử thêm rằng mô hình khả vi theo trung bình bình phương tại điểm trong $\theta_0$ với thông tin $I$ khả nghịch. Khi đó có một hằng số $c > 0$ với tính chất sau. Với mỗi dãy $M_n \to \infty$ có các kiểm định $\phi_n$ nhận giá trị trong $\{0, 1\}$ với $E_0 \phi_n \to 0$ sao cho với mọi $n$ đủ lớn
$$ E_\theta (1 - \phi_n) \le \exp ( {-c} \, n \min ( r^2, 1 ) ) \quad \text{nếu } r \ge \frac{M_n}{\sqrt n} . $$ {#eq:brvm-tests}
:::

Ở xa $\theta_0$, ta dùng một kiểm định cố định trên nhiều khối dữ liệu; ở gần $\theta_0$, ta dùng trung bình của hàm điểm (@fig:brvm-shells).

::: figure fig:brvm-shells {fig=p7-brvm-shells width=0.98 panels=2}
Chứng minh và một ví dụ. (a) Một tập tham số trong mặt phẳng. Hình cầu bán kính $M_n/\sqrt n$ được tô màu. Trong vành khăn, kiểm định dùng hàm điểm, còn ở ngoài bán kính $\delta$, nó dùng các khối. (b) Lôgarit của sai lầm loại hai cho $N(\theta, 1)$, $\theta_0 = 0$ và $n = 100$: giá trị chính xác của kiểm định bác bỏ khi $\lvert \bar X \rvert \ge 0.25$ (nét liền) và cận $-c \, n \min(\theta^2, 1)$ với $c = \frac18$ (nét đứt). Cận này đúng từ $0.29$ trở đi.
:::

::: proof
*Phần 1.* Theo @eq:brvm-separated, có một hàm $\psi = \psi_{k_0}$ với $E_0 \psi \le \frac14$, và với $E_\theta (1 - \psi) \le \frac14$ nếu $r \ge \varepsilon$. Với $n \ge k_0$, ta cắt dữ liệu thành $m = \lfloor n/k_0 \rfloor$ khối có độ dài $k_0$ và bỏ phần còn lại. Đặt $\phi_n = 1$ nếu trung bình các giá trị của $\psi$ trên các khối ít nhất bằng $\frac12$, và $\phi_n = 0$ nếu trái lại. Một sai lầm thuộc loại nào cũng có nghĩa là trung bình này cách kỳ vọng của nó ít nhất $\frac14$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), mỗi sai lầm không vượt quá $e^{-m/8} \le e^{-n/(16 k_0)}$, vì $m \ge n/(2k_0)$. Với $n < k_0$, đặt $\phi_n = 0$. Khi đó @eq:brvm-exponential đúng với $C = e$.

*Phần 2, ở gần $\theta_0$.* Gọi $s$ là hàm điểm tại $\theta_0$, đặt $s^L = s \, \mathbf{1} \{ \lvert s \rvert \le L \}$, và đặt $Y = s^L - E_0 s^L$. Ma trận $H = E_0 s^L s^{\mathsf T}$ tiến tới $I$ khi $L \to \infty$ theo định lý hội tụ trội. Vậy ta có thể cố định $L$ và $a > 0$ sao cho $\lvert H v \rvert \ge 2a \lvert v \rvert$ với mọi vectơ $v$. Ta khẳng định rằng với $h = \theta - \theta_0$
$$ E_\theta Y = H h + o( \lvert h \rvert ) , \qquad h \to 0 . $$ {#eq:brvm-cut-score}
Theo @eq:cgla-dqm, $\sqrt{p_\theta} - \sqrt{p_{\theta_0}} = \frac12 h^{\mathsf T} s \sqrt{p_{\theta_0}} + R$ với $\lVert R \rVert = o(\lvert h \rvert)$ trong $L^2(\mu)$. Ta nhân với $2 \sqrt{p_{\theta_0}}$ và cộng thêm bình phương của vế trái ban đầu; tích phân của bình phương này có cấp $\lvert h \rvert^2$. Kết quả là $p_\theta - p_{\theta_0}$. Vì $Y$ bị chặn và $E_0 Y = 0$,
$$ E_\theta Y = \int Y (p_\theta - p_{\theta_0}) \, d\mu = E_0 [ Y s^{\mathsf T} ] h + o(\lvert h \rvert) = H h + o(\lvert h \rvert) . $$
Bước cuối cùng dùng $E_0 s = 0$ (@prop:cgla-dqm-score).

Vậy có $\delta \in (0, 1]$ sao cho $\lvert E_\theta Y \rvert \ge a r$ với $r \le \delta$. Đặt $\phi_n' = 1$ nếu $\lvert P_n Y \rvert \ge \sqrt{M_n/n}$, và bằng $0$ nếu trái lại. Vì $E_0 \lvert Y \rvert^2 \le L^2$, bất đẳng thức Chebyshev cho ta $E_0 \phi_n' \le L^2/M_n \to 0$.

Bây giờ giả sử $\frac{M_n}{\sqrt n} \le r \le \delta$ và $M_n \ge 4/a^2$. Khi đó $\sqrt{M_n/n} \le r / \sqrt{M_n} \le \frac a2 r$. Nếu $\phi_n' = 0$ thì $\lvert P_n Y - E_\theta Y \rvert \ge \frac a2 r$, và ở một tọa độ nào đó hiệu này có độ lớn ít nhất $\frac{a r}{2 \sqrt k}$. Mỗi tọa độ của $Y$ luôn thuộc một khoảng có độ dài $2L$. Theo bất đẳng thức Hoeffding,
$$ E_\theta (1 - \phi_n') \le 2k e^{-2 c_1 n r^2} , \qquad c_1 = \frac{a^2}{16 k L^2} . $$
Ở đây $n r^2 \ge M_n^2 \to \infty$. Vậy với mọi $n$ đủ lớn, đều theo $\theta$, thừa số $2k$ không vượt quá $e^{c_1 n r^2}$, và sai lầm không vượt quá $e^{-c_1 n r^2}$.

*Phần 2, ở xa $\theta_0$.* Phần 1 với $\varepsilon = \delta$ cho ta các kiểm định $\phi_n''$ có các sai lầm không vượt quá $e^{-c_2 n}$ với mọi $n$ đủ lớn. Kiểm định $\phi_n = \max(\phi_n', \phi_n'')$ và số $c = \min(c_1, c_2)$ thỏa mãn khẳng định.
:::

::: example ex:brvm-exponents (Các số mũ cho kỳ vọng của phân phối chuẩn)
Cho $P_\theta = N(\theta, 1)$, $\theta_0 = 0$ và $\varepsilon = 1$. Kiểm định bác bỏ khi $\lvert \bar X \rvert \ge \frac12$ có sai lầm $2 \Phi(-\frac{\sqrt n}{2})$ tại $0$ và có sai lầm nhỏ hơn $\Phi(-\frac{\sqrt n}{2})$ tại các $\theta$ với $\lvert \theta \rvert \ge 1$. Với $n = 5$, sai lầm thứ nhất là $0.2636$; với $n = 6$, nó là $0.2207$. Vậy các khối có độ dài $k_0 = 6$, và chứng minh cho ta cận $e^{-n/48}$ nếu $n$ chia hết cho $6$. Bản thân kiểm định này có cận tốt hơn là $e^{-n/8}$.
:::

::: proposition prop:brvm-tests-exist (Hai trường hợp có kiểm định) {lean="none: không có trong Mathlib"}
Tham số $\theta_0$ là tách biệt trong mỗi trường hợp sau:

1. tập $\Theta$ là compact, và ánh xạ $\theta \mapsto P_\theta$ là đơn ánh và liên tục đối với $d_{TV}$;
2. mô hình là một họ mũ đủ hạng (@def:smod-exponential) với tham số tự nhiên của nó, và $\theta_0$ là một điểm trong của $\Theta$.
:::

::: proof
*Trường hợp 1.* Tập $B = \{ \theta \in \Theta : r \ge \varepsilon \}$ là compact. Cho $\theta_1 \in B$. Vì $P_{\theta_1} \ne P_0$, có một tập $F$ và một số $d > 0$ sao cho $P_{\theta_1}(F) = P_0(F) + 3d$. Lấy kiểm định bác bỏ khi tỉ lệ dữ liệu thuộc $F$ ít nhất bằng $P_0(F) + d$. Nếu $d_{TV}(P_\theta, P_{\theta_1}) < d$ thì $P_\theta(F) > P_0(F) + 2d$. Theo bất đẳng thức Hoeffding, các sai lầm tại $\theta_0$ và tại $\theta$ không vượt quá $e^{-2nd^2}$. Các $\theta$ này tạo thành một lân cận của $\theta_1$. Hữu hạn lân cận như vậy phủ $B$, và giá trị lớn nhất của các kiểm định tương ứng thỏa mãn @eq:brvm-separated.

*Trường hợp 2.* Cho $\varepsilon$ đủ nhỏ để hình cầu đóng bán kính $\varepsilon$ quanh $\theta_0$ là tập con của phần trong của $\Theta$. Đặt $\tau(\theta) = E_\theta T = \nabla A(\theta)$. Với một vectơ đơn vị $u$, đặt $\theta_u = \theta_0 + \varepsilon u$. Theo @thm:smod-cumulants,
$$ u^{\mathsf T} ( \tau(\theta_u) - \tau(\theta_0) ) = \int_0^\varepsilon u^{\mathsf T} \nabla^2 A(\theta_0 + t u) \, u \, dt > 0 . $$
Biểu thức này liên tục theo $u$, nên giá trị nhỏ nhất của nó trên mặt cầu đơn vị là một số $2d > 0$. Đặt $\phi_n = 1$ nếu $\lvert P_n T - \tau(\theta_0) \rvert \ge d$, và bằng $0$ nếu trái lại. Theo bất đẳng thức Chebyshev, $E_0 \phi_n \to 0$.

Cho $\theta = \theta_0 + r u \in \Theta$ với $r \ge \varepsilon$. Tỉ số hợp lý của $\theta$ so với $\theta_u$ là một hàm tăng $g$ của $Z = u^{\mathsf T} P_n T$ với $E_{\theta_u} g(Z) = 1$. Vậy khi đối số tăng, $g - 1$ lúc đầu không vượt quá $0$ và sau đó ít nhất bằng $0$, và với mọi số $z$
$$ P_\theta(Z \le z) - P_{\theta_u}(Z \le z) = E_{\theta_u} [ (g(Z) - 1) \mathbf{1} \{ Z \le z \} ] \le 0 . $$ {#eq:brvm-order}
Nếu $\phi_n = 0$ thì $Z \le u^{\mathsf T} \tau(\theta_0) + d \le u^{\mathsf T} \tau(\theta_u) - d$. Theo @eq:brvm-order và bất đẳng thức Chebyshev,
$$ E_\theta (1 - \phi_n) \le P_{\theta_u} ( Z \le E_{\theta_u} Z - d ) \le \frac{u^{\mathsf T} \nabla^2 A(\theta_u) \, u}{n d^2} . $$
Vế phải không vượt quá một hằng số chia cho $n$, đồng thời với mọi $u$.
:::

::: check chk:brvm-tests
1. Vì sao kiểm định cho các tham số ở xa dùng các khối mà không dùng hàm điểm?
2. Cho $\Theta = [0, 1)$, và cho $P_\theta$ là phân phối của một điểm có góc $2 \pi \theta$ trên một đường tròn cộng với một sai số ngẫu nhiên nhỏ. Vì sao $\theta_0 = 0$ không tách biệt?
:::
