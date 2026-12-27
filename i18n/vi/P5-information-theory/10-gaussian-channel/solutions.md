---
title: "Lời giải"
source: content/P5-information-theory/10-gaussian-channel/solutions.md
source_hash: "4954da36"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gchn-opening
1. Ta có $\frac12 \log 16 = 2$ bit.
2. Lấy các bit làm các chữ số nhị phân sau dấu chấm. Khi không có nhiễu, bên nhận đọc được tất cả các chữ số. Vậy giới hạn là do nhiễu.
3. Đường dây mang được 30898 bit. Với công suất gấp đôi, số bit là $6200 \cdot \frac12 \log 2001 = 33996$ bit. Mức tăng là 3098 bit trong một giây, khoảng 10 phần trăm.
:::

::: answer chk:gchn-entropy
1. Ta có $h(X) = \log 1 = 0$. Số được làm tròn có khoảng $0 + 10 = 10$ bit. Ở đây giá trị này là chính xác, vì tất cả $2^{10}$ ô có cùng xác suất.
2. Theo @eq:gchn-normal-entropy, kết quả là $\frac12 \log(8 \pi e) = 3.047$. Mặt khác, $X = 2U$ với một biến chuẩn tắc $U$, nên $h(X) = 2.047 + \log 2 = 3.047$.
3. “Có”. Phân phối đều trên một khoảng dài $\frac14$ mm có giá trị này. Tính bằng micrômét, các số lớn gấp 1000 lần, nên $h$ là $-2 + \log 1000 = 7.966$.
4. Điều kiện thứ ba: tích phân $\int_1^\infty x^2 \cdot \frac1{x^2} \, dx$ là vô hạn. Mật độ bị chặn bởi 1 và chỉ có một bước nhảy.
:::

::: answer chk:gchn-maximum
1. Giá trị lớn nhất là $\frac12 \log \big( 2 \pi e \cdot \frac14 \big) = 1.047$.
2. Trong @eq:gchn-normal-divergence, lấy $\mu = s = t = 1$. Kết quả là $\frac{\log e}2 = 0.721$.
3. Với mật độ $g$ của $\mathcal{N}(0, \sigma^2)$, hàm $-\log g(x)$ có một hằng số và một số hạng chứa $x^2$, nhưng không có số hạng nào chứa $x$.
4. “Có”. Hàm $\log g$ phải là một hằng số cộng với một bội của $|x|$. Vậy $g(x) = \frac12 e^{-|x|}$, và giá trị lớn nhất là $\log 2 + \log e = 2.443$.
:::

::: answer chk:gchn-channel
1. Tổng các bình phương được phép nhiều nhất là 4. Hai từ đầu có tổng 4 và được phép dùng. Từ thứ ba có tổng 5 và không được phép dùng.
2. Tỉ số là $\frac PN = 100$. Khi nhiễu giảm một nửa, tỉ số là 200, và $C$ tăng từ 3.329 lên $\frac12 \log 201 = 3.826$, tức là gần nửa bit.
3. Mọi giá trị trở nên lớn gấp 1000 lần. Theo @prop:gchn-scaling, cả hai entropy tăng thêm $\log 1000$, và hiệu vẫn giữ nguyên.
4. Ta có $P = \frac14 (9 + 1 + 1 + 9) = 5$ và $C = \frac12 \log 6 = 1.292$.
:::

::: answer chk:gchn-coding
1. Số hình cầu là $(1 + 3)^{50} = 2^{100}$.
2. Tổng các bình phương có trung bình bằng $n$ lần trung bình bình phương. Với trung bình bình phương $P$, trung bình này chính là ranh giới $nP$, và một phần đáng kể các từ được lấy sẽ vi phạm ràng buộc. Với $P - \delta$, phần này dần tới 0.
3. Bảng chữ cái đầu vào sẽ là vô hạn. Kết quả trong @cor:ccth-real-output dành cho một bảng chữ cái đầu vào hữu hạn, khi đó các bảng từ tạo thành một tập hữu hạn.
4. Trong hai lần dùng bất đẳng thức Chebyshev. Các số $J$, $\varepsilon$, $v$ và $s$ phụ thuộc vào các mức. Vì các số này cố định nên $\frac v{n \varepsilon^2}$ và $\frac s{n \delta^2}$ dần tới 0.
:::

::: answer chk:gchn-converse
1. Ta có $R - C - \delta = 0.1$. Cận là $2^{-1000} + \frac{0.7805}{10000 \cdot 0.01}$, nhỏ hơn 0.0079.
2. Với $P = N$, giá trị là $\frac{(\log e)^2}2 \cdot \frac34 = 0.781$. Khi $\frac PN \to 0$, số $V$ dần tới 0.
3. Mọi độ phân kỳ bằng 0, nên $(1 - e) \log M \le 1$ và $e \ge 1 - \frac1{\log M}$. Đầu ra không nói gì về thông điệp, và sai số nhỏ nhất thật sự là $1 - \frac1M$. Vậy cận này đúng, nhưng không chặt.
4. Trong trung bình và phương sai của $S$. Cả hai cận đều dùng $\sum_i x_i^2 \le nP$ cho từ của thông điệp $m$. Với một từ có công suất lớn hơn, trung bình của $S$ có thể lớn hơn $nC$.
:::

