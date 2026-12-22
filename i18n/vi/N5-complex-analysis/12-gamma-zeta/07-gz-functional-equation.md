---
title: Phương trình hàm
source: content/N5-complex-analysis/12-gamma-zeta/07-gz-functional-equation.md
source_hash: "851aeff3"
translator: agent
reviewed_by: ""
---

Riemann thác triển $\zeta$ lên toàn mặt phẳng trong công trình năm 1859 của ông [@riemann1859]. Ông đưa ra hai chứng minh, và mục này theo chứng minh thứ hai. Nó dùng một hàm theta và tích phân gamma, và nó cho phương trình hàm, liên hệ $\zeta(s)$ với $\zeta(1 - s)$.

## Hàm theta

::: definition def:gz-theta (Hàm theta)
Với $t > 0$, **hàm theta** là
$$ \theta(t) = \sum_{n = -\infty}^{\infty} e^{-\pi n^2 t} = 1 + 2 \sum_{n = 1}^{\infty} e^{-\pi n^2 t} . $$ {#eq:gz-theta}
:::

::: lean def:gz-theta
:::

Chuỗi hội tụ nhanh, và cùng chuỗi đó xác định một hàm chỉnh hình của $t$ trên nửa mặt phẳng $\operatorname{Re} t > 0$. Jacobi viết nó theo biến $\tau = it$, dưới dạng $\sum e^{\pi i n^2 \tau}$ với $\operatorname{Im} \tau > 0$. Khi $t \to \infty$, $\theta(t) \to 1$. Khi $t \to 0^+$ nó tăng, và kết quả tiếp theo cho biết tăng như thế nào.

::: proposition prop:gz-theta (Phép biến đổi của theta)
Với mọi $t > 0$,
$$ \theta\Big( \frac1t \Big) = \sqrt t \, \theta(t) . $$ {#eq:gz-theta-transform}
:::

::: lean prop:gz-theta
:::

Chứng minh dùng công thức tổng Poisson của giải tích Fourier, được chứng minh trong N8, và sự kiện rằng hàm Gauss $e^{-\pi x^2}$ là biến đổi Fourier của chính nó. Sự kiện thứ hai là một tích phân chu tuyến, và @exr:gz-theta-proof đưa ra các chi tiết. @fig:gz-theta minh họa đồng nhất thức này.

::: figure fig:gz-theta {fig=n5-gz-theta width=0.5}
Hàm theta $\theta(t)$ với $0.2 \le t \le 3$ (màu nhấn), hàm $\theta(1/t)$ (màu đậm), và các chấm tại các giá trị $\sqrt t \, \theta(t)$, nằm trên đường cong thứ hai. Hai đường cong cắt nhau tại $t = 1$, nơi $\theta(1) = \pi^{1/4}/\Gamma(\frac34) = 1.0864$.
:::

## Tích phân Riemann và phương trình hàm

Với $\operatorname{Re} s > 0$ và $n \ge 1$, phép đổi biến $u = \pi n^2 t$ trong @eq:gz-euler-integral cho
$$ \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \, \frac{1}{n^s} = \int_0^\infty e^{-\pi n^2 t} \, t^{s/2 - 1} \, dt . $$
Đặt $\psi(t) = \sum_{n \ge 1} e^{-\pi n^2 t} = \frac12 (\theta(t) - 1)$. Với $\operatorname{Re} s > 1$ ta cộng các đồng nhất thức này theo $n$. Tổng các tích phân của môđun là hữu hạn, nên có thể đổi chỗ tổng và tích phân, và
$$ \Lambda(s) = \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \, \zeta(s) = \int_0^\infty \psi(t) \, t^{s/2 - 1} \, dt . $$ {#eq:gz-riemann-integral}
Hàm $\Lambda$ là hàm zeta đầy đủ. @eq:gz-theta-transform cho $\psi(1/t) = \sqrt t \, \psi(t) + \frac12 (\sqrt t - 1)$. Đặt $t = 1/u$ trong phần tích phân trên $(0, 1)$, rồi dùng hệ thức này. Các số hạng với $\frac12 (\sqrt u - 1)$ cho tích phân bằng $\frac{1}{s - 1} - \frac1s$, và do đó
$$ \Lambda(s) = \frac{1}{s - 1} - \frac{1}{s} + \int_1^\infty \psi(t) \big( t^{s/2} + t^{(1 - s)/2} \big) \frac{dt}{t} . $$ {#eq:gz-lambda}
Với $t \ge 1$, $0 < \psi(t) \le \sum_{n \ge 1} e^{-\pi n t} \le 2 e^{-\pi t}$. Vậy tích phân cuối hội tụ với mọi $s$, đều trên các tập compact, và nó là một hàm nguyên của $s$, như trong chứng minh của @prop:gz-gamma-holomorphic.

::: theorem thm:gz-functional-equation (Phương trình hàm)
Hàm $\Lambda$ thác triển thành một hàm phân hình trên $\mathbb C$ chỉ có các cực điểm đơn tại $0$ và $1$, với các thặng dư $-1$ và $1$, và
$$ \Lambda(s) = \Lambda(1 - s) . $$ {#eq:gz-functional-equation}
Hàm zeta thác triển thành một hàm phân hình trên $\mathbb C$ có cực điểm duy nhất là cực điểm đơn tại $1$. Với mọi $s \ne 0, 1$,
$$ \zeta(1 - s) = 2 \, (2\pi)^{-s} \cos\Big( \frac{\pi s}{2} \Big) \, \Gamma(s) \, \zeta(s) . $$ {#eq:gz-asymmetric}
:::

::: proof
Vế phải của @eq:gz-lambda là phân hình trên $\mathbb C$ với các cực điểm như đã nêu. Nó không thay đổi khi thay $s$ bởi $1 - s$. Nó trùng với $\Lambda$ trên $\operatorname{Re} s > 1$, nên theo định lý đồng nhất (@thm:cif-identity) trên tập liên thông $\mathbb C \setminus \{0, 1\}$, nó là thác triển duy nhất của $\Lambda$.

Tiếp theo, $1/\Gamma$ là hàm nguyên theo @cor:gz-gamma-no-zeros, nên $\zeta(s) = \pi^{s/2} \Lambda(s) / \Gamma(\frac s2)$ là phân hình trên $\mathbb C$. Tại $s = 0$ cực điểm đơn của $\Lambda$ gặp cực điểm đơn của $\Gamma(\frac s2)$, nên $\zeta$ chỉnh hình ở đó. Cực điểm duy nhất của nó là tại $1$.

Với @eq:gz-asymmetric, viết @eq:gz-functional-equation thành $\zeta(1 - s) = \pi^{1/2 - s} \, \Gamma(\frac s2) \, \zeta(s) / \Gamma(\frac{1 - s}{2})$. Công thức phản xạ @eq:gz-reflection tại $z = \frac{1 - s}{2}$ cho $1/\Gamma(\frac{1 - s}{2}) = \Gamma(\frac{1 + s}{2}) \cos(\frac{\pi s}{2}) / \pi$. Sau đó @thm:gz-duplication tại $z = \frac s2$ cho $\Gamma(\frac s2) \Gamma(\frac{s + 1}{2}) = 2^{1 - s} \sqrt\pi \, \Gamma(s)$, và các thừa số kết hợp thành @eq:gz-asymmetric.
:::

::: lean thm:gz-functional-equation
:::

## Các giá trị tại các số nguyên

Tại $s = 0$, $\Lambda(s) \sim -\frac1s$ và $\Gamma(\frac s2) \sim \frac2s$, nên $\zeta(0) = -\frac12$. Tại $s = -2k$ với $k \ge 1$, hàm $1/\Gamma(\frac s2)$ có một không điểm đơn, và $\Lambda(-2k) = \Lambda(1 + 2k)$ hữu hạn và khác không. Vậy $\zeta$ có các không điểm đơn tại $-2, -4, -6$ và tại mọi số nguyên chẵn âm. Đây là các không điểm tầm thường. @fig:gz-zeta-real cho thấy chúng.

::: figure fig:gz-zeta-real {fig=n5-gz-zeta-real width=0.82}
(a) Hàm zeta trên đường thẳng thực từ $-10$ tới $10$, cắt tại $-3$ và $4$, với cực điểm tại $1$, $\zeta(0) = -\frac12$ và $\zeta(2) = \frac{\pi^2}{6} = 1.645$. (b) Các giá trị $100 \, \zeta(x)$ với $-10 \le x \le 0$, với các không điểm tầm thường tại $-2, -4, -6, -8$ và $-10$. Giữa hai không điểm, các giá trị cực trị nhỏ: $0.0092$ gần $-2.72$, $-0.0040$ gần $-4.94$, $0.0042$ gần $-7.08$ và $-0.0079$ gần $-9.17$.
:::

Tại các số nguyên chẵn $2k \ge 2$, các số Bernoulli của @prop:laur-bernoulli cho các giá trị. Với $|z| < 1$, khai triển mỗi số hạng của @eq:res-cot-series thành một chuỗi hình học:
$$ \pi \cot \pi z = \frac1z - 2 \sum_{k = 1}^{\infty} \zeta(2k) \, z^{2k - 1} . $$
So sánh các hệ số với @eq:laur-cot tại $\pi z$. Điều này cho
$$ \zeta(2k) = (-1)^{k + 1} \, \frac{2^{2k - 1} \pi^{2k}}{(2k)!} \, B_{2k} , $$ {#eq:gz-zeta-even}
nên $\zeta(2) = \frac{\pi^2}{6}$, $\zeta(4) = \frac{\pi^4}{90}$ và $\zeta(6) = \frac{\pi^6}{945}$.

::: proposition prop:gz-zeta-bernoulli (Zeta tại các số nguyên âm)
Với mọi số nguyên $n \ge 0$, với $B_1 = -\frac12$,
$$ \zeta(-n) = (-1)^n \, \frac{B_{n + 1}}{n + 1} . $$
:::

::: proof
Với $n = 0$ cả hai vế bằng $-\frac12$. Với $n \ge 2$ chẵn, cả hai vế bằng $0$, vì $B_{n + 1} = 0$ theo @prop:laur-bernoulli. Với $n = 2k - 1$ lẻ, đặt $s = 2k$ trong @eq:gz-asymmetric. Vì $\cos \pi k = (-1)^k$ và $\Gamma(2k) = (2k - 1)!$, @eq:gz-zeta-even cho $\zeta(1 - 2k) = -\frac{B_{2k}}{2k}$.
:::

::: lean prop:gz-zeta-bernoulli
:::

## Các không điểm khác nằm ở đâu

Với $\operatorname{Re} s > 1$, $\zeta(s) \ne 0$ theo @thm:gz-euler-product. Với $\operatorname{Re} s < 0$, $\Lambda(s) = \Lambda(1 - s) \ne 0$, vì $\Gamma$ và $\zeta$ không có không điểm tại $\frac{1 - s}{2}$ và $1 - s$. Vậy các không điểm duy nhất của $\zeta$ trong $\operatorname{Re} s < 0$ là các không điểm tầm thường. Mọi không điểm khác nằm trong dải tới hạn $0 \le \operatorname{Re} s \le 1$. Chúng là các không điểm của $\Lambda$, và $\Lambda(s) = \Lambda(1 - s)$ và $\Lambda(\bar s) = \overline{\Lambda(s)}$. Vậy các không điểm trong dải đối xứng qua trục thực và qua đường tới hạn $\operatorname{Re} s = \frac12$.

::: check chk:gz-functional-equation
1. Dùng @eq:gz-zeta-even và $B_8 = -\frac{1}{30}$ để tính $\zeta(8)$.
2. Dùng @prop:gz-zeta-bernoulli để tính $\zeta(-7)$.
3. Vì sao $\Lambda(\frac12 + it)$ thực với $t$ thực?
:::
