---
title: "Lời giải"
source: content/P8-high-dimensional-probability/11-applications/solutions.md
source_hash: "8e1eaadc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aps-opening
1. Ta có $\Sigma = \frac12 \cdot 4 e_1 e_1^{\mathsf T} = 2 e_1 e_1^{\mathsf T}$. Kỳ vọng là $e_1$, nên ma trận hiệp phương sai là $e_1 e_1^{\mathsf T}$.
2. Nhiều nhất là $k$, vì ảnh của $\Sigma$ được sinh bởi $k$ giá trị đó.
3. Theo @ex:aps-two-measurements, vectơ thứ nhất cần $\lvert \beta \rvert < \lvert \alpha \rvert$. Tương tự, vectơ thứ hai cần $\lvert \alpha \rvert < \lvert \beta \rvert$.
:::

::: answer chk:aps-covariance
1. Số $\log 9$ đến từ $9^n$ điểm của lưới. Một nhân tử $2$ của hằng số $8$ đến từ việc chuyển từ lưới sang mặt cầu.
2. Một dấu ngẫu nhiên có chuẩn $\psi_2$ bằng $1/\sqrt{\log 2}$, và $X$ đẳng hướng. Vậy chứng minh của @prop:rvd-product cho $K = \frac{4}{\sqrt{3 \log 2}} \le 2.78$.
3. Ta dùng $X$ thay cho $Z$. Khi đó $\mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^2 (\sqrt{n/N} + n/N)$, không có nhân tử $\lVert \Sigma \rVert$. Vậy sai số không được so sánh với $\Sigma$.
:::

::: answer chk:aps-general
1. Đó là @thm:aps-covariance, vì chuẩn $\psi_2$ của $X$ có một cận không phụ thuộc vào $n$. Định lý này không có lôgarit.
2. Ở đây $XX^{\mathsf T} = vv^{\mathsf T} = \Sigma$, nên sai số là $0$. Cận có $K = 1$ và $r = 1$, và là một số dương.
3. @cor:mci-expectation cần các số hạng có kỳ vọng $0$. Ngoài ra, $\mathbb{E} Y^2 = \mathbb{E} (XX^{\mathsf T})^2 - \Sigma^2$ dùng $\mathbb{E} XX^{\mathsf T} = \Sigma$.
:::

::: answer chk:aps-components
1. Nếu $v_N$ là một vectơ riêng thì $-v_N$ cũng vậy. Không có quy tắc nào để chọn một trong hai vectơ này.
2. Khi đó $\Sigma = I$ và $\gamma = 0$. Mọi vectơ đơn vị đều là vectơ riêng thứ nhất của $\Sigma$, nên $v_N$ không ước lượng gì cả.
3. Ở đây $r \le k$. Theo Bước 1 trong chứng minh của @eq:aps-covariance, cận này cũng đúng khi thay $n$ bằng $k$. Số $r$ có thể nhỏ hơn $k$ nhiều, nhưng cận với $r$ có $K^4$ thay cho $K^2$.
:::

::: answer chk:aps-recovery
1. Ta có $D_x = \{ h : h \le 0 \}$. Một phép đo $b = \alpha x$ với $\alpha \ne 0$ là đủ, vì hạt nhân của phép đo này là $\{0\}$.
2. @thm:gcp-escape là một khẳng định cho các tập đóng. Nếu hạt nhân tránh được nón lớn hơn thì hạt nhân cũng tránh được $D_x$.
3. Cận này cho $w(T)^2 \le \frac54 n$. Mọi tập con của mặt cầu đều có $w(T)^2 \le n$, và $n$ phép đo xác định được $x$ mà không cần quy hoạch nào.
:::

::: answer chk:aps-isometry
1. Hiệu của hai vectơ $s$-thưa có thể có $2s$ tọa độ khác $0$, và $A$ không được biến hiệu này thành $0$. Chứng minh cũng so sánh $h$ trong $J$ với các khối tiếp theo.
2. Các hàng của $A_J$ đẳng hướng vì hai phần tử của một hàng có hiệp phương sai $0$, và @prop:rvd-product cần các tọa độ độc lập.
3. Không. Nếu có nhiều hơn $m$ cột thì các cột này phụ thuộc tuyến tính, nên có một vectơ $2s$-thưa $x \ne 0$ với $Ax = 0$.
:::