::: answer chk:gchn-parallel
1. Nếu chỉ một kênh ngập thì $\nu = 1 + 2 = 3$, thấp hơn 4. Vậy các phần công suất là 2 và 0. Kênh thứ hai nhận được công suất nếu mực nước cao hơn 4, tức là với mỗi ngân sách lớn hơn 3.
2. Với $\nu \le \min_j N_j$, mọi số hạng $\max(\nu - N_j, 0)$ đều bằng 0, nhưng ngân sách là số dương.
3. Ta có $0.5 < 0.693$. Vậy trong mô hình này, với mọi tốc độ và mọi dải tần, sai số không thể dần tới 0.
4. Tỉ số $\frac P{N_0 W}$ giữ nguyên, nên $C_W$ trở nên lớn gấp đôi.
:::

::: answer chk:gchn-epi
1. Biến $X + Y$ có phân phối $\mathcal{N}(0, 2)$. Trong @eq:gchn-sum, các số là $\frac12 \log(4 \pi e) = 2.547$ và 2.047. Trong @eq:gchn-epi, cả hai vế là $4 \pi e = 34.16$.
2. Các cận là 1 và $\frac12 \log(4 + 1) = 1.161$.
3. Mật độ $f_S$ có thể bằng 0 trên một khoảng hoặc có thể giảm nhanh về 0, và khi đó không có gì chặn tích phân của $f_X(s - y) \, |\log f_S(s)|$. Mật độ $g$ dương, và $|\log g|$ không vượt quá $a + b s^2$.
4. Biến $X + Y = 0$ không có mật độ, nên $h(X + Y)$ không tồn tại. Hai biến không độc lập.
:::

## Bài tập

::: solution exr:gchn-triangle
**1.** Theo tính đối xứng và với $t = \frac{c - |x|}c$, biến $T = \frac{c - |X|}c$ có mật độ $2t$ trên $[0, 1]$. Ngoài ra $f = \frac tc$. Vậy $h(X) = \log c - \mathbb{E} \log T$. Ở đây $\mathbb{E} \ln T = \int_0^1 2t \ln t \, dt = \big[ t^2 \ln t - \frac{t^2}2 \big]_0^1 = -\frac12$. Do đó $h(X) = \log c + \frac12 \log e$.

**2.** Phân phối đều có entropy $\log(2c) = \log c + 1$. Mật độ tam giác có entropy $\log c + 0.721$. Số này nhỏ hơn, đúng như ta chờ đợi ở một phân phối trên cùng khoảng đó (@exr:gchn-interval).
:::

::: solution exr:gchn-units
**1.** Theo @prop:gchn-scaling, các giá trị lần lượt là $1.5 + 1 = 2.5$, 1.5 và $1.5 - 2 = -0.5$.

**2.** Entropy là $1.5 + \log \frac95 = 2.348$.

**3.** Với $\Delta = 2^{-8}$ theo độ Celsius, số bit vào khoảng $1.5 + 8 = 9.5$, theo @thm:gchn-quantization cho một mật độ liên tục trên một khoảng. Nếu các giá trị Fahrenheit được lưu với 8 chữ số nhị phân thì số bit là 10.3. Lý do là khi đó các ô mịn hơn. Với cùng các ô, số bit không phụ thuộc vào đơn vị.
:::

::: solution exr:gchn-ratios
**1.** Ta có $\frac PN = 2^{2C} - 1$, nên các tỉ số là 1, 3, 15 và 63.

**2.** Tỉ số tăng từ 3 lên 63, nên công suất tăng 21 lần.

**3.** Thêm một bit thì $1 + \frac PN$ được nhân với 4. Khi tỉ số cao, số 1 không quan trọng, nên $\frac PN$ được nhân với gần 4, tức là tăng $10 \log_{10} 4 = 6.02$ dB.
:::

::: solution exr:gchn-equal-channels
**1.** Ta có $2(\nu - 1) = 6$, nên $\nu = 4$. Mỗi kênh nhận 3, và tổng là $2 \cdot \frac12 \log 4 = 2$ bit. Một kênh với toàn bộ công suất cho $\frac12 \log 7 = 1.404$.

**2.** Mực nước là $N + \frac Pk$ và tổng là $\frac k2 \log \big( 1 + \frac P{kN} \big)$. Vì $\frac{\ln(1 + t)}t \to 1$ khi $t \to 0$ nên giới hạn là $\frac P{2N} \log e$. Đây là phép tính của @cor:gchn-band.
:::

