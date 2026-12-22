---
title: "Lời giải"
source: content/C6-signal-processing/03-discrete-fourier-transform/solutions.md
source_hash: "2da1270c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fftp-opening
1. Khoảng cách là $\frac{48000}{2000} = 24$ Hz. Vì $\frac{440}{24} = 18.33$, ngăn gần nhất là ngăn 18, tại 432 Hz.
2. $X[7] = 2 + i$ và $X[5] = -4i$. Với một bản ghi thực, $X[0]$ và $X[4]$ là số thực, nhưng bạn không biết giá trị của chúng.
3. Ít nhất một giây, tốt hơn là hai. Khoảng cách $\frac FN$ bằng một chia cho thời gian của bản ghi tính bằng giây, nên một tốc độ cao hơn không thay đổi gì.
:::

::: answer chk:fftp-windows
1. Với cửa sổ chữ nhật, chỉ ngăn 10. Với cửa sổ Hann, các ngăn 9, 10 và 11, theo @prop:fftp-cosine-windows (c).
2. Cửa sổ chữ nhật. Búp chính của nó kết thúc cách đỉnh một ngăn, còn búp chính của các cửa sổ khác kết thúc cách đỉnh hai ngăn trở lên. Các búp phụ ít gây hại khi hai biên độ bằng nhau.
3. $\hat w(0) = \frac N2$, và $\sum w[n]^2 = N(\frac14 + \frac18) = \frac{3N}{8}$ với $N \ge 3$. Băng thông nhiễu là $N \cdot \frac{3N}{8} \cdot \frac{4}{N^2} = \frac32$.
:::

::: answer chk:fftp-factoring
1. $12 = 2 \cdot 2 \cdot 3$ cho $12 \cdot (7 + 2) = 108$ phép nhân, so với $144$. Với một độ dài ngắn như vậy, phần tiết kiệm được là nhỏ.
2. $N = 8$, và $k_2$ là $0$ hoặc $1$. Với $k_2 = 1$ và $n_1 = 1, 2, 3$, các hệ số là $e^{-\pi i/4}$, $-i$ và $e^{-3\pi i/4}$. Các hệ số còn lại bằng $1$.
3. Nó cho thấy biến đổi của một bản ghi ngắn hơn. Các ngăn cách nhau $\frac{F}{1008}$, và một âm trước đây nằm trên một ngăn thì bây giờ nằm giữa hai ngăn. Số phép nhân là $1008 \cdot (21 + 7 - 1) = 27216$.
:::

::: answer chk:fftp-bluestein
1. Với $N = 500$, ta cần $L \ge 999$, nên $L = 1024$. Với $N = 520$, ta cần $L \ge 1039$, nên $L = 2048$.
2. $c = (1, e^{-\pi i/3}, e^{-4\pi i/3})$. Khi đó $c[3] = e^{-3\pi i} = -1$, khác $c[0]$, vì $N$ lẻ.
3. Một biến đổi độ dài $2^t$ chỉ cần khoảng một phần tư công việc hoặc ít hơn, vì thuật toán Bluestein cần ít nhất hai biến đổi độ dài $L \ge 2N - 1$. Sai số làm tròn cũng ít hơn.
:::

::: answer chk:fftp-overlap
1. Ở đây $M = 2$. Khối $j$ cho các đầu ra tại $4j \le n \le 4j + 5$. Vậy $n = 4j$ và $n = 4j + 1$ nhận hai đóng góp khi $j \ge 1$.
2. Tích chập vòng độ dài $B$ đặt $M$ đầu ra cuối của khối chồng lên $M$ đầu ra đầu của nó. Không thể tách các tổng này ra được nữa.
3. $B = 4096 - 128 = 3968$ mẫu, tức là $0.496$ giây.
:::

::: answer chk:fftp-toeplitz
1. Có, $(j - k) \bmod N$ chỉ phụ thuộc vào $j - k$. Tích cũng tuần hoàn: $C_c C_d x = c \circledast (d \circledast x) = (c \circledast d) \circledast x$.
2. $\hat t(\omega) = 2 - 2\cos \omega$, bằng $0$ tại $\omega = 0$. Vậy giả thiết $\hat t > 0$ không đúng. Các hàng của $C_N$ có tổng $2 - 1 - 1 = 0$, nên $C_N \cdot (1, \dots, 1) = 0$, và $C_N$ suy biến.
3. Nhiều nhất $2K$. Phần đuôi @eq:fftp-tail bằng $0$, nên định lý đúng với mỗi $\varepsilon > 0$.
:::

