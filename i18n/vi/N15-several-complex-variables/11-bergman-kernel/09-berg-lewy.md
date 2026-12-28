---
title: "Một phương trình không có nghiệm"
source: content/N15-several-complex-variables/11-bergman-kernel/09-berg-lewy.md
source_hash: "ece847e9"
translator: agent
reviewed_by: ""
---

Cho $L = \frac{\partial}{\partial \bar z} - i z \frac{\partial}{\partial t}$ trên $\mathbb{C} \times \mathbb{R}$. Đây là trường @eq:berg-heisenberg của siêu mặt $\operatorname{Im} w = \lvert z \rvert^2$, với $t$ thay cho $\operatorname{Re} w$. Phương trình $L u = f$ là tuyến tính, các hệ số của phương trình là đa thức, và $L$ khác 0 tại mọi điểm. Đối với phương trình đơn giản hơn $\partial u / \partial \bar z = f$, có một nghiệm địa phương với mỗi $f$ trơn. Ta thử vế phải $f = t$. Ta tìm được
$$ u = \bar z t + \tfrac i2 z \bar z^2 , \qquad L u = t + i z \bar z - i z \bar z = t . $$ {#eq:berg-lewy-example}
Năm 1957, Hans Lewy phát hiện rằng đối với nhiều hàm trơn $f(t)$, phương trình không có nghiệm nào cả [@lewy1957].

::: theorem thm:berg-lewy (Lewy) {lean="none: thư viện không có định lý này"}
Cho $\psi$ là một hàm thực thuộc lớp $C^1$ trên một khoảng quanh $0$. Giả sử tồn tại một hàm $u$ thuộc lớp $C^1$ trên một lân cận của $0$ trong $\mathbb{C} \times \mathbb{R}$ sao cho
$$ \frac{\partial u}{\partial \bar z} - i z \, \frac{\partial u}{\partial t} = \psi'(t) . $$ {#eq:berg-lewy}
Khi đó $\psi$ giải tích thực ở gần $0$.
:::

::: proof
Giả sử $u$ thỏa mãn @eq:berg-lewy với $\lvert z \rvert^2 \le S$ và $\lvert t \rvert < \tau$. Ta lấy tích phân trên các đường tròn. Với $0 \le s \le S$ và $\lvert t \rvert < \tau$, đặt
$$ U(s, t) = \oint_{\lvert z \rvert = \sqrt s} u(z, t) \, dz = i \sqrt s \int_0^{2\pi} u(\sqrt s \, e^{i\theta}, t) \, e^{i\theta} \, d\theta . $$ {#eq:berg-circle-integral}
Khi đó $U$ và $\partial U / \partial t$ liên tục, và $U(0, t) = 0$. Theo @prop:cint-green và phương trình,
$$ U(s, t) = 2i \int_{\lvert z \rvert^2 < s} \frac{\partial u}{\partial \bar z} \, d\lambda = - 2 \int_{\lvert z \rvert^2 < s} z \, \frac{\partial u}{\partial t} \, d\lambda + 2 \pi i s \, \psi'(t) . $$
Trong tích phân cuối cùng, đặt $z = \sqrt\sigma \, e^{i\theta}$, nên $d\lambda = \frac12 \, d\sigma \, d\theta$. Tích phân theo $\theta$ là $-i \, \frac{\partial U}{\partial t}(\sigma, t)$, theo đạo hàm của @eq:berg-circle-integral theo $t$. Vậy
$$ U(s, t) = i \int_0^s \frac{\partial U}{\partial t}(\sigma, t) \, d\sigma + 2 \pi i s \, \psi'(t) , \qquad \frac{\partial U}{\partial s} = i \, \frac{\partial U}{\partial t} + 2 \pi i \, \psi'(t) . $$ {#eq:berg-lewy-ode}
Bây giờ đặt $V(s, t) = U(s, t) + 2 \pi \psi(t)$. Đây là một hàm thuộc lớp $C^1$ với $\frac{\partial V}{\partial s} = i \frac{\partial V}{\partial t}$. Đối với biến phức $\omega = t + i s$, đây là phương trình
$$ \frac{\partial V}{\partial \bar\omega} = \frac12 \Bigl( \frac{\partial V}{\partial t} + i \, \frac{\partial V}{\partial s} \Bigr) = 0 . $$
Vậy $V$ chỉnh hình theo $\omega$ trên hình chữ nhật $0 < s < S$, $\lvert t \rvert < \tau$. Hàm này liên tục cho đến tận cạnh $s = 0$, và ở đó có các giá trị thực $2 \pi \psi(t)$. Theo phần 2 của @thm:harm-schwarz-reflection, hàm này thác triển được thành một hàm chỉnh hình ở gần $0$. Do đó $\psi$ giải tích thực.
:::

@fig:berg-circles minh họa hai biến của chứng minh. Trong ví dụ @eq:berg-lewy-example, ta có $\psi = \frac12 t^2$, và chứng minh cho ta $V = \pi (t + is)^2$.

::: figure fig:berg-circles {fig=n15-berg-circles width=0.95 panels=2}
Bên trái: các đường tròn $\lvert z \rvert^2 = s$ mà trên đó ta lấy tích phân của $u(\cdot, t)$. Bên phải: mặt phẳng của $\omega = t + is$. Hàm $V$ chỉnh hình trên hình chữ nhật màu xám, và nhận giá trị thực trên cạnh $s = 0$.
:::

Vậy phương trình $L u = f$ không có nghiệm nào thuộc lớp $C^1$ ở gần $0$ nếu $f = \psi'$ với một hàm thực $\psi$ thuộc lớp $C^\infty$ mà không giải tích thực ở gần $0$. Một ví dụ là
$$ \psi(t) = e^{-1/t^2} , \qquad f(t) = \frac{2}{t^3} \, e^{-1/t^2} , \qquad \psi(0) = f(0) = 0 . $$ {#eq:berg-no-solution}
Mọi đạo hàm của $\psi$ tại $0$ đều bằng 0, nhưng $\psi \ne 0$. Nếu $f$ giải tích thực thì định lý Cauchy-Kovalevskaya (@thm:pcl-kovalevskaya) cho ta một nghiệm địa phương, vì khi viết $z = x + iy$, hệ số của $\partial / \partial x$ trong $L$ khác 0. Vậy các vế phải trơn và các vế phải giải tích thực cho kết quả khác nhau. Nguyên nhân là hoán tử $[L, \bar L] = 2i \, \partial / \partial t$, tức là dạng Levi. Đối với siêu mặt phẳng $\operatorname{Im} w = 0$, trường này là $\partial / \partial\bar z$, và khi đó với mỗi vế phải trơn đều có một nghiệm.

## Phức trên biên

Kohn và Rossi [@kohnrossi1965] đã biến các phương trình tiếp xúc thành một phức các toán tử $\bar\partial_b$ trên biên, song song với phức của $\bar\partial$. Đối với các hàm, $\bar\partial_b f = 0$ có nghĩa là $f$ là một hàm CR. Đối với hình cầu trong $\mathbb{C}^2$, phương trình $\bar\partial_b u = \alpha$ là một phương trình $L u = f$ với trường @eq:berg-sphere-field, và theo @thm:berg-lewy, phương trình này không phải lúc nào cũng giải được.

Bên trong miền, tình hình tốt hơn. Định lý của Kohn về bài toán $\bar\partial$-Neumann [@kohn1963; @kohn1964] phát biểu như sau. Cho $\Omega$ là một miền giả lồi mạnh với biên thuộc lớp $C^\infty$, và cho $\alpha$ là một dạng kiểu $(0, 1)$ với các hệ số trong $C^\infty(\overline\Omega)$ và $\bar\partial\alpha = 0$. Khi đó nghiệm $u$ của $\bar\partial u = \alpha$ có chuẩn nhỏ nhất trong $L^2(\Omega)$ thuộc $C^\infty(\overline\Omega)$. Với $\alpha = \bar\partial f$, nghiệm này là $f - P_\Omega f$. Vậy phép chiếu $P_\Omega$ ánh xạ $C^\infty(\overline\Omega)$ vào chính nó, như ta đã dùng trong Mục 11.5.

::: check chk:berg-lewy
1. Tìm một nghiệm của $L u = 1$.
2. Chứng minh dùng ở chỗ nào giả thiết $\psi$ là hàm thực?
3. Cho $\psi(t) = \lvert t \rvert^3$. Phương trình @eq:berg-lewy có nghiệm nào thuộc lớp $C^1$ ở gần điểm $(0, 1)$ không, và ở gần $(0, 0)$ không?
:::
