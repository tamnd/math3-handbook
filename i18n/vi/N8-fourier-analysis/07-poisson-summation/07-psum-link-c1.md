---
title: "Phép nội suy và biến đổi rời rạc"
source: content/N8-fourier-analysis/07-poisson-summation/07-psum-link-c1.md
source_hash: "6eaec33a"
translator: agent
reviewed_by: ""
---

Mục này so sánh chương này với phép nội suy lượng giác của Tập C1.

## Cùng công thức đó trên các nhóm hữu hạn {#sec:psum-c1-link link=C1}

Lấy mẫu một hàm có chu kỳ $2\pi$ tại $N$ điểm cách đều cho $N$ số, và biến đổi Fourier rời rạc của A2 (@def:cip-dft), chia cho $\sqrt N$, biến chúng thành $N$ hệ số $\tilde c_k$. C1 dựng từ chúng đa thức nội suy lượng giác $p$, một tổng các sóng có tần số lên đến khoảng $\frac N2$ (@def:tgi-interpolant). Nó đi qua mọi mẫu (@thm:tgi-interpolant). Vậy $p$ đối với một hàm tuần hoàn cũng như chuỗi $Sf$ của Mục 7.6 đối với một hàm trên đường thẳng.

Nếu $f(x) = \sum_k c_k e^{ikx}$ với $\sum_k |c_k| < \infty$, thì @thm:tgi-aliasing nói rằng
$$ \tilde c_k = \sum_{m \in \mathbb{Z}} c_{k + mN}, \qquad \lVert f - p \rVert_\infty \le 2 \sum_{|k| \ge N/2} |c_k| . $$
Đây là @eq:psum-folding và @eq:psum-aliasing-bound với các tổng thay cho các tích phân: các mẫu gập các tần số theo modulo $N$, và sai số không quá hai lần phần bên ngoài băng tần.

Một công thức bao gồm cả hai: một tổng trên một nhóm con bằng một tổng trên các sóng không đổi trên nhóm con đó. Trên $\mathbb{R}$ nhóm con là $\mathbb{Z}$, và các sóng $e^{2\pi i \xi x}$ bằng $1$ trên $\mathbb{Z}$ là các sóng với $\xi \in \mathbb{Z}$. Với C1 nhóm là đường tròn, nhóm con là tập gồm $N$ điểm lấy mẫu, và các sóng là $e^{imNx}$. Trường hợp $k = 0$ ở trên là $\frac1N \sum_{j=0}^{N-1} f(\frac{2\pi j}{N}) = \sum_m c_{mN}$. Trên một nhóm hữu hạn công thức không cần giải tích. Cho $M = ND$, cho $a$ là một hàm trên $\mathbb{Z}/M$, và cho $\hat a(k) = \sum_{x} a(x) e^{-2\pi i k x/M}$. Các bội của $D$ tạo thành một nhóm con có $N$ phần tử, và
$$ \sum_{j=0}^{N-1} a(jD) = \frac1D \sum_{l=0}^{D-1} \hat a(lN) . $$ {#eq:psum-finite}
Thật vậy, ở vế phải hệ số của $a(x)$ là $\frac1D \sum_l e^{-2\pi i l x/D}$, bằng $1$ khi $D$ chia hết $x$ và $0$ trong các trường hợp khác. Chương 9 bàn về biến đổi Fourier trên các nhóm abel hữu hạn nói chung.

Tính theo định nghĩa, biến đổi rời rạc của $N$ mẫu tốn $N^2$ phép nhân, tức là $1048576$ với $N = 1024$. Biến đổi Fourier nhanh cần $\frac N2 \log_2 N = 5120$ (@thm:tgi-fft-count). Mục 9.6 đếm lại các phép tính từ phía các nhóm.

::: check chk:psum-link-c1
1. Lấy $N = 4$ trong công thức chồng phổ và $f(x) = \cos 5x$. Những $\tilde c_k$ nào khác $0$, và $p$ là sóng nào?
2. Kiểm tra @eq:psum-finite với $M = 4$, $N = D = 2$ và $a = (1, 2, 3, 4)$.
:::
