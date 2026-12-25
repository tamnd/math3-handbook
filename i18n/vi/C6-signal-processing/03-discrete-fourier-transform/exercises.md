---
title: "Bài tập"
source: content/C6-signal-processing/03-discrete-fourier-transform/exercises.md
source_hash: "a0cd7910"
translator: agent
reviewed_by: ""
---

::: exercise exr:fftp-bin-distance {level=1}
Một bản ghi có $4096$ mẫu ở $44100$ Hz. Các ngăn cách nhau bao nhiêu? Một âm $440$ Hz nằm ở vị trí nào? Bản ghi dài bao nhiêu giây?
:::

::: exercise exr:fftp-half-ones {level=1}
Tính biến đổi của $(1, 1, 1, 1, 0, 0, 0, 0)$. Những phần tử nào bằng $0$, và chúng nói gì về đường cong @eq:fftp-kernel với $N = 4$?
:::

::: exercise exr:fftp-circulant {level=1}
Viết ma trận tuần hoàn có cột đầu tiên $(4, 1, 0, 1)$. Tìm các trị riêng và định thức của nó.
:::

::: exercise exr:fftp-counts {level=1}
Dùng @eq:fftp-cost, tìm số phép nhân của biến đổi cơ số hỗn hợp với $N = 360$, $1000$, $1009$ và $1024$. Bạn có $1009$ mẫu, và được phép bỏ bớt vài mẫu hoặc thêm các số không. Bạn làm gì, và điều gì thay đổi trong phổ?
:::

::: exercise exr:fftp-bins {level=2}
Chứng minh @prop:fftp-bins. Sau đó chứng minh rằng các giá trị $X[0], \dots, X[N-1]$ xác định cả đường cong $\hat x$, nên phép đệm số không chẳng thêm thông tin nào.
:::

::: exercise exr:fftp-hann {level=2}
Chứng minh @prop:fftp-cosine-windows.

1. Viết cửa sổ Hann theo $e^{\pm 2\pi i n/N}$, và tìm (a) và (c) cho nó. Trường hợp tổng quát làm giống hệt.
2. Chứng minh (b) từ các không điểm của @eq:fftp-kernel.
3. Áp dụng cửa sổ Hann cho bản ghi hằng $x[n] = 1$. Những ngăn nào khác $0$?
:::

::: exercise exr:fftp-real {level=2}
Chứng minh @prop:fftp-real. Sau đó thử nó với $x = (0, 1, 2, 3, 4, 5)$ và so sánh với @ex:fftp-length-six.
:::

::: exercise exr:fftp-block-length {level=2}
Một bộ lọc có $33$ hệ số. Tìm lũy thừa của 2 làm cho @eq:fftp-block-cost nhỏ nhất, và chứng minh rằng không có lũy thừa nào của 2 lớn hơn mà tốt hơn. So sánh với tổng trực tiếp theo số phép nhân thực, khi một phép biến đổi chứa một khối và khi nó chứa hai khối.
:::

::: exercise exr:fftp-padding {level=2}
Một âm phức có vị trí $p$ trong một bản ghi độ dài $N$. Ta thêm các số không đến độ dài $L \ge N$ và đọc tần số từ phần tử lớn nhất.

1. Chứng minh rằng $\frac{\lvert \sin \pi d \rvert}{\sin(\pi d/N)}$ giảm với $0 < d < 1$, và rằng với $1 \le d \le \frac N2$ nó nhỏ hơn giá trị tại $d = \frac12$.
2. Suy ra rằng sai số của số đọc không quá $\frac{F}{2L}$.
3. So với $L = N$, số đọc có thể dời đi xa nhất là bao nhiêu? Điều gì xảy ra với âm 440 Hz của ta khi $L = 4096$?
:::

::: exercise exr:fftp-noise-bandwidth {level=2}
Cho $x[n]$ là nhiễu trắng có phương sai $\sigma^2$, và cho $w$ là một hàm cửa sổ độ dài $N$.

1. Chứng minh rằng biến đổi $Y$ của $w[n]\, x[n]$ có $\mathbb{E}\, \lvert Y[k] \rvert^2 = \sigma^2 \sum_n w[n]^2$ với mọi $k$.
2. Một âm $A e^{2\pi i kn/N}$ nằm trên ngăn $k$. Chứng minh rằng tỉ số giữa $\lvert Y[k] \rvert^2$ của nó và nhiễu là $\frac{A^2 N}{\sigma^2 b}$, trong đó $b$ là băng thông nhiễu của @sec:fftp-windows.
3. Chứng minh rằng $b \ge 1$. Khi nào $b = 1$? Tính $b$ theo đêxiben cho cửa sổ Hann.
:::

::: exercise exr:fftp-toeplitz-product {level=3}
Chứng minh @prop:fftp-toeplitz-product. Sau đó chứng minh rằng mọi ma trận tuần hoàn $N \times N$ giao hoán với nhau, và rằng nghịch đảo của một ma trận tuần hoàn khả nghịch là tuần hoàn.
:::