::: solution exr:gchn-infinite-value
**1.** Mật độ $f$ không bị chặn gần 0, và không có giới hạn hữu hạn từ bên phải tại 0. Vậy các điều kiện 2 và 1 không được thỏa mãn, còn điều kiện 3 thì có. Biến $X = U^2$ có $\mathbb{P}(X \le x) = \sqrt x$, nên mật độ của biến này là $f$. Ta có $-\ln f(x) = \ln 2 + \frac12 \ln x$, và $\mathbb{E} \ln X = 2 \, \mathbb{E} \ln U = -2$. Tích phân của $f \, |\ln x|$ bằng 2, nên $h(X)$ tồn tại. Giá trị là $\log 2 + \frac12 (-2) \log e = 1 - \log e = -0.443$.

**2.** Hàm $-\frac1{\ln x}$ có đạo hàm $f(x)$. Hàm này bằng 1 tại $\frac1e$ và dần tới 0 khi $x \to 0$. Vậy $\int f = 1$. Đặt $u = -\ln x$. Khi đó $\ln f = u - 2 \ln u$, và số này dương với $u \ge 1$. Ta có
$$ \int f \ln f \, dx = \int_1^\infty \frac{u - 2 \ln u}{u^2} \, du = \infty , $$
vì $\int \frac{du}u$ phân kỳ và $\int \frac{\ln u}{u^2} \, du$ hội tụ. Vậy một biến trên một khoảng bị chặn có thể có entropy bằng $-\infty$. Mật độ này không thuộc lớp mật độ của cuốn sách, vì $f$ không bị chặn.
:::

::: solution exr:gchn-interval
**1.** Đặt $g = \frac1{b - a}$ trên $[a, b]$. Theo @lem:gchn-divergence, $0 \le D(f \,\Vert\, g) = -h(X) + \log(b - a)$. Dấu bằng có nghĩa là $f = g$ tại mọi điểm mà cả hai liên tục.

**2.** Ta thử một mật độ là hằng số trên mỗi phần: $g = \frac\theta{c - a}$ trên $[a, c]$ và $g = \frac{1 - \theta}{b - c}$ trên $(c, b]$. Với mỗi $f$ được phép,
$$ -\int f \log g = \theta \log \frac{c - a}\theta + (1 - \theta) \log \frac{b - c}{1 - \theta} . $$
Số này không phụ thuộc vào $f$, và chính $g$ cũng được phép. Theo @lem:gchn-divergence, số này ít nhất là $h(X)$, và dấu bằng chỉ xảy ra với phân phối có mật độ $g$. Vậy đó là entropy lớn nhất.
:::

::: solution exr:gchn-exponential
**1.** Đặt $g(x) = \frac1m e^{-x/m}$ với $x \ge 0$, và bằng 0 với $x < 0$. Mật độ $f$ của $X$ bằng 0 tại mọi điểm $x < 0$ mà $f$ liên tục, và ta có thể thay đổi $f$ tại các điểm còn lại. Khi đó $-\int f \log g = \log m + \frac{\mathbb{E} X}m \log e = \log(em)$. Theo @lem:gchn-divergence, số này ít nhất là $h(X)$, và dấu bằng xảy ra khi và chỉ khi $X$ có mật độ $g$.

**2.** Phần nguyên của $\frac X\Delta$ bằng $k$ với xác suất $q (1 - q)^k$, trong đó $q = 1 - e^{-\Delta}$. Trung bình của phần nguyên này là $\frac{1 - q}q$, nên
$$ H = -\log q - \frac{1 - q}q \log(1 - q) . $$
Với $\Delta = 1$, entropy này là 1.501, so với $\log e = 1.443$. Với $\Delta = 0.1$, entropy là 4.7652, so với $\log(10 e) = 4.7646$.
:::

::: solution exr:gchn-two-antennas
**1.** Trung bình của hai đầu ra là $x + \frac12 (Z_1 + Z_2)$, với một nhiễu chuẩn có phương sai $\frac N2$. Theo @thm:gchn-coding, bên nhận đạt được mỗi tốc độ nhỏ hơn $C_2 = \frac12 \log(1 + \frac{2P}N)$.

**2.** Đặt $U = \frac{Y_1 + Y_2}{\sqrt 2} = \sqrt 2 \, x + \frac{Z_1 + Z_2}{\sqrt 2}$ và $V = \frac{Y_1 - Y_2}{\sqrt 2} = \frac{Z_1 - Z_2}{\sqrt 2}$. Bên nhận có thể tính $(U, V)$ từ $(Y_1, Y_2)$ và ngược lại.