::: answer chk:aps-noise
1. Cận là $C w(T)/\sqrt m$. Thật ra $\ker A = \{0\}$ hầu chắc chắn, và $\Delta_A(T) = 0$.
2. Với $m \le n/2$, hạt nhân chứa một vectơ đơn vị, nên $\Delta_A(T) = 2$. Cận có cỡ $\sqrt{n/m}$. Cận này chỉ có cỡ đúng nếu $m$ là một phần cố định của $n$.
3. Ta chỉ biết $x \in T$. Khi đó mọi điểm của $T$ trong $x + \ker A$ đều phù hợp với dữ liệu, và số hạng $w(T)/\sqrt m$ chặn khoảng cách giữa các điểm này.
:::

::: answer chk:aps-low-rank
1. Ba chuẩn này lần lượt là $n$, $\sqrt n$ và $1$.
2. Với $D = \{ a e_1 : a \ge 0 \}$, ta có $\Pi_D g = (g_1)_+ e_1$, và kỳ vọng của bình phương là $\frac12$.
3. Không. Cận là $3r^2$ với $n_1 = n_2 = r$, và $r^2$ phép đo xác định được mọi ma trận.
:::

::: answer chk:aps-computing
1. Trong bước đầu tiên, $x = 0$ và $y = P(0) = 0$. Thuật toán trả về $0$, là câu trả lời đúng.
2. Ta có $x = 0$ và $y = P(0) = \frac{3}{10} (3, 1) = (0.9, 0.3)$, và đây cũng là $z$ mới.
3. Không, nếu thuật toán dừng với $\lvert y - x \rvert$ nhỏ. Theo @eq:aps-stopping, khi đó $\lVert y \rVert_1$ gần bằng giá trị nhỏ nhất, và vectơ của thí nghiệm không phải là điểm duy nhất có chuẩn nhỏ như vậy.
:::

## Bài tập

::: solution exr:aps-halves
Vết là $2 - 2^{1-n}$ và chuẩn là $1$, nên $r = 2 - 2^{1-n} < 2$. Với mọi $n$, cận không vượt quá $C K^4 \big( \sqrt{2/N} + 2/N \big)$.
:::

::: solution exr:aps-accuracy
Muốn sai số nhỏ hơn mười lần thì cần số điểm gấp một trăm lần, tức là $N = 1000000$.
:::

::: solution exr:aps-corner
Theo @eq:aps-cone-l1, nón $D_x$ là nửa mặt phẳng $h_1 + h_2 \le 0$. Hạt nhân của một ma trận $1 \times 2$ chứa một đường thẳng qua $0$, và mỗi đường thẳng như vậy có các điểm khác $0$ trong một nửa mặt phẳng có biên là một đường thẳng qua $0$. Vậy không có ma trận nào như thế khôi phục được $(1, 1)$.
:::

::: solution exr:aps-dependent
Có $h \ne 0$ với $Ah = 0$ và có nhiều nhất $2s$ tọa độ khác $0$. Viết $h = p - q$ với các vectơ $s$-thưa $p$ và $q$, chẳng hạn sao cho $p$ và $-q$ là hai phần của $h$ có giá rời nhau. Khi đó $Ap = Aq$ và $p \ne q$, nên không có phương pháp nào phân biệt được $p$ với $q$. Nếu $m < 2s$ thì mọi bộ $2s$ cột đều phụ thuộc tuyến tính.
:::

::: solution exr:aps-unknown-mean
1. Đặt $Y_i = X_i - \mu$ và $\bar Y = \bar X - \mu$. Khi đó $\frac1N \sum_i (Y_i - \bar Y)(Y_i - \bar Y)^{\mathsf T} = \frac1N \sum_i Y_i Y_i^{\mathsf T} - \bar Y \bar Y^{\mathsf T}$, vì $\frac1N \sum_i Y_i = \bar Y$.
2. Chuẩn của $\bar Y \bar Y^{\mathsf T}$ là $\lvert \bar Y \rvert^2$, có kỳ vọng $\frac1N \mathbb{E} \lvert Y_1 \rvert^2 = \frac1N \operatorname{tr} \Sigma \le \frac nN \lVert \Sigma \rVert$. Ma trận thứ nhất của phần 1 là $\Sigma_N$ ứng với $X - \mu$. Nếu $\Sigma \ne 0$ thì $K \ge 1$, nên số hạng mới không vượt quá số hạng thứ hai của @eq:aps-covariance với $C = 1$. Do đó $C + 1$ là đủ.
3. Ta có $\mathbb{E} \bar Y \bar Y^{\mathsf T} = \frac1N \Sigma$, nên $\mathbb{E} \hat\Sigma = \frac{N-1}N \Sigma$. Nhân tử cần tìm là $\frac1{N-1}$, với $N \ge 2$.
:::

