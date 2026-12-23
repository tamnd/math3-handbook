---
title: "Bổ đề Riemann-Lebesgue"
source: content/N8-fourier-analysis/01-fourier-series/05-fser-riemann-lebesgue.md
source_hash: "80ea20a9"
translator: agent
reviewed_by: ""
---

Độ trơn cho sự giảm dần với một tốc độ xác định. Khi hoàn toàn không có độ trơn, các hệ số vẫn dần tới $0$, nhưng không theo tốc độ xác định nào. Đây là **bổ đề Riemann-Lebesgue**. Riemann chứng minh điều này cho tích phân của ông năm 1854 [@riemann1867], và Lebesgue chứng minh cho tích phân của ông [@lebesgue1906].

::: theorem thm:fser-riemann-lebesgue (Bổ đề Riemann-Lebesgue)
Với mọi $f \in L^1(\mathbb{T})$,
$$ \hat f(n) \to 0 \qquad \text{as } |n| \to \infty . $$
:::

::: proof
Trước hết cho $f = \mathbf{1}_{[a, b]}$ trên $[-\pi, \pi]$, với $-\pi \le a < b \le \pi$. Với $n \ne 0$,
$$ \hat f(n) = \frac{1}{2\pi} \int_a^b e^{-i n \theta} \, d\theta = \frac{e^{-i n a} - e^{-i n b}}{2\pi i n} , \qquad |\hat f(n)| \le \frac{1}{\pi |n|} . $$
Do tính tuyến tính, $\hat s(n) \to 0$ với mỗi hàm bậc thang $s = \sum_i c_i \mathbf{1}_{[a_i, b_i]}$ trên $[-\pi, \pi]$.

Bây giờ cho $f \in L^1(\mathbb{T})$ và $\varepsilon > 0$. Thác triển $f|_{[-\pi, \pi]}$ bằng $0$ thành một hàm của $L^1(\mathbb{R})$. Theo @thm:lsp-dense, có một hàm bậc thang $s$ trên $\mathbb{R}$ với $\int_{\mathbb{R}} |f - s| < \varepsilon$. Hạn chế của nó trên $[-\pi, \pi]$ là một hàm bậc thang trên đó, và $\lVert f - s \rVert_1 < \varepsilon / 2\pi$ trong $L^1(\mathbb{T})$. Theo @eq:fser-coefficient-bound,
$$ |\hat f(n)| \le |\widehat{(f - s)}(n)| + |\hat s(n)| \le \lVert f - s \rVert_1 + |\hat s(n)| < \varepsilon $$
với mọi $|n|$ đủ lớn.
:::

::: lean thm:fser-riemann-lebesgue
:::

N1 đã chứng minh cùng khẳng định đó cho tích phân $\int_a^b f(x) \sin \lambda x \, dx$ của một hàm $f$ khả tích Riemann, với $\lambda \to \infty$ chạy qua các số thực (@exr:ftc-riemann-lebesgue). @exr:fser-riemann-lebesgue-translation cho một chứng minh thứ hai, từ tính liên tục của phép tịnh tiến.

@fig:fser-riemann-lebesgue cho thấy cơ chế. Trung bình của $f(\theta) \cos n\theta$ là phần thực của $\hat f(n)$ với $f$ thực. Khi $n$ tăng, $f$ thay đổi rất ít trên một chu kỳ của $\cos n\theta$, và các múi dương và âm triệt tiêu nhau.

::: figure fig:fser-riemann-lebesgue {fig=n8-fser-riemann-lebesgue width=0.95}
Hàm $e^{\theta/2} \cos n\theta$ trên $(-\pi, \pi)$ với $n = 1$, $5$ và $20$, nằm giữa các đường bao nét đứt $\pm e^{\theta/2}$. Các trung bình là $-0.2930$, $-0.01451$ và $0.000915$, tức các giá trị của $(-1)^n \sinh(\pi/2) / (2\pi (\frac14 + n^2))$.
:::

## Ánh xạ Fourier

Theo @eq:fser-coefficient-bound và bổ đề, ánh xạ $f \mapsto \hat f$ là một ánh xạ tuyến tính bị chặn
$$ L^1(\mathbb{T}) \to c_0(\mathbb{Z}) , \qquad \sup_n |\hat f(n)| \le \lVert f \rVert_1 , $$
vào không gian các dãy trên $\mathbb{Z}$ dần tới $0$ ở cả hai đầu, với chuẩn sup. N7 đã nghiên cứu ánh xạ này ở dạng thực, với các hệ số $a_k$ và $b_k$ (@prop:omap-fourier-not-onto). Ở đó N7 đã chứng minh rằng ánh xạ đi vào $c_0$, bằng lập luận ở trên, rằng nó là đơn ánh, và, nhờ định lý ánh xạ ngược bị chặn, rằng nó không là toàn ánh. Mục 1.7 cho một chứng minh thứ hai rằng nó là đơn ánh.

## Không có tốc độ giảm

::: example ex:fser-slow-decay (Các hệ số giảm chậm tùy ý)
Cho $\varepsilon_n > 0$ với $\varepsilon_n \to 0$. Chọn $n_1 < n_2 < \dots$ với $\varepsilon_{n_k} \le 2^{-k}$, và đặt
$$ f(\theta) = \sum_{k = 1}^{\infty} 2^{-k} e^{i n_k \theta} . $$
Tiêu chuẩn M, với các cận $2^{-k}$, cho thấy chuỗi hội tụ đều, nên $f$ liên tục trên $\mathbb{T}$. Lấy tích phân từng số hạng, như trong @prop:fser-poisson-coefficients, ta được $\hat f(n_k) = 2^{-k} \ge \varepsilon_{n_k}$ với mọi $k$. Vậy $|\hat f(n)| \ge \varepsilon_n$ với vô hạn $n$: không có dãy nào dần tới $0$ chặn được các hệ số của mọi hàm liên tục.
:::

::: check chk:fser-riemann-lebesgue
1. Tìm các hệ số của $\mathbf{1}_{[0, \pi/2]}$, và kiểm tra rằng chúng dần tới $0$.
2. Hàm $|\theta|^{-1/2}$ có thuộc $L^1(\mathbb{T})$ không? Bổ đề nói gì về các hệ số của nó?
3. Có $f \in L^1(\mathbb{T})$ nào với $\hat f(n) = 1$ với mọi $n$ không?
:::