Ta chỉ ra rằng hai nhiễu mới độc lập và có phân phối $\mathcal{N}(0, N)$. Chỉ cần làm điều này với $N = 1$. Đặt $A = \frac{Z_1 + Z_2}{\sqrt 2}$ và $B = \frac{Z_1 - Z_2}{\sqrt 2}$. Theo phần 3 của @prop:jd-bivariate-normal, cặp $(Z_1, A)$ có mật độ $f_\rho$ với $\rho = \frac1{\sqrt 2}$. Nói riêng, $A$ có phân phối chuẩn tắc, theo phần 2. Mật độ này đối xứng theo hai biến của nó, nên cặp $(A, Z_1)$ cũng có mật độ đó. Bây giờ cho $G$ có phân phối chuẩn tắc và độc lập với $A$. Cũng theo phần 3, cặp $\big( A, \frac{A + G}{\sqrt 2} \big)$ cũng có mật độ $f_\rho$. Vậy $(A, Z_1)$ và cặp này có cùng phân phối. Ta có $B = \sqrt 2 \, Z_1 - A$, và cùng công thức đó biến cặp thứ hai thành $\sqrt 2 \cdot \frac{A + G}{\sqrt 2} - A = G$. Do đó $(A, B)$ có phân phối của $(A, G)$, tức là phân phối của hai biến chuẩn tắc độc lập. Các cặp của những lần dùng khác nhau độc lập, nên tất cả $2n$ nhiễu của một từ độc lập.

Vậy một mã có độ dài $n$ có $2n$ vị trí với công suất nhiễu $N$. Dùng @lem:gchn-product-bound với $\mathcal{N}(0, 2P + N)$ cho các vị trí của $U$ và $\mathcal{N}(0, N)$ cho các vị trí của $V$. Các độ phân kỳ cho $V$ bằng 0. Với $U$, các chữ cái $\sqrt 2 \, x_i$ có tổng các bình phương không vượt quá $2nP$, nên theo @eq:gchn-normal-divergence, tổng các độ phân kỳ không vượt quá $n C_2$. Do đó $(1 - e) \log M - 1 \le n C_2$, và với một tốc độ $R > C_2$, sai số luôn ít nhất là $1 - \frac{C_2}R - \frac1{nR}$.

**3.** Ta có $\big( 1 + \frac PN \big)^2 = 1 + \frac{2P}N + \frac{P^2}{N^2} > 1 + \frac{2P}N$. Khi $\frac PN$ nhỏ, số hạng cuối không quan trọng, và ăng ten thứ hai làm tốc độ tăng gần gấp đôi. Khi $\frac PN$ lớn, ăng ten thứ hai thêm khoảng nửa bit.
:::

::: solution exr:gchn-normal-pair
**1.** Entropy không thay đổi nếu ta trừ đi các trung bình, nên ta có thể giả sử các trung bình bằng 0. Mật độ của @def:bivariate-normal cho
$$ -\ln f(x, y) = \ln \big( 2 \pi \sigma_1 \sigma_2 \sqrt{1 - \rho^2} \big) + \frac1{2 (1 - \rho^2)} \Big( \frac{x^2}{\sigma_1^2} - \frac{2 \rho x y}{\sigma_1 \sigma_2} + \frac{y^2}{\sigma_2^2} \Big) . $$
Trung bình của biểu thức trong ngoặc là $1 - 2 \rho^2 + 1 = 2 (1 - \rho^2)$. Vậy số hạng cuối có trung bình 1, và khi đổi sang $\log$, số hạng này trở thành $\log e$.

**2.** Ta có $h(X) + h(Y) = \log(2 \pi e \, \sigma_1 \sigma_2)$. Hiệu là $-\log \sqrt{1 - \rho^2}$.

**3.** Cho $X$ có phân phối $\mathcal{N}(0, P)$ và $Y = X + Z$. Hiệp phương sai là $P$, nên $\rho^2 = \frac{P^2}{P (P + N)} = \frac P{P + N}$ và $1 - \rho^2 = \frac N{P + N}$. Từ đó ta được $\frac12 \log \frac{P + N}N = C$. Số này cũng là $h(Y) - h(Z)$ với đầu vào chuẩn. Vậy với cặp này, công thức của phần 2 phù hợp với @eq:gchn-information.
:::

::: solution exr:gchn-bit-energy
**1.** Bất đẳng thức $r < W \log(1 + \frac P{N_0 W})$ có nghĩa là $2^\rho < 1 + \frac P{N_0 W}$. Ngoài ra $P = E_b r$, nên $\frac P{N_0 W} = \rho \, \frac{E_b}{N_0}$.

**2.** Ta có $\frac{2^\rho - 1}\rho = \ln 2 \int_0^1 2^{\rho s} \, ds$. Tích phân này tăng ngặt theo $\rho$ và dần tới 1.

**3.** Các số là $\frac{63}6 = 10.5$, 1.5, 1 và 0.718. Tính bằng đêxiben, các số này là 10.21, 1.76, 0 và $-1.44$.

**4.** Giá trị 3 dB ứng với tỉ số 1.995. Phương trình $\frac{2^\rho - 1}\rho = 1.995$ có nghiệm $\rho = 2.65$, tìm được bằng cách chia đôi một khoảng. Theo phần 2, chỉ có thể dùng các giá trị $\rho$ nhỏ hơn.
:::

::: solution exr:gchn-uniform-noise
**1.** Biến $X + Z$ có một mật độ là hằng số từng khúc trên $[-2, 2]$. Theo @exr:gchn-interval, entropy của biến này không vượt quá $\log 4 = 2$, và $h(Z) = \log 2 = 1$. Nếu $X$ là $1$ hoặc $-1$ với xác suất bằng nhau thì $X + Z$ có phân phối đều trên $[-2, 2]$, và hiệu là 1.

