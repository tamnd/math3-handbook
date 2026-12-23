---
title: "Phổ của các mẫu"
source: content/C6-signal-processing/02-sampling/02-smpl-spectrum.md
source_hash: "7598e7e9"
translator: agent
reviewed_by: ""
---

Một âm thuần gập thành một âm thuần. Một âm thanh là hỗn hợp của nhiều âm thuần, được mô tả bởi [[fourier-transform|biến đổi Fourier]] $\hat f(\xi) = \int f(t)\, e^{-2\pi i t \xi} \, dt$ của nó, với $t$ tính bằng giây và $\xi$ tính bằng héc. Các mẫu giữ lại gì của $\hat f$?

Cho $f(t) = e^{-\pi t^2}$, hàm này là biến đổi của chính nó. Lấy hai mẫu mỗi giây, nên $x[n] = e^{-\pi n^2/4}$. Tổng của tất cả các mẫu là $1 + 2(e^{-\pi/4} + e^{-\pi} + e^{-9\pi/4} + \cdots) = 2.0000139$. Số này gần với $2 \hat f(0) = 2$. Phần còn lại là $2(\hat f(2) + \hat f(-2)) = 4 e^{-4\pi} = 0.0000139$. Vậy các mẫu trộn $\hat f(0)$ với các giá trị của $\hat f$ tại những bội khác của tốc độ lấy mẫu.

## Các bản sao của một phổ

Với một tín hiệu $x$, ta viết $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$, một hàm có chu kỳ $2\pi$. Các số $x[n]$ thuộc về các thời điểm $\frac nF$, nên sóng $e^{2\pi i \xi t}$ có các mẫu $e^{in\omega}$ với $\omega = \frac{2\pi \xi}{F}$. Tần số gấp $\xi = \frac F2$ ứng với $\omega = \pi$.

::: theorem thm:smpl-spectrum (Phổ của các mẫu) {lean="none: Mathlib has the Poisson summation formula, but not the version for the samples of f with the given decay of f and its transform, nor the second part for band-limited functions"}
Cho $F > 0$ và $x[n] = f(\frac nF)$.

1. Cho $f$ liên tục, và giả sử cả $|f(t)|$ và $|\hat f(t)|$ đều không quá $C(1 + |t|)^{-1-\eta}$ với $C, \eta > 0$ nào đó và mọi $t$ thực. Khi đó với mọi $\omega$ thực
$$ \hat x(\omega) = F \sum_k \hat f\Big( \frac{F\omega}{2\pi} + kF \Big) , $$ {#eq:smpl-spectrum}
và cả hai tổng hội tụ tuyệt đối.
2. Cho $f$ có băng tần giới hạn trong $[-\frac W2, \frac W2]$ với $W \le F$, và lấy $f$ liên tục. Khi đó $\sum_n |x[n]|^2$ hữu hạn, chuỗi $\hat x$ hội tụ trong $L^2$ của một chu kỳ, và @eq:smpl-spectrum đúng với hầu hết $\omega$. Với hầu hết $\omega \in [-\pi, \pi]$, đẳng thức đó trở thành $\hat x(\omega) = F \hat f(\frac{F\omega}{2\pi})$.
:::

::: proof
Điều kiện về sự giảm trong phần 1 là giả thiết của @thm:psum-poisson. Vậy ta áp dụng được @cor:psum-aliasing với tốc độ $F$ thay cho $W$. Đặt $\xi = \frac{F\omega}{2\pi}$ trong phương trình @eq:psum-folding của hệ quả đó rồi nhân với $F$.

Với phần 2, $f$ cũng có băng tần giới hạn trong $[-\frac F2, \frac F2]$. Các phương trình @eq:psum-sampling-energy và @eq:psum-band-series, với $F$ thay cho $W$, nói rằng $\sum_n |x[n]|^2 = F \int |f|^2$ và $\hat f(\xi) = \frac1F \sum_n x[n]\, e^{-2\pi i n\xi/F}$ trong $L^2[-\frac F2, \frac F2]$. Đó là khẳng định cuối cùng. Với hầu hết $\xi$ trong khoảng này, mọi $\hat f(\xi + kF)$ với $k \ne 0$ đều bằng $0$. Vậy @eq:smpl-spectrum đúng với hầu hết $\omega \in [-\pi, \pi]$, và cả hai vế của nó có chu kỳ $2\pi$.
:::

Vậy hãy lấy đồ thị của $\hat f$, dời các bản sao của nó đi mọi bội của $F$, rồi cộng chúng lại. @fig:smpl-copies cho thấy hai tốc độ với cùng một phổ.

::: figure fig:smpl-copies {fig=c6-smpl-copies width=0.95}
Các bản sao của một phổ bằng $0$ khi $|\xi| \ge 1$. (a) Ở tốc độ $2.6$ các bản sao tách rời nhau, và dải giữa hai đường đứt nét tại $\pm\frac F2$ chỉ chứa bản sao được tô chứ không có gì khác. (b) Ở tốc độ $1.5$ các bản sao chồng lên nhau. Các mẫu chỉ biết tổng, vẽ bằng nét đứt.
:::

Khung (a) cho thấy ý tưởng nằm sau [[shannon-sampling-theorem|định lý lấy mẫu]]. Nếu $f$ [[band-limited-function|có băng tần giới hạn]] trong $[-\frac W2, \frac W2]$ và $F \ge W$ thì các bản sao không chồng lên nhau. Hãy cắt lấy bản sao ở giữa bằng hàm hộp bằng $\frac1F$ trên $[-\frac F2, \frac F2]$ và bằng $0$ ở ngoài. Hàm hộp này là biến đổi của $\operatorname{sinc}(Ft)$ với $\operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}$, và từ đó ta được chuỗi $f(t) = \sum_n x[n] \operatorname{sinc}(Ft - n)$ của @thm:psum-sampling. Số $W$ nhỏ nhất có thể là [[nyquist-rate|tốc độ Nyquist]] của $f$.

Trong khung (b), hàm hộp cắt ra một phổ sai. Chuỗi cho một hàm khác có cùng các mẫu. Với $f$ như trong phần 1, theo @cor:psum-aliasing, tại mọi $t$ hàm đó sai khác $f$ không quá $2 \int_{|\xi| > F/2} |\hat f(\xi)| \, d\xi$.

::: remark rem:smpl-l2
Một hàm trong $L^2(\mathbb{R})$ chỉ được xác định sai khác một tập có độ đo không, nên các mẫu của nó không có nghĩa. Một hàm liên tục thì có mẫu, nhưng các mẫu có thể quá lớn. Hãy đặt một tam giác có chiều cao $1$ và bề rộng $2^{-|n|}$ tại mỗi số nguyên $n$. Tổng của chúng liên tục và thuộc $L^2(\mathbb{R})$, và mọi mẫu của nó ở tốc độ $1$ đều bằng $1$. Vậy chuỗi $\hat x$ không hội tụ tại $\omega$ nào. Phần 2 loại trừ những hàm như thế.
:::

::: check chk:smpl-spectrum
1. Một phổ bằng $0$ ở ngoài $[-3000, 3000]$ Hz. Tốc độ lấy mẫu là $5000$ Hz. Trong phần nào của dải $[-2500, 2500]$ thì tổng các bản sao có thể sai?
2. Dùng @thm:smpl-spectrum với $\omega = \pi$ và $F = 1$ cho $f(t) = e^{-\pi t^2}$. Bạn được đẳng thức nào, và giá trị chung của hai vế là bao nhiêu, tính đến bốn chữ số thập phân?
:::
