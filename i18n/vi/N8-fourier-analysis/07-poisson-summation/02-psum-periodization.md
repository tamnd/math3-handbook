---
title: "Tuần hoàn hóa"
source: content/N8-fourier-analysis/07-poisson-summation/02-psum-periodization.md
source_hash: "a784d3b7"
translator: agent
reviewed_by: ""
---

Hãy quấn đường thẳng quanh đường tròn. Các điểm cách nhau một số nguyên vòng rơi vào cùng một điểm, và các giá trị của chúng được cộng lại.

Chương này dùng đường tròn $\mathbb{R}/\mathbb{Z}$ có độ dài $1$, với biến $x$, vì khi đó các số nguyên là các điểm quan trọng. Các Chương 1 đến 4 dùng góc $\theta = 2\pi x$. Một hàm $F$ có chu kỳ $1$ là hàm $\theta \mapsto F(\frac{\theta}{2\pi})$ có chu kỳ $2\pi$, và $e^{in\theta}$ trở thành $e^{2\pi i n x}$. Theo @def:fser-fourier-coefficient hệ số thứ $k$ là
$$ c_k(F) = \int_0^1 F(x) e^{-2\pi i k x} \, dx , $$ {#eq:psum-coefficient}
và trung bình trên đường tròn là $\int_0^1 F$. Với phép đổi biến này, mọi định lý của các Chương 1 đến 4 áp dụng được cho các hàm có chu kỳ $1$. Trong các Mục 7.2 đến 7.6 ký hiệu $\hat f$ chỉ dùng cho phép biến đổi trên đường thẳng.

::: definition def:psum-periodization (Tuần hoàn hóa)
Cho $f \in L^1(\mathbb{R})$. Hàm gọi là **tuần hoàn hóa** của $f$ là hàm có chu kỳ $1$
$$ f_{\mathrm{per}}(x) = \sum_{n \in \mathbb{Z}} f(x + n) , $$ {#eq:psum-periodization}
xác định tại mọi $x$ mà chuỗi hội tụ tuyệt đối.
:::

::: lean def:psum-periodization
:::

Hàm hộp $f = \mathbf{1}_{[0, 1)}$ có $f_{\mathrm{per}} = 1$ khắp nơi: mỗi $x$ có đúng một $n$ với $x + n \in [0, 1)$. Hàm tam giác $\Lambda(x) = \max(1 - |x|, 0)$ cũng có $\Lambda_{\mathrm{per}} = 1$, vì với $0 \le x < 1$ hai số hạng khác không là $1 - x$ và $x$. Vậy các hàm khác nhau có thể có cùng tuần hoàn hóa.

@fig:psum-periodization cho thấy hai hàm Gauss có tích phân $1$. Với hàm rộng, hầu như không còn gì của hình dạng ban đầu. Mệnh đề tiếp theo nói cái gì còn lại: các giá trị của $\hat f$ tại các số nguyên.

::: figure fig:psum-periodization {fig=n8-psum-periodization width=0.95}
Hàm Gauss $f(x) = \frac1\sigma e^{-\pi x^2/\sigma^2}$ (nét đứt) và tuần hoàn hóa của nó (nét liền). (a) $\sigma = 0.2$: các bản tịnh tiến hầu như không chồng lên nhau, và $f_{\mathrm{per}}$ là một dãy các bướu rời nhau có chiều cao $5$. (b) $\sigma = 1$: các bản chồng lên nhau, và $f_{\mathrm{per}}$ nằm giữa $0.9136$ và $1.0864$.
:::

::: proposition prop:psum-periodization-coefficients (Các hệ số của một tuần hoàn hóa) {lean="none: Mathlib has Poisson summation for Schwartz functions but no periodization of an L1 function"}
Cho $f \in L^1(\mathbb{R})$.

1. Chuỗi @eq:psum-periodization hội tụ tuyệt đối với hầu hết mọi $x$, và $\int_0^1 |f_{\mathrm{per}}| \le \lVert f \rVert_1$.
2. Với mọi $k \in \mathbb{Z}$, $c_k(f_{\mathrm{per}}) = \hat f(k)$.
3. Giả sử $f$ liên tục và $|f(x)| \le C (1 + |x|)^{-1-\delta}$ với các $C, \delta > 0$ nào đó và mọi $x$. Khi đó chuỗi hội tụ tuyệt đối tại mọi $x$ và đều trên $[0, 1]$, và $f_{\mathrm{per}}$ liên tục.
:::

::: proof
Phần 1. Theo định lý Tonelli (@thm:fub-tonelli),
$$ \int_0^1 \sum_{n \in \mathbb{Z}} |f(x + n)| \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n+1} |f(y)| \, dy = \lVert f \rVert_1 < \infty . $$
Vậy tổng các giá trị tuyệt đối hữu hạn với hầu hết mọi $x$, và nó chặn $|f_{\mathrm{per}}|$.

Phần 2. Hàm $\sum_n |f(x + n)|$ khả tích trên $[0, 1]$ và chặn mọi tổng riêng. Theo sự hội tụ bị trội (@thm:mct-dominated) tổng và tích phân đổi chỗ được cho nhau. Vì $e^{-2\pi i k x} = e^{-2\pi i k (x + n)}$,
$$ c_k(f_{\mathrm{per}}) = \sum_{n \in \mathbb{Z}} \int_0^1 f(x + n) e^{-2\pi i k (x + n)} \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n+1} f(y) e^{-2\pi i k y} \, dy = \hat f(k) . $$