::: solution exr:aps-kernel
*Có một nghiệm.* Tập các $z$ với $Az = Ax$ và $f(z) \le f(x)$ chứa $x$. Tập này đóng, vì $f$ liên tục, và bị chặn, vì $f(z) \ge c \lvert z \rvert$ với một số $c > 0$. Vậy $f$ có giá trị nhỏ nhất trên tập này, và đây là giá trị nhỏ nhất trên $x + \ker A$.

*Tính duy nhất.* Cho $z \ne x$ là một nghiệm khác, và đặt $h = z - x$. Khi đó $Ah = 0$ và $f(x + h) \le f(x)$, nên $h \in \ker A \cap D_x$ và $h \ne 0$. Để chứng minh chiều ngược lại, cho $h \ne 0$ thuộc $\ker A \cap D_x$. Có $\tau > 0$ với $f(x + \tau h) \le f(x)$. Điểm $x + \tau h$ thỏa mãn $Az = Ax$ và khác $x$. Vậy $x$ không phải là nghiệm duy nhất.
:::

::: solution exr:aps-supports
Từ $\delta \le 1$, ta có $m \ge s$. Đặt $\tau = \sqrt{2s \log(en/s)} + u$. Với một tập $J$ gồm $s$ cột, @thm:gcp-gaussian-matrix cho biết các giá trị kỳ dị của $\frac1{\sqrt m} A_J$ nằm giữa $1 - \delta$ và $1 + \delta$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-\tau^2/2}$. Ở đây $\tau^2 \ge 2s \log(en/s) + u^2$. Có nhiều nhất $(en/s)^s$ tập $J$, nên cận hợp cho
$$ 2 \Big( \frac{en}s \Big)^s e^{-\tau^2/2} \le 2 e^{-u^2/2} . $$

Với $n = 1000$ và $s = 30$, biểu thức trong ngoặc là $21.92 + u$, và $\delta = \frac16$ cần $m \ge 36 \, (21.92 + u)^2$. Số này lớn hơn $17000$ khi $u = 0$, là trường hợp mà xác suất không cho biết gì, và lớn hơn $22000$ khi $u = 3$.
:::

::: solution exr:aps-few-samples
1. Theo @cor:man-weyl, giá trị riêng nhỏ nhất của $\Sigma_N$ không nhỏ hơn $\lambda_n - \lVert \Sigma_N - \Sigma \rVert > 0$. Vậy $\Sigma_N$ có hạng $n$. Hạng này không vượt quá $N$, nên $N \ge n$.
2. Ma trận $S = \Sigma^{-1/2} \Sigma_N \Sigma^{-1/2}$ có hạng không vượt quá $N < n$. Vậy $Sx = 0$ với một vectơ đơn vị $x$ nào đó, và $\lvert (S - I) x \rvert = 1$.
:::

::: solution exr:aps-components
Ta dùng @thm:rmn-davis-kahan với $S = \Sigma$, $T = \Sigma_N$ và $k = 1$. Khoảng cách từ $\lambda_1$ đến các giá trị riêng khác là $\lambda_1 - \lambda_2 = \gamma$, và cận thứ hai của @eq:rmn-davis-kahan là @eq:aps-components. Vế phải không phụ thuộc vào cách chọn $v_N$. Giá trị lớn nhất của vế trái là một biến ngẫu nhiên, theo lập luận với một dãy con như ở đầu chứng minh của @thm:aps-section. Ta lấy kỳ vọng và dùng @eq:aps-covariance.

Trong ví dụ, $S - \Sigma = \operatorname{diag}(-\gamma, \gamma)$ có chuẩn $\gamma$. Các vectơ riêng thứ nhất là $\pm e_1$ và $\pm e_2$, cách nhau $\sqrt2$. Vậy một sai số lớn bằng khe có thể làm thành phần thứ nhất quay một góc vuông.
:::

