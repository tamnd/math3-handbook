---
title: "Bốn biến đổi, một khuôn mẫu"
source: content/N8-fourier-analysis/10-pontryagin-duality/01-pont-examples.md
source_hash: "4f98641e"
translator: agent
reviewed_by: ""
---

Một sóng trên đường thẳng là một hàm $e^{2\pi i x \xi}$, và một sóng trên đường tròn là $e_n(\theta) = e^{in\theta}$. Với một $\theta$ cố định, hàm $n \mapsto e^{in\theta}$ là một sóng trên $\mathbb{Z}$. Trên $\mathbb{Z}/N\mathbb{Z}$ các sóng là $\chi_k(j) = e^{2\pi i jk/N}$. Tất cả đều thỏa mãn một phương trình,
$$ \chi(x + y) = \chi(x) \, \chi(y) , \qquad |\chi(x)| = 1 . $$ {#eq:pont-wave}
Mỗi biến đổi lấy tích phân của $f$ nhân với liên hợp của một sóng:

| nhóm | phần tử | sóng | biến đổi của $f$ |
| --- | --- | --- | --- |
| đường tròn | $\theta$ | $e^{in\theta}$, $n \in \mathbb{Z}$ | $\frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-in\theta} \, d\theta$ |
| $\mathbb{R}$ | $x$ | $e^{2\pi i x\xi}$, $\xi \in \mathbb{R}$ | $\int_{\mathbb{R}} f(x) e^{-2\pi i x \xi} \, dx$ |
| $\mathbb{Z}$ | $n$ | $e^{in\theta}$, $\theta$ trên đường tròn | $\sum_{n} f(n) e^{-in\theta}$ |
| $\mathbb{Z}/N\mathbb{Z}$ | $j$ | $e^{2\pi i jk/N}$, $k \in \mathbb{Z}/N\mathbb{Z}$ | $\sum_{j} f(j) e^{-2\pi i jk/N}$ |

Phép lấy tích phân hoặc tổng trong cột cuối không đổi khi ta thay hàm bằng một tịnh tiến của nó, tức là thay $f$ bằng $f(\cdot - h)$. Thừa số đứng trước là một lựa chọn. Với $\frac{1}{2\pi}$ cả đường tròn có độ đo $1$. Trong hàng cuối ta đếm các điểm, còn Chương 9 lấy trung bình.

::: example ex:pont-decay (Một hàm trên bốn nhóm)
Lấy một hàm có đỉnh tại $0$.

1. Trên $\mathbb{R}$ cho $f(x) = e^{-|x|}$. Khi đó $\hat f(\xi) = \frac{1}{1 + 2\pi i \xi} + \frac{1}{1 - 2\pi i \xi} = \frac{2}{1 + 4\pi^2 \xi^2}$.
2. Trên $\mathbb{Z}$ cho $f(n) = 2^{-|n|}$. Hai chuỗi hình học cho
$$ \sum_{n \in \mathbb{Z}} 2^{-|n|} e^{-in\theta} = \frac{1}{1 - \frac12 e^{-i\theta}} + \frac{1}{1 - \frac12 e^{i\theta}} - 1 = \frac{3}{5 - 4\cos\theta} . $$ {#eq:pont-geometric}
3. Trên đường tròn cho $f(\theta) = \frac{3}{5 - 4\cos\theta}$. Theo @eq:pont-geometric các hệ số của nó là $\hat f(n) = 2^{-|n|}$, vì chuỗi hội tụ đều.
4. Trên $\mathbb{Z}/8\mathbb{Z}$ cho $f(j) = 2^{-|j|}$, với $|j|$ là khoảng cách từ $j$ đến $0$, nên $f$ có các giá trị $1, \frac12, \frac14, \frac18, \frac1{16}, \frac18, \frac14, \frac12$. Biến đổi là $\frac{45}{16}$ tại $k = 0$ và $\frac{5}{16}$ tại $k = 4$.
:::

Các mục 2 và 3 là cùng một cặp đọc theo hai chiều. Trong cả bốn trường hợp biến đổi là dương, và Mục 10.5 giải thích điều này nói gì về $f$.

Bốn hàng đặt ra cùng những câu hỏi, và ta trả lời chúng cho mọi nhóm cùng một lúc.

- Những nhóm nào có một tích phân bất biến? (Mục 10.2)
- Các sóng của $G$ có lập thành một nhóm với một tôpô, trên đó $\hat f$ được xác định, hay không? (Các Mục 10.3 và 10.4)
- Những hàm nào là biến đổi của các độ đo dương? (Mục 10.5)
- Thừa số nào đứng trong công thức nghịch đảo? (Mục 10.6)
- Các sóng của nhóm các sóng là gì? (Mục 10.7)

Chúng tôi dựng nhóm đối ngẫu và chứng minh bổ đề Riemann-Lebesgue cho mọi nhóm. Chúng tôi chứng minh định lý Bochner trên $\mathbb{R}^n$, công thức nghịch đảo và định lý Plancherel trong bốn trường hợp của bảng, và tính đối ngẫu cho các tích của những nhóm này. Các dạng tổng quát được phát biểu kèm nguồn.

::: check chk:pont-examples
1. Chứng tỏ rằng một hàm $\chi$ trên $\mathbb{Z}$ thỏa mãn @eq:pont-wave được xác định bởi $\chi(1)$.
2. Tính @eq:pont-geometric tại $\theta = 0$ và tại $\theta = \pi$.
3. Hàm $\cos 2\pi x \xi$, với một $\xi \ne 0$ cố định, có phải là một nghiệm của @eq:pont-wave trên $\mathbb{R}$ không?
:::
