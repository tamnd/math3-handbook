---
title: "Biến đổi của một hàm khả tích"
source: content/N8-fourier-analysis/05-fourier-transform/02-ftr-l1.md
source_hash: "43fc9346"
translator: agent
reviewed_by: ""
---

Các hệ số của một hàm khả tích trên đường tròn bị chặn bởi trung bình của giá trị tuyệt đối của nó và dần tới $0$ (@thm:fser-riemann-lebesgue). Điều tương tự đúng trên $\mathbb{R}^n$, với tính liên tục đều thay cho một dãy. Ta viết $\lVert f \rVert_1 = \int_{\mathbb{R}^n} |f|$.

::: theorem thm:ftr-riemann-lebesgue (Bổ đề Riemann-Lebesgue)
Cho $f \in L^1(\mathbb{R}^n)$. Khi đó $|\hat f(\xi)| \le \lVert f \rVert_1$ với mọi $\xi$, hàm $\hat f$ liên tục đều trên $\mathbb{R}^n$, và $\hat f(\xi) \to 0$ khi $|\xi| \to \infty$.
:::

::: proof
Cận đúng vì hàm dưới dấu tích phân của @eq:ftr-transform có môđun $|f|$. Phép biến đổi là tuyến tính, nên cận này cho $\sup_\xi |\hat f(\xi) - \hat g(\xi)| \le \lVert f - g \rVert_1$ với $f, g \in L^1(\mathbb{R}^n)$.

Với $\xi, h \in \mathbb{R}^n$,
$$ |\hat f(\xi + h) - \hat f(\xi)| \le \int_{\mathbb{R}^n} |f(x)| \, \big| e^{-2\pi i x \cdot h} - 1 \big| \, dx . $$
Vế phải không phụ thuộc vào $\xi$. Nó dần tới $0$ khi $h \to 0$ theo hội tụ bị trội (@thm:mct-dominated), với hàm trội $2 |f|$. Vậy $\hat f$ liên tục đều.

Cho $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ là một hộp. Tích phân của tích $\prod_j \mathbf{1}_{[a_j, b_j]}(x_j) e^{-2\pi i x_j \xi_j}$ tách ra theo @thm:fub-fubini, nên
$$ \widehat{\mathbf{1}_Q}(\xi) = \prod_{j=1}^{n} \int_{a_j}^{b_j} e^{-2\pi i x_j \xi_j} \, dx_j , \qquad \Big| \int_{a_j}^{b_j} e^{-2\pi i x_j \xi_j} \, dx_j \Big| \le \min\Big( b_j - a_j, \frac{1}{\pi |\xi_j|} \Big) . $$
Có một tọa độ với $|\xi_j| \ge |\xi| / \sqrt{n}$, nên $|\widehat{\mathbf{1}_Q}(\xi)| \le \frac{\sqrt n}{\pi |\xi|} \prod_{k \ne j} (b_k - a_k)$, và cận này dần tới $0$. Theo tính tuyến tính, $\hat s(\xi) \to 0$ với mọi hàm bậc thang $s$. Cho $\varepsilon > 0$. Các hàm bậc thang trù mật trong $L^1(\mathbb{R}^n)$ (@thm:lsp-dense), nên có $s$ với $\lVert f - s \rVert_1 < \varepsilon$. Khi đó $|\hat f(\xi)| \le \varepsilon + |\hat s(\xi)|$, và $\limsup_{|\xi| \to \infty} |\hat f(\xi)| \le \varepsilon$.
:::

::: lean thm:ftr-riemann-lebesgue
:::

Vậy $\hat f$ nằm trong không gian $C_0(\mathbb{R}^n)$ của các hàm liên tục dần tới $0$ ở vô cực. Bổ đề không cho tốc độ nào. Biến đổi $\frac{\sin \pi \xi}{\pi \xi}$ ở phần 1 của @ex:ftr-four dần tới $0$ cỡ $\frac{1}{\pi |\xi|}$, và @fig:ftr-riemann-lebesgue cho thấy điều đó chậm đến đâu. Nó không khả tích (@prop:lint-sinc), nên $\hat f$ không nhất thiết nằm trong $L^1$ khi $f$ nằm trong đó. @exr:ftr-slow-decay xây dựng các hàm khả tích có biến đổi giảm chậm hơn bất kỳ lũy thừa cho trước nào của $|\xi|$.

::: figure fig:ftr-riemann-lebesgue {fig=n8-ftr-riemann-lebesgue width=0.85}
Biến đổi $\frac{\sin \pi \xi}{\pi \xi}$ của hàm chỉ thị của $[-\frac12, \frac12]$ trên $[0, 10]$, cùng đường bao $\pm \frac{1}{\pi \xi}$ (nét đứt). Các không điểm là các số nguyên khác không. Tại $\xi = 9.5$, biến đổi vẫn có độ lớn $\frac{1}{9.5 \pi} \approx 0.0335$.
:::

Các quy tắc tiếp theo cho biết phép biến đổi phản ứng thế nào với các chuyển động của $\mathbb{R}^n$. Với một ma trận khả nghịch $A$, ta viết $A^{-\mathsf T}$ cho chuyển vị của $A^{-1}$.