**2.** Lấy tất cả $2^n$ từ gồm các chữ cái $1$ và $-1$. Với chữ cái $1$, đầu ra thuộc $[0, 2]$; với chữ cái $-1$, đầu ra thuộc $[-2, 0]$. Dấu của đầu ra cho chữ cái, và đầu ra 0 có xác suất 0.

**3.** Mật độ của từ đầu ra không vượt quá $2^{-n}$, và bằng 0 ở ngoài $[-2, 2]^n$. Gọi $Q$ là phân phối đều trên $[-2, 2]^n$, có mật độ $4^{-n}$. Theo tính chất 2 của @sec:gchn-converse, xác suất thành công đối với $m$ không vượt quá $2^n Q(D_m)$. Các số $Q(D_m)$ có tổng không vượt quá 1, nên trung bình không vượt quá $\frac{2^n}M$.

**4.** Bây giờ $X + Z$ thuộc $[-A - 1, A + 1]$, nên hiệu không vượt quá $\log(2A + 2) - 1 = \log(A + 1)$. Dấu bằng xảy ra với $A + 1$ mức có xác suất bằng nhau $-A, -A + 2, \ldots, A$, vì các khoảng của đầu ra ghép với nhau không có khe hở. Tất cả các từ gồm những mức này tạo thành một mã có tốc độ $\log(A + 1)$ và không có sai số.
:::

::: solution exr:gchn-large-power
**1.** Gọi $\overline N$ là trung bình của các $N_j$ và đặt $\nu = \overline N + \frac Pk$. Điều kiện nói rằng $P \ge k \max_i N_i - k \overline N$, tức là $\nu \ge \max_i N_i$. Vậy mọi số hạng $\nu - N_j$ ít nhất là 0, và tổng của chúng là $k \nu - k \overline N = P$. Do đó $P_j = \frac Pk + \overline N - N_j$.

**2.** Ở đây $\overline N = \frac83$ và điều kiện là $P \ge 7$. Với $P = 13$, mực nước là 7 và các phần công suất là 6, 5 và 2. Tổng là $\frac12 \log \big( 7 \cdot \frac72 \cdot \frac75 \big) = 2.550$. Các phần công suất bằng nhau cho 2.489.

**3.** Khi $P$ lớn, hiệu là $\sum_j \frac12 \log \frac{\overline N + P/k}{N_j + P/k}$. Mỗi thương dần tới 1.
:::

::: solution exr:gchn-worst-noise
**1.** Biến $T$ được định nghĩa khi $f(Z) > 0$, và điều này có xác suất 1. Cặp $(Z, Y)$ có mật độ đồng thời $f(z) \, \varphi_P(y - z)$. Hàm dưới dấu tích phân không âm, nên ta có thể lấy tích phân theo $z$ trước:
$$ \mathbb{E} T \le \int \frac{q(y)}{\varphi_{P + N}(y)} \Big( \int \varphi_N(z) \, \varphi_P(y - z) \, dz \Big) dy = \int q(y) \, dy = 1 . $$
Tích phân bên trong là $\varphi_{P + N}(y)$ theo @ex:jd-normal-sum. Ở đây có dấu $\le$ vì các điểm mà $f(z) = 0$ bị bỏ ra ngoài.

**2.** Các mật độ $q$ và $f$ là các mật độ thuần, nên $\ln T$ có trung bình hữu hạn, và $\mathbb{E} \ln T \le \mathbb{E} T - 1 \le 0$. Ta có $\mathbb{E} Z^2 = N$ và $\mathbb{E} Y^2 = P + N$, nên các phần $\frac{Z^2}{2N}$ và $\frac{Y^2}{2(P + N)}$ đều có trung bình $\frac12$ và triệt tiêu nhau:
$$ \mathbb{E} \ln \frac{\varphi_N(Z)}{\varphi_{P + N}(Y)} = \frac12 \ln \frac{P + N}N . $$
Do đó $\mathbb{E} \log q(Y) - \mathbb{E} \log f(Z) + \frac12 \log \frac{P + N}N \le 0$, và đây là điều cần chứng minh.

**3.** Nhiễu chuẩn cho dấu bằng, nên đó là nhiễu xấu nhất. Bất đẳng thức công suất entropy cho $h(Y) - h(Z) \ge \frac12 \log \big( 1 + 2 \pi e P \, 2^{-2h(Z)} \big)$. Vì $2^{2h(Z)} \le 2 \pi e N$ nên cận này ít nhất bằng cận của phần 2. Cận này lớn hơn nếu nhiễu không có phân phối chuẩn.
:::

::: solution exr:gchn-counting-questions
**1.** Cho $U$ có phân phối đều trên $[0, 1]$ và độc lập với $K$. Mật độ của $K + U$ là $\mathbb{P}(K = k)$ trên khoảng $(k, k + 1)$. Vậy $h(K + U) = H(K)$. Phương sai là $\operatorname{Var} K + \frac1{12}$. Bây giờ dùng @thm:gchn-gaussian-maximum ở dạng cho phương sai.

