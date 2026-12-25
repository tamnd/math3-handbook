---
title: Nhân Poisson
source: content/N5-complex-analysis/08-harmonic/03-harm-poisson.md
source_hash: "a1b64df0"
translator: agent
reviewed_by: ""
---

Tính chất giá trị trung bình cho giá trị của một hàm điều hòa tại tâm của một đĩa từ các giá trị của nó trên mép. Một trung bình có trọng số cho giá trị tại mọi điểm của đĩa. Ta làm việc trên đĩa đơn vị $\mathbb{D} = D(0, 1)$; một phép đổi biến $z \mapsto a + Rz$ chuyển các kết quả sang mọi đĩa $D(a, R)$.

## Nhân và chuỗi của nó

Cho $u$ điều hòa trên một tập mở chứa $\bar{\mathbb{D}}$, và cho $c_n = \frac{1}{2\pi} \int_0^{2\pi} u(e^{it}) e^{-int} \, dt$ với $n \in \mathbb{Z}$. Chứng minh của @thm:harm-poisson-formula dưới đây cho thấy
$$ u(re^{i\theta}) = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} \qquad (0 \le r < 1) . $$ {#eq:harm-series}
Thay các tích phân của $c_n$ vào tổng này, và lấy tổng dưới dấu tích phân. Trọng số nhân với $u(e^{it})$ là một hàm của $r$ và $\theta - t$.

::: definition def:harm-poisson-kernel (Nhân Poisson)
Với $0 \le r < 1$ và $t \in \mathbb{R}$, **nhân Poisson** là
$$ P_r(t) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{int} = \frac{1 - r^2}{1 - 2r\cos t + r^2} . $$ {#eq:harm-kernel}
:::

::: lean def:harm-poisson-kernel
:::

Chuỗi hội tụ tuyệt đối, vì $|r^{|n|} e^{int}| = r^{|n|}$. Với $w = re^{it}$ nó bằng $1 + 2 \operatorname{Re} \sum_{n \ge 1} w^n = \operatorname{Re} \frac{1 + w}{1 - w}$. Nhân tử số và mẫu số với $1 - \bar w$:
$$ \frac{1 + w}{1 - w} = \frac{1 - |w|^2 + w - \bar w}{|1 - w|^2} , \qquad \operatorname{Re} \frac{1 + w}{1 - w} = \frac{1 - r^2}{1 - 2r \cos t + r^2} . $$
Vậy hai dạng trong @eq:harm-kernel trùng nhau. Với $z = re^{i\theta}$ và $\zeta = e^{it}$ điều này trở thành
$$ P_r(\theta - t) = \operatorname{Re} \frac{\zeta + z}{\zeta - z} = \frac{1 - |z|^2}{|\zeta - z|^2} . $$ {#eq:harm-kernel-complex}

::: proposition prop:harm-kernel-properties (Các tính chất của nhân) {lean="none: thư viện này chỉ có các cận của nhân, chưa có tích phân và giới hạn của nó"}
Cho $0 \le r < 1$.

1. $P_r(t) > 0$, $P_r(-t) = P_r(t)$, và $\frac{1 - r}{1 + r} \le P_r(t) \le \frac{1 + r}{1 - r}$, với các cận đạt được tại $t = \pi$ và $t = 0$.
2. $\frac{1}{2\pi} \int_{-\pi}^{\pi} P_r(t) \, dt = 1$.
3. Với mỗi $\delta \in (0, \pi)$, $\max_{\delta \le |t| \le \pi} P_r(t) \to 0$ khi $r \to 1$.
:::

::: proof
1. Tử số dương, và mẫu số là $|1 - re^{it}|^2 > 0$. Mẫu số nằm giữa $(1 - r)^2$ và $(1 + r)^2$, và $1 - r^2 = (1 - r)(1 + r)$.

2. Chuỗi hội tụ đều theo $t$, nên ta có thể lấy tích phân từng số hạng. Chỉ số hạng $n = 0$ có tích phân khác $0$.

3. Với $\delta \le |t| \le \pi$ ta có $1 - 2r\cos t + r^2 = (1 - r)^2 + 2r(1 - \cos t) \ge 2r(1 - \cos \delta)$. Vậy $P_r(t) \le (1 - r^2)/(2r(1 - \cos \delta))$, và đại lượng này tiến tới $0$.
:::

@fig:harm-poisson-kernel cho thấy nhân. Khi $r \to 1$ nó giữ trung bình $1$ và dồn khối lượng của nó về gần $t = 0$. Khi đó tích phân với $P_r$ chọn ra giá trị tại $t = 0$, và đây là nội dung của mục tiếp theo.

::: figure fig:harm-poisson-kernel {fig=n5-harm-poisson-kernel width=0.6}
Nhân Poisson $P_r(t)$ với $-\pi \le t \le \pi$ và $r = 0.5$, $0.8$ và $0.95$. Các đỉnh tại $t = 0$ là $3$, $9$ và $39$. Mỗi đường cong có trung bình $1$, và ở xa $t = 0$ các đường cong giảm về $0$ khi $r$ tăng.
:::

## Công thức Poisson

::: theorem thm:harm-poisson-formula (Công thức Poisson)
Cho $u$ điều hòa trên một tập mở chứa $\bar{\mathbb{D}}$. Khi đó với $0 \le r < 1$ và $\theta \in \mathbb{R}$,
$$ u(re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, u(e^{it}) \, dt . $$ {#eq:harm-poisson}
:::

::: proof
Tập mở chứa một đĩa $D(0, R)$ với $R > 1$, vì đĩa đóng là compact. Trên đĩa đó $u = \operatorname{Re} f$ với $f$ chỉnh hình (@thm:harm-conjugate-exists), và $f(z) = \sum_{n \ge 0} a_n z^n$ với $|z| < R$. Theo @eq:cif-coefficients trên đường tròn đơn vị, $a_n = \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) e^{-int} \, dt$. Với $n \ge 1$, định lý Cauchy cho đĩa (@thm:cint-cauchy-disc) cho
$$ \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) e^{int} \, dt = \frac{1}{2\pi i} \oint_{|\zeta| = 1} f(\zeta) \zeta^{n - 1} \, d\zeta = 0 . $$
Bây giờ $u = (f + \bar f)/2$. Vậy $c_n = a_n/2$ với $n \ge 1$, $c_0 = \operatorname{Re} a_0$ và $c_{-n} = \bar c_n$. Khi đó
$$ u(re^{i\theta}) = \operatorname{Re} \sum_{n \ge 0} a_n r^n e^{in\theta} = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} , $$
đó chính là @eq:harm-series. Thay các tích phân của $c_n$ vào:
$$ u(re^{i\theta}) = \sum_{n \in \mathbb{Z}} \frac{1}{2\pi} \int_0^{2\pi} r^{|n|} e^{in(\theta - t)} u(e^{it}) \, dt = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, u(e^{it}) \, dt . $$
Chuỗi của $P_r(\theta - t)$ hội tụ đều theo $t$, và $u$ bị chặn trên đường tròn, nên có thể đổi thứ tự tổng và tích phân.
:::

::: lean thm:harm-poisson-formula
:::

Tại $r = 0$ nhân bằng $1$, và công thức chính là tính chất giá trị trung bình. Với $r > 0$ công thức đặt trọng số lớn hơn cho các giá trị gần $e^{i\theta}$ và nhỏ hơn cho các giá trị ở xa.

Vế phải của @eq:harm-poisson có nghĩa với mọi hàm liên tục trên đường tròn. Ta viết một hàm liên tục trên đường tròn đơn vị dưới dạng một hàm liên tục $g$ trên $\mathbb{R}$ với chu kỳ $2\pi$, sao cho $g(t)$ là giá trị tại $e^{it}$.

::: definition def:harm-poisson-integral (Tích phân Poisson)
Cho $g$ liên tục trên $\mathbb{R}$ với chu kỳ $2\pi$. **Tích phân Poisson** của nó là hàm trên $\mathbb{D}$
$$ P[g](re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, g(t) \, dt . $$
:::

::: lean def:harm-poisson-integral
:::

Vậy @thm:harm-poisson-formula nói rằng $u = P[g]$ với $g(t) = u(e^{it})$. Theo @eq:harm-kernel-complex tích phân Poisson là một phần thực:
$$ P[g](z) = \operatorname{Re} H[g](z) , \qquad H[g](z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{e^{it} + z}{e^{it} - z} \, g(t) \, dt . $$ {#eq:harm-herglotz}
Hàm dưới dấu tích phân liên tục theo $(t, z)$ và chỉnh hình theo $z \in \mathbb{D}$. Theo @prop:cif-integral-holomorphic, $H[g]$ chỉnh hình trên $\mathbb{D}$, và do đó $P[g]$ điều hòa trên $\mathbb{D}$ theo @thm:harm-real-part.

Việc đổi thứ tự tổng và tích phân trong chứng minh có hiệu lực với mọi $g$ liên tục. Với $c_n = \frac{1}{2\pi} \int_0^{2\pi} g(t) e^{-int} \, dt$ nó cho
$$ P[g](re^{i\theta}) = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} . $$ {#eq:harm-poisson-series}

::: example ex:harm-poisson-cos (Hai tích phân Poisson)
1. Cho $g(t) = \cos t = \frac{1}{2}(e^{it} + e^{-it})$. Trong @eq:harm-poisson-series chỉ còn $n = \pm 1$, và $P[g](re^{i\theta}) = r\cos\theta = x$.
2. Cho $g(t) = \cos^2 t = \frac{1}{2} + \frac{1}{4}(e^{2it} + e^{-2it})$. Khi đó $P[g](re^{i\theta}) = \frac{1}{2} + \frac{1}{2} r^2 \cos 2\theta = \frac{1}{2} + \frac{1}{2}(x^2 - y^2)$.
:::

::: check chk:harm-poisson
1. Tính $P_{0.5}(0)$, $P_{0.5}(\pi/2)$ và $P_{0.5}(\pi)$.
2. Dùng @eq:harm-poisson với $u = 1$ để kiểm tra lại phần 2 của @prop:harm-kernel-properties.
3. Cho $u$ điều hòa gần $\bar{\mathbb{D}}$ với $0 \le u \le 1$ trên đường tròn. Chứng tỏ rằng $0 \le u \le 1$ trên $\mathbb{D}$ theo hai cách: bằng nguyên lý cực đại và bằng công thức Poisson.
:::