::: solution exr:aps-width
1. Mật độ của $\lvert g_1 \rvert$ là $\frac2{\sqrt{2\pi}} e^{-u^2/2}$ với $u > 0$. Ta đặt $u = \tau + v$ và dùng $(\tau + v)^2 = \tau^2 + 2\tau v + v^2$.
2. Với $q = \tau^2/2 \ge 0$, ta có $1 - \frac sn = 1 - e^{-q} \le \min(1, q) \le \sqrt q$. Hàm $a e^{-a}$ có giá trị lớn nhất $\frac1e$ tại $a = 1$; ta đặt $a = \tau v$.
3. Theo $e^{-\tau^2/2} = \frac sn$ và các phần 1 và 2, ta có
$$ (n - s) \, \mathbb{E} ( \lvert g_1 \rvert - \tau )_+^2 \le s \cdot \frac{\tau}{\sqrt2} \cdot \frac2{\sqrt{2\pi}} \int_0^\infty v^2 e^{-\tau v - v^2/2} \, dv \le \frac s{e \sqrt\pi} \int_0^\infty v e^{-v^2/2} \, dv = \frac s{e \sqrt\pi} < \frac s4 . $$
Ngoài ra, $s(1 + \tau^2) = s + 2s \log(n/s)$. Tổng này nhỏ hơn vế phải của @eq:aps-descent-width.
:::

::: solution exr:aps-lower
1. Vectơ $x = X_1/\lvert X_1 \rvert$ độc lập với $X_2, \ldots, X_N$. Vậy
$$ \mathbb{E} L \ge \mathbb{E} \langle (\Sigma_N - I) x, x \rangle = \frac1N \mathbb{E} \lvert X_1 \rvert^2 + \frac1N \sum_{i=2}^N \mathbb{E} \langle X_i, x \rangle^2 - 1 = \frac{n + (N - 1)}N - 1 = \frac{n-1}N . $$
2. Cho $z_j \in \mathbb{R}^N$ là vectơ gồm các tọa độ thứ $j$ của mẫu. Các $z_j$ là các vectơ Gauss chuẩn tắc độc lập, và cột thứ nhất của $\Sigma_N - I$ có các phần tử $\frac1N \langle z_1, z_j \rangle$ với $j \ge 2$. Khi cố định $z_1$, các phần tử này là $\frac1N \lvert z_1 \rvert$ nhân với các tọa độ của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^{n-1}$. Vậy $\mathbb{E} L \ge \frac1N a_N a_{n-1}$, và $a_k \ge \sqrt{2k/\pi}$ như trong chứng minh của @thm:aps-section.
3. Đặt $W = \sum_i (X_i^2 - 1)$. Các số hạng có mômen cấp hai là $2$ và mômen cấp bốn là $60$. Vậy $\mathbb{E} W^2 = 2N$ và $\mathbb{E} W^4 = 60N + 12N(N - 1) \le 60N^2$. Bất đẳng thức Hölder cho $\mathbb{E} W^2 \le (\mathbb{E} \lvert W \rvert)^{2/3} (\mathbb{E} W^4)^{1/3}$. Do đó
$$ \mathbb{E} L = \frac1N \mathbb{E} \lvert W \rvert \ge \frac{(2N)^{3/2}}{N \sqrt{60} \, N} \ge \frac{0.36}{\sqrt N} . $$

*Mệnh đề.* Với $n \ge 2$, ta có $n - 1 \ge \frac n2$. Trung bình của hai cận cho $\mathbb{E} L \ge \frac{n}{4N} + 0.22 \sqrt{n/N}$. Với $n = 1$, ta có $\frac1N \le \frac1{\sqrt N}$, và phần 3 cho khẳng định với $0.18$. Vậy $c = 0.18$ là đủ.
:::