::: answer chk:fftp-rounding
1. Gấp đôi. Mẫu số gần bằng 1 nên ảnh hưởng của nó nhỏ.
2. Các sai số cộng lại ở bậc nhất. Phép chia cho $N = 2^t$ là chính xác trong số học nhị phân, nên cận là $2 \cdot 4.83\, u \log_2 N$.
3. Không. Chuẩn của $X$ là $N = 65536$, nên định lý cho phép các sai số lên đến $4.6 \cdot 10^{-6} \cdot 65536 = 0.30$ theo chuẩn.
:::

::: answer chk:fftp-periodogram
1. Các đoạn có 256 mẫu. Trung bình là $1$, và độ lệch chuẩn là $\frac{1}{\sqrt8} = 0.354$. Có $127$ ngăn giữa $0$ và tần số gấp.
2. Tại ngăn này, $e^{-5} = 0.0067$. Với tung độ lớn nhất, $1 - (1 - e^{-5})^{511} = 0.968$. Vậy nhiễu gần như luôn tạo ra một đỉnh như thế.
3. Chúng có một phân phối khác, $\sigma^2 \chi^2(1)$ thay cho phân phối mũ. Phân phối này đặt nhiều trọng số hơn vào các giá trị lớn. Một phần hằng của tín hiệu cũng hiện ra ở ngăn 0.
:::

## Lời giải

::: solution exr:fftp-bin-distance
Khoảng cách là $\frac{44100}{4096} = 10.7666$ Hz, và vị trí là $\frac{440 \cdot 4096}{44100} = 40.87$. Bản ghi kéo dài $\frac{4096}{44100} = 0.0929$ giây, bằng một chia cho khoảng cách đó.
:::

::: solution exr:fftp-half-ones
$X[0] = 4$. Với $k \ne 0$, tổng cấp số nhân là
$$ X[k] = \frac{1 - e^{-\pi i k}}{1 - e^{-\pi i k/4}} . $$
Với $k \ne 0$ chẵn, số này bằng $0$. Với $k$ lẻ, tử số là $2$, và $\frac{2}{1 - e^{-i\theta}} = 1 - i \cot \frac\theta2$ với $\theta = \frac{\pi k}{4}$. Vì $\cot \frac\pi8 = 1 + \sqrt2$ và $\cot \frac{3\pi}{8} = \sqrt2 - 1$,
$$ X = \big( 4,\ 1 - 2.4142\, i,\ 0,\ 1 - 0.4142\, i,\ 0,\ 1 + 0.4142\, i,\ 0,\ 1 + 2.4142\, i \big) . $$
Độ lớn tại $k = 1$ và $k = 3$ là $2.6131$ và $1.0824$. Bản ghi này là bản ghi hằng độ dài $4$ được thêm bốn số không. Vậy các phần tử chẵn là các ngăn của độ dài 4, nơi một hằng số chỉ hiện ra ở ngăn 0. Các phần tử lẻ cho thấy đường cong $\lvert \hat r \rvert$ ở giữa các không điểm của nó.
:::

::: solution exr:fftp-circulant
$$ C = \begin{pmatrix} 4 & 1 & 0 & 1 \\ 1 & 4 & 1 & 0 \\ 0 & 1 & 4 & 1 \\ 1 & 0 & 1 & 4 \end{pmatrix} . $$
Các trị riêng là biến đổi của cột đầu tiên, $4 + (-i)^k + i^k = 4 + 2\cos \frac{\pi k}{2}$, tức là $6, 4, 2, 4$. Định thức là tích của chúng, $192$.
:::

::: solution exr:fftp-counts
$360 = 2^3 \cdot 3^2 \cdot 5$ cho $360 \cdot (6 + 6 + 5 + 5) = 7920$. $1000 = 2^3 \cdot 5^3$ cho $1000 \cdot (21 + 5) = 26000$. Số nguyên tố $1009$ cho $1009^2 = 1018081$. $1024 = 2^{10}$ cho $1024 \cdot (20 + 9) = 29696$.