::: exercise exr:fftp-rotation {level=3}
Chứng minh @lem:fftp-rotation bằng các mật độ (@prop:cvar-density). Sau đó chứng minh rằng bổ đề cần đến phân phối chuẩn: cho $Z_1$ và $Z_2$ độc lập, mỗi biến bằng $\pm 1$ với xác suất $\frac12$ cho mỗi giá trị, và xét $\frac{Z_1 + Z_2}{\sqrt2}$ và $\frac{Z_1 - Z_2}{\sqrt2}$.
:::

::: exercise exr:fftp-largest-ordinate {level=3}
1. Chứng minh @prop:fftp-largest-ordinate.
2. Chứng minh rằng $\mathbb{P}(\max I[k] > (\log m + v)\, \sigma^2) \to 1 - e^{-e^{-v}}$ khi $m \to \infty$, với mọi số thực $v$.
3. Phần 2 cho gì với $m = 511$ và $\alpha = 0.05$? So sánh với $9.207$.
:::

::: exercise exr:fftp-toeplitz-inverse {level=3}
Tìm một ma trận Toeplitz đối xứng khả nghịch cỡ $3 \times 3$ có nghịch đảo không phải là ma trận Toeplitz. Sau đó chứng minh rằng nghịch đảo $S$ của một ma trận Toeplitz khả nghịch cỡ $N$ bất kỳ thỏa mãn $S_{jk} = S_{N-1-k,\, N-1-j}$.
:::

::: exercise exr:fftp-rader {level=4 source=rader1968}
Cho $p$ là một số nguyên tố lẻ và $g$ là một căn nguyên thủy modulo $p$, nên các lũy thừa $g^0, \dots, g^{p-2}$ là các số $1, \dots, p - 1$ modulo $p$ theo một thứ tự nào đó.

1. Đặt $n = g^{-q}$ và $k = g^r$ trong @eq:fftp-dft, và chứng minh rằng $X[g^r] - x[0]$ là một tích chập vòng độ dài $p - 1$.
2. Viết hai tín hiệu của tích chập với $p = 5$, $g = 2$ và $x = (0, 1, 2, 3, 4)$, và tính $X[1]$.
3. Với những số nguyên tố nào thì cách này tốt hơn @alg:fftp-bluestein? Đọc trong nguồn xem Rader tính tích chập như thế nào.
:::

::: exercise exr:fftp-split-radix {level=4 source=duhamelhollmann1984}
Cho $N = 2^t \ge 8$. Cho $E$ là biến đổi của $x[2n]$, $A$ là biến đổi của $x[4n + 1]$ và $B$ là biến đổi của $x[4n + 3]$.

1. Với $w = e^{-2\pi i/N}$, $S = w^k A[k] + w^{3k} B[k]$ và $D = w^k A[k] - w^{3k} B[k]$, chứng minh với $0 \le k < \frac N4$ rằng $X[k] = E[k] + S$, $X[k + \frac N2] = E[k] - S$, $X[k + \frac N4] = E[k + \frac N4] - iD$ và $X[k + \frac{3N}{4}] = E[k + \frac N4] + iD$.
2. Đếm các phép toán thực như trong @sec:fftp-factoring. Chứng minh rằng $T(N) = T(\frac N2) + 2T(\frac N4) + 6N - 16$ và suy ra $T(N) = 4N \log_2 N - 6N + 8$.
3. Giải thích bằng lời xem khoản tiết kiệm đến từ đâu.
:::

::: exercise exr:fftp-toeplitz-steps {level=2 compute=true}
Giải $T_N x = b$ có các phần tử $0.9^{\lvert j-k \rvert}$ với $N = 64$, $256$ và $1024$ bằng @alg:pcd-pcg, tính các tích bằng phép biến đổi. Lấy $b = (1, \dots, 1)$ và dừng khi phần dư tương đối đạt $10^{-10}$. In số bước khi không có bộ tiền điều kiện và khi dùng ma trận của Strang. Sau đó thử các phần tử $\frac{1}{1 + \lvert j - k \rvert^2}$.
:::

::: exercise exr:fftp-lean {level=2 lean=true}
Trong Mathlib, biến đổi của `x : ZMod N → ℂ` là `ZMod.dft x`, tức tổng @eq:fftp-dft không có thừa số. Chứng minh trong Lean rằng biến đổi của biến đổi là $N\, x[-n]$, bằng bổ đề `ZMod.dft_dft`. Suy ra rằng bốn lần biến đổi liên tiếp cho $N^2 x$. Ma trận của phép biến đổi có thể có những trị riêng nào?
:::

::: lean exr:fftp-lean
:::

## Cùng trao đổi

- Một người bạn thêm các số không vào một bản ghi cho đến khi nó dài gấp 16 lần và nói: "Bây giờ độ phân giải của tôi tốt hơn 16 lần." Điều gì trong câu này đúng, và điều gì không đúng?
- Bản ghi nhiễu của bạn cho một chu kỳ đồ lởm chởm. Có người đề nghị ghi thêm một giờ nữa. Khi nào thì việc này có ích, và bạn phải thay đổi gì trong cách phân tích?
- Dự án: ghi một nốt kéo dài của một nhạc cụ hoặc của giọng bạn trong vài giây. Chọn một cửa sổ và một độ dài, tìm tần số của các đỉnh lớn nhất, và dùng @prop:fftp-largest-ordinate để kiểm định xem những đỉnh nào nhô lên trên nhiễu của một bản ghi im lặng trong cùng căn phòng.