::: solution exr:aps-low-rank
1. Đặt $Y = UV^{\mathsf T} + W$. Với $p \in \mathbb{R}^{n_2}$, các vectơ $UV^{\mathsf T} p$ và $Wp = W(I - VV^{\mathsf T}) p$ trực giao với nhau. Vậy $\lvert Yp \rvert^2 \le \lvert V^{\mathsf T} p \rvert^2 + \lvert (I - VV^{\mathsf T}) p \rvert^2 = \lvert p \rvert^2$, và $\lVert Y \rVert \le 1$. Từ $U^{\mathsf T} W = 0$, ta có $\langle W, X \rangle = 0$ và $\langle Y, X \rangle = \sum_k \sigma_k = \lVert X \rVert_*$. Nếu $\lVert X + \tau H \rVert_* \le \lVert X \rVert_*$ với $\tau > 0$ thì theo @eq:aps-nuclear
$$ \lVert X \rVert_* \ge \langle Y, X + \tau H \rangle = \lVert X \rVert_* + \tau \langle Y, H \rangle . $$
Vậy $\langle Y, H \rangle \le 0$, và bất đẳng thức này cũng đúng với các giới hạn của những $H$ như vậy.
2. Ánh xạ $G \mapsto G_\perp$ là phép chiếu trực giao lên không gian các ma trận $W$ với $U^{\mathsf T} W = 0$ và $WV = 0$. Không gian này có số chiều $(n_1 - r)(n_2 - r)$. Hai phần trực giao của một vectơ Gauss chuẩn tắc là độc lập, và $G_1$ là Gauss chuẩn tắc trong một không gian có số chiều $n_1 n_2 - (n_1 - r)(n_2 - r) = r(n_1 + n_2 - r)$.
3. Theo phần 1, ta có $\langle Z, H \rangle \le 0$ với $H \in T$: lấy $W = G_\perp/\tau$ nếu $\tau > 0$, và $Z = 0$ nếu $\tau = 0$. Vậy $\langle G, H \rangle \le \langle G - Z, H \rangle \le \lVert G_1 - \tau UV^{\mathsf T} \rVert_F$. Vì $G_1$ có kỳ vọng $0$ và độc lập với $\tau$, ta có
$$ w(T)^2 \le \mathbb{E} \lVert G_1 \rVert_F^2 + \mathbb{E} \tau^2 \lVert UV^{\mathsf T} \rVert_F^2 = r (n_1 + n_2 - r) + r \, \mathbb{E} \tau^2 . $$
Nếu $r = n_1$ hoặc $r = n_2$ thì $\tau = 0$. Trong trường hợp còn lại, $\tau$ là chuẩn của một ma trận Gauss $(n_1 - r) \times (n_2 - r)$, một hàm $1$-Lipschitz. Theo @thm:gcp-gaussian-matrix và @thm:lsi-poincare, ta có
$$ \mathbb{E} \tau^2 \le \big( \sqrt{n_1 - r} + \sqrt{n_2 - r} \big)^2 + 1 \le 2 (n_1 + n_2 - 2r) + 1 . $$
Tổng không vượt quá $r \, (3(n_1 + n_2) - 5r + 1)$, và $1 \le 2r$ cho @eq:aps-low-rank.
:::

::: solution exr:aps-coupons
Cho $M$ là số các $j$ có $N_j = 0$. Từ $\log(1 - \frac1n) \ge -\frac1{n-1}$ và $N \le \frac12 n \log n$, ta có
$$ \mathbb{E} M = n \Big( 1 - \frac1n \Big)^N \ge n \exp\Big( - \frac{n \log n}{2(n-1)} \Big) = n^{\frac{n-2}{2(n-1)}} \ge 10^{4/9} > 2.78 , $$
vì số mũ và cơ số đều tăng theo $n$. Phương sai của $M$ không vượt quá kỳ vọng (@ex:rmn-coupon). Theo bất đẳng thức Chebyshev, $\mathbb{P}(M = 0) \le 1/\mathbb{E} M \le 0.36$. Nếu $M \ge 1$ thì sai số ít nhất là $1$. Vậy kỳ vọng của sai số ít nhất là $0.64$.
:::

::: solution exr:aps-noise
Đặt $a = a_m$ và $w = w(T)$. Nếu $\rho = 0$ thì $w = 0$ và $\eta = 0$, nên $T$ chỉ có một điểm và $x = z$. Giả sử $\rho > 0$. Nếu $V$ rỗng thì $\lvert x - z \rvert < \rho$ với mọi $x, z \in T$. Nếu $V$ khác rỗng thì $w(V) \le 2w/\rho$ như trong chứng minh của @thm:aps-section.