Nếu bạn không cần đúng các ngăn đó, hãy thêm 15 số không và dùng $1024$. Đường cong $\hat x$ giữ nguyên, và bạn thấy nó ở những điểm khác, cách nhau $\frac{F}{1024}$. Nếu bạn bỏ 9 mẫu thì chính đường cong thay đổi chút ít. Nếu các ngăn của $1009$ là quan trọng, chẳng hạn vì bản ghi chứa trọn các vòng quay, hãy dùng thuật toán Bluestein với $26594$ phép nhân.
:::

::: solution exr:fftp-bins
(a) Đặt $\omega = \frac{2\pi k}{N}$ trong $\hat x(\omega) = \sum_{n=0}^{N-1} x[n]\, e^{-in\omega}$. (b) Các số không chẳng thêm gì vào tổng, nên $Y[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i kn/L}$. (c) Vì $e^{-2\pi i Nn/N} = 1$, ta có $X[N - k] = \sum_n x[n]\, e^{2\pi i kn/N}$, và với $x$ thực, đây là liên hợp của $X[k]$. Mỗi chỉ số lớn hơn $\frac N2$ có dạng $N - k$ với một $k$ nhỏ hơn $\frac N2$.

Biến đổi ngược cho $x$ từ $X[0], \dots, X[N-1]$, và $x$ cho $\hat x$. Viết ra bằng @eq:fftp-kernel,
$$ \hat x(\omega) = \frac1N \sum_{k=0}^{N-1} X[k]\, \hat r\big( \omega - \tfrac{2\pi k}{N} \big) . $$
Vậy mỗi giá trị có được sau khi đệm là một tổ hợp của $N$ giá trị mà ta đã có.
:::

::: solution exr:fftp-hann
1. Cửa sổ Hann là $w[n] = \frac12 - \frac14 e^{2\pi i n/N} - \frac14 e^{-2\pi i n/N}$ với $0 \le n < N$. Một thừa số $e^{2\pi i jn/N}$ thay $\omega$ bằng $\omega - \frac{2\pi j}{N}$ trong biến đổi. Vậy
$$ \hat w(\omega) = \tfrac12 \hat r(\omega) - \tfrac14 \hat r\big( \omega - \tfrac{2\pi}{N} \big) - \tfrac14 \hat r\big( \omega + \tfrac{2\pi}{N} \big) , $$
chính là @eq:fftp-cosine với $J = 1$ và $a_0 = a_1 = \frac12$. Cùng bước đó áp dụng cho $x[n]\, w[n]$ tại ngăn $k$ cho $\frac12 X[k] - \frac14 X[k-1] - \frac14 X[k+1]$. Các chỉ số được lấy modulo $N$ vì $e^{-2\pi i kn/N}$ có chu kỳ $N$ theo $k$. Với $J$ tổng quát, viết mỗi số hạng $(-1)^j a_j \cos \frac{2\pi jn}{N}$ thành $\frac{(-1)^j a_j}{2} (e^{2\pi i jn/N} + e^{-2\pi i jn/N})$ rồi cộng lại.
2. $\hat r(\frac{2\pi \ell}{N})$ bằng $0$ trừ khi $\ell$ là một bội của $N$. Trong $\hat w(\frac{2\pi k}{N})$, các đối số có $\ell = k$ và $\ell = k \pm j$ với $j \le J$. Với $J < k < N - J$, tất cả chúng nằm hẳn giữa $0$ và $N$, nên mọi số hạng bằng $0$.
3. $X = (N, 0, \dots, 0)$. Vậy các phần tử là $\frac N2$ tại ngăn 0 và $-\frac N4$ tại các ngăn $1$ và $N - 1$. Mọi phần tử khác bằng $0$.
:::

::: solution exr:fftp-real
Cho $E$ và $O$ là các biến đổi độ dài $\frac N2$ của $x[2n]$ và $x[2n+1]$. Theo tính tuyến tính, $Z = E + iO$. Cả hai phần đều thực, nên @prop:fftp-bins (c) cho $\overline{E[\frac N2 - k]} = E[k]$ và điều tương tự cho $O$, trong đó chỉ số lấy modulo $\frac N2$. Do đó $\overline{Z[\frac N2 - k]} = E[k] - iO[k]$. Tổng và hiệu với $Z[k]$ cho hai công thức. Bước cuối là @thm:fftp-cooley-tukey với $N_1 = 2$: tổng bên ngoài có hai số hạng $E[k]$ và $\pm e^{-2\pi i k/N} O[k]$.