Phần 3. Với $0 \le x \le 1$ ta có $|x + n| \ge |n| - 1$, nên $|f(x + n)| \le C |n|^{-1-\delta}$ với $n \ne 0$. Các cận này có tổng hữu hạn. Chuỗi hội tụ đều trên $[0, 1]$, và một giới hạn đều của các hàm liên tục là liên tục. Phép tịnh tiến $x$ một số nguyên chỉ đánh số lại các số hạng, nên điều tương tự đúng trên mọi khoảng bị chặn.
:::

Chứng minh của phần 2 cần $e^{-2\pi i k x}$ có cùng giá trị tại $x$ và $x + n$, nên nó chỉ dùng được cho các tần số nguyên. Ở giữa các số nguyên, $\hat f$ bị mất: hàm hộp $\mathbf{1}_{[-1/2, 1/2]}$ và hàm tam giác $\Lambda$ có các biến đổi khác nhau, $\frac{\sin \pi\xi}{\pi\xi}$ và bình phương của nó, và chúng trùng nhau tại mọi số nguyên.

## Nhân nhiệt là dương

Mục 4.6 định nghĩa [[heat-kernel-circle|nhân nhiệt trên đường tròn]] bằng chuỗi Fourier của nó, $H_t(\theta) = \sum_n e^{-n^2 t} e^{in\theta}$. Chuỗi không cho thấy $H_t > 0$, và chứng minh ở đó đi qua phương trình truyền nhiệt. Phép tuần hoàn hóa cho thấy điều này ngay lập tức.