Hàm $F(A) = \min_{v \in V} \lvert Av \rvert$ là $1$-Lipschitz trên $\mathbb{R}^{mn}$, và $\mathbb{E} F(A) \ge a - 2w/\rho$ theo @eq:gcp-escape-mean. Theo @thm:lsi-herbst, với xác suất ít nhất là $1 - e^{-a^2/8}$, ta có
$$ F(A) > \mathbb{E} F(A) - \frac a2 \ge \frac a2 - \frac{2w}\rho = \frac{a\rho - 4w}{2\rho} = \frac{2 \eta \sqrt m}\rho . $$
Cho $A$ thỏa mãn bất đẳng thức này, và cho $x$, $z$ và $b$ như trong hệ quả, với $h = x - z$. Khi đó $\lvert Ah \rvert \le 2\eta \sqrt m$. Nếu $\lvert h \rvert \ge \rho$ thì $\lvert Ah \rvert \ge \rho F(A) > 2\eta \sqrt m$, và đây là một mâu thuẫn. Vậy $\lvert h \rvert < \rho$.

Từ $a \ge \sqrt{2m/\pi}$, ta có $\rho \le 4 \sqrt{\frac\pi2} \, \big( \frac w{\sqrt m} + \eta \big)$, trong đó nhân tử nhỏ hơn $5.02$, và $a^2/8 \ge \frac m{4\pi} \ge \frac m{13}$.
:::

::: solution exr:aps-one-bit
Đặt $\gamma_i = \langle A_i, x \rangle$. Đây là các biến $N(0, 1)$ độc lập, và các $A_i'$ độc lập với mọi $\gamma_i$.

1. Ta có $b_i A_i = \lvert \gamma_i \rvert x + b_i A_i'$ hầu chắc chắn. Kỳ vọng là $\sqrt{2/\pi} \, x + \mathbb{E} b_i \, \mathbb{E} A_i' = \sqrt{2/\pi} \, x$.
2. Ta có $0 \le \langle z, \hat x - x \rangle = \langle z - x, \hat x - x \rangle + \langle x, \hat x - x \rangle$. Số hạng cuối cùng là $-\frac12 \lvert \hat x - x \rvert^2$, vì cả hai điểm đều là vectơ đơn vị.
3. Khi cố định các giá trị của các $\gamma_i$, các $b_i$ là những dấu cố định, và các vectơ $b_i A_i'$ là các vectơ Gauss chuẩn tắc độc lập trong $x^\perp$. Tổng của các vectơ này chia cho $\sqrt m$ cũng là một vectơ như vậy.
4. Cho $g'$ là vectơ của phần 3, và $\xi = \sqrt{\frac\pi2} \frac1m \sum_i \lvert \gamma_i \rvert - 1$. Khi đó $z - x = \xi x + \sqrt{\frac\pi{2m}} \, g'$. Phương sai của $\xi$ là $\frac\pi{2m} (1 - \frac2\pi)$, nên $\mathbb{E} \lvert \xi \rvert \le \sqrt{(\frac\pi2 - 1)/m}$. Ngoài ra, $\lvert \langle x, \hat x - x \rangle \rvert = \frac12 \lvert \hat x - x \rvert^2 \le \lvert \hat x - x \rvert \le \Delta(T) \le \sqrt{2\pi} \, w(T)$. Biến $\sup_{p \in T} \langle g', p - x \rangle = \sup_{p \in T} \langle g', p \rangle$ có kỳ vọng là độ rộng của hình chiếu của $T$ lên $x^\perp$, và độ rộng này không vượt quá $w(T)$ (@prop:gcp-width). Theo phần 2, kỳ vọng cần tìm không vượt quá
$$ 2 \Big( \sqrt{\tfrac\pi2 - 1} \cdot \sqrt{2\pi} + \sqrt{\tfrac\pi2} \Big) \frac{w(T)}{\sqrt m} \le \frac{6.3 \, w(T)}{\sqrt m} . $$
:::