Với $x = (0, \dots, 5)$, ta có $z = (i, 2 + 3i, 4 + 5i)$. Khi đó $Z[0] = 6 + 9i$, nên $E[0] = 6$ và $O[0] = 9$, như trong ví dụ. Từ $E[1] = O[1] = -3 + \sqrt3\, i$, ta được $Z[1] = (-3 + \sqrt3\, i)(1 + i)$ và $Z[2] = (-3 - \sqrt3\, i)(1 + i)$, và các công thức trả lại $E[1]$ và $O[1]$.
:::

::: solution exr:fftp-block-length
Ở đây $M = 32$. Chi phí $\frac{L(\log_2 L + 1)}{L - 32}$ là $14.00$, $10.67$, $10.29$ và $10.67$ với $L = 64, 128, 256, 512$. Với $L \ge 1024$, nó lớn hơn $\log_2 L + 1 \ge 11$. Vậy tốt nhất là $L = 256$ với $B = 224$.

Theo số phép nhân thực, đó là $4 \cdot 10.29 = 41.1$ khi mỗi phép biến đổi chứa một khối, kém hơn $33$ của tổng trực tiếp. Khi một phép biến đổi chứa hai khối, con số là $20.6$, và cách này tốt hơn. Với các bộ lọc ngắn, khó có gì hơn được tổng trực tiếp.
:::

::: solution exr:fftp-padding
1. Cho $f(d)$ là thương đó. Với $0 < d < 1$, đạo hàm của $\log f$ là $\pi \cot \pi d - \frac\pi N \cot \frac{\pi d}{N} = \frac1d \big( g(\pi d) - g(\tfrac{\pi d}{N}) \big)$ với $g(v) = v \cot v$. Trên $(0, \pi)$, ta có $g'(v) = \frac{\sin 2v - 2v}{2 \sin^2 v} < 0$, nên $g(\pi d) < g(\frac{\pi d}{N})$ với $N \ge 2$, và $f$ giảm. Với $1 \le d \le \frac N2$, ta có $f(d) \le \frac{1}{\sin(\pi/N)} < \frac{1}{\sin(\pi/(2N))} = f(\frac12)$.
2. Phần tử $j$ của biến đổi đã đệm là giá trị của đường cong tại vị trí $\frac{jN}{L}$ tính theo các ngăn cũ. Theo @prop:fftp-leakage, độ lớn của nó là $\lvert A \rvert f(d)$, trong đó $d$ là khoảng cách từ $\frac{jN}{L}$ đến $p$ theo đường tròn có độ dài $N$, và $f(0) = N$. Phần tử gần nhất có $d \le \frac{N}{2L} \le \frac12$. Theo phần 1, mọi phần tử có khoảng cách lớn hơn đều nhỏ hơn. Vậy phần tử lớn nhất là một phần tử gần nhất, và sai số không quá $\frac{N}{2L}$ ngăn, tức là $\frac{N}{2L} \cdot \frac FN = \frac{F}{2L}$.
3. Số đọc cũ sai không quá $\frac{F}{2N}$ và số đọc mới sai không quá $\frac{F}{2L}$. Vậy số đọc dời đi không quá $\frac{F}{2N} + \frac{F}{2L}$. Với 440 Hz, các vị trí là $56.32$ và $4 \cdot 56.32 = 225.28$. Số đọc dời từ ngăn 56 đến ngăn 225, từ $437.5$ đến $439.45$ Hz, tức là dời $1.95$ Hz. Âm của ta là một côsin chứ không phải một âm phức, nhưng phần ở $-440$ Hz nhỏ ở đây, và chương trình tìm thấy cùng các ngăn đó.
:::

::: solution exr:fftp-noise-bandwidth
1. $\mathbb{E}\, \lvert Y[k] \rvert^2 = \sum_{n,m} w[n]\, w[m]\, \mathbb{E}(x[n]\, x[m])\, e^{-2\pi i k(n-m)/N}$. Với nhiễu trắng, trung bình là $\sigma^2$ khi $n = m$ và $0$ trong trường hợp còn lại.
2. Âm cho $Y[k] = A \sum_n w[n]$. Tỉ số là $\frac{A^2 (\sum w[n])^2}{\sigma^2 \sum w[n]^2} = \frac{A^2 N}{\sigma^2 b}$ với $b = \frac{N \sum w[n]^2}{(\sum w[n])^2}$.
3. Theo bất đẳng thức Cauchy-Schwarz, $(\sum_n w[n] \cdot 1)^2 \le N \sum_n w[n]^2$, nên $b \ge 1$. Dấu bằng chỉ xảy ra nếu $w$ không đổi trên $0, \dots, N - 1$, tức là cửa sổ chữ nhật sai khác một thừa số. Với cửa sổ Hann, $b = 1.5$, và $10 \log_{10} 1.5 = 1.76$ dB. Vậy độ cao của âm so với nhiễu giảm đi $1.76$ dB. Đây là cái giá của các búp phụ thấp.
:::

