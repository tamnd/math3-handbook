---
title: "Đổi tốc độ lấy mẫu"
source: content/C6-signal-processing/02-sampling/09-smpl-rate.md
source_hash: "6453c78d"
translator: agent
reviewed_by: ""
---

Đĩa CD âm thanh có $44100$ mẫu mỗi giây, còn âm thanh của phim có $48000$. Để đưa một bài hát từ đĩa CD vào phim, một chương trình phải tính các mẫu mới từ các mẫu cũ. Một bộ lọc làm được việc này.

## Ít mẫu hơn, nhiều mẫu hơn

Lấy tín hiệu có các giá trị $3, 5, 4, 8, 13, 11, 7, 5$ tại $n = 0, \dots, 7$. Cứ hai giá trị giữ lại một, bạn có $3, 4, 13, 7$. Đặt một số không sau mỗi giá trị này, bạn có $3, 0, 4, 0, 13, 0, 7, 0$.

::: definition def:smpl-resampling (Giảm mẫu và tăng mẫu)
Cho $M \ge 1$ là một số nguyên và $x$ là một tín hiệu. **Giảm mẫu** theo $M$ cho tín hiệu $(\downarrow_M x)[n] = x[Mn]$. **Tăng mẫu** theo $M$ cho tín hiệu $\uparrow_M x$ với $(\uparrow_M x)[Mn] = x[n]$, và với giá trị $0$ tại mọi thời điểm không chia hết cho $M$.
:::

::: lean def:smpl-resampling
:::

Cả hai ánh xạ đều tuyến tính, nhưng chúng không bất biến theo thời gian khi $M \ge 2$ (@def:ltis-lti). Nếu bạn dời $x$ đi một bước, $\downarrow_2 x$ nhận nửa kia của các giá trị. Tích chập $h * x$ trong mệnh đề tiếp theo là tích chập của @def:ltis-convolution.

::: proposition prop:smpl-resampling (Các quy tắc khi đổi tốc độ) {lean="none: the rules need the discrete time Fourier transform of l^1 signals as a function on the circle with its sums over the M branches, which the Lean files do not develop"}
Cho $M \ge 1$, và cho $x \in \ell^1$. Với mọi $\omega$ thực:

1. $\widehat{\uparrow_M x}(\omega) = \hat x(M\omega)$.
2. $\widehat{\downarrow_M x}(\omega) = \frac1M \sum_{j=0}^{M-1} \hat x\big( \frac{\omega + 2\pi j}{M} \big)$.

Cho $h \in \ell^1$, và cho $x$ bị chặn. Khi đó:

3. $h * (\downarrow_M x) = \downarrow_M \big( (\uparrow_M h) * x \big)$ và $\uparrow_M (h * x) = (\uparrow_M h) * (\uparrow_M x)$.
:::

::: proof
*Phần 1.* Chỉ các thời điểm $k = Mn$ có đóng góp, nên $\sum_k (\uparrow_M x)[k]\, e^{-ik\omega} = \sum_n x[n]\, e^{-inM\omega}$.

*Phần 2* là @exr:smpl-downsampling. Trung bình của các số $e^{2\pi i jn/M}$ trên $j = 0, \dots, M - 1$ bằng $1$ nếu $M$ chia hết $n$ và bằng $0$ trong trường hợp còn lại, và điều này chọn ra đúng các mẫu cần lấy.

*Phần 3.* Mọi tổng đều hội tụ tuyệt đối. Tại thời điểm $n$, tín hiệu $\downarrow_M ((\uparrow_M h) * x)$ bằng $\sum_k h[k]\, x[Mn - Mk]$, và số này bằng $\sum_k h[k]\, (\downarrow_M x)[n - k]$.

Với quy tắc thứ hai, $((\uparrow_M h) * (\uparrow_M x))[r] = \sum_k h[k]\, (\uparrow_M x)[r - Mk]$. Nếu $M$ không chia hết $r$ thì mọi số hạng bằng $0$. Nếu $r = Mn$ thì tổng là $\sum_k h[k]\, x[n - k]$.
:::

Tăng mẫu co đồ thị của phổ lại, nên $M$ bản sao của băng tần cũ nằm trong một chu kỳ. Phần 2 lại chính là @thm:smpl-spectrum, lần này cho một tín hiệu thay vì cho một hàm. Giảm mẫu cộng $M$ bản sao đã giãn ra, và chúng có thể chồng lên nhau, trừ khi $\hat x$ bằng $0$ với $\frac\pi M \le |\omega| \le \pi$. Vì vậy trước khi giảm mẫu, hãy áp dụng một bộ lọc thông thấp kết thúc tại $\frac\pi M$.

