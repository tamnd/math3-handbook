---
title: "Từ chuỗi đến tích phân"
source: content/N8-fourier-analysis/05-fourier-transform/01-ftr-examples.md
source_hash: "28151866"
translator: agent
reviewed_by: ""
---

Cho $f$ khả tích trên $\mathbb{R}$ và $L > 0$. Trên $[-\frac{L}{2}, \frac{L}{2}]$, chuỗi có chu kỳ $L$ của $f$ có các hệ số
$$ c_n = \frac{1}{L} \int_{-L/2}^{L/2} f(x) \, e^{-2\pi i n x / L} \, dx , \qquad n \in \mathbb{Z} . $$
Với $L = 2\pi$, đây là các hệ số $\hat f(n)$ của @def:fser-fourier-coefficient. Viết $F_L(\xi) = \int_{-L/2}^{L/2} f(x) e^{-2\pi i x \xi} \, dx$ với $\xi$ thực. Khi đó $L c_n = F_L(\frac{n}{L})$, và về mặt hình thức, với $|x| < \frac{L}{2}$, chuỗi có dạng
$$ f(x) = \sum_{n \in \mathbb{Z}} F_L\Big(\frac{n}{L}\Big) \, e^{2\pi i (n/L) x} \, \frac{1}{L} . $$ {#eq:ftr-riemann-sum}

Vế phải là một tổng Riemann với bước $\frac{1}{L}$. Khi $L \to \infty$, $F_L$ dần tới tích phân của $f(x) e^{-2\pi i x \xi}$ trên cả đường thẳng, và tổng gợi ra tích phân của hàm đó nhân với $e^{2\pi i x \xi}$ trên mọi $\xi$. Với $f(x) = e^{-|x|}$, cả hai đều tường minh. Phép tính ở phần 2 của @ex:ftr-four, trên $[0, \frac{L}{2}]$ thay cho $[0, \infty)$, cho
$$ L c_n = \big( 1 - (-1)^n e^{-L/2} \big) \, \frac{2}{1 + 4\pi^2 \xi^2} , \qquad \xi = \frac{n}{L} , $$
tức là đường cong của @fig:ftr-opening sai khác thừa số $1 - (-1)^n e^{-L/2}$. Fourier đã đi tới tích phân bằng một bước chuyển tương tự giữa tổng và tích phân. Mục 5.6 biến giới hạn của @eq:ftr-riemann-sum thành một định lý.

::: definition def:ftr-fourier-transform (Biến đổi Fourier)
Cho $f \in L^1(\mathbb{R}^n)$. Ta gọi **biến đổi Fourier** của $f$ là hàm trên $\mathbb{R}^n$
$$ \hat f(\xi) = \int_{\mathbb{R}^n} f(x) \, e^{-2\pi i x \cdot \xi} \, dx , \qquad \xi \in \mathbb{R}^n , $$ {#eq:ftr-transform}
trong đó $x \cdot \xi = x_1 \xi_1 + \dots + x_n \xi_n$.
:::

::: lean def:ftr-fourier-transform
:::

Tích phân hội tụ tuyệt đối với mọi $\xi$, vì $|e^{-2\pi i x \cdot \xi}| = 1$. Biến $\xi$ là tần số, và $\hat f(\xi)$ đo lượng sóng $e^{2\pi i x \cdot \xi}$ mà hàm $f$ chứa. Các hàm bằng nhau hầu khắp nơi có cùng biến đổi. Ta viết $\mathbf{1}_A$ cho hàm chỉ thị của một tập $A$.

::: example ex:ftr-four (Bốn biến đổi)
1. Cho $f = \mathbf{1}_{[-1/2, 1/2]}$. Khi đó $\hat f(0) = 1$, và với $\xi \ne 0$
$$ \hat f(\xi) = \int_{-1/2}^{1/2} e^{-2\pi i x \xi} \, dx = \frac{e^{\pi i \xi} - e^{-\pi i \xi}}{2\pi i \xi} = \frac{\sin \pi \xi}{\pi \xi} . $$
2. Cho $f(x) = e^{-|x|}$. Hai nửa đường thẳng cho hai tích phân liên hợp, nên
$$ \hat f(\xi) = 2 \operatorname{Re} \int_0^\infty e^{-(1 + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{1 + 2\pi i \xi} = \frac{2}{1 + 4\pi^2 \xi^2} . $$
3. Cho $f(x) = e^{-\pi x^2}$. Khi đó $\hat f(\xi) = e^{-\pi \xi^2}$, nên $f$ là biến đổi của chính nó. Mục 5.4 chứng minh điều này.
4. Cho $f(x) = \frac{1}{\pi (1 + x^2)}$, mật độ Cauchy. Theo @ex:res-cauchy-fourier với $a = -2\pi \xi$,
$$ \hat f(\xi) = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{e^{-2\pi i x \xi}}{1 + x^2} \, dx = e^{-2\pi |\xi|} . $$
:::

@fig:ftr-pairs vẽ bốn cặp này. Mỗi biến đổi tại $0$ là tích phân của hàm: $1$, $2$, $1$ và $1$. Biến đổi ở các phần 2 và 4 chính là các hàm ở phần 4 và 2, sai khác một phép đổi tỉ lệ. Đó là dấu hiệu đầu tiên của tính đối xứng mà Mục 5.6 chứng minh.

::: figure fig:ftr-pairs {fig=n8-ftr-pairs width=0.95}
Bốn hàm $f$ (nét liền) và các biến đổi $\hat f$ của chúng (nét đứt), trên $[-3, 3]$. (a) Hàm chỉ thị của $[-\frac12, \frac12]$ và $\frac{\sin \pi \xi}{\pi \xi}$. (b) $e^{-|x|}$ và $\frac{2}{1 + 4\pi^2 \xi^2}$. (c) $e^{-\pi x^2}$, biến đổi của chính nó, nên hai đường cong trùng nhau. (d) Mật độ Cauchy $\frac{1}{\pi (1 + x^2)}$ và $e^{-2\pi |\xi|}$.
:::

Bước nhảy của hàm chỉ thị hiện ra trong sự giảm chậm của biến đổi của nó, cỡ $\frac{1}{|\xi|}$. Góc của $e^{-|x|}$ cho sự giảm $\frac{1}{\xi^2}$, và hàm Gauss trơn cho một biến đổi giảm nhanh hơn mọi lũy thừa. Trên đường tròn, đây là quy tắc của Mục 1.4, và Mục 5.3 chứng minh nó trên $\mathbb{R}^n$.

Hằng số $2\pi$ trong số mũ là một lựa chọn. N5 đã tính các tích phân có dạng $\int f(x) e^{-i \xi x} \, dx$, tức là $\hat f(\frac{\xi}{2\pi})$ theo ký hiệu của @eq:ftr-transform. Chẳng hạn, @prop:res-gaussian-fourier cho $\int e^{-x^2} e^{-i \xi x} \, dx = \sqrt{\pi} \, e^{-\xi^2/4}$. Với $g(x) = e^{-x^2}$, điều này nói rằng $\hat g(\eta) = \sqrt{\pi} \, e^{-\pi^2 \eta^2}$, trong đó $\eta = \frac{\xi}{2\pi}$. Xác suất dùng $\int e^{itx} f(x) \, dx = \hat f(-\frac{t}{2\pi})$, và Mục 5.8 liên hệ hai cách viết. Lựa chọn của @eq:ftr-transform là lựa chọn của Stein và Shakarchi, và của Mathlib. Nó không đặt hằng số nào trước công thức nghịch đảo và làm cho $e^{-\pi x^2}$ là biến đổi của chính nó.

Phần ghi chú của N5 Chương 6 đã nói rằng các tích phân Fourier của chương đó sẽ trở lại trong N8, nơi phép biến đổi được nghiên cứu tổng quát. Các phần 3 và 4 của @ex:ftr-four là hai trong số đó, và Mục 5.7 dùng tích phân Dirichlet để nghịch đảo hàm hộp.

::: check chk:ftr-examples
1. Tính biến đổi của $\mathbf{1}_{[0, 1]}$ và kiểm tra giá trị của nó tại $0$.
2. Dùng @prop:res-gaussian-fourier để viết biến đổi của $e^{-x^2}$ theo ký hiệu của @eq:ftr-transform, và đối chiếu giá trị của nó tại $0$ với @thm:gaussian-integral.
3. Với $L = 4$, thừa số $1 - (-1)^n e^{-L/2}$ bằng $0.8647$ khi $n$ chẵn. Nó bằng bao nhiêu khi $n$ lẻ, và vì sao các điểm của @fig:ftr-opening lần lượt nằm dưới rồi nằm trên đường cong?
:::