**2.** Phương sai là $\frac14$. Vế trái là 1, vế phải là $\frac12 \log \frac{2 \pi e}3 = 1.255$.

**3.** Giả sử các đồng xu cân đối và độc lập. Đây là một phân phối có thể xảy ra, và phương pháp phải thành công với tất cả $2^k$ trạng thái. Các đồng xu có entropy $k$. Các câu trả lời $K_1, \ldots, K_s$ xác định các đồng xu, nên $k \le H(K_1, \ldots, K_s) \le \sum_i H(K_i)$. Nếu tập $i$ có $m$ đồng xu thì $\operatorname{Var} K_i = \frac m4 \le \frac k4$. Vậy mỗi số hạng không vượt quá $\frac12 \log \big( 2 \pi e (\frac k4 + \frac1{12}) \big)$.

**4.** Với $k = 100$, một câu trả lời có không quá 4.371 bit, và $\frac{100}{4.371} = 22.9$. Vậy cần ít nhất 23 tập. Với $\log 101 = 6.658$, ta chỉ được $15.02$, tức là ít nhất 16 tập.
:::

::: solution exr:gchn-time-slots
**1.** Chỉ có $\frac n2$ lần dùng có ích, và đầu ra của các lần khác không nói gì. Các chữ cái của một từ tại các vị trí có ích có tổng các bình phương không vượt quá $nP = \frac n2 \cdot 2P$. Vậy một mã cũng chính là một mã có độ dài $\frac n2$ với ràng buộc công suất $2P$. Theo @cor:gchn-capacity, ranh giới của mã này là $\frac12 \log(1 + \frac{2P}N)$ cho mỗi vị trí có ích, và là một nửa số đó cho mỗi lần trong $n$ lần dùng.

**2.** Với tỉ số 1000, các số là 2.742 và 4.984, nên việc tắt kênh làm mất gần một nửa. Với tỉ số 0.01, các số là 0.00714 và 0.00718. Khi tỉ số cao, số lần dùng là quan trọng. Khi tỉ số thấp, năng lượng là quan trọng, và năng lượng không bị mất.

**3.** Dùng $\lfloor \theta n \rfloor$ vị trí với ràng buộc công suất $\frac P\theta$, và gửi 0 tại các vị trí khác. Tổng các bình phương không vượt quá $nP$. Theo @thm:gchn-coding, tại các vị trí này có thể đạt được mỗi tốc độ nhỏ hơn $\frac12 \log(1 + \frac P{\theta N})$, và tỉ lệ các vị trí này dần tới $\theta$. Đặt $t = \frac P{\theta N}$. Đạo hàm của $\theta \ln(1 + \frac P{\theta N})$ là $\ln(1 + t) - \frac t{1 + t}$. Đạo hàm này dương với $t > 0$, vì biểu thức này bằng 0 tại $t = 0$ và có đạo hàm $\frac t{(1 + t)^2}$.

**4.** Mỗi bên gửi có ranh giới $\frac14 \log(1 + \frac{2P}N)$ của phần 1. Tổng là $\frac12 \log(1 + \frac{2P}N)$, đúng bằng ranh giới của một bên gửi có ràng buộc công suất $2P$. Vậy việc luân phiên không làm mất gì trong tổng, nếu mỗi bên dành công suất của mình cho lượt của mình.
:::

::: solution exr:gchn-two-levels
**1.** Ở đây $q(y) = \frac12 \varphi_1(y - a) + \frac12 \varphi_1(y + a) = \varphi_1(y) \, e^{-a^2/2} \cosh(ay)$. Với $x = \pm a$, ta có $\varphi_1(y - x) = \varphi_1(y) \, e^{xy - a^2/2}$. Vậy $\ln \frac{\varphi_1(y - x)}{q(y)} = xy - \ln \cosh(ay)$, và $\mathbb{E} XY = \mathbb{E} X^2 = a^2$. Cùng với @eq:gchn-mean-divergence, đây là điều cần chứng minh.

**2.** Ta có $\cosh t = \sum_k \frac{t^{2k}}{(2k)!}$ và $e^{t^2/2} = \sum_k \frac{t^{2k}}{2^k k!}$. Ngoài ra $(2k)! \ge 2^k k!$, vì $(2k)!$ là tích của $k!$ và $k$ thừa số $k + 1, \ldots, 2k$, và các thừa số này ít nhất là 2 khi $k \ge 1$.

**3.** Chia đầu vào và đầu ra cho $\sqrt N$. Phép chia này không thay đổi $I$ và cũng không thay đổi $C$, nên ta có thể lấy công suất nhiễu là 1 và $a^2 = u$. Theo phần 2, $\ln \cosh(aY) \le \frac{a^2 Y^2}2$, và $\mathbb{E} Y^2 = 1 + a^2$. Vậy
$$ I(X; Y) \ge \Big( u - \frac{u (1 + u)}2 \Big) \log e = \Big( \frac u2 - \frac{u^2}2 \Big) \log e . $$
Mặt khác, $C = \frac12 \ln(1 + u) \log e \le \frac u2 \log e$. Bất đẳng thức bên trái là @thm:gchn-capacity-formula.