::: pitfall pit:smpl-down-first
Giảm mẫu mà không lọc thì gây ra sự gập. Tín hiệu $x[n] = (-1)^n$ là âm nhanh nhất có thể có. Cứ hai giá trị giữ lại một, bạn được hằng số $1$, âm chậm nhất.
:::

## Đổi tốc độ theo một phân số

Để đi từ tốc độ $F$ đến $\frac LM F$ với các số nguyên $L$ và $M$, hãy dùng ba bước: tăng mẫu theo $L$, lọc, rồi giảm mẫu theo $M$. Bộ lọc làm việc ở tốc độ trung gian $LF$. Nó có hai nhiệm vụ. Nó loại bỏ $L - 1$ bản sao thừa nằm trên $\frac\pi L$, và nó loại bỏ mọi thứ trên $\frac\pi M$ sẽ bị gập. Vậy băng tần của nó kết thúc tại số nhỏ hơn trong hai số $\frac\pi L$ và $\frac\pi M$. Độ lợi của nó là $L$, vì các số không làm cho trung bình của tín hiệu nhỏ đi $L$ lần.

::: example ex:smpl-three-halves (Từ 8000 lên 12000)
Cho $x[n] = \cos(\frac{\pi n}{4})$, một âm $1000$ Hz ở $F = 8000$. Ta muốn có tốc độ $12000$, nên $L = 3$ và $M = 2$.

Sau $\uparrow_3$, tốc độ là $24000$. Theo phần 1, phổ tại $\omega$ là phổ của $x$ tại $3\omega$. Vậy có một âm ở mọi chỗ mà $3\omega = \pm\frac\pi4 + 2\pi k$, tức là, trong $[0, \pi]$, tại $\frac{\pi}{12}$, $\frac{7\pi}{12}$ và $\frac{3\pi}{4}$. Tính theo héc, đó là $1000$, $7000$ và $9000$, mỗi âm có biên độ $\frac13$.

Bộ lọc kết thúc tại số nhỏ hơn trong hai số $\frac\pi3$ và $\frac\pi2$, tức $\frac\pi3$ hay $4000$ Hz, và có độ lợi $3$. Nó để lại $\cos(\frac{\pi n}{12})$. Bây giờ $\downarrow_2$ cho $\cos(\frac{\pi n}{6})$, một âm $1000$ Hz ở tốc độ $12000$.
:::

Ba bước này làm nhiều việc thừa, vì phần lớn đầu vào của bộ lọc là số không và phần lớn đầu ra bị bỏ đi. Nếu $h$ là bộ lọc ở tốc độ trung gian thì kết quả là
$$ y[n] = \big( h * (\uparrow_L x) \big)[Mn] = \sum_k x[k]\, h[Mn - Lk] . $$ {#eq:smpl-resample}
Chương trình `Resample` tính tổng này. Với bộ lọc lý tưởng và $L \ge M$, ta có $h[r] = \operatorname{sinc}(\frac rL)$, nên $y[n] = \sum_k x[k] \operatorname{sinc}(\frac{Mn}{L} - k)$. Đây là chuỗi lấy mẫu tại thời điểm mới $\frac{Mn}{LF}$.

::: example ex:smpl-cd-film (Từ 44100 lên 48000)
Vì $44100 = 300 \cdot 147$ và $48000 = 300 \cdot 160$, ta cần $\frac LM = \frac{160}{147}$. Tốc độ trung gian là $160 \cdot 44100 = 7056000$ Hz. Bộ lọc kết thúc tại $22050$ Hz, số nhỏ hơn trong hai tần số gấp, và có độ lợi $160$.

Giả sử nhân trải trên $64$ mẫu cũ. Khi đó $h$ có $64 \cdot 160 = 10240$ hệ số. Ba bước cần $10240 \cdot 7056000$ phép nhân mỗi giây, khoảng $7 \cdot 10^{10}$. Trong @eq:smpl-resample, mỗi đầu ra chỉ dùng $64$ hệ số trong số đó, nên khối lượng tính toán là $64 \cdot 48000 = 3072000$ phép nhân mỗi giây. Số này nhỏ hơn $160 \cdot 147 = 23520$ lần.
:::

Các quy tắc trong phần 3 của @prop:smpl-resampling cũng tiết kiệm công sức: một bộ lọc $\uparrow_M h$ đứng trước $\downarrow_M$ trở thành bộ lọc $h$ đứng sau nó, ở tốc độ thấp. Các dàn bộ lọc và các chương trình sóng con nhanh được dựng từ hai quy tắc này.

::: check chk:smpl-rate
1. Cho $x[n] = \cos(\frac{3\pi n}{4})$. $\downarrow_2 x$ là âm nào?
2. $L$ và $M$ nào đổi $48000$ thành $32000$ mẫu mỗi giây? Băng tần của bộ lọc kết thúc ở đâu, tính theo héc?
:::
