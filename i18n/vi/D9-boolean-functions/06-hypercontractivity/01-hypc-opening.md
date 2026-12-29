---
title: "Một đa thức bậc thấp có thể ẩn mình không?"
source: content/D9-boolean-functions/06-hypercontractivity/01-hypc-opening.md
source_hash: "6258884b"
translator: agent
reviewed_by: ""
---

Cho $n = 40$, và cho $f = 2^{20} \cdot 1_{\{(1, \dots, 1)\}}$ là $2^{20}$ lần hàm chỉ thị của một điểm của $\{-1, 1\}^{40}$. Khi đó $\mathbb{E}[f^2] = 2^{40} \cdot 2^{-40} = 1$, nên theo trung bình bình phương, $f$ có cùng cỡ với một dấu. Nhưng $f = 0$ tại mọi điểm trừ một điểm. Một mẫu gồm một triệu điểm của hình lập phương gần như không bao giờ phát hiện ra $f$. Hàm $f$ này có bậc $40$, và câu hỏi của chương này là: một hàm bậc thấp có thể ẩn mình theo cùng cách đó không?

Cho $f$ là một hàm thực có bậc không quá $k$ với $\mathbb{E}[f^2] = 1$, trong đó $k$ cố định và $n$ lớn. Theo @lem:dsen-nonzero, $f$ khác $0$ trên ít nhất một tỉ lệ $2^{-k}$ của các điểm. Nhưng một giá trị khác $0$ có thể rất nhỏ. Liệu $f$ có thể có $|f(x)| < \frac{1}{2}$ với mọi $x$, trừ một tỉ lệ $10^{-6}$ của các điểm, không? Câu trả lời là không với $k \le 6$. Tổng quát hơn, tỉ lệ đó ít nhất là $\frac{9}{16} \cdot 9^{-k}$, với mọi $n$. Đây là @cor:hypc-anticoncentration.

Công cụ là mômen bậc bốn. Một hàm có một đỉnh lớn trên ít điểm có $\mathbb{E}[f^4]$ lớn hơn nhiều so với $\mathbb{E}[f^2]^2$. Một hàm trải đều các giá trị của nó có tỉ số gần $1$. Theo bất đẳng thức Cauchy-Schwarz, tỉ số này ít nhất là $1$ với mỗi $f \ne 0$. Một chương trình tính tỉ số này cho năm ví dụ, trong đó $Q_n = \binom{n}{2}^{-1/2} \sum_{i < j} x_i x_j$.

| Hàm | Bậc | $\mathbb{E}[f^4] / \mathbb{E}[f^2]^2$ |
| --- | --- | --- |
| một hàm chẵn lẻ $\chi_S$ | $\lvert S \rvert$ | $1$ |
| $(x_1 + \dots + x_n)/\sqrt{n}$ | $1$ | $3 - 2/n$ |
| $Q_n$ | $2$ | $(15 n^2 - 63 n + 68)/(n (n - 1))$ |
| $\prod_{i \le k} (1 + x_i)$ | $k$ | $2^k$ |
| $2^{n/2} \cdot 1_{\{(1, \dots, 1)\}}$ | $n$ | $2^n$ |

Tỉ số của $Q_n$ tăng theo $n$, từ $\frac{7}{3}$ tại $n = 3$ đến $\frac{368}{33} \approx 11.15$ tại $n = 12$, và nó dần tới $15$. Nó không tăng vô hạn. Bổ đề Bonami (@lem:hypc-bonami) nói rằng tỉ số này không vượt quá $9^k$ với mỗi $f$ có bậc không quá $k$, với mọi $n$.

@fig:hypc-spread vẽ các giá trị của $Q_{12}$. Giá trị lớn nhất là $\sqrt{66} \approx 8.12$, tại hai điểm có mọi tọa độ bằng nhau, và giá trị tại các điểm có tổng $0$ là khoảng $-0.74$. Dù vậy, $\lvert Q_{12} \rvert \ge \frac{1}{2}$ với xác suất khoảng $0.372$, nên $Q_{12}$ không ẩn mình trên một vài điểm.

::: figure fig:hypc-spread {fig=d9-hypc-spread width=0.85}
Phân phối của $Q_{12}$, tổng chuẩn hóa của $66$ tích $x_i x_j$. Mỗi cột là xác suất của một giá trị. Cột tại $8.12$ có chiều cao $\frac{1}{2048}$. Dải xám là $\lvert t \rvert < \frac{1}{2}$. Các cột màu xanh, ở ngoài dải, mang xác suất $\frac{761}{2048} \approx 0.372$, cao hơn nhiều so với cận $\frac{9}{16} \cdot 9^{-2} = \frac{1}{144}$ cho bậc $2$.
:::

Một dạng thứ hai của cùng sự kiện này dùng toán tử nhiễu $T_\rho$ của @def:nstb-noise-operator, toán tử nhân phần ở mức $k$ với $\rho^k$. Viết $\lVert f \rVert_p = (\mathbb{E} \lvert f(x) \rvert^p)^{1/p}$, với $x$ có phân phối đều. Bất đẳng thức siêu co (@thm:hypc-main) nói rằng $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ với $1 < p \le q < \infty$ và $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$. Với $q \ge p$, mỗi $g$ có $\lVert g \rVert_p \le \lVert g \rVert_q$ theo @prop:lsp-inclusions. Vậy bất đẳng thức này nói nhiều hơn là chỉ rằng nhiễu làm $f$ nhỏ đi. Sau nhiễu, ngay cả chuẩn lớn hơn, chuẩn bậc $q$, cũng không vượt quá chuẩn bậc $p$ của $f$.

Chương này đi qua bốn bước. @sec:hypc-bonami chứng minh bổ đề Bonami bằng quy nạp theo $n$. @sec:hypc-two-four đưa ra trường hợp đầu tiên $p = 2$, $q = 4$ của bất đẳng thức. @sec:hypc-two-point và @sec:hypc-tensor chứng minh bất đẳng thức tổng quát, trước hết cho một bit và sau đó cho $n$ bit. Từ @sec:hypc-consequences đến @sec:hypc-biased là các ứng dụng. Các mục này chặn các chuẩn và các đuôi của đa thức, và chúng chứng minh tính nở của các tập nhỏ và bất đẳng thức mức $k$ (level-$k$ inequality). Sau đó chúng chứng minh định lý Friedgut-Kalai-Naor và xét các bit không có phân phối đều.

::: check chk:hypc-opening

1. Tính $\mathbb{E}[f^4] / \mathbb{E}[f^2]^2$ với $f = x_1 + x_2$ trên $\{-1, 1\}^2$, và so sánh nó với $3 - 2/n$.
2. Chỉ ra rằng $\mathbb{E}[f^4] \ge \mathbb{E}[f^2]^2$ với mọi hàm thực $f$, bằng bất đẳng thức Cauchy-Schwarz.
3. $2^{20} \cdot 1_{\{(1, \dots, 1)\}}$ khác $0$ trên một tỉ lệ bao nhiêu của các điểm của $\{-1, 1\}^{40}$, và tại sao điều đó không mâu thuẫn với @lem:dsen-nonzero?
:::