**4.** Bây giờ $u = \frac P{N_0 W}$, và mỗi từ gồm các mức này có công suất đúng bằng $P$. Với $W$ cố định, mã ngẫu nhiên của @cor:ccth-real-output đạt được mỗi tốc độ nhỏ hơn $I$ cho mỗi mẫu, như trong chứng minh của @thm:gchn-coding. Trong một giây, đó là mỗi tốc độ nhỏ hơn $2W I \ge \frac P{N_0} \log e \cdot (1 - \frac P{N_0 W})$. Vậy với mỗi $r < \frac P{N_0} \log e$, có một dải tần đủ rộng. Với hai mức, ta có thể đến gần giới hạn $-1.59$ dB bao nhiêu tùy ý.
:::

::: solution exr:gchn-mean-power
**1.** Đặt $M' = \lceil 2^{nR} \rceil$. Theo @thm:gchn-coding, tồn tại các mã có $M'$ từ, có ràng buộc công suất $2P$ và có các sai số lớn nhất $\lambda_n \to 0$, vì $R < C(2P)$. Thêm $M'$ thông điệp nữa, và gán cho mỗi thông điệp này từ gồm toàn số 0. Trung bình của các công suất không vượt quá $\frac12 \cdot 2P = P$. Bộ giải mã vẫn như cũ. Các thông điệp mới có thể bị mất, nên sai số trung bình không vượt quá $\frac12 (\lambda_n + 1)$, và số này dần tới $\frac12$.

Trong @thm:gchn-strong-converse, mỗi từ phải có công suất không vượt quá $P$. Ở đây một nửa số từ có thể có công suất $2P$. Với một từ như vậy, trung bình của $S$ có thể lớn hơn $nC(P)$, và chứng minh không còn đúng.