::: proposition prop:psum-heat-positive (Nhân nhiệt như một tổng các hàm Gauss) {lean="none: Mathlib has no heat kernel on the circle"}
Với $t > 0$ và mọi $\theta$ thực,
$$ H_t(\theta) = \sqrt{\frac{\pi}{t}} \, \sum_{k \in \mathbb{Z}} e^{-(\theta - 2\pi k)^2/(4t)} . $$ {#eq:psum-heat}
Nói riêng $H_t(\theta) > 0$.
:::

::: proof
Cho $g(x) = \sqrt{\pi/t} \; e^{-\pi^2 x^2/t}$. Đây là $\sqrt{\pi/t} \; e^{-\pi\delta x^2}$ với $\delta = \frac{\pi}{t}$, nên theo @thm:ftr-gaussian $\hat g(\xi) = \sqrt{\pi/t} \, \sqrt{t/\pi} \; e^{-t\xi^2} = e^{-t\xi^2}$. Theo @prop:psum-periodization-coefficients, $g_{\mathrm{per}}$ liên tục với các hệ số $e^{-k^2 t}$. Tổng của chúng hữu hạn, nên theo @thm:fser-absolute-convergence chuỗi Fourier của $g_{\mathrm{per}}$ hội tụ tới nó tại mọi điểm, và $g_{\mathrm{per}}(x) = \sum_k e^{-k^2 t} e^{2\pi i k x} = H_t(2\pi x)$. Đặt $x = \frac{\theta}{2\pi}$. Khi đó $\frac{\pi^2 (x + n)^2}{t} = \frac{(\theta + 2\pi n)^2}{4t}$, và $n = -k$ cho @eq:psum-heat. Mọi số hạng đều dương.
:::

Hàm Gauss $\frac{1}{\sqrt{4\pi t}} e^{-x^2/(4t)}$ là nhân nhiệt của đường thẳng (@exr:ftr-heat). Trên đường tròn, nhiệt đã đi vòng quanh $k$ lần được cộng lại, như @fig:psum-heat cho thấy. Thừa số lớn hơn $2\pi$ lần vì trung bình của $H_t$ trên đường tròn bằng $1$, chứ không phải tích phân của nó.

::: figure fig:psum-heat {fig=n8-psum-heat width=0.85}
Nhân nhiệt $H_1$ trên $[-\pi, \pi]$ (nét liền) như một tổng các hàm Gauss $\sqrt\pi \, e^{-(\theta - 2\pi k)^2/4}$ với $k = -1, 0, 1$ (nét đứt). Tại $\theta = 0$ hàm Gauss ở giữa cho $1.77245$ của $H_1(0) = 1.77264$. Tại $\theta = \pi$ hai hàm Gauss mỗi hàm cho $0.15031$, và cộng lại $H_1(\pi) = 0.30063$.
:::

Với $t$ lớn chuỗi Fourier cần ít số hạng, và với $t$ nhỏ thì tổng các hàm Gauss cần ít số hạng. Tại $t = 0.1$ và $\theta = \pi$ các số hạng của chuỗi Fourier có độ lớn lên đến $1$, và chúng triệt tiêu nhau thành một giá trị cỡ $10^{-10}$. Tổng các hàm Gauss cho giá trị này từ hai số hạng (@exr:psum-heat-small).

## Nhân Poisson

Cùng bước đó áp dụng cho mật độ Cauchy cho [[poisson-kernel|nhân Poisson]] của hình tròn. Với $y > 0$ cho $q_y(x) = \frac{y}{\pi(x^2 + y^2)}$, nhân Poisson của nửa mặt phẳng trên ở độ cao $y$. Nó là $\frac1y C(\frac xy)$ với mật độ Cauchy $C$, nên $\hat q_y(\xi) = e^{-2\pi y|\xi|}$ theo @ex:ftr-four và @prop:ftr-rules. Với $r = e^{-2\pi y}$ các hệ số của tuần hoàn hóa là $r^{|k|}$, chính là các hệ số của $P_r$ (@prop:fejr-poisson-good). Vậy, tại mọi $x$,
$$ \sum_{n \in \mathbb{Z}} \frac{y}{\pi \big( (x + n)^2 + y^2 \big)} = \sum_{k \in \mathbb{Z}} r^{|k|} e^{2\pi i k x} = \frac{1 - r^2}{1 - 2r \cos 2\pi x + r^2} . $$ {#eq:psum-poisson-kernel}
Ánh xạ $z \mapsto e^{2\pi i z}$ quấn nửa mặt phẳng quanh hình tròn bỏ đi tâm, và đưa độ cao $y$ thành bán kính $r$.

::: check chk:psum-periodization
1. Cho $f = \mathbf{1}_{[0, 5/2)}$. Tìm $f_{\mathrm{per}}$ trên $[0, 1)$, và kiểm tra $c_0(f_{\mathrm{per}}) = \hat f(0)$.
2. Cho $f \in L^1(\mathbb{R})$ và $g(x) = f(x - h)$. Biểu diễn $c_k(g_{\mathrm{per}})$ qua $\hat f(k)$.
3. Đặt $x = \frac12$ trong @eq:psum-poisson-kernel và cho $y \to \infty$. Giới hạn là gì, và vì sao?
:::
