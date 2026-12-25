---
title: "Đọc một phổ"
source: content/C6-signal-processing/03-discrete-fourier-transform/01-fftp-opening.md
source_hash: "14720f3c"
translator: agent
reviewed_by: ""
---

Bản ghi ở phần mở đầu có $N = 1024$ giá trị $x[0], \dots, x[N-1]$, lấy ở tốc độ lấy mẫu $F = 8000$ mỗi giây. [[discrete-fourier-transform|Biến đổi Fourier rời rạc]] biến chúng thành
$$ X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i kn/N} , \qquad k = 0, \dots, N - 1 . $$ {#eq:fftp-dft}
Trong tập này, phép biến đổi không có thừa số đứng trước. Dạng unita của @def:cip-dft là $\frac{1}{\sqrt N} X$. Biến đổi ngược là $x[n] = \frac1N \sum_k X[k]\, e^{2\pi i kn/N}$.

Phần tử $X[k]$ ứng với tần số nào? Sóng $e^{2\pi i kn/N}$ quay $k$ vòng trong $N$ mẫu, tức là trong $\frac NF$ giây. Vậy nó quay $\frac{kF}{N}$ vòng mỗi giây.

::: definition def:fftp-bin (Ngăn tần số)
Cho $N$ mẫu được lấy ở tốc độ $F$. **Ngăn tần số** $k$ là chỉ số $k$ của @eq:fftp-dft cùng với tần số $\frac{kF}{N}$. Khoảng cách giữa hai ngăn kề nhau là $\frac FN$. [Vị trí]{.idx} của một tần số $\nu$ tính theo ngăn là số $p = \frac{\nu N}{F}$, không nhất thiết là số nguyên.
:::

::: lean def:fftp-bin
:::

Các tần số khác nhau $F$ có cùng các mẫu (@prop:smpl-folding). Vì vậy ngăn $k > \frac N2$ cũng ứng với tần số âm $\frac{(k - N)F}{N}$. Mệnh đề tiếp theo cho biết các số $X[k]$ từ đâu mà có. Hãy mở rộng bản ghi bằng cách đặt $x[n] = 0$ với mọi $n \in \mathbb{Z}$ còn lại. Đó là [tín hiệu cắt]{.idx}, và theo @eq:ltis-transform nó có biến đổi $\hat x(\omega) = \sum_{n=0}^{N-1} x[n]\, e^{-in\omega}$.

::: proposition prop:fftp-bins (Các ngăn là mẫu của một đường cong) {lean="none: thư viện này chỉ có phần (c) về bản ghi thực, chưa có việc các ô là mẫu của một đường cong"}
Cho $x[0], \dots, x[N-1]$ là một bản ghi có biến đổi $X$ như trong @eq:fftp-dft, và cho $\hat x$ là biến đổi của tín hiệu cắt.

(a) $X[k] = \hat x\big( \frac{2\pi k}{N} \big)$ với $k = 0, \dots, N - 1$.

(b) Cho $L \ge N$. Biến đổi $Y$ của $x$ sau khi nối thêm $L - N$ số không có $Y[k] = \hat x\big( \frac{2\pi k}{L} \big)$.

(c) Nếu $x$ thực thì $X[N - k] = \overline{X[k]}$ với $1 \le k \le N - 1$. Vậy các phần tử $X[0], \dots, X[\lfloor N/2 \rfloor]$ xác định mọi phần tử khác.
:::

Chứng minh là @exr:fftp-bins. Phần (c) là lý do khiến một chương trình dành cho tín hiệu thực chỉ in ra các ngăn từ $0$ đến $\frac N2$, ứng với các tần số từ $0$ đến tần số gấp $\frac F2$.

Trong @fig:fftp-bins, các ngăn cách nhau $7.8125$ Hz, và 440 Hz có vị trí $\frac{440 \cdot 1024}{8000} = 56.32$. Phần tử lớn nhất nằm ở ngăn 56, ứng với $437.5$ Hz. Nếu đọc từ phần tử này, biên độ sẽ là $\frac2N \lvert X[56] \rvert = 0.840$ chứ không phải 1. Đỉnh của đường cong nằm giữa hai ngăn, mà ta chỉ thấy các chấm.

## Thêm điểm hay ghi lâu hơn

Theo phần (b), phép [[zero-padding|đệm số không]] tính thêm nhiều điểm của cùng một đường cong. Với 3072 số không, độ dài là 4096 và các ngăn gần nhau hơn bốn lần. Bây giờ phần tử lớn nhất nằm ở ngăn 225, ứng với $439.45$ Hz. Các giá trị cũ vẫn còn đó, cứ bốn ngăn lại có một.

Các điểm mới không tách được những âm mà đường cong đã nhập làm một. Lấy hai âm 440 và 442 Hz, cả hai có dạng $\cos(2\pi \nu n/F)$ với biên độ 1. Trong 1024 mẫu, chúng cách nhau $0.26$ ngăn. Đường cong $\lvert \hat x \rvert$ có một cực đại cao, tại $441.0$ Hz, và thêm bao nhiêu số không cũng không sinh ra cực đại thứ hai. Một bản ghi 4096 mẫu kéo dài nửa giây, và ở đó hai âm cách nhau $1.02$ ngăn. Đường cong của nó có hai cực đại cao, tại $439.7$ và $442.3$ Hz.

Vậy độ dài của bản ghi tính bằng giây quyết định ta có thể tách những âm nào. Theo kinh nghiệm, hai âm cần cách nhau ít nhất một hoặc hai ngăn, tức là hơn nhau một hoặc hai vòng trong thời gian của bản ghi.

::: check chk:fftp-opening
1. Một bản ghi có 2000 mẫu ở tốc độ 48000 mẫu mỗi giây. Các ngăn cách nhau bao nhiêu? Ngăn nào gần 440 Hz nhất?
2. Một bản ghi thực độ dài 8 có $X[1] = 2 - i$ và $X[3] = 4i$. Bạn biết những phần tử nào khác?
3. Bạn cần tách hai âm cách nhau 1 Hz. Bạn phải ghi trong bao lâu, ít nhất là theo quy tắc ở trên? Một tốc độ lấy mẫu cao hơn có giúp gì không?
:::
