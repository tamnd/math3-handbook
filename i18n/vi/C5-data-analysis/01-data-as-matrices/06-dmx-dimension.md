---
title: "Lời nguyền của số chiều"
source: content/C5-data-analysis/01-data-as-matrices/06-dmx-dimension.md
source_hash: "3274ce01"
translator: agent
reviewed_by: ""
---

Những con chim cánh cụt sống trong $\mathbb{R}^4$, một ảnh chữ số trong $\mathbb{R}^{64}$, và một hồ sơ biểu hiện gen trong $\mathbb{R}^{20000}$. Các hình vẽ trên mặt phẳng dẫn dắt cách ta nghĩ về khoảng cách, và trong số chiều cao, một vài hình dung như vậy là sai. R. Bellman gọi rắc rối này là **lời nguyền của số chiều** [@bellman1961]. Ông muốn nói rằng một lưới có 10 điểm dọc theo mỗi trục có $10^d$ điểm, nên để lấp đầy một không gian bằng dữ liệu cần một số lượng đối tượng tăng theo hàm mũ của $d$. Mục này chỉ ra thêm hai bộ mặt của lời nguyền.

## Phần lớn hình lập phương nằm ở các góc

Cho $V_d$ là thể tích của quả cầu đơn vị trong $\mathbb{R}^d$. Quả cầu nằm gọn trong hình lập phương $[-1, 1]^d$, có thể tích $2^d$.

::: proposition prop:dmx-ball-volume (Quả cầu trong hình lập phương)
Thể tích của quả cầu đơn vị trong $\mathbb{R}^d$ là
$$ V_d = \frac{\pi^{d/2}}{\Gamma(d/2 + 1)} , $$
với [[gamma-function|hàm gamma]] $\Gamma$. Tỷ phần $V_d / 2^d$ của hình lập phương $[-1, 1]^d$ nằm trong quả cầu giảm về 0 khi $d \to \infty$, và $V_d \to 0$ cũng vậy.
:::

::: lean prop:dmx-ball-volume
:::

@exr:dmx-ball-volume chứng minh công thức bằng quy nạp theo $d$ và các giới hạn bằng công thức Stirling. Các tỷ phần là 0.785 trong mặt phẳng, 0.524 trong không gian, 0.164 với $d = 5$, 0.0025 với $d = 10$ và $2.5 \times 10^{-8}$ với $d = 20$. Một điểm được rút đều từ hình lập phương trong $\mathbb{R}^{20}$ hầu như không bao giờ rơi vào quả cầu. Nó nằm gần biên và lệch về một góc, và một góc cách tâm một khoảng $\sqrt{d}$ trong khi các mặt chỉ cách tâm một khoảng 1.

## Các khoảng cách tập trung lại

Bộ mặt thứ hai liên quan đến khoảng cách giữa các điểm ngẫu nhiên. Trong số chiều cao, mọi khoảng cách đó đều gần bằng nhau.

::: theorem thm:dmx-distance-concentration (Sự tập trung của khoảng cách) {lean="none: Mathlib has the laws of large numbers for one sequence, but not the limit in the dimension of the ratio of the largest and the smallest of n distances, with new coordinates for each d"}
Cho $\xi$ là một biến ngẫu nhiên có phương sai $\sigma^2 > 0$ và $\operatorname{E} \xi^4 < \infty$. Với mỗi $d$, cho $q$ và $x_1, \ldots, x_n$ là các vectơ ngẫu nhiên độc lập trong $\mathbb{R}^d$ mà $(n + 1)d$ tọa độ của chúng là các bản sao độc lập của $\xi$. Cho $D_{\max}$ và $D_{\min}$ là khoảng cách lớn nhất và nhỏ nhất trong các khoảng cách $\lVert x_i - q \rVert_2$. Khi đó với $n$ cố định và mọi $\varepsilon > 0$,
$$ \lim_{d \to \infty} P\Big( \frac{D_{\max}}{D_{\min}} > 1 + \varepsilon \Big) = 0 . $$
:::

::: proof
Kế hoạch: mỗi bình phương khoảng cách chia cho $d$ là trung bình của $d$ số hạng độc lập, nên nó gần giá trị kỳ vọng của nó theo bất đẳng thức Chebyshev, và một cận hợp xử lý cả $n$ khoảng cách cùng một lúc.