**2.** Ta có thể lấy $R > 0$. Hàm $C$ liên tục, nên có một $\varepsilon'$ với $0 < \varepsilon' < \varepsilon$ và $R < C\big( \frac P{1 - \varepsilon'} \big)$. Lấy các mã có $M' = \lceil 2^{nR} \rceil$ từ, có ràng buộc công suất $\frac P{1 - \varepsilon'}$ và có các sai số lớn nhất $\lambda_n \to 0$. Thêm $s = \big\lceil \frac{\varepsilon'}{1 - \varepsilon'} M' \big\rceil$ thông điệp với từ gồm toàn số 0. Khi đó $M' + s \ge \frac{M'}{1 - \varepsilon'}$, nên trung bình của các công suất không vượt quá $\frac{M'}{M' + s} \cdot \frac P{1 - \varepsilon'} \le P$. Sai số trung bình không vượt quá $\lambda_n + \frac s{M' + s}$. Số hạng thứ hai dần tới $\varepsilon'$, vì $M' \to \infty$. Vậy tổng nhỏ hơn $\varepsilon$ với mọi $n$ đủ lớn.

**3.** Điều kiện $0.6 < \frac12 \log \big( 1 + \frac1{1 - \varepsilon} \big)$ có nghĩa là $\frac1{1 - \varepsilon} > 2^{1.2} - 1 = 1.297$. Vậy mỗi $\varepsilon > 0.2293$ đều được. Cận @eq:gchn-weak dần tới $1 - \frac{0.5}{0.6} = 0.167$ và chỉ loại trừ các sai số nhỏ hơn số đó. Định lý trong luận án lấp khoảng trống này: 0.229 là ranh giới thật.

**4.** Lấy một số $p > P$ với $R > C(p)$. Trong một mã có giới hạn @eq:gchn-mean-power, số thông điệp có từ với công suất lớn hơn $p$ ít hơn $\frac Pp M$, vì nếu không thì trung bình sẽ lớn hơn $P$. Vậy có hơn $(1 - \frac Pp) M$ thông điệp có từ với công suất không vượt quá $p$. Chỉ giữ các thông điệp này. Chúng tạo thành một mã có ràng buộc công suất $p$ và có tốc độ ít nhất là $R - \frac an$, trong đó $a = -\log(1 - \frac Pp)$. Với $n$ lớn, tốc độ này lớn hơn một số cố định lớn hơn $C(p)$. Theo @thm:gchn-strong-converse, sai số trung bình của các thông điệp được giữ dần tới 1. Sai số lớn nhất của cả mã không nhỏ hơn sai số trung bình đó.

Vậy sai số trung bình bỏ qua việc một phần các thông điệp bị mất, còn sai số lớn nhất thì không.
:::

::: solution exr:gchn-many-levels
**1.** Đặt $d_k = x_j - x_k$. Khi đó $J_j(z) = -\ln \frac1m \sum_k e^{-d_k^2/2 - d_k z}$. Số hạng $k = j$ bằng 1, nên $J_j \le \ln m$. Mỗi số mũ là $\frac{z^2}2 - \frac{(d_k + z)^2}2 \le \frac{z^2}2$, nên $J_j \ge -\frac{z^2}2$. Gọi $w_k$ là các số hạng của tổng, chia cho tổng. Các trọng số này là một phân phối trên các mức. Đạo hàm $J_j'$ là trung bình của $d_k$ theo các trọng số, và $|d_k| \le 2A$. Còn $J_j''$ bằng trừ phương sai của $d_k$ theo các trọng số. Các số $d_k$ thuộc một khoảng có độ dài $2A$, nên phương sai không vượt quá $A^2$.

**2.** Ba cận này cũng đúng cho trung bình $J$. Ta có $G'' = \varphi_1'' J + 2 \varphi_1' J' + \varphi_1 J''$, với $\varphi_1' = -z \varphi_1$ và $\varphi_1'' = (z^2 - 1) \varphi_1$. Các tích phân là
$$ \int |\varphi_1''| \, dz = 4 \varphi_1(1) < 1 , \quad \int |\varphi_1''| \, \frac{z^2}2 \, dz \le \frac12 (3 + 1) = 2 , \quad \int |\varphi_1'| \, dz = 2 \varphi_1(0) < 0.8 . $$
Với $|J| \le \ln m + \frac{z^2}2$, tổng không vượt quá $\ln m + 2 + 2 \cdot 0.8 \cdot 2A + A^2$.

**3.** Trên một ô $[b, b + s]$, tích phân từng phần hai lần:
$$ \frac s2 \big( G(b) + G(b + s) \big) - \int_b^{b + s} G \, dz = \int_b^{b + s} \frac{(z - b)(b + s - z)}2 \, G''(z) \, dz . $$
Thừa số trước $G''$ không vượt quá $\frac{s^2}8$. Cộng theo tất cả các ô.

**4.** Chương trình của @sec:gchn-channel cho các giá trị sau tại 10 dB, ở đó $C = 1.730$.

| số mức | 2 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- |
| số bit | 0.997 | 1.582 | 1.634 | 1.642 | 1.644 | 1.644 |

Với $m = 64$, ta có $A = 5.39$. Với $s = 0.001$, sai số nhỏ hơn 0.00001 bit. Phần của tổng ở ngoài $[-10, 10]$ nhỏ hơn $10^{-18}$.

Các giá trị không dần tới $C$. Khi có nhiều mức, đầu vào đến gần phân phối đều trên $[-\sqrt{3P}, \sqrt{3P}]$, và theo @thm:gchn-capacity-formula, chỉ phân phối chuẩn đạt được $C$. Theo @ex:gchn-uniform-input, phần bị mất với đầu vào đều nhỏ hơn 0.255 bit. Ở đây phần này là 0.086 bit. Các tổng của dấu trong @lem:gchn-levels không bị mất như vậy, vì phân phối của chúng không phẳng.
:::

::: solution exr:gchn-lean-water
Như trong chứng minh của @thm:gchn-water-filling, $\ln \frac{N + P}\nu \le \frac{N + P}\nu - 1$ với mỗi kênh trong hai kênh. Tổng của các vế phải không vượt quá 0, vì $N_1 + P_1 + N_2 + P_2 \le 2 \nu$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem water_two (N₁ N₂ ν P₁ P₂ : ℝ) (h₁ : 0 < N₁) (h₂ : 0 < N₂)
    (hν₁ : N₁ ≤ ν) (hP₁ : 0 ≤ P₁) (hP₂ : 0 ≤ P₂)
    (hsum : P₁ + P₂ ≤ (ν - N₁) + (ν - N₂)) :
    Real.log (1 + P₁ / N₁) + Real.log (1 + P₂ / N₂)
      ≤ Real.log (ν / N₁) + Real.log (ν / N₂) := by
  have hν : 0 < ν := by linarith
  have step : ∀ N P : ℝ, 0 < N → 0 ≤ P →
      Real.log (1 + P / N) ≤ Real.log (ν / N) + ((N + P) / ν - 1) := by
    intro N P hN hP
    have h := Real.log_le_sub_one_of_pos (show 0 < (N + P) / ν by positivity)
    have e : 1 + P / N = ν / N * ((N + P) / ν) := by field_simp
    rw [e, Real.log_mul (by positivity) (by positivity)]
    linarith
  have a := step N₁ P₁ h₁ hP₁
  have b := step N₂ P₂ h₂ hP₂
  have c : (N₁ + P₁) / ν + (N₂ + P₂) / ν ≤ 2 := by
    rw [← add_div, div_le_iff₀ hν]
    linarith
  linarith
```

Chứng minh chỉ dùng $\nu > 0$ và tổng của các phần công suất. Nếu $N_2 > \nu$ thì $\ln \frac\nu{N_2}$ âm, và giả thiết về tổng đòi hỏi $P_1 < \nu - N_1$. Vậy bất đẳng thức vẫn đúng, nhưng không còn cách chia công suất được phép nào đạt tới vế phải.
:::
