---
title: "Tính ổn định"
source: content/N24-integral-equations/04-abel-radon/09-abeq-stability.md
source_hash: "734fc909"
translator: agent
reviewed_by: ""
---

Hai hàm $f$ có gần như cùng các tích phân trên các đường thẳng. Chúng có thể cách nhau bao xa? Với các hàm xuyên tâm, câu trả lời có từ @sec:abeq-loss: biến đổi theo đường thẳng là một tích phân cấp $\frac12$ theo biến $p^2$. Với mọi hàm, biến đổi Fourier cho một câu trả lời chính xác.

Với $f \in L^1(\mathbb{R}^2)$, ta dùng $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \cdot \xi} \, dx$ như trong N8. Một phép quay giữ nguyên độ đo của mặt phẳng, nên theo định lý Fubini, $Rf(\varphi, p)$ tồn tại với mọi $\varphi$ và hầu khắp $p$, và $\int |Rf(\varphi, p)| \, dp \le \lVert f \rVert_1$. Gọi $\hat g(\varphi, \sigma) = \int Rf(\varphi, p) \, e^{-2\pi i p \sigma} \, dp$ là biến đổi theo $p$. Các điểm của đường thẳng thỏa mãn $x \cdot \theta = p$, nên theo định lý Fubini,
$$ \hat g(\varphi, \sigma) = \int_{-\infty}^\infty \int_{-\infty}^\infty f(p\theta + t\theta^\perp) \, e^{-2\pi i \sigma p} \, dt \, dp = \hat f(\sigma \theta) . $$ {#eq:abeq-slice}
Vậy các tích phân trên mọi đường thẳng vuông góc với $\theta$ cho $\hat f$ trên đường thẳng đi qua 0 theo hướng $\theta$.

::: theorem thm:abeq-stability (Nửa đạo hàm) {lean="none: Mathlib không có biến đổi Radon"}
Cho $f \in L^1(\mathbb{R}^2) \cap L^2(\mathbb{R}^2)$.

1. Ta có
$$ \lVert f \rVert_2^2 = \int_0^\pi \int_{-\infty}^\infty |\sigma| \, |\hat g(\varphi, \sigma)|^2 \, d\sigma \, d\varphi . $$ {#eq:abeq-stability}
2. Cho $0 \le N_1 \le N_2 < \infty$, và giả sử $\hat f(\xi) = 0$ trừ khi $N_1 \le |\xi| \le N_2$. Đặt $\lVert Rf \rVert^2 = \int_0^\pi \int_{-\infty}^\infty |Rf(\varphi, p)|^2 \, dp \, d\varphi$. Khi đó
$$ \sqrt{N_1} \, \lVert Rf \rVert \le \lVert f \rVert_2 \le \sqrt{N_2} \, \lVert Rf \rVert . $$ {#eq:abeq-band}
:::

::: proof
*Phần 1.* Theo định lý Plancherel, $\lVert f \rVert_2^2 = \int |\hat f(\xi)|^2 \, d\xi$ (@thm:plch-plancherel). Trong tọa độ cực (@thm:cvar-polar), tích phân này là $\int_0^{2\pi} \int_0^\infty |\hat f(\sigma\theta)|^2 \, \sigma \, d\sigma \, d\varphi$. Với $\varphi$ nằm giữa $\pi$ và $2\pi$, ta viết điểm $\sigma\theta$ với góc $\varphi - \pi$ và với $-\sigma$ thay cho $\sigma$. Vậy tích phân này là $\int_0^\pi \int_{-\infty}^\infty |\hat f(\sigma\theta)|^2 \, |\sigma| \, d\sigma \, d\varphi$. Bây giờ dùng @eq:abeq-slice.

*Phần 2.* Cố định $\varphi$. Hàm $\hat g(\varphi, \cdot)$ liên tục và bằng 0 ở ngoài $[-N_2, N_2]$. Vậy hàm này thuộc $L^1$ và thuộc $L^2$. Theo công thức nghịch đảo (@thm:ftr-inversion), $Rf(\varphi, p) = \int \hat g(\varphi, \sigma) \, e^{2\pi i p \sigma} \, d\sigma$ với hầu khắp $p$. Theo định lý Plancherel, $\int |Rf(\varphi, p)|^2 \, dp = \int |\hat g(\varphi, \sigma)|^2 \, d\sigma$. Trong @eq:abeq-stability, thừa số $|\sigma|$ nằm giữa $N_1$ và $N_2$ ở những chỗ mà $\hat g \ne 0$. Từ đó có @eq:abeq-band.
:::

Phép lấy đạo hàm của $Rf$ theo $p$ nhân $\hat g(\varphi, \sigma)$ với $2\pi i \sigma$. Trong @eq:abeq-stability, chỉ có thừa số $|\sigma|^{1/2}$ đứng trước $\hat g$. Vậy phép nghịch đảo của $R$ làm mất nửa đạo hàm, giống như phép nghịch đảo của $J^{1/2}$. Một sai số trong dữ kiện gồm các tần số ở gần $N$ tăng lên theo thừa số $\sqrt N$.

::: example ex:abeq-wave (Một sóng mà ít đường thẳng nhìn thấy)
Cho $f(x) = e^{-\pi |x|^2} \cos 2\pi N x_1$ với $N > 0$. Đây là một sóng có $N$ chu kỳ trên mỗi đơn vị độ dài, và giá trị lớn nhất của sóng là 1. Biến đổi Fourier của sóng này là $\hat f(\xi) = \frac12 e^{-\pi |\xi - N e|^2} + \frac12 e^{-\pi |\xi + N e|^2}$ với $e = (1, 0)$. Theo @eq:abeq-slice và $|\sigma\theta - Ne|^2 = (\sigma - N \cos \varphi)^2 + N^2 \sin^2 \varphi$, ta được
$$ Rf(\varphi, p) = e^{-\pi p^2} \, e^{-\pi N^2 \sin^2 \varphi} \, \cos(2\pi N p \cos \varphi) . $$ {#eq:abeq-wave}
Chỉ các đường thẳng gần như song song với các đỉnh sóng mới nhìn thấy sóng, tức là khi $\varphi$ ở gần 0 hoặc $\pi$. Trên mọi đường thẳng khác, các đỉnh sóng và các đáy sóng triệt tiêu nhau.

| $N$ | 1 | 4 | 16 | 64 |
| --- | --- | --- | --- | --- |
| $\lVert f \rVert_2$ | 0.5005 | 0.5000 | 0.5000 | 0.5000 |
| $\lVert Rf \rVert$ | 0.5148 | 0.2503 | 0.1250 | 0.0625 |
| thương | 0.9722 | 1.9975 | 3.9997 | 8.0000 |

Thương $\frac{\lVert f \rVert_2}{\lVert Rf \rVert}$ gần với $\sqrt N$. Vậy cận @eq:abeq-band có cấp đúng.
:::

## Những hàm nào là các tích phân trên các đường thẳng?

Dữ kiện từ một máy quét có sai số, nên dữ kiện không phải đúng là các tích phân của một hàm trên các đường thẳng. Làm sao ta thấy được điều này? Một phép kiểm tra là @eq:abeq-even. Dưới đây là các phép kiểm tra khác.

::: proposition prop:abeq-moments (Mômen của các tích phân trên các đường thẳng) {lean="none: Mathlib không có biến đổi Radon"}
Cho $m \ge 0$ là một số nguyên, và cho $f$ là một hàm Borel với $\int (1 + |x|)^m |f(x)| \, dx < \infty$. Khi đó với mọi $\varphi$,
$$ \int_{-\infty}^\infty p^m \, Rf(\varphi, p) \, dp = \sum_{j=0}^m \binom mj \cos^{m-j} \varphi \, \sin^j \varphi \int_{\mathbb{R}^2} x_1^{m-j} x_2^j \, f(x) \, dx . $$ {#eq:abeq-moments}
:::

::: proof
Trên đường thẳng, ta có $p = x \cdot \theta$, và hàm $|x \cdot \theta|^m |f(x)| \le (1 + |x|)^m |f(x)|$ khả tích. Vậy theo định lý Fubini, vế trái là $\int (x \cdot \theta)^m f(x) \, dx$. Bây giờ $(x_1 \cos \varphi + x_2 \sin \varphi)^m$ là tổng của các số hạng $\binom mj (x_1 \cos \varphi)^{m-j} (x_2 \sin \varphi)^j$. Tích của mỗi số hạng này với $f$ khả tích.
:::

Vế phải là một đa thức thuần nhất bậc $m$ của $\cos \varphi$ và $\sin \varphi$. Với $m = 0$, đó là khối lượng toàn phần, và khối lượng này không phụ thuộc vào góc. Với $m = 1$, đó là hình chiếu của khối tâm, nhân với khối lượng.

::: definition def:abeq-moment-conditions (Điều kiện mômen) {lean="none: Mathlib không có biến đổi Radon"}
Cho $g$ là một hàm trên $\mathbb{R} \times \mathbb{R}$ sao cho $\int |p|^m |g(\varphi, p)| \, dp < \infty$ với mọi $\varphi$ và mọi số nguyên $m \ge 0$. Hàm này thỏa mãn các **điều kiện mômen cho biến đổi Radon** nếu với mỗi $m$ có một đa thức thuần nhất $P_m$ bậc $m$ của hai biến sao cho
$$ \int_{-\infty}^\infty p^m \, g(\varphi, p) \, dp = P_m(\cos \varphi, \sin \varphi) \qquad \text{với mọi } \varphi . $$ {#eq:abeq-moment-conditions}
:::

::: example ex:abeq-moments-disc (Hai phép kiểm tra đầu tiên)
Với hình tròn của @ex:abeq-off-center, khối lượng là $0.09 \pi = 0.2827$, và khối tâm là $(0.5, 0)$. Vậy với mọi góc, $\int Rf(\varphi, p) \, dp = 0.2827$ và $\int p \, Rf(\varphi, p) \, dp = 0.1414 \cos \varphi$. Nếu vật chuyển động trong lúc đo, thì đẳng thức thứ nhất vẫn đúng, nhưng nói chung đẳng thức thứ hai không còn đúng.
:::

Với các hàm trơn, hai loại phép kiểm tra này mô tả ảnh của biến đổi Radon một cách đầy đủ. Định lý này do Helgason và Donald Ludwig tìm ra [@helgason1965; @ludwig1966]. Cho $g$ khả vi vô hạn lần và có chu kỳ $2\pi$ theo $\varphi$. Giả sử mỗi đạo hàm của $g$ giảm nhanh hơn mọi lũy thừa của $\frac{1}{|p|}$, đều theo $\varphi$. Khi đó $g = Rf$ với một hàm Schwartz $f$ khi và chỉ khi $g(\varphi + \pi, -p) = g(\varphi, p)$ và $g$ thỏa mãn các điều kiện mômen. Ta đã chứng minh rằng các điều kiện này là cần. Chứng minh rằng chúng là đủ có trong [@natterer2001, Chương 2], và ta không dùng kết quả đó.

Các điều kiện mômen làm gì trong chứng minh ấy? Nếu $g$ có tính chẵn này, thì $\hat g(\varphi, \sigma)$ là một hàm của điểm $\sigma\theta$ với $\sigma \ne 0$, và hàm này phải là $\hat f$. Tại điểm 0, mọi góc gặp nhau. Các điều kiện mômen nói rằng hàm này trơn ở đó.

::: check chk:abeq-stability
1. Hàm $f(x - a)$ có các tích phân trên các đường thẳng là $Rf(\varphi, p - a \cdot \theta)$. Khi đó $\hat g(\varphi, \sigma)$ được nhân thêm thừa số nào? Công thức @eq:abeq-stability có thay đổi không?
2. Hàm $g(\varphi, p) = (1 + \cos 2\varphi) \, e^{-\pi p^2}$ có phải là hàm $Rf$ với một hàm Schwartz $f$ nào đó không?
3. Trong @ex:abeq-wave, giả sử đã biết các đường thẳng có $\varphi$ nằm giữa $5^\circ$ và $175^\circ$. Với $N = 16$, các tích phân trên những đường thẳng này lớn nhất là bao nhiêu?
:::