Cố định $i$ và viết $\lVert x_i - q \rVert_2^2 = \sum_{k = 1}^{d} y_k$ với $y_k = (x_{ik} - q_k)^2$. Các $y_k$ độc lập, có phân phối của $(\xi - \xi')^2$ với $\xi'$ là một bản sao độc lập. Trung bình của chúng là $\operatorname{E}(\xi - \xi')^2 = 2\sigma^2$. Vì $(a - b)^4 \le 8(a^4 + b^4)$, phương sai $\tau^2$ của chúng không vượt quá $\operatorname{E}(\xi - \xi')^4 \le 16 \operatorname{E} \xi^4 < \infty$. Trung bình $\frac1d \sum_k y_k$ có kỳ vọng $2\sigma^2$ và phương sai $\tau^2/d$. Cho $\delta > 0$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality),
$$ P\Big( \Big\lvert \frac{\lVert x_i - q \rVert_2^2}{d} - 2\sigma^2 \Big\rvert \ge \delta \Big) \le \frac{\tau^2}{d \delta^2} . $$
Xác suất để điều này xảy ra với ít nhất một trong $n$ điểm không vượt quá $n \tau^2/(d \delta^2)$. Ngoài biến cố này, với $\delta < 2\sigma^2$, mọi bình phương khoảng cách nằm giữa $d(2\sigma^2 - \delta)$ và $d(2\sigma^2 + \delta)$, nên
$$ \frac{D_{\max}}{D_{\min}} \le \sqrt{\frac{2\sigma^2 + \delta}{2\sigma^2 - \delta}} . $$
Với $\varepsilon$ cho trước, chọn $\delta$ đủ nhỏ để vế phải không vượt quá $1 + \varepsilon$. Khi đó $P(D_{\max}/D_{\min} > 1 + \varepsilon) \le n \tau^2/(d \delta^2)$, và đại lượng này dần về 0 khi $d \to \infty$.
:::

Chứng minh cho nhiều hơn giới hạn. Với các tọa độ phân phối đều trên $[0, 1]$, $2\sigma^2 = \frac16$ và $\tau^2 = \frac{7}{180}$, nên các bình phương khoảng cách chia cho $d$ có độ phân tán tương đối $\sqrt{7/180}/(1/6)/\sqrt{d} \approx 1.18/\sqrt{d}$. Tỷ số tiến tới 1 với tốc độ $1/\sqrt{d}$. Cận này cũng cho phép $n$ tăng, miễn là $n/d \to 0$, và @exr:dmx-distance-concentration cải thiện điều này. @fig:dmx-concentration cho thấy một mô phỏng.

::: figure fig:dmx-concentration {fig=c5-dmx-concentration width=0.85}
Tỷ số giữa khoảng cách lớn nhất và khoảng cách nhỏ nhất từ một điểm ngẫu nhiên tới 100 điểm ngẫu nhiên khác, tất cả có tọa độ phân phối đều trên $[0, 1]$, theo số chiều $d$. Đường cong là trung vị qua 50 lần thử, và dải chạy từ phân vị thứ 10 đến phân vị thứ 90. Cả hai trục đều theo thang lôgarit.
:::

Tỷ số trung vị là 16.5 với $d = 2$, 2.56 với $d = 10$, 1.34 với $d = 100$ và 1.09 với $d = 1000$.

## Điều này có nghĩa gì cho các láng giềng gần nhất

Một phương pháp láng giềng gần nhất dự đoán nhãn của một đối tượng mới từ những đối tượng gần nó nhất. Nếu mọi khoảng cách đều gần bằng nhau, những đối tượng gần nhất hầu như không giống đối tượng mới hơn những đối tượng khác, và phương pháp chỉ đoán mò. Định lý giả thiết các tọa độ độc lập có cùng một phân phối, và dữ liệu thực không thỏa điều này. Các điểm ảnh của một ảnh chữ số phụ thuộc mạnh vào nhau, và các ảnh nằm gần một tập có số chiều thấp hơn 64 nhiều.

Các chữ số cho thấy sự khác biệt. Với mỗi ảnh trong 1797 ảnh, lấy tỷ số giữa khoảng cách lớn nhất và khoảng cách nhỏ nhất tới 1796 ảnh còn lại. Trung vị của tỷ số này là 4.12, và 80 phần trăm số ảnh có tỷ số nằm giữa 3.03 và 5.57. Với 1797 điểm có 64 tọa độ độc lập phân phối đều, trung vị vào khoảng 1.61. Vậy các chữ số hành xử như dữ liệu trong một số chiều thấp hơn nhiều, và các láng giềng gần nhất hoạt động tốt trên chúng. Chương 5 dùng điều này, và Phần IV của tập sách quay lại với dữ liệu có số chiều cao nhưng cấu trúc thấp.

::: check chk:dmx-dimension
1. Bao nhiêu phần của hình vuông $[-1, 1]^2$ nằm trong đĩa đơn vị?
2. Trong chứng minh, vì sao trung bình của $(\xi - \xi')^2$ bằng $2\sigma^2$?
3. Các tọa độ của một điểm trong $\mathbb{R}^{100}$ là 100 bản sao của cùng một số ngẫu nhiên. Định lý có áp dụng được không?
:::