::: solution exr:fftp-toeplitz-product
(a) $(Cx)[j] = \sum_k c[(j - k) \bmod N]\, x[k] = (c \circledast x)[j]$. Với vectơ $x[k] = e^{2\pi i k\ell/N}$, đặt $n = (j - k) \bmod N$. Khi $k$ chạy qua $0, \dots, N - 1$ thì $n$ cũng vậy, và $x[k] = e^{2\pi i (j - n)\ell/N}$. Vậy $(Cx)[j] = e^{2\pi i j\ell/N} \sum_n c[n]\, e^{-2\pi i n\ell/N}$, và tổng này là phần tử $\ell$ của biến đổi của $c$.

(b) Các chỗ $0, \dots, N - 1$ và $L - N + 1, \dots, L - 1$ khác nhau vì $L - N + 1 \ge N$. Vậy $c$ được định nghĩa đúng đắn. Cho $0 \le j, k < N$. Nếu $j \ge k$ thì phần tử của ma trận tuần hoàn là $c[j - k] = t[j - k]$. Nếu $j < k$ thì nó là $c[L - (k - j)] = t[-(k - j)] = t[j - k]$. Vậy khối đó là $T$. Trong tích với $(x, 0)$, chỉ $N$ cột đầu có vai trò, và $N$ hàng đầu cho $Tx$.

$N$ vectơ trong (a) là một cơ sở của $\mathbb{C}^N$ và không phụ thuộc vào $c$. Trong cơ sở này, mọi ma trận tuần hoàn đều là ma trận chéo, và các ma trận chéo giao hoán với nhau. Nếu $C$ khả nghịch thì không trị riêng nào bằng $0$. Cho $d$ là tín hiệu mà các phần tử của biến đổi của nó là một chia cho các trị riêng. Trong cơ sở này, ma trận tuần hoàn của $d$ là nghịch đảo, nên nó là $C^{-1}$.
:::

::: solution exr:fftp-rotation
Theo @thm:independence-product-density, $Z$ có mật độ đồng thời $f(z) = (2\pi)^{-N/2} e^{-\lVert z \rVert^2/2}$. Ánh xạ $z \mapsto Qz$ có nghịch đảo $y \mapsto Q^{\mathsf T} y$ với $\lvert \det Q^{\mathsf T} \rvert = 1$ và $\lVert Q^{\mathsf T} y \rVert = \lVert y \rVert$. Theo @prop:cvar-density, $QZ$ có mật độ $f(Q^{\mathsf T} y) = f(y)$. Đây lại là tích của $N$ mật độ chuẩn tắc, nên các phần tử của $QZ$ độc lập và có phân phối chuẩn tắc.

Với các dấu, cho $U = \frac{Z_1 + Z_2}{\sqrt2}$ và $V = \frac{Z_1 - Z_2}{\sqrt2}$. Nếu $Z_1 = Z_2$ thì $V = 0$ và $\lvert U \rvert = \sqrt2$. Trong trường hợp còn lại, $U = 0$ và $\lvert V \rvert = \sqrt2$. Vậy $\mathbb{P}(U = 0, V = 0) = 0$, trong khi $\mathbb{P}(U = 0)\, \mathbb{P}(V = 0) = \frac14$. Chúng không tương quan nhưng không độc lập.
:::

::: solution exr:fftp-largest-ordinate
1. Giá trị lớn nhất không quá $s\sigma^2$ đúng khi cả $m$ tung độ đều như vậy. Chúng độc lập, và mỗi tung độ thỏa mãn $\mathbb{P}(I[k] \le s\sigma^2) = 1 - e^{-s}$, theo @thm:fftp-periodogram. Vậy xác suất là $(1 - e^{-s})^m$, và @eq:fftp-largest là xác suất của biến cố đối. Nó giảm từ $1$ tại $s = 0$ về $0$, liên tục và ngặt. Giải $1 - (1 - e^{-s})^m = \alpha$: $e^{-s} = 1 - (1 - \alpha)^{1/m}$.
2. Với $s = \log m + v$, dương khi $m$ lớn, ta có $e^{-s} = \frac{e^{-v}}{m}$. Và $\big( 1 - \frac{e^{-v}}{m} \big)^m \to e^{-e^{-v}}$.
3. Đặt $1 - e^{-e^{-v}} = 0.05$. Khi đó $v = -\log(-\log 0.95) = 2.970$, và $\log 511 = 6.236$. Tổng là $9.207$, bằng giá trị chính xác ở mọi chữ số được in ra.
:::