::: solution exr:aps-four-moments
1. Hiệu $u^2 - \psi(u)$ là $0$ khi $\lvert u \rvert \le R$ và không vượt quá $u^2 \le u^4/R^2$ trong trường hợp còn lại. Vậy $\mathbb{E} \psi(\langle X, x \rangle) \ge 1 - L/R^2$. Độ dốc của $\psi$ không vượt quá $2R$.
2. Cho $X_i'$ là bản sao. Theo bất đẳng thức Jensen, $\mathbb{E} D \le \frac1N \mathbb{E} \sup_x \sum_i ( \psi(\langle X_i', x \rangle) - \psi(\langle X_i, x \rangle) )$. Các số hạng độc lập và đối xứng, nên ta có thể nhân các số hạng này với các dấu ngẫu nhiên độc lập $\varepsilon_i$. Cận trên đúng tách thành hai cận trên đúng có cùng kỳ vọng, và $\mathbb{E} D \le \frac2N \mathbb{E} \sup_x \sum_i \varepsilon_i \psi(\langle X_i, x \rangle)$. Bây giờ $g_i$ có cùng phân phối với $\varepsilon_i \lvert g_i' \rvert$, trong đó $g_i'$ là một biến $N(0, 1)$ độc lập, và $\mathbb{E} \lvert g_i' \rvert = \sqrt{2/\pi}$. Bất đẳng thức Jensen cho các $g_i'$ cho nhân tử $\sqrt{\pi/2}$.
3. Cố định mẫu. Với hai vectơ đơn vị $x$ và $y$, bình phương khoảng cách của quá trình là $\sum_i ( \psi(\langle X_i, x \rangle) - \psi(\langle X_i, y \rangle) )^2 \le 4R^2 \sum_i \langle X_i, x - y \rangle^2$. Vế phải ứng với quá trình $2R \sum_i g_i \langle X_i, x \rangle$, và cận trên đúng của quá trình này là $2R \, \lvert \sum_i g_i X_i \rvert$. Theo @thm:gcp-sudakov-fernique và $\mathbb{E} \lvert \sum_i g_i X_i \rvert^2 = Nn$, ta có
$$ \mathbb{E} D \le \frac2N \sqrt{\frac\pi2} \cdot 2R \sqrt{Nn} = 4R \sqrt{\frac{\pi n}{2N}} . $$
Vì $u^2 \ge \psi(u)$, ta có $\lambda_{\min}(\Sigma_N) \ge 1 - \frac L{R^2} - D$. Với $R = 2\sqrt L$, kỳ vọng không nhỏ hơn $\frac34 - 8 \sqrt{\frac{\pi L n}{2N}}$. Số này ít nhất là $\frac12$ khi $N \ge 512 \pi L n$, và $512 \pi < 1609$.
:::

::: solution exr:aps-table
Phần kiểm thử của gói chương trình có các số đếm sau đây, với một hạt giống mới cho mỗi cặp $(s, m)$ và nhiều nhất $1000$ bước.

| $m$ | $10$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ | $80$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s = 5$ | $0$ | $2$ | $16$ | $20$ | $20$ | $20$ | $20$ | $20$ |
| $s = 10$ | $0$ | $0$ | $0$ | $11$ | $19$ | $20$ | $20$ | $20$ |
| $s = 20$ | $0$ | $0$ | $0$ | $0$ | $0$ | $3$ | $16$ | $20$ |

Với $m = 90$ đến $120$, mọi số đếm đều là $20$. Số $m$ đầu tiên có ít nhất $10$ lần thành công là $30$, $40$ và $70$, và số $m$ đầu tiên có $20$ lần thành công là $40$, $60$ và $80$. Công thức cho $43.1$, $72.4$ và $117.1$. Trong các lần chạy này, mọi vectơ đều được tìm thấy với số phép đo ít hơn số mà công thức cho. Sự chuyển nằm gần các cận tốt nhất $24.6$, $40.8$ và $65.8$ của @eq:aps-width-tau.
:::

::: solution exr:aps-lean-unique
Dùng giả thiết với $h = z - x$. Ảnh của $h$ là $Az - Ax = 0$, và `simpa` biến $x_i + (z_i - x_i)$ thành $z_i$.

```lean
example {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x : Fin n → ℝ)
    (hx : ∀ h : Fin n → ℝ, A.mulVec h = 0 → h ≠ 0 →
      ∑ i, |x i| < ∑ i, |x i + h i|)
    (z : Fin n → ℝ) (hz : A.mulVec z = A.mulVec x) (hne : z ≠ x) :
    ∑ i, |x i| < ∑ i, |z i| := by
  have h := hx (z - x) (by rw [Matrix.mulVec_sub, hz, sub_self])
    (sub_ne_zero.2 hne)
  simpa using h
```
:::
