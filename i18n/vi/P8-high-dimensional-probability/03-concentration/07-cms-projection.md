---
title: "Một phép chiếu ngẫu nhiên"
source: content/P8-high-dimensional-probability/03-concentration/07-cms-projection.md
source_hash: "c50cf894"
translator: agent
reviewed_by: ""
---

Một tập dữ liệu có $N$ điểm trong một không gian có số chiều $n$ lớn. Có thể đưa nó vào một không gian có số chiều $m$ nhỏ hơn nhiều mà gần như giữ nguyên mọi khoảng cách không? Một phép chiếu cố định có thể cho kết quả rất xấu, vì nó đưa hai điểm sai khác nhau một vectơ thuộc hạt nhân của nó đến cùng một điểm. Một phép chiếu ngẫu nhiên xuống $m$ chiều, nhân với $\sqrt{n/m}$, giữ mỗi khoảng cách riêng lẻ, sai khác một nhân tử trong $[1 - \varepsilon, 1 + \varepsilon]$, với xác suất ít nhất là $1 - 2e^{-c\varepsilon^2m}$ (@thm:cms-projection).

Trước hết ta nói rõ một không gian con ngẫu nhiên là gì. Cho $1 \le m \le n$, và gọi $P$ là phép chiếu trực giao lên một không gian con ngẫu nhiên có số chiều $m$. Ta nói rằng phân phối của $P$ bất biến dưới các phép quay nếu với mỗi ma trận trực giao $Q$ cỡ $n \times n$, ma trận $QPQ^{\mathsf T}$ có cùng phân phối với $P$. Một ví dụ là không gian sinh bởi $m$ vectơ Gauss chuẩn tắc độc lập $g_1, \ldots, g_m$ của $\mathbb{R}^n$. Với xác suất $1$, các vectơ này độc lập tuyến tính, vì không gian sinh bởi ít hơn $n$ vectơ có độ đo Lebesgue $0$. Các vectơ $Qg_1, \ldots, Qg_m$ có cùng phân phối đồng thời với $g_1, \ldots, g_m$, và phép chiếu lên không gian do chúng sinh ra là $QPQ^{\mathsf T}$.