::: solution exr:fftp-toeplitz-inverse
Lấy $t[0] = 1$, $t[\pm 1] = \frac12$ và $t[\pm 2] = 0$. Khi đó
$$ T = \begin{pmatrix} 1 & \frac12 & 0 \\ \frac12 & 1 & \frac12 \\ 0 & \frac12 & 1 \end{pmatrix} , \qquad T^{-1} = \frac12 \begin{pmatrix} 3 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 3 \end{pmatrix} . $$
Nhân ra để kiểm tra: hàng đầu của $T$ nhân với cột đầu của $T^{-1}$ là $\frac12 (3 - 1) = 1$, và các tích khác cũng đơn giản như vậy. Đường chéo của $T^{-1}$ không phải là hằng.

Cho $J$ là ma trận đảo ngược thứ tự của các phần tử, $J_{jk} = 1$ khi $j + k = N - 1$ và $0$ trong trường hợp còn lại. Khi đó $J^2 = I$, và $(JT^{\mathsf T}J)_{jk} = T_{N-1-k,\, N-1-j} = t[j - k] = T_{jk}$. Lấy nghịch đảo: $S = J S^{\mathsf T} J$, chính là điều cần chứng minh. Vậy nghịch đảo giữ lại một tính đối xứng của $T$, phép phản xạ qua đường chéo phụ.
:::

::: solution exr:fftp-rader
1. Với $k = 0$, phần tử là tổng của $x$. Với $k = g^r$, các số hạng có $n \ne 0$ có thể được xếp theo $n = g^{-q}$, $0 \le q \le p - 2$, với các lũy thừa lấy modulo $p$. Số mũ $kn$ là $g^{r - q}$ modulo $p$. Vậy
$$ X[g^r] = x[0] + \sum_{q=0}^{p-2} x[g^{-q}]\, e^{-2\pi i g^{r-q}/p} = x[0] + (a \circledast b)[r] , $$
với $a[q] = x[g^{-q}]$ và $b[q] = e^{-2\pi i g^q/p}$. Cả hai có chu kỳ $p - 1$ theo $q$, theo định lý Fermat.
2. Các lũy thừa của $2$ modulo $5$ là $1, 2, 4, 3$, và các lũy thừa của $2^{-1} = 3$ là $1, 3, 4, 2$. Vậy $a = (1, 3, 4, 2)$, và $b = (w, w^2, w^4, w^3)$ với $w = e^{-2\pi i/5}$. Với $r = 0$, ta được $a[0] b[0] + a[1] b[3] + a[2] b[2] + a[3] b[1] = w + 3w^3 + 4w^4 + 2w^2 = -2.5 + 3.4410\, i$, như trong @ex:fftp-length-five.
3. Tích chập có độ dài $p - 1$, không bao giờ nguyên tố khi $p \ge 5$. Nếu $p - 1$ chỉ có các thừa số nhỏ, như với $p = 257$ hoặc $p = 1009$ với $1008 = 2^4 \cdot 3^2 \cdot 7$, thì hai biến đổi độ dài $p - 1$ bằng @alg:fftp-mixed là đủ. Chúng ngắn hơn độ dài $L \ge 2p - 1$ của Bluestein. Nếu $p - 1$ có một thừa số nguyên tố lớn, chẳng hạn $p = 2p' + 1$ với một số nguyên tố $p'$, thì người ta cũng đệm tích chập này hoặc dùng thuật toán Bluestein.
:::