::: proposition prop:ftr-rules (Phép tịnh tiến, phép điều biến và các ánh xạ tuyến tính)
Cho $f \in L^1(\mathbb{R}^n)$, cho $h, \eta \in \mathbb{R}^n$, và cho $A$ là một ma trận thực khả nghịch cỡ $n \times n$.

1. Nếu $g(x) = f(x - h)$ thì $\hat g(\xi) = e^{-2\pi i h \cdot \xi} \hat f(\xi)$.
2. Nếu $g(x) = e^{2\pi i x \cdot \eta} f(x)$ thì $\hat g(\xi) = \hat f(\xi - \eta)$.
3. Nếu $g(x) = f(A x)$ thì $\hat g(\xi) = |\det A|^{-1} \hat f(A^{-\mathsf T} \xi)$. Nói riêng, với $\delta > 0$, hàm $f(\delta x)$ có biến đổi $\delta^{-n} \hat f(\xi / \delta)$, và $f(-x)$ có biến đổi $\hat f(-\xi)$.
4. Hàm $\overline{f}$ có biến đổi $\overline{\hat f(-\xi)}$. Vậy nếu $f$ thực và chẵn thì $\hat f$ thực và chẵn.
:::

::: proof
Phần 1: thế $x = y + h$, theo tính bất biến tịnh tiến (@prop:lint-translation). Khi đó $e^{-2\pi i (y + h) \cdot \xi} = e^{-2\pi i h \cdot \xi} e^{-2\pi i y \cdot \xi}$. Phần 2: $e^{2\pi i x \cdot \eta} e^{-2\pi i x \cdot \xi} = e^{-2\pi i x \cdot (\xi - \eta)}$. Phần 3: thế $y = Ax$. Theo @thm:cvar-change-of-variables, $dy = |\det A| \, dx$, và $x \cdot \xi = A^{-1} y \cdot \xi = y \cdot A^{-\mathsf T} \xi$. Phép co giãn ứng với $A = \delta I$, và phép đối xứng ứng với $A = -I$. Phần 4: lấy liên hợp @eq:ftr-transform. Nếu $f$ thực và chẵn, các phần 3 và 4 cho $\hat f(\xi) = \hat f(-\xi) = \overline{\hat f(\xi)}$.
:::

::: lean prop:ftr-rules
:::

Phép tịnh tiến trở thành một pha, và phép điều biến trở thành phép tịnh tiến. Phép co giãn đổi độ rộng theo $x$ lấy độ rộng theo $\xi$. @fig:ftr-dilation cho thấy điều này với hàm Gauss ở phần 3 của @ex:ftr-four. Hàm $e^{-\pi x^2 / \delta^2}$ có biến đổi $\delta \, e^{-\pi \delta^2 \xi^2}$, nên một hàm hẹp có biến đổi rộng. Chương 11 phát biểu chính xác sự đánh đổi này thành nguyên lý bất định.

::: figure fig:ftr-dilation {fig=n8-ftr-dilation width=0.95}
(a) Các hàm Gauss $e^{-\pi x^2 / \delta^2}$ với $\delta = \frac12$ (nét liền) và $\delta = 2$ (nét đứt). (b) Các biến đổi $\delta \, e^{-\pi \delta^2 \xi^2}$ của chúng. Hàm hẹp có biến đổi thấp và rộng, cao $\frac12$, còn hàm rộng có biến đổi cao và hẹp, cao $2$. Mỗi biến đổi có tích phân $1$, là giá trị của hàm tại $0$.
:::

Một hàm $f$ trên $\mathbb{R}^n$ là xuyên tâm khi $f(x)$ chỉ phụ thuộc vào $|x|$ (@def:cvar-radial). Các phép quay không làm nó thay đổi, và phần 3 truyền điều này sang biến đổi.

::: proposition prop:ftr-radial (Các hàm xuyên tâm)
Cho $f \in L^1(\mathbb{R}^n)$ xuyên tâm. Khi đó $\hat f$ xuyên tâm.
:::

::: proof
Cho $A$ là một ma trận trực giao. Khi đó $|\det A| = 1$, $A^{-\mathsf T} = A$ và $f(Ax) = f(x)$, nên phần 3 của @prop:ftr-rules cho $\hat f(A \xi) = \hat f(\xi)$. Hai điểm bất kỳ với $|\xi| = |\xi'|$ thỏa mãn $\xi' = A\xi$ với một ma trận trực giao $A$ nào đó, nên $\hat f(\xi') = \hat f(\xi)$.
:::

::: lean prop:ftr-radial
:::

::: check chk:ftr-l1
1. Dùng phần 1 của @prop:ftr-rules để tìm biến đổi của $\mathbf{1}_{[0, 1]}$ từ phần 1 của @ex:ftr-four.
2. Tìm biến đổi của $e^{-|x|} \cos(2\pi x)$ bằng phần 2 của @prop:ftr-rules.
3. Cho $f \in L^1(\mathbb{R}^2)$ với $f(x_1, x_2) = f(x_2, x_1)$. Hàm $\hat f$ có tính đối xứng nào?
:::