::: theorem thm:cms-projection (Độ dài của một hình chiếu ngẫu nhiên) {lean="none: Mathlib không có phân phối của một không gian con ngẫu nhiên"}
Có một hằng số tuyệt đối $c > 0$ với tính chất sau. Cho $1 \le m \le n$, và cho $P$ là phép chiếu lên một không gian con ngẫu nhiên của $\mathbb{R}^n$ có số chiều $m$, với phân phối bất biến dưới các phép quay. Khi đó với mỗi $x \in \mathbb{R}^n$ cố định và mỗi $\varepsilon > 0$
$$ (1 - \varepsilon) \sqrt{\frac mn} \, \lvert x \rvert \le \lvert Px \rvert \le (1 + \varepsilon) \sqrt{\frac mn} \, \lvert x \rvert $$ {#eq:cms-projection}
với xác suất ít nhất là $1 - 2e^{-c\varepsilon^2m}$. Hằng số $c = \frac1{36\pi^2}$ là đủ.
:::

Ý tưởng là đổi vai trò: vị trí tương đối giữa một vectơ cố định và một không gian con ngẫu nhiên cũng giống như giữa một vectơ ngẫu nhiên và một không gian con cố định. Độ dài hình chiếu của một điểm ngẫu nhiên $\theta$ lên một không gian con cố định là một hàm $1$-Lipschitz của $\theta$, nên áp dụng được @thm:cms-sphere.

::: proof
Với $x = 0$, khẳng định là tầm thường, nên do tính thuần nhất ta có thể giả sử $\lvert x \rvert = 1$. Gọi $P_0$ là phép chiếu lên $m$ tọa độ đầu tiên.

*Một điểm ngẫu nhiên và một không gian con cố định.* Cho $a \ge 0$. Với mỗi $\xi \in S^{n-1}$ có một ma trận trực giao $Q$ với $Qx = \xi$. Vì $\lvert P\xi \rvert = \lvert PQx \rvert = \lvert Q^{\mathsf T}PQx \rvert$ và $Q^{\mathsf T}PQ$ có cùng phân phối với $P$, ta được $\mathbb{P}(\lvert Px \rvert \le a) = \mathbb{P}(\lvert P\xi \rvert \le a)$. Lấy trung bình theo $\xi$ với độ đo $\sigma_{n-1}$ và đổi thứ tự lấy tích phân (@thm:fub-tonelli):
$$ \mathbb{P}(\lvert Px \rvert \le a) = \mathbb{E} \, \sigma_{n-1}\big( \{ \xi : \lvert P\xi \rvert \le a \} \big) = \sigma_{n-1}\big( \{ \xi : \lvert P_0\xi \rvert \le a \} \big) . $$
Với bước cuối, viết $P = QP_0Q^{\mathsf T}$ với một ma trận trực giao $Q$, nên $\lvert P\xi \rvert = \lvert P_0Q^{\mathsf T}\xi \rvert$. Độ đo $\sigma_{n-1}$ bất biến dưới $Q$ (@thm:cvar-polar), nên độ đo của tập này như nhau với mỗi giá trị của $P$. Do đó $\lvert Px \rvert$ có cùng phân phối với $f(\theta) = \lvert P_0\theta \rvert$.

*Kỳ vọng.* Đặt $b = \sqrt{m/n}$. Vì $\lvert g \rvert$ và $\theta = g/\lvert g \rvert$ độc lập, $\mathbb{E} \lvert P_0g \rvert = \mathbb{E} \lvert g \rvert \cdot \mathbb{E} f(\theta)$. Ở đây $P_0g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^m$. Vậy $\mathbb{E} \lvert P_0g \rvert \ge \sqrt{m - 1}$ (@exr:rvd-variance-half; với $m = 1$ điều này là tầm thường), và $\mathbb{E} \lvert g \rvert \le \sqrt n$. Từ đó suy ra một cận dưới cho $\mathbb{E} f(\theta)$. Cận trên là $(\mathbb{E} f(\theta)^2)^{1/2} = b$. Vậy
$$ 0 \le b - \mathbb{E} f(\theta) \le \frac{\sqrt m - \sqrt{m-1}}{\sqrt n} \le \frac1{\sqrt{mn}} = \frac bm . $$ {#eq:cms-projection-mean}

*Đuôi.* Cho $\varepsilon \ge \frac2m$. Nếu $\lvert f(\theta) - b \rvert > \varepsilon b$ thì $\lvert f(\theta) - \mathbb{E} f(\theta) \rvert > \varepsilon b - \frac bm \ge \frac{\varepsilon b}2$. Hàm $f$ là $1$-Lipschitz, nên theo @thm:cms-sphere với $t = \frac{\varepsilon b}2$, biến cố này có xác suất không vượt quá $2 e^{-\varepsilon^2m/(36\pi^2)}$. Cho $\varepsilon < \frac2m$. Khi đó $\varepsilon^2m < \frac4m \le 4$, và $2e^{-4/(36\pi^2)} > 1$. Vậy cận là tầm thường.
:::

@fig:cms-projection cho thấy các độ dài với $n = 1000$ và ba giá trị của $m$. Độ lệch chuẩn của chúng gần với $1/\sqrt{2m}$ khi $m$ nhỏ so với $n$.

::: figure fig:cms-projection {fig=p8-cms-projection width=0.85}
Các độ dài $\sqrt{n/m} \, \lvert Px \rvert$ với một vectơ đơn vị $x$ trong số chiều $n = 1000$ và $m = 10$, $50$ và $250$: các biểu đồ tần suất, mỗi biểu đồ gồm $20000$ giá trị. Các độ lệch chuẩn là $0.220$, $0.097$ và $0.039$.
:::

## Mọi khoảng cách cùng một lúc

Xác suất thất bại nhỏ theo hàm mũ của $m$, nên ta có thể dùng cận hợp cho mọi cặp điểm.

::: corollary cor:cms-few-dimensions (Ít chiều là đủ) {lean="none: suy ra từ định lý về các phép chiếu ngẫu nhiên"}
Có một hằng số tuyệt đối $C$ với tính chất sau. Cho $x_1, \ldots, x_N \in \mathbb{R}^n$ với $N \ge 2$, cho $0 < \varepsilon < 1$, và cho $m$ là một số nguyên với
$$ C \varepsilon^{-2} \log N \le m \le n . $$ {#eq:cms-dimension}
Cho $P$ như trong @thm:cms-projection, và đặt $A = \sqrt{n/m} \, P$. Với xác suất ít nhất là $1 - \frac1N$, ta có
$$ (1 - \varepsilon) \lvert x_i - x_j \rvert \le \lvert Ax_i - Ax_j \rvert \le (1 + \varepsilon) \lvert x_i - x_j \rvert \qquad \text{với mọi } i, j . $$ {#eq:cms-distances}
:::

::: proof
Áp dụng @thm:cms-projection cho từng vectơ $x_i - x_j$ với $i < j$. Xác suất để một trong các cận không đúng không vượt quá $\frac{N(N-1)}2 \cdot 2e^{-c\varepsilon^2m} \le N^2e^{-c\varepsilon^2m}$. Đại lượng này không vượt quá $\frac1N$ nếu $c\varepsilon^2m \ge 3 \log N$, nên $C = 3/c$ là đủ.
:::

Ảnh của $A$ là một không gian con có số chiều $m$, nên ta có thể viết các ảnh bằng $m$ tọa độ. Số $m$ cỡ $\varepsilon^{-2} \log N$ là đủ, với mọi $n$.

::: example ex:cms-million (Một triệu điểm)
Cho $N = 10^6$ và $\varepsilon = \frac1{10}$. Khi đó $\varepsilon^{-2} \log N = 1382$, với các điểm trong số chiều $n$ bất kỳ. Hằng số $C = 108\pi^2 = 1066$ của chứng minh trên chỉ cho $m = 1.5 \cdot 10^6$.

Một phép tính trực tiếp cho kết quả tốt hơn. Thay $P$ bằng một ma trận $G$ cỡ $m \times n$ có các phần tử độc lập và có phân phối chuẩn tắc. Với một vectơ đơn vị $x$, vectơ $Gx$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^m$, và $\lvert Gx \rvert^2$ là một tổng của $m$ bình phương. Nếu $\big\lvert \frac1m \lvert Gx \rvert^2 - 1 \big\rvert \le \varepsilon$ thì $\big\lvert \frac1{\sqrt m} \lvert Gx \rvert - 1 \big\rvert \le \varepsilon$. Vậy theo @eq:sgv-chi-squared, xác suất thất bại với một vectơ không vượt quá $2e^{-\varepsilon^2m/8}$. Khi đó $C = 24$ là đủ trong @eq:cms-dimension cho ma trận $\frac1{\sqrt m} G$, và $m = 33158$.
:::

@exr:cms-signs chứng minh điều tương tự cho một ma trận gồm các dấu ngẫu nhiên độc lập; ma trận này dễ lưu trữ hơn.

::: check chk:cms-projection
1. @thm:cms-projection cho biết điều gì khi $m = n$?
2. Một tập cố định có $N = 1000$ điểm. Số điểm tăng lên $10^6$. Cận cho $m$ tăng lên bao nhiêu lần?
3. Hệ quả đúng với một $A$ ngẫu nhiên khi các điểm cố định. Có thể có một ma trận $A$ với $m < n$ thỏa mãn @eq:cms-distances với mọi tập gồm $N$ điểm không?
:::