::: solution exr:fftp-split-radix
1. Tách tổng @eq:fftp-dft theo phần dư của $n$ modulo $4$, gộp hai phần dư chẵn lại: $X[k] = E[k] + w^k A[k] + w^{3k} B[k]$, trong đó $E$ có chu kỳ $\frac N2$ theo $k$ và $A$, $B$ có chu kỳ $\frac N4$. Đây là công thức thứ nhất. Với $k + \frac N2$, cả $w^k$ và $w^{3k}$ đều đổi dấu. Với $k + \frac N4$, chúng nhận thêm các thừa số $w^{N/4} = -i$ và $w^{3N/4} = i$, nên $S$ trở thành $-iD$. Với $k + \frac{3N}{4}$, các thừa số là $i$ và $-i$.
2. Với mỗi $k$ có hai phép nhân với hệ số xoay, $12$ phép toán, và sáu phép cộng phức, $12$ phép toán: $S$, $D$ và bốn đầu ra. Phép nhân với $i$ đổi chỗ hai số và không tốn gì. Với $\frac N4$ giá trị của $k$, tổng cộng là $6N$. Tại $k = 0$, hai phép nhân không tốn gì, và ta tiết kiệm được $12$. Tại $k = \frac N8$, các hệ số là $\frac{1 - i}{\sqrt2}$ và $\frac{-1 - i}{\sqrt2}$, mỗi hệ số tốn bốn phép toán, và ta tiết kiệm được $4$. Điều này cho hệ thức truy hồi với $N \ge 8$. Các giá trị ban đầu là $T(1) = 0$, $T(2) = 4$ và $T(4) = T(2) + 2T(1) + 24 - 12 = 16$. Công thức cho $4$ và $16$ với $N = 2$ và $N = 4$. Nếu nó đúng với $\frac N2$ và $\frac N4$ thì với $t = \log_2 N$
$$ T(N) = \big( 2N(t-1) - 3N + 8 \big) + 2 \big( N(t-2) - \tfrac{3N}{2} + 8 \big) + 6N - 16 = 4Nt - 6N + 8 . $$
3. Cơ số 2 áp dụng hai lần nhân các mẫu của $B$ trước với $w^{2k}$ rồi sau với $w^k$. Cơ số tách gộp cả hai vào một phép nhân với $w^{3k}$. Phần chẵn không có hệ số xoay nào ở bước này, nên ở đó cơ số 2 đã là lựa chọn tốt hơn.
:::

::: solution exr:fftp-toeplitz-steps
Chương trình là `SolveToeplitz` trong `examples/C6/fft/toeplitz.go`. Nó lấy $L = 2N$ cho các tích với $T_N$. Số bước là khoảng $40$, $92$ và $144$ khi không có bộ tiền điều kiện, và $3$, $3$ và $2$ với ma trận của Strang. Ba số đầu có thể thay đổi một hoặc hai đơn vị trên một máy khác, vì phép làm tròn ảnh hưởng đến phương pháp gradient liên hợp thuần túy.

Với $t[k] = \frac{1}{1 + k^2}$, tổng các phần tử hữu hạn, và $\hat t(\omega) = \frac{\pi \cosh(\pi - \omega)}{\sinh \pi}$ trên $[0, 2\pi]$ có giá trị nhỏ nhất $\frac{\pi}{\sinh \pi} = 0.272$ tại $\omega = \pi$ và giá trị lớn nhất $\pi \coth \pi = 3.153$ tại $0$. Vậy số điều kiện luôn nhỏ hơn $11.6$. Cả hai số bước đều bị chặn: khoảng $26$, $32$ và $32$ bước khi không có bộ tiền điều kiện, và $5$ bước khi có nó với cả ba độ dài. Bộ tiền điều kiện có lợi ít hơn khi số điều kiện vốn đã nhỏ.
:::

::: solution exr:fftp-lean
Bổ đề chính là phát biểu thứ nhất. Phát biểu thứ hai dùng nó hai lần.

```lean
import Mathlib

theorem fftp_dft_dft (N : ℕ) [NeZero N] (x : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft x) = fun n ↦ (N : ℂ) • x (-n) :=
  ZMod.dft_dft x

theorem fftp_dft_four (N : ℕ) [NeZero N] (x : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft (ZMod.dft (ZMod.dft x))) = fun n ↦ (N : ℂ) ^ 2 • x n := by
  rw [ZMod.dft_dft, ZMod.dft_dft]
  funext n
  simp [pow_two, mul_assoc]
```

Nếu $\lambda$ là một trị riêng của phép biến đổi thì $\lambda^4 = N^2$. Vậy $\lambda$ là một trong các số $\sqrt N$, $-\sqrt N$, $i\sqrt N$ và $-i\sqrt N$.
:::
